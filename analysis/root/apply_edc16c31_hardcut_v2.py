#!/usr/bin/env python3
"""Build the corrected v2 EDC16C31 4250 rpm hardcut with retarded SOI.

EdcMasterHP's SOI layout is:
    rows    = RPM   (16 values: 500 .. 5000)
    columns = IQ    (16 values: raw 0 .. 7500; factor 0.01)
The first axis array at map-64 is RPM and the second axis at map-32 is IQ.
This script leaves both SOI axis arrays stock and retards ONLY the high-IQ
columns in RPM rows at/after the hardcut limit. Earlier rows stay stock.

v2 calibration:
  * SVRL remains at its stock 5250 rpm as an over-speed backup.
  * The three Nm->IQ maps get a zero-fuel row at 4250 rpm. Rows at 4248
    and 4249 rpm stay at high fuel output, giving a one-rpm fuel wall.
  * Main/other torque limiters hold 5400 (540.0 Nm raw) through 4249 rpm
    and drop to zero at 4250 rpm. The stationary limiter is extended in
    the same way so neutral can reach the wall.
  * SOI rows are RPM 4000, 4250, 4500, 5000. Rows at/after 4250 rpm
    (indices 13, 14, 15) get the high-IQ ramp in columns 8..15:
    IQ 40 -> -5, 45 -> -8, 50 -> -10, 55 -> -12, 60 -> -13,
    65 -> -14, 70/75 -> -15 deg ATDC. Columns below 40 and RPM rows below
    4250 remain stock. Both SOI axis arrays remain stock.
  * The EDC16 additive calibration checksum at 0xFFBF8 is resealed.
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
CHECKSUM_START_CPU = 0x8DFF80
CHECKSUM_END_CPU = 0x8FFBFB
CHECKSUM_CONST = 0x2FE01B00
CHECKSUM_ADDR = 0xFFBF8
CHECKSUM_MARKER = bytes.fromhex("fadecafe cafeaffe")

CUT_RPM = 4250
RAW_FULL_TORQUE = 5400
TORQUE_AXIS_TAIL = [4244, 4248, 4249, 4250, 5000, 5050]
TORQUE_AXIS_TAIL_MAIN = [4244, 4248, 4249, 4250, 5000, 5010]

TQ2IQ_MAPS = (0xEA5EE, 0xEAAD2, 0xEAD16)
SOI_MAPS = (0xECD2C, 0xECF70, 0xED1B4, 0xEEC5E)
TORQUE_LIMITERS = (
    # (map address, axis address, old axis tail, new axis tail, first raised value index)
    (0xE7CA6, 0xE7C7C, [4200, 4400, 4600, 4800, 5000, 5010], TORQUE_AXIS_TAIL_MAIN, 15),
    (0xE8262, 0xE8238, [4200, 4400, 4600, 4800, 5000, 5050], TORQUE_AXIS_TAIL, 15),
    (0xE82B8, 0xE828E, [4200, 4400, 4600, 4800, 5000, 5050], TORQUE_AXIS_TAIL, 10),
    (0xE830E, 0xE82E4, [4200, 4400, 4600, 4800, 5000, 5050], TORQUE_AXIS_TAIL, 15),
    (0xE838E, 0xE8364, [4200, 4400, 4600, 4800, 5000, 5050], TORQUE_AXIS_TAIL, 15),
)

# TQ2IQ layout used by this binary: columns = torque axis, rows = RPM axis.
TORQUE_AXIS = [0, 250, 500, 750, 1000, 1250, 1500, 1750, 2000,
               2500, 3000, 3500, 4000, 4200, 4400, 4800]
RPM_AXIS_TQ = [0, 200, 400, 600, 800, 1100, 1400, 1700, 2000,
               2500, 3000, 3500, 4000, 4500, 5000, 5500]

# SOI layout shown by EdcMasterHP: rows = RPM axis (stored first at map-64),
# columns = IQ axis (stored second at map-32, raw values 0..7500, factor 0.01).
SOI_RPM_ROWS = [500, 700, 800, 1000, 1250, 1500, 1750, 2000,
                2250, 2500, 3000, 3500, 4000, 4250, 4500, 5000]
SOI_IQ_COLUMNS_RAW = [0, 500, 1000, 1500, 2000, 2500, 3000, 3500,
                      4000, 4500, 5000, 5500, 6000, 6500, 7000, 7500]
SOI_RETARD_FIRST_COLUMN = 8   # raw IQ 4000 -> 40.00 mg/stroke
SOI_RETARD_RAW = -640         # -640 * 0.0234375 = -15.0 deg ATDC
# IQ columns 8..15 are 40, 45, 50, 55, 60, 65, 70, 75 mg/stroke.
SOI_RETARD_RAMP = [-213, -341, -427, -512, -555, -597, -640, -640]
SOI_RETARD_ROWS_4250 = (13, 14, 15)   # RPM rows 4250, 4500, 5000


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def u16s(buf: bytearray | bytes, off: int, count: int) -> list[int]:
    return list(struct.unpack_from(">" + str(count) + "H", buf, off))


def s16s(buf: bytearray | bytes, off: int, count: int) -> list[int]:
    return list(struct.unpack_from(">" + str(count) + "h", buf, off))


def put_u16s(buf: bytearray, off: int, values: list[int]) -> None:
    struct.pack_into(">" + str(len(values)) + "H", buf, off, *values)


def put_s16s(buf: bytearray, off: int, values: list[int]) -> None:
    struct.pack_into(">" + str(len(values)) + "h", buf, off, *values)


def edc16_checksum(buf: bytearray | bytes) -> int:
    """EDC16 additive checksum for the calibration window ending at 0xFFBF7."""
    start = CHECKSUM_START_CPU - CPU_BASE
    end = CHECKSUM_END_CPU - CPU_BASE
    covered = ((end - start) & ~3) + start
    if covered != CHECKSUM_ADDR:
        raise AssertionError("Unexpected checksum coverage")
    acc = 0
    for pos in range(start, covered, 4):
        acc = (acc + struct.unpack_from(">I", buf, pos)[0]) & 0xFFFFFFFF
    return (-(acc + CHECKSUM_CONST)) & 0xFFFFFFFF


def interp(xs, ys, x):
    if x <= xs[0]:
        return float(ys[0])
    if x >= xs[-1]:
        return float(ys[-1])
    j = next(i for i in range(len(xs) - 1) if xs[i] <= x <= xs[i + 1])
    return float(ys[j] + (ys[j + 1] - ys[j]) * (x - xs[j]) / (xs[j + 1] - xs[j]))


def torque_at(buf: bytearray | bytes, rpm: float) -> float:
    """Lowest raw torque permitted by the five 21x1 torque limiters."""
    return min(interp(u16s(buf, a, 21), u16s(buf, m, 21), rpm)
               for m, a, _, _, _ in TORQUE_LIMITERS)


def tq2iq_raw(buf: bytearray | bytes, map_addr: int, rpm: float, torque: float) -> float:
    """TQ2IQ lookup: columns=torque axis at map-64, rows=RPM axis at map-32."""
    tx = u16s(buf, map_addr - 64, 16)
    rx = u16s(buf, map_addr - 32, 16)
    rows = [u16s(buf, map_addr + r * 32, 16) for r in range(16)]
    if rpm <= rx[0]:
        row = [float(v) for v in rows[0]]
    elif rpm >= rx[-1]:
        row = [float(v) for v in rows[-1]]
    else:
        j = next(i for i in range(15) if rx[i] <= rpm <= rx[i + 1])
        f = (rpm - rx[j]) / (rx[j + 1] - rx[j])
        row = [rows[j][k] * (1 - f) + rows[j + 1][k] * f for k in range(16)]
    return interp(tx, row, torque)


def soi_deg(buf: bytearray | bytes, map_addr: int, rpm: float, iq_mg: float) -> float:
    """SOI lookup in EdcMasterHP orientation: rows=RPM, columns=IQ."""
    rx = u16s(buf, map_addr - 64, 16)          # row axis: RPM
    iqx = u16s(buf, map_addr - 32, 16)         # column axis: IQ*100? factor .01
    rows = [s16s(buf, map_addr + r * 32, 16) for r in range(16)]
    iq_raw = iq_mg * 100.0
    # Interpolate along IQ columns for each RPM row, then along RPM rows.
    per_row = [interp(iqx, row, iq_raw) for row in rows]
    raw_deg = interp(rx, per_row, rpm)
    return raw_deg * 0.0234375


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
    if orig.count(CHECKSUM_MARKER) != 2:
        raise SystemExit("Expected two EDC16 calibration checksum descriptor records")

    original_checksum = int.from_bytes(orig[CHECKSUM_ADDR:CHECKSUM_ADDR + 4], "big")
    if original_checksum != edc16_checksum(orig):
        raise SystemExit("Original file does not pass its EDC16 calibration checksum")
    if u16s(orig, 0xE8200, 1) != [5250]:
        raise SystemExit("Unexpected stock SVRL")

    # ---- Validate the stock maps and record their original values. -----------
    old_soi: dict[str, list[list[int]]] = {}
    for m in SOI_MAPS:
        if u16s(orig, m - 64, 16) != SOI_RPM_ROWS or u16s(orig, m - 32, 16) != SOI_IQ_COLUMNS_RAW:
            raise SystemExit(f"Unexpected SOI layout at 0x{m:X}")
        old_soi[f"0x{m:X}"] = [s16s(orig, m + r * 32, 16) for r in range(16)]

    old_tq2iq: dict[str, list[list[int]]] = {}
    for m in TQ2IQ_MAPS:
        if u16s(orig, m - 64, 16) != TORQUE_AXIS or u16s(orig, m - 32, 16) != RPM_AXIS_TQ:
            raise SystemExit(f"Unexpected TQ2IQ axis layout at 0x{m:X}")
        old_tq2iq[f"0x{m:X}"] = [u16s(orig, m + r * 32, 16) for r in range(16)]

    old_torque: dict[str, list[int]] = {}
    for map_addr, axis_addr, old_tail, _, _ in TORQUE_LIMITERS:
        ax = u16s(orig, axis_addr, 21)
        if ax[-6:] != old_tail or ax != sorted(ax):
            raise SystemExit(f"Unexpected 21x1 torque-limiter axis at 0x{axis_addr:X}")
        old_torque[f"0x{map_addr:X}"] = u16s(orig, map_addr, 21)

    # ---- Build the corrected v2 image. ---------------------------------------
    out = bytearray(orig)
    edits: list[dict] = []

    # A) Full-torque plateau through 4249 rpm, then a zero-torque step at 4250.
    for map_addr, axis_addr, old_tail, new_tail, first_raise in TORQUE_LIMITERS:
        before_axis = u16s(orig, axis_addr, 21)
        put_u16s(out, axis_addr + 15 * 2, new_tail)
        before_values = old_torque[f"0x{map_addr:X}"]
        after_values = list(before_values)
        for idx in range(first_raise, 18):
            after_values[idx] = RAW_FULL_TORQUE
        for idx in range(18, 21):
            after_values[idx] = 0
        put_u16s(out, map_addr, after_values)
        edits.append({
            "name": "Torque limiter: full plateau to 4249 rpm, zero at 4250 rpm",
            "map_address": f"0x{map_addr:X}", "axis_address": f"0x{axis_addr:X}",
            "axis_before_tail": before_axis[-6:], "axis_after_tail": new_tail,
            "values_before": before_values, "values_after": after_values,
        })

    # B) Nm->IQ conversion wall: 4248 and 4249 normal, 4250 row all zero.
    #    This map is stored with columns=torque axis and rows=RPM axis.
    for m in TQ2IQ_MAPS:
        axis_addr = m - 32 + 13 * 2
        before_axis = u16s(orig, axis_addr, 3)
        put_u16s(out, axis_addr, [4248, 4249, 4250])
        row15 = m + 15 * 32
        out[row15:row15 + 32] = b"\x00" * 32
        edits.append({
            "name": "Nm->IQ RPM tail", "address": f"0x{axis_addr:X}",
            "before": before_axis, "after": [4248, 4249, 4250],
        })
        edits.append({
            "name": "Nm->IQ 4250 rpm row zeroed", "address": f"0x{row15:X}",
            "before": old_tq2iq[f"0x{m:X}"][15], "after": [0] * 16,
        })

    # C) SOI: RETAIN both stock axes. Retard ONLY high-IQ columns in RPM rows
    #    at/after the limiter. Rows and columns below the thresholds stay stock.
    soi_summary: dict[str, dict] = {}
    for m in SOI_MAPS:
        orig_rows = old_soi[f"0x{m:X}"]
        for row_index in SOI_RETARD_ROWS_4250:
            new_row = list(orig_rows[row_index])
            old_row = list(orig_rows[row_index])
            new_row[SOI_RETARD_FIRST_COLUMN:] = SOI_RETARD_RAMP
            put_s16s(out, m + row_index * 32, new_row)
            soi_summary.setdefault(f"0x{m:X}", {})[str(SOI_RPM_ROWS[row_index])] = {
                "raw_before": old_row, "raw_after": new_row,
            }
        edits.append({
            "name": "SOI: high-IQ columns only, in RPM rows at/after 4250 rpm",
            "map_address": f"0x{m:X}", "rpm_axis_address": f"0x{m-64:X}",
            "iq_axis_address": f"0x{m-32:X}", "axes_changed": False,
            "rpm_rows_changed": [SOI_RPM_ROWS[i] for i in SOI_RETARD_ROWS_4250],
            "iq_columns_changed_raw": SOI_IQ_COLUMNS_RAW[SOI_RETARD_FIRST_COLUMN:],
            "retard_ramp_raw": SOI_RETARD_RAMP,
            "retard_ramp_deg_atdc": [round(v * 0.0234375, 3) for v in SOI_RETARD_RAMP],
        })

    # D) Reseal the embedded EDC16 additive calibration checksum.
    new_checksum = edc16_checksum(out)
    out[CHECKSUM_ADDR:CHECKSUM_ADDR + 4] = new_checksum.to_bytes(4, "big")
    edits.append({
        "name": "EDC16 calibration checksum", "address": f"0x{CHECKSUM_ADDR:X}",
        "before": f"0x{original_checksum:08X}", "after": f"0x{new_checksum:08X}",
    })

    # ---- Verify exactly which offsets changed. --------------------------------
    allowed: set[int] = set()
    for _, axis_addr, _, _, first_raise in TORQUE_LIMITERS:
        allowed.update(range(axis_addr + 15 * 2, axis_addr + 21 * 2))
    for map_addr, _, _, _, first_raise in TORQUE_LIMITERS:
        allowed.update(range(map_addr + first_raise * 2, map_addr + 21 * 2))
    for m in TQ2IQ_MAPS:
        allowed.update(range(m - 32 + 13 * 2, m - 32 + 16 * 2))
        allowed.update(range(m + 15 * 32, m + 16 * 32))
    for m in SOI_MAPS:
        for row_index in SOI_RETARD_ROWS_4250:
            allowed.update(range(m + row_index * 32 + SOI_RETARD_FIRST_COLUMN * 2,
                                 m + row_index * 32 + 32))
    allowed.update(range(CHECKSUM_ADDR, CHECKSUM_ADDR + 4))

    diff = [i for i, (a, b) in enumerate(zip(orig, out)) if a != b]
    unexpected = sorted(set(diff) - allowed)
    if unexpected:
        raise SystemExit(f"Unexpected modified offsets: {[hex(x) for x in unexpected[:30]]}")
    if edc16_checksum(out) != int.from_bytes(out[CHECKSUM_ADDR:CHECKSUM_ADDR + 4], "big"):
        raise SystemExit("Output checksum did not verify")
    if u16s(out, 0xE8200, 1) != [5250]:
        raise SystemExit("SVRL should remain stock 5250 rpm in v2")

    # Torque and Nm->IQ shape validation.
    torque_check = {str(r): torque_at(out, r) for r in
                    (4000, 4200, 4248, 4249, 4249.5, 4249.9, 4250, 4300)}
    if not all(torque_check[str(r)] == RAW_FULL_TORQUE for r in (4000, 4200, 4248, 4249)):
        raise SystemExit(f"Torque limiter plateau failed: {torque_check}")
    if torque_check["4250"] != 0 or torque_check["4300"] != 0:
        raise SystemExit(f"Torque limiter wall failed: {torque_check}")
    for m in TQ2IQ_MAPS:
        if u16s(out, m - 32, 16)[-3:] != [4248, 4249, 4250] or any(u16s(out, m + 15 * 32, 16)):
            raise SystemExit(f"Nm->IQ wall did not verify at 0x{m:X}")

    # SOI orientation/scope validation against the ORIGINAL axes and rows.
    for m in SOI_MAPS:
        if u16s(out, m - 64, 16) != SOI_RPM_ROWS or u16s(out, m - 32, 16) != SOI_IQ_COLUMNS_RAW:
            raise SystemExit(f"SOI axis was modified unexpectedly at 0x{m:X}")
        for r in range(16):
            got = s16s(out, m + r * 32, 16)
            if r in SOI_RETARD_ROWS_4250:
                expected = old_soi[f"0x{m:X}"][r]
                expected = expected[:SOI_RETARD_FIRST_COLUMN] + SOI_RETARD_RAMP
            else:
                expected = old_soi[f"0x{m:X}"][r]
            if got != expected:
                raise SystemExit(f"SOI row {r} failed orientation/shape check at 0x{m:X}")

    # Read-only model for the report.
    model = {}
    for r in (4000, 4100, 4150, 4200, 4230, 4240, 4248, 4249, 4249.2,
              4249.4, 4249.5, 4249.9, 4250):
        trq = torque_at(out, r)
        fuels = [tq2iq_raw(out, m, r, trq) / 100.0 for m in TQ2IQ_MAPS]
        iq_mg = min(fuels)
        sois = [soi_deg(out, m, r, iq_mg) for m in SOI_MAPS]
        model[str(r)] = {
            "torque_raw": round(trq, 3),
            "iq_mg_stroke": [round(v, 3) for v in fuels],
            "command_soi_deg_btc_negative_is_atdc": [round(v, 3) for v in sois],
        }

    out_bytes = bytes(out)
    out_path.write_bytes(out_bytes)

    report = {
        "version": "v2 corrected SOI orientation (RPM rows x IQ columns)",
        "input": str(in_path),
        "input_sha256": sha256(orig),
        "output": str(out_path),
        "output_sha256": sha256(out_bytes),
        "output_size": len(out_bytes),
        "cutoff_rpm": CUT_RPM,
        "svrl_rpm": 5250,
        "soi_layout": "rows=RPM (map-64, 500..5000), columns=IQ (map-32, raw 0..7500)",
        "soi_retard_command": {
            "raw_signed_hex_minus15": f"0x{SOI_RETARD_RAW & 0xFFFF:04X}",
            "factor_deg_per_raw": 0.0234375,
            "retard_rows_rpm": [4250, 4500, 5000],
            "unchanged_rows_below_rpm": 4000,
            "iq_columns_changed_raw": SOI_IQ_COLUMNS_RAW[SOI_RETARD_FIRST_COLUMN:],
            "iq_columns_changed_display": [round(v * 0.01, 2) for v in SOI_IQ_COLUMNS_RAW[SOI_RETARD_FIRST_COLUMN:]],
            "retard_ramp_raw": SOI_RETARD_RAMP,
            "retard_ramp_deg": [round(v * 0.0234375, 3) for v in SOI_RETARD_RAMP],
            "axes_changed": False,
        },
        "unchanged_maps": {
            "injection_duration": {
                "address": "0xF53D2", "status": "stock",
                "rail_axis_bar": [120.0, 1600.0], "iq_axis_mg": [0.0, 85.0],
                "model_duration_us_at_1325bar_80mg": 1004.8,
            },
            "rail_pressure_targets": {
                "0xFC488_at_4250_max_column_raw": 14750,
                "0xFCA0A_at_4250_max_column_raw": 13250,
                "status": "stock; targets remain in place",
            },
            "soi_ceiling_0xEEEC4": "stock; 23.9-25.5 deg BTDC maximum ceiling; -15 deg ATDC is below it",
        },
        "edits": edits,
        "soi_rows_changed": soi_summary,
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
        "model_at_points": model,
    }
    if args.report:
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in
                      ("version", "input_sha256", "output_sha256", "cutoff_rpm",
                       "changed_byte_count", "checksum")}, indent=2))
    print(f"Wrote {out_path} ({len(out_bytes)} bytes)")
    print(f"Modified {len(diff)} byte offsets; all changes verified in allowed calibration ranges.")


if __name__ == "__main__":
    main()
