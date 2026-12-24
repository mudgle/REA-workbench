#!/usr/bin/env python3
"""Make a fuel-cut hardcut ("popcorn") limiter for this EDC16C31 image.

Target: BMW EDC16C31 calibration image, SW 1037361891 / 388AC63B.
Chosen cutoff: 4250 rpm, all gears.

The screenshot's "IQ to Nm Conversion" maps are the ECU's Nm->IQ conversion
maps. Each has a 16-entry rpm row axis immediately before its 16x16 data.
The tail of each row axis is reshaped to 4248/4249/4250 rpm, and the 4250 rpm
row is zeroed. That makes requested fuel quantity collapse from normal to
zero in the last rpm, instead of the stock soft torque taper above ~4400.

E82B8 is the stationary/neutral torque limiter. Its high-rpm tail is replaced
with the high-rpm tail from the normal limiter at E8262, so the neutral
limiter no longer stops the engine before it can reach the new 4250 rpm wall.
SVRL is also set to 4250 rpm as the rev-limit threshold.

Finally the EDC16 additive checksum block declared at E0078/E00A0 is resealed.
The input image is only read; the output is written to a separate path.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import struct
from pathlib import Path


EXPECTED_INPUT_SHA256 = "3f43fdf63c7c0780ee5f3b1b771fab44e6cc8b8c8309abd6d8db7f097ebfcba8"
SIZE = 0x200000
CPU_BASE = 0x800000

SVRL = 0xE8200
STATIONARY_TL = 0xE82B8
NORMAL_TL = 0xE8262
TQ2IQ_MAPS = (0xEA5EE, 0xEAAD2, 0xEAD16)
RPM_AXIS_LEN = 16
MAP_COLS = 16
CUT_RPM = 4250

CHECKSUM_START_CPU = 0x8DFF80
CHECKSUM_END_CPU = 0x8FFBFB
CHECKSUM_CONST = 0x2FE01B00
CHECKSUM_ADDR = 0xFFBF8
CHECKSUM_MARKER = bytes.fromhex("fadecafe cafeaffe")


def be16(buf: bytearray | bytes, off: int) -> int:
    return struct.unpack_from(">H", buf, off)[0]


def put_be16(buf: bytearray, off: int, value: int) -> None:
    struct.pack_into(">H", buf, off, value)


def u16s(buf: bytearray | bytes, off: int, count: int) -> list[int]:
    return list(struct.unpack_from(">" + str(count) + "H", buf, off))


def put_u16s(buf: bytearray, off: int, values: list[int]) -> None:
    struct.pack_into(">" + str(len(values)) + "H", buf, off, *values)


def edc16_checksum(buf: bytearray | bytes) -> int:
    """EDC16 additive checksum, as stored big-endian at 0xFFBF8."""
    start = CHECKSUM_START_CPU - CPU_BASE
    end = CHECKSUM_END_CPU - CPU_BASE
    covered = ((end - start) & ~3) + start
    assert covered == CHECKSUM_ADDR
    acc = 0
    for pos in range(start, covered, 4):
        acc = (acc + struct.unpack_from(">I", buf, pos)[0]) & 0xFFFFFFFF
    return (-(acc + CHECKSUM_CONST)) & 0xFFFFFFFF


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rpm_rows(buf: bytearray | bytes, map_addr: int) -> tuple[list[int], list[int]]:
    """Return (torque axis, rpm row axis) for a TQ2IQ map."""
    row_axis_addr = map_addr - 2 * MAP_COLS
    torque_axis_addr = row_axis_addr - 2 * MAP_COLS
    return u16s(buf, torque_axis_addr, 16), u16s(buf, row_axis_addr, 16)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--report", type=Path, default=None)
    args = ap.parse_args()

    in_path: Path = args.input
    out_path: Path = args.output
    if in_path.resolve() == out_path.resolve():
        raise SystemExit("Refusing to overwrite the input; choose a new output path")

    orig = in_path.read_bytes()
    if len(orig) != SIZE:
        raise SystemExit(f"Expected {SIZE} bytes, got {len(orig)}")
    if sha256(orig) != EXPECTED_INPUT_SHA256:
        raise SystemExit("Input SHA-256 does not match the inspected original")

    # Verify the original EDC16 calibration checksum and its two metadata markers.
    if orig.count(CHECKSUM_MARKER) != 2:
        raise SystemExit("Expected two EDC16 calibration checksum markers")
    original_checksum = int.from_bytes(orig[CHECKSUM_ADDR:CHECKSUM_ADDR + 4], "big")
    calculated_original = edc16_checksum(orig)
    if original_checksum != calculated_original:
        raise SystemExit("Original file does not pass its EDC16 calibration checksum")

    # -- Inspect original map values before changing anything. -----------------
    torque_axis = u16s(orig, TQ2IQ_MAPS[0] - 64, 16)
    rpm_axis = u16s(orig, TQ2IQ_MAPS[0] - 32, 16)
    expected_torque_axis = [0, 250, 500, 750, 1000, 1250, 1500, 1750,
                            2000, 2500, 3000, 3500, 4000, 4200, 4400, 4800]
    expected_rpm_axis = [0, 200, 400, 600, 800, 1100, 1400, 1700, 2000,
                         2500, 3000, 3500, 4000, 4500, 5000, 5500]
    if torque_axis != expected_torque_axis or rpm_axis != expected_rpm_axis:
        raise SystemExit("TQ2IQ axis layout does not match the inspected calibration")
    if be16(orig, SVRL) != 5250:
        raise SystemExit("Unexpected stock SVRL value")

    old_tq_values = []
    for m in TQ2IQ_MAPS:
        ta, ra = rpm_rows(orig, m)
        if ta != expected_torque_axis or ra != expected_rpm_axis:
            raise SystemExit(f"Unexpected TQ2IQ layout at 0x{m:X}")
        rows = [u16s(orig, m + r * 32, 16) for r in range(16)]
        if rows[15][1:] != [195, 355, 530, 760, 960, 1300, 1620, 1975,
                             2620, 3320, 4150, 4833, 5842, 6632, 8085]:
            # The first two conversions are identical; EA5EE has a slightly
            # different last row from EAAD2/EAD16. Just require high, non-zero
            # fuel output across the torque columns for the final stock row.
            if max(rows[15]) < 7900:
                raise SystemExit(f"Unexpected final TQ2IQ row at 0x{m:X}")
        old_tq_values.append(rows)

    old_stationary = u16s(orig, STATIONARY_TL, 21)
    normal_tail = u16s(orig, NORMAL_TL, 21)[10:]
    expected_stationary = [4470, 4220, 3500, 3500, 3640, 4450, 4700,
                           4780, 4200, 3800, 3000, 2100, 1700, 1400,
                           1250, 790, 0, 0, 0, 0, 0]
    if old_stationary != expected_stationary:
        raise SystemExit("Unexpected stock stationary torque-limiter values")
    if normal_tail != [5400, 5400, 5400, 5400, 5400, 4850, 4170, 3560,
                       2700, 940, 0]:
        raise SystemExit("Unexpected normal limiter tail at 0xE8262")

    # -- Apply the calibration edits. ------------------------------------------
    out = bytearray(orig)
    edits: list[dict] = []

    # SVRL: 5250 -> 4250 rpm.
    edits.append({"name": "SVRL rev limit", "address": SVRL,
                  "before": be16(orig, SVRL), "after": CUT_RPM})
    put_be16(out, SVRL, CUT_RPM)

    # Reshape the final three RPM rows of each Nm->IQ conversion map:
    # 4000, 4500, 5000, 5500 -> 4000, 4248, 4249, 4250.
    # Rows 13 and 14 retain their stock fuel output; row 15 (4250) is zero.
    new_tail_rpm = [CUT_RPM - 2, CUT_RPM - 1, CUT_RPM]
    for m in TQ2IQ_MAPS:
        axis_addr = m - 32 + 13 * 2
        old_axis_tail = u16s(orig, axis_addr, 3)
        put_u16s(out, axis_addr, new_tail_rpm)
        row15_addr = m + 15 * 32
        out[row15_addr:row15_addr + 32] = b"\x00" * 32
        edits.append({
            "name": "Nm->IQ RPM axis tail", "address": axis_addr,
            "before": old_axis_tail, "after": new_tail_rpm,
        })
        edits.append({
            "name": "Nm->IQ row 15 zeroed",
            "address": row15_addr, "before": old_tq_values[TQ2IQ_MAPS.index(m)][15],
            "after": [0] * 16,
        })

    # Extend the stationary/neutral torque limiter with the normal limiter's
    # high-RPM tail from 3000 rpm onward. This lets free-revving reach 4250
    # instead of being held by the stock stationary taper near 4200-4400 rpm.
    stationary_tail_addr = STATIONARY_TL + 10 * 2
    put_u16s(out, stationary_tail_addr, normal_tail)
    edits.append({
        "name": "Stationary torque limiter high-RPM tail",
        "address": stationary_tail_addr,
        "before": old_stationary[10:], "after": normal_tail,
    })

    # Reseal the calibration checksum declared by the EDC16 metadata markers.
    new_checksum = edc16_checksum(out)
    out[CHECKSUM_ADDR:CHECKSUM_ADDR + 4] = new_checksum.to_bytes(4, "big")
    edits.append({
        "name": "EDC16 calibration checksum", "address": CHECKSUM_ADDR,
        "before": f"0x{original_checksum:08X}", "after": f"0x{new_checksum:08X}",
    })

    # -- Validate that only the intended bytes changed. ------------------------
    diff = [i for i, (a, b) in enumerate(zip(orig, out)) if a != b]
    allowed = set(range(SVRL, SVRL + 2))
    for m in TQ2IQ_MAPS:
        allowed.update(range(m - 32 + 13 * 2, m - 32 + 16 * 2))
        allowed.update(range(m + 15 * 32, m + 16 * 32))
    allowed.update(range(stationary_tail_addr, stationary_tail_addr + 22))
    allowed.update(range(CHECKSUM_ADDR, CHECKSUM_ADDR + 4))
    unexpected = sorted(set(diff) - allowed)
    if unexpected:
        raise SystemExit(f"Unexpected modified offsets: {[hex(x) for x in unexpected[:20]]}")

    if edc16_checksum(out) != int.from_bytes(out[CHECKSUM_ADDR:CHECKSUM_ADDR + 4], "big"):
        raise SystemExit("Output checksum did not verify")
    if be16(out, SVRL) != CUT_RPM:
        raise SystemExit("Output SVRL did not stick")

    final_rows = {}
    for m in TQ2IQ_MAPS:
        _, ra = rpm_rows(out, m)
        rows = [u16s(out, m + r * 32, 16) for r in range(16)]
        if ra != [0, 200, 400, 600, 800, 1100, 1400, 1700, 2000, 2500,
                  3000, 3500, 4000, 4248, 4249, 4250]:
            raise SystemExit(f"Final RPM axis did not verify at 0x{m:X}")
        if any(rows[15]) or max(rows[14]) < 6000 or max(rows[13]) < 6000:
            raise SystemExit(f"Final cut wall did not verify at 0x{m:X}")
        final_rows[f"0x{m:X}"] = {"rpm_axis": ra, "row_14_4249rpm": rows[14],
                                   "row_15_4250rpm": rows[15]}

    # Write a separate, new output file only after all checks pass.
    out_bytes = bytes(out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(out_bytes)

    report = {
        "input": str(in_path),
        "input_sha256": sha256(orig),
        "output": str(out_path),
        "output_sha256": sha256(out_bytes),
        "output_size": len(out_bytes),
        "cutoff_rpm": CUT_RPM,
        "scope": "all gears / neutral included via stationary limiter extension",
        "method": "EDC16C31 Nm->IQ hard cut (zero fuel mapping row at cutoff) + SVRL",
        "edits": edits,
        "changed_byte_count": len(diff),
        "changed_offsets": [f"0x{x:X}" for x in diff],
        "checksum": {
            "algorithm": "EDC16 additive checksum (0x2FE01B00 constant)",
            "covered_range": "0xDFF80..0xFFBF7 (file offsets); 0xFFBF8 checksum",
            "original": f"0x{original_checksum:08X}",
            "output": f"0x{new_checksum:08X}",
            "original_verified": True,
            "output_verified": True,
        },
        "post_edit_maps": final_rows,
    }
    if args.report:
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in
                      ("input_sha256", "output_sha256", "cutoff_rpm",
                       "changed_byte_count", "checksum")}, indent=2))
    print(f"Wrote {out_path} ({len(out_bytes)} bytes)")
    print(f"Modified {len(diff)} byte offsets; all changes verified in allowed map/checksum ranges.")


if __name__ == "__main__":
    main()
