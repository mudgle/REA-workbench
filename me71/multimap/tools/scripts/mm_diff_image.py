#!/usr/bin/env python3
"""mm_diff_image.py - diff two 1 MiB ME7 images and classify every changed run.

Built for one job: compare a stock image against a patched one from another
author (e.g. phila_dot's 8D0907551L multi_map example against the stock L-box we
already have) and say exactly what the patch touched:

  * calibration bank      file 0x10000-0x1FFFF   (map sets / cloned calibration)
  * checksum fields       the 74 records of that image (optional map json)
  * code                   everything below 0x90000 that is not a checksum field
  * free / was-erased     runs whose bytes in A are all 0xFF  <- new code and
                          appended tables live here

For each run it prints file offset, CPU address, length, region and a hex
sample; it also writes a TSV of all runs so nothing is lost to the console.

Usage:
  python mm_diff_image.py --a stock.bin --b patched.bin
  python mm_diff_image.py --a stock.bin --b patched.bin --map out/checksums.json --max 40
"""
import argparse
import json
import os
import sys

CPU_BASE = 0x800000
CAL_START, CAL_END = 0x10000, 0x20000


def runs(a, b):
    out, start, prev = [], None, None
    for i in range(min(len(a), len(b))):
        if a[i] != b[i]:
            if start is None:
                start = i
            prev = i
        elif start is not None:
            out.append((start, prev))
            start = None
    if start is not None:
        out.append((start, prev))
    return out


def checksum_ranges(path):
    """byte ranges covered by the checked fields of the image, if a map is given."""
    if not path or not os.path.exists(path):
        return []
    recs = json.load(open(path))["records"]
    rng = []
    for r in recs:
        n = 8 if r["len"] == 8 else 4
        if r["len"] == 1024:
            n = 1024
        rng.append((r["off"], r["off"] + n - 1))
    return rng


def classify(a, s, e, csums):
    if all(x == 0xFF for x in a[s:e + 1]):
        return "free/was-erased"
    for cs, ce in csums:
        if s >= cs and e <= ce:
            return "checksum field"
    if s >= CAL_START and e < CAL_END:
        return "calibration bank"
    return "code"


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True, help="reference (stock) image")
    ap.add_argument("--b", required=True, help="patched image")
    ap.add_argument("--map", default=None, help="checksum map json (optional)")
    ap.add_argument("--max", type=int, default=60, help="runs to print")
    ap.add_argument("--tsv", default=None, help="write all runs here")
    args = ap.parse_args(argv[1:])

    a = open(args.a, "rb").read()
    b = open(args.b, "rb").read()
    if len(a) != len(b):
        print("size differs: %d vs %d" % (len(a), len(b)))
    csums = checksum_ranges(args.map)

    rs = runs(a, b)
    total = sum(e - s + 1 for s, e in rs)
    print("A  %s  md5 %s" % (os.path.basename(args.a), __import__("hashlib").md5(a).hexdigest()))
    print("B  %s  md5 %s" % (os.path.basename(args.b), __import__("hashlib").md5(b).hexdigest()))
    print("changed: %d bytes in %d runs\n" % (total, len(rs)))

    by = {}
    for s, e in rs:
        k = classify(a, s, e, csums)
        n, t = by.get(k, (0, 0))
        by[k] = (n + e - s + 1, t + 1)
    print("%-20s %10s %8s" % ("region", "bytes", "runs"))
    for k in sorted(by):
        print("%-20s %10d %8d" % (k, by[k][0], by[k][1]))

    print("\n%-12s %-12s %6s  %-18s %s" % ("file off", "cpu", "len", "region", "first bytes"))
    shown = 0
    for s, e in rs:
        k = classify(a, s, e, csums)
        if shown >= args.max:
            print("... (%d more runs, see the tsv)" % (len(rs) - shown))
            break
        sample = " ".join("%02X" % x for x in b[s:s + 8])
        print("0x%07X  0x%06X  %6d  %-18s %s" % (s, CPU_BASE + s, e - s + 1, k, sample))
        shown += 1

    # biggest runs first, useful to find an appended routine
    print("\nlargest runs:")
    for s, e in sorted(rs, key=lambda r: r[0] - r[1])[:10]:
        k = classify(a, s, e, csums)
        print("  0x%07X-0x%07X  %6d B  %s" % (s, e, e - s + 1, k))

    if args.tsv:
        with open(args.tsv, "w", encoding="utf-8") as fh:
            fh.write("file_off\tcpu\tlen\tregion\n")
            for s, e in rs:
                fh.write("0x%07X\t0x%06X\t%d\t%s\n" % (s, CPU_BASE + s, e - s + 1,
                                                       classify(a, s, e, csums)))
        print("\nwrote %s" % args.tsv)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
