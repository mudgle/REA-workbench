#!/usr/bin/env python3
"""mm_locate.py - derive the multimap hook map for an ME7.1 image (WP1).

The installer must never copy hook offsets from another binary: the family shares
the addressing architecture but not the addresses (measured: helper routines sit at
0x803FCE in 4B0907551G, 0x80481E in 4B0907551T, 0x80481A in 8D0907551L).

This tool finds, per image:
  * the calibration bank              (0x810000-0x81FFFF, pages 0x204-0x207)
  * the near-path hook sites          mov dpp0,#0x204  /  mov dpp1,#0x205
  * the far-path hook targets         CALLS targets fed by (r12=offset, r13=0x206|0x207)

Usage:
    python mm_locate.py <image.bin> [--json out.json] [--quiet]
    python mm_locate.py <clean.bin> --expect <hookmap.json>     # audit

Exit status: 0 = counts within the reference band, 1 = out of band / bad image.
"""
import hashlib
import json
import os
import struct
import sys

CPU_BASE = 0x800000
IMG_SIZE = 0x100000
CAL_START, CAL_END = 0x810000, 0x81FFFF
PAGE_NEAR = (0x0204, 0x0205)
PAGE_FAR = (0x0206, 0x0207)
ID_OFF = 0x014250
ID_REQ = ("X22k6", "Dstb1g")

# reference bands, derived from the three measured 2.7T images
BANDS = {"near_dpp0": (30, 45), "near_dpp1": (3, 8), "far_targets": (20, 40)}


def u16(b, i):
    return struct.unpack_from("<H", b, i)[0]


def ident(b):
    """printable EPK-ish dump around the ID area (kept for manual inspection)."""
    raw = b[ID_OFF - 0x10:ID_OFF + 0x50]
    txt = "".join(chr(c) if 0x20 <= c < 0x7F else " " for c in raw)
    return " ".join(txt.split())


def find_epk(b):
    """Locate the EPK/ID string without assuming a fixed offset (it moves between layouts)."""
    i = b.find(b"ME7.1")
    if i < 0:
        return None, ""
    j = i
    while j > 0 and 0x20 <= b[j - 1] < 0x7F:
        j -= 1
    k = i
    while k < len(b) and (0x20 <= b[k] < 0x7F or b[k] in (0x00,)):
        k += 1
    txt = "".join(chr(c) if 0x20 <= c < 0x7F else " " for c in b[j:k])
    return j, " ".join(txt.split())


def find_near(b):
    """word-aligned mov dppN,#imm writes that point at the calibration bank."""
    dpp0, dpp1 = [], []
    limit = min(len(b), 0x90000) - 4
    for i in range(0, limit, 2):
        if b[i] != 0xE6:
            continue
        reg, val = b[i + 1], u16(b, i + 2)
        if reg == 0x00 and val == PAGE_NEAR[0]:
            dpp0.append(i)
        elif reg == 0x01 and val == PAGE_NEAR[1]:
            dpp1.append(i)
    return dpp0, dpp1


def find_far(b):
    """CALLS targets reached with (r12=calibration offset, r13=0x206|0x207)."""
    limit = min(len(b), 0x90000)
    r12, r13 = [], {}
    for i in range(0, limit - 4, 2):
        if b[i] != 0xE6:
            continue
        if b[i + 1] == 0xFC:
            r12.append((i, u16(b, i + 2)))
        elif b[i + 1] == 0xFD:
            r13[i] = u16(b, i + 2)

    pairs = []
    for off, lo in r12:
        for d in range(2, 22, 2):
            if off + d in r13:
                page = r13[off + d]
                phys = (page << 14) | (lo & 0x3FFF)
                if page in PAGE_FAR and CAL_START <= phys <= CAL_END:
                    pairs.append((off, lo, page, phys))
                break

    targets = {}
    for off, lo, page, phys in pairs:
        for d in range(2, 18, 2):
            j = off + d
            if j + 3 < len(b) and b[j] == 0xDA:
                tgt = (b[j + 1] << 16) | u16(b, j + 2)
                # a real helper lives in flash and is not erased
                if not (0x800000 <= tgt < 0x900000):
                    break
                ti = tgt - CPU_BASE
                if ti + 1 >= len(b) or (b[ti] == 0xFF and b[ti + 1] == 0xFF):
                    break
                targets.setdefault(tgt, []).append(off)
                break
    return pairs, targets


def check_image(b, strict=False):
    errs = []
    if len(b) != IMG_SIZE:
        errs.append(f"size 0x{len(b):X}, expected 0x{IMG_SIZE:X}")
    off, epk = find_epk(b)
    if epk is None:
        errs.append("no ME7.1 EPK string found")
    elif strict:
        for need in ID_REQ:
            if need not in epk:
                errs.append(f"EPK missing {need!r} (found: {epk})")
    return errs, epk


def locate(path, strict=False):
    b = open(path, "rb").read()
    errs, epk = check_image(b, strict)
    dpp0, dpp1 = find_near(b)
    pairs, targets = find_far(b)

    # sanity: no hook may sit inside the calibration bank
    bad_near = [o for o in dpp0 + dpp1 if CAL_START <= CPU_BASE + o <= CAL_END]
    bad_far = [t for t in targets if not (0x800000 <= t < 0x900000)]

    res = {
        "image": os.path.abspath(path),
        "md5": hashlib.md5(b).hexdigest(),
        "id_block": epk or "",
        "calibration_bank": {"cpu": f"0x{CAL_START:06X}-0x{CAL_END:06X}"},
        "near": {
            "dpp0_0x204": [f"0x{CPU_BASE + o:06X}" for o in dpp0],
            "dpp1_0x205": [f"0x{CPU_BASE + o:06X}" for o in dpp1],
        },
        "far": {
            "pointer_pairs": len(pairs),
            "targets": {f"0x{t:06X}": len(v) for t, v in sorted(targets.items())},
        },
        "errors": errs + ([f"{len(bad_near)} hook(s) inside calibration bank"] if bad_near else [])
                  + ([f"far target outside flash: {bad_far}"] if bad_far else []),
        "counts": {"near_dpp0": len(dpp0), "near_dpp1": len(dpp1), "far_targets": len(targets)},
    }
    verdict = []
    for k, (lo, hi) in BANDS.items():
        n = res["counts"][k]
        verdict.append(f"{k}={n} {'ok' if lo <= n <= hi else f'OUT OF BAND ({lo}-{hi})'}")
    res["verdict"] = verdict
    res["ok"] = not res["errors"] and all("OUT OF BAND" not in v for v in verdict)
    return res


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    path = argv[1]
    as_json = None
    expect = None
    quiet = "--quiet" in argv
    if "--json" in argv:
        as_json = argv[argv.index("--json") + 1]
    if "--expect" in argv:
        expect = argv[argv.index("--expect") + 1]
    strict = "--strict" in argv

    res = locate(path, strict=strict)
    if as_json:
        json.dump(res, open(as_json, "w"), indent=2)
    if not quiet:
        print(f"image     {res['image']}")
        print(f"md5       {res['md5']}")
        print(f"id block  {res['id_block'][:60]}")
        print(f"near      {res['counts']['near_dpp0']} x dpp0=0x204, "
              f"{res['counts']['near_dpp1']} x dpp1=0x205")
        print(f"far       {res['counts']['far_targets']} targets from "
              f"{res['far']['pointer_pairs']} pointer pairs")
        for v in res["verdict"]:
            print(f"  {v}")
        for e in res["errors"]:
            print(f"  ERROR {e}")
        top = sorted(res["far"]["targets"].items(), key=lambda kv: -kv[1])[:5]
        print("far top   " + ", ".join(f"{k} x{v}" for k, v in top))

    if expect:
        ref = json.load(open(expect))
        diffs = []
        if ref["near"] != res["near"]:
            diffs.append("near hook sites differ")
        a, c = set(ref["far"]["targets"]), set(res["far"]["targets"])
        if a - c:
            diffs.append(f"far targets missing: {sorted(a - c)}")
        if c - a:
            diffs.append(f"far targets extra: {sorted(c - a)}")
        print("audit     " + ("hook map identical to reference" if not diffs else "; ".join(diffs)))
        return 0 if not diffs else 1

    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
