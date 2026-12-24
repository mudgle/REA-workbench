#!/usr/bin/env python3
"""mm_seal.py - deterministic checksum sealer for the 4B0907551G multimap image.

Why this exists
---------------
me7sum discovers the checksum descriptor locations by *pattern searching* the
whole image.  The ME7.1 calibration block (0x810000-0x81FFFF) contains those
descriptors, so cloning the block to 0x888000/0x898000 makes every descriptor
appear twice.  me7sum then reports

    ERROR! Skipping Main Program Checksums.. UNDEFINED
    ERROR! Skipping Multipoint Checksum Block... UNDEFINED

and aborts without writing, because it refuses to guess between two candidates.
That is a *tool* limitation, not an ECU problem: the ECU reads its descriptors
from fixed CPU addresses and never sees the clone.

This tool therefore does what me7sum would have done, but with the descriptor
map taken from the *unmodified master* (where discovery is unambiguous):

  1. `me7sum -r report.txt master.bin` gives the complete record map
     (76 records: 3 CRC32 blocks, 1 CRC32 table, 72 word sums).
  2. The map is saved as JSON and is the authoritative layout for this SW.
  3. For any image derived from the master, every record is recomputed and
     stamped.  Word sums are additive LE16 sums over the record's data ranges,
     with the "substituted pair" rule of csum__common.c:word_sum_subst().
  4. `--self-test` recomputes all records on the untouched master and requires
     every value to reproduce exactly.  If that fails, the model is wrong and
     nothing is sealed.

Record semantics (from the me7sum sources in ../../work/me7sum):
  * word_sum(name, csum_off, ranges):
        S = sum of LE16 words of every range (32-bit accumulator)
        if the 8-byte checksum pair starts inside one of the ranges:
            substitute ~v into the iv field before summing, restore after
        write v=S, iv=~S           (4 bytes when only v is stored)
  * CRC32 blocks:  v = crc32(0, image[start:end+1])  (standard zlib/IEEE)
  * CRC32 table:   a constant 1 KiB table at 0x1E3AA - never written, only
                   checked for "did not move".

A word-sum pair that is inside its own range contributes a constant 0x1FFFE
(v + ~v as 16-bit halves), so recomputation converges after one pass; the
sealer still iterates to a fixpoint and asserts that it converged.

Usage
-----
  # one-off: derive the map from the clean master
  python mm_seal.py --map-out out/checksums.json --from-report out/report_master.txt

  # prove the model against the master (must say PASS)
  python mm_seal.py --map out/checksums.json --self-test \
         --master me71/definition/4B0907551G-350241-original.bin

  # seal a built image
  python mm_seal.py --map out/checksums.json --master <master> --in <built> --out <sealed>
"""
import argparse
import array
import hashlib
import json
import os
import re
import struct
import sys
import zlib

CRC_TABLE_NAME = "CRC32 table"
CRC_BLOCK_NAME = "CRC32 blocks"

RE_HEAD = re.compile(r"^(0x[0-9a-fA-F]+)-(0x[0-9a-fA-F]+)\s+(.*?)\s+CSUM\s*$")
RE_RANGE = re.compile(r"^\s+(0x[0-9a-fA-F]+)-(0x[0-9a-fA-F]+)\s*$")


# --------------------------------------------------------------------------
# report parsing
# --------------------------------------------------------------------------
def parse_report(path):
    """me7sum -r output -> [ {name, off, end, data:[(a,b),...]}, ... ]"""
    recs, cur = [], None
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.rstrip("\r\n")
            m = RE_HEAD.match(line)
            if m:
                cur = {"name": m.group(3).strip(),
                       "off": int(m.group(1), 16),
                       "end": int(m.group(2), 16),
                       "data": []}
                recs.append(cur)
                continue
            m = RE_RANGE.match(line)
            if m and cur is not None:
                cur["data"].append([int(m.group(1), 16), int(m.group(2), 16)])
    for r in recs:
        r["len"] = r["end"] - r["off"] + 1
    return recs


# --------------------------------------------------------------------------
# primitives (exact ports of csum__common.c / csum__vag-csum.c)
# --------------------------------------------------------------------------
def u32(buf, off):
    return struct.unpack_from("<I", buf, off)[0]


def u16(buf, off):
    return struct.unpack_from("<H", buf, off)[0]


def p32(buf, off, val):
    struct.pack_into("<I", buf, off, val & 0xFFFFFFFF)


def word_sum(words, ranges):
    """CalcChecksumBlk16() summed over every range."""
    total = 0
    for a, b in ranges:
        total += sum(words[a >> 1:(b >> 1) + 1])
    return total & 0xFFFFFFFF


def pair_inside(rec):
    """me7sum: nCsumAddr+8 >= r.start && nCsumAddr <= r.end, any block."""
    off = rec["off"]
    return any(a <= off + 8 and off <= b for a, b in rec["data"])


def stored_value(buf, rec):
    return u32(buf, rec["off"])


# --------------------------------------------------------------------------
# per-record compute + stamp
# --------------------------------------------------------------------------
def compute(buf, words, rec):
    """Return the value me7sum would calculate for this record."""
    name = rec["name"]
    if name == CRC_TABLE_NAME:
        return None                      # constant table: verify, never write
    if name == CRC_BLOCK_NAME:
        a, b = rec["data"][0]
        return zlib.crc32(buf[a:b + 1]) & 0xFFFFFFFF
    off = rec["off"]
    if pair_inside(rec):
        v = u32(buf, off)
        saved = u32(buf, off + 4)
        p32(buf, off + 4, ~v & 0xFFFFFFFF)      # substitute so the pair cancels
        s = word_sum(words, rec["data"])
        p32(buf, off + 4, saved)
        return s
    return word_sum(words, rec["data"])


def stamp(buf, words, rec, value):
    """Write the corrected value(s); returns the byte ranges touched."""
    off = rec["off"]
    if rec["len"] == 8:
        p32(buf, off, value)
        p32(buf, off + 4, ~value & 0xFFFFFFFF)
    else:
        p32(buf, off, value)


def seal(buf, recs, max_passes=8):
    """Iterate to a fixpoint, then assert every record verifies."""
    for p in range(1, max_passes + 1):
        before = bytes(buf)
        words = array.array("H")
        words.frombytes(bytes(buf))
        for rec in recs:
            v = compute(buf, words, rec)
            if v is None:
                continue
            stamp(buf, words, rec, v)
        if bytes(buf) == before:
            break
    else:
        raise SystemExit("seal: did not converge after %d passes" % max_passes)

    bad = []
    words = array.array("H")
    words.frombytes(bytes(buf))
    for rec in recs:
        v = compute(buf, words, rec)
        if v is None:
            continue
        if stored_value(buf, rec) != v:
            bad.append((rec["name"], hex(rec["off"]), hex(stored_value(buf, rec)), hex(v)))
    return p, bad


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------
def load_map(path):
    d = json.load(open(path))
    return d["records"], d["master"]


def save_map(recs, master_path, out):
    md5 = hashlib.md5(open(master_path, "rb").read()).hexdigest()
    json.dump({"master": {"path": os.path.relpath(master_path), "md5": md5},
               "records": recs}, open(out, "w"), indent=1)
    return md5


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--map", help="checksum map JSON")
    ap.add_argument("--map-out", help="write the map JSON here")
    ap.add_argument("--from-report", help="me7sum -r report of the clean master")
    ap.add_argument("--master", help="master binary (record source / self-test image)")
    ap.add_argument("--in", dest="inp", help="image to seal")
    ap.add_argument("--out", help="sealed image")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    # --- derive a map ------------------------------------------------------
    if args.map_out:
        if not (args.from_report and args.master):
            raise SystemExit("--map-out needs --from-report and --master")
        recs = parse_report(args.from_report)
        md5 = save_map(recs, args.master, args.map_out)
        n_word = sum(1 for r in recs if r["name"] not in (CRC_TABLE_NAME, CRC_BLOCK_NAME))
        print("map: %d records (%d word sums, %d CRC32 blocks, 1 table) from %s (%s)"
              % (len(recs), n_word, sum(1 for r in recs if r["name"] == CRC_BLOCK_NAME),
                 os.path.basename(args.from_report), md5))
        return 0

    if not args.map:
        raise SystemExit("--map required")
    recs, master_meta = load_map(args.map)

    # --- self test ---------------------------------------------------------
    if args.self_test:
        if not args.master:
            raise SystemExit("--self-test needs --master")
        buf = bytearray(open(args.master, "rb").read())
        words = array.array("H")
        words.frombytes(bytes(buf))
        ok, bad = 0, []
        for rec in recs:
            v = compute(buf, words, rec)
            if v is None:
                continue
            if stored_value(buf, rec) == v:
                ok += 1
            else:
                bad.append((rec["name"], hex(rec["off"]),
                            hex(stored_value(buf, rec)), hex(v)))
        print("self-test on %s: %d/%d records reproduced"
              % (os.path.basename(args.master), ok, ok + len(bad)))
        for b in bad:
            print("  MISMATCH %-24s @%s stored=%s calc=%s" % b)
        if bad:
            print("RESULT: FAIL - checksum model does not match me7sum")
            return 1
        # the constant CRC table must also be byte-identical to the master
        tab = [r for r in recs if r["name"] == CRC_TABLE_NAME]
        if tab:
            r = tab[0]
            print("  %s @%s..%s present, %d bytes"
                  % (CRC_TABLE_NAME, hex(r["off"]), hex(r["end"]), r["len"]))
        print("RESULT: PASS")
        return 0

    # --- seal --------------------------------------------------------------
    if not (args.inp and args.out):
        raise SystemExit("--in and --out required")
    master = bytearray(open(args.master, "rb").read())
    buf = bytearray(open(args.inp, "rb").read())
    if len(buf) != len(master):
        raise SystemExit("size mismatch: %d vs master %d" % (len(buf), len(master)))

    # the CRC table is a constant of the software: refuse if it moved
    for rec in recs:
        if rec["name"] != CRC_TABLE_NAME:
            continue
        a, b = rec["off"], rec["end"] + 1
        if buf[a:b] != master[a:b]:
            raise SystemExit("CRC32 table at 0x%X changed - refusing to seal" % a)

    passes, bad = seal(buf, recs)
    if bad:
        print("seal FAILED:")
        for b in bad:
            print("  %-24s @%s stored=%s calc=%s" % b)
        return 1
    open(args.out, "wb").write(buf)

    # report what actually changed vs. the input
    diff = [i for i in range(len(buf)) if buf[i] != master[i]]
    if not args.quiet:
        print("sealed %s" % args.out)
        print("  passes: %d   records verified: %d" % (passes, len(recs)))
        print("  bytes differing from master: %d" % len(diff))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
