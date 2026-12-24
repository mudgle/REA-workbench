#!/usr/bin/env python3
"""mm_verify.py - prove a built multimap image is what it claims to be.

Checks, all re-derived from the *master* (no trust in the builder):
  1. identity block unchanged
  2. bank 2 / bank 3 == the calibration block of their source tune files
  3. every calibration page constant was redirected by exactly +delta
     (lit mode: 37 dpp0 + 5 dpp1 + 479 r13 + 58 r15 = 579 four-byte immediates)
     or, in stub mode, every far/near hook points at a stub with the right body
  4. the checksum-only registers (r4/r5/r8/r9) were NOT redirected
  5. all 74 checksum records of the master's map verify
  6. the byte diff against the master touches nothing outside
     {banks, redirected page constants, checksum fields, stubs}

Usage:
  python mm_verify.py <master.bin> <built.bin> [delta] [--mode=lit] [--map-csum=...]
"""
import array
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mm_build
import mm_seal

CPU = 0x800000
DELTA = 0x1E
NEAR, NEAR_D1 = mm_build.STUB_NEAR, mm_build.STUB_NEAR_D1
FAR0, STRIDE = mm_build.STUB_FAR_BASE, mm_build.STUB_FAR_STRIDE
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # ...\multimap\tools
ROOT = os.path.dirname(HERE)                                        # ...\multimap

argv = [a for a in sys.argv[1:] if not a.startswith("--")]
opts = [a for a in sys.argv[1:] if a.startswith("--")]
master_p, built_p = argv[0], argv[1]
delta = int(argv[2], 16) if len(argv) > 2 else DELTA
mode = "lit"
off_delta = 0
mil = False
mil_phase = mm_build.MIL_DEFAULT_PHASE
csum_map = os.path.join(ROOT, "out", "checksums.json")
bank_src = {}
for o in opts:
    if o.startswith("--mode="):
        mode = o.split("=", 1)[1]
    elif o.startswith("--off-delta="):
        off_delta = int(o.split("=", 1)[1], 16)
    elif o.startswith("--mil-phase="):
        mil = True
        mil_phase = int(o.split("=", 1)[1], 16)
    elif o == "--mil":
        mil = True
    elif o.startswith("--map-csum="):
        csum_map = o.split("=", 1)[1]
    elif o.startswith("--bank-src"):
        # --bank-src2=<file> / --bank-src3=<file>: override the expected slot content
        k, v = o.split("=", 1)
        bank_src[int(k[-1])] = v

banks = json.load(open(os.path.join(ROOT, "banks.json")))
hm = json.load(open(os.path.join(ROOT, "analysis", "hookmap_4B0907551G.json")))
far_regs_path = os.path.join(ROOT, "analysis", "far_regs.json")
far_regs = {}
if os.path.exists(far_regs_path):
    far_regs = {int(k, 16): [int(x[1:]) for x in v["regs"]]
                for k, v in json.load(open(far_regs_path)).items()}

m = open(master_p, "rb").read()
b = bytearray(open(built_p, "rb").read())   # bytearray: mm_seal substitutes words in place
fail = []
redirected = set()


def ok(cond, msg):
    print(("  PASS  " if cond else "  FAIL  ") + msg)
    if not cond:
        fail.append(msg)


print(f"1) identity  (mode={mode}, delta=+0x{delta:X})")
ok(b[0x14240:0x14290] == m[0x14240:0x14290], "ID block bytes unchanged")

print("2) banks")
for idx, base in ((2, 0x888000), (3, 0x898000)):
    src_p = bank_src.get(idx) or banks["banks"][idx - 1]["file"]
    src = open(src_p, "rb").read()[0x10000:0x20000]
    ok(b[base - CPU:base - CPU + 0x10000] == src,
       f"bank {idx} @0x{base:06X} == cal block of {os.path.basename(src_p)}")

if mode == "lit":
    print("3) calibration page constants redirected")
    sites = mm_build.scan_page_literals(m)
    cats = {"dpp0": [], "dpp1": [], "r13": [], "r15": []}
    for off, op2, page in sites:
        cats[{0x00: "dpp0", 0x01: "dpp1", 0xFD: "r13", 0xFF: "r15"}[op2]].append((off, page))
    for name, want in (("dpp0", 37), ("dpp1", 5), ("r13", 479), ("r15", 58)):
        good = 0
        pages = {page for _off, page in cats[name]}
        for off, page in cats[name]:
            exp = bytes([0xE6, {"dpp0": 0x00, "dpp1": 0x01, "r13": 0xFD, "r15": 0xFF}[name],
                         (page + delta) & 0xFF, ((page + delta) >> 8) & 0xFF])
            if bytes(b[off:off + 4]) == exp:
                good += 1
                redirected.update(range(off, off + 4))
        ok(good == len(cats[name]) and len(cats[name]) == want,
           f"{good}/{len(cats[name])} {name} page loads redirected "
           f"({', '.join('0x%X->0x%X' % (p, p + delta) for p in sorted(pages))}); "
           f"expected {want} sites")

    print("4) checksum-walker pointers untouched")
    bad = []
    kept = 0
    for i in range(0, min(len(m), 0x90000) - 4, 2):
        if m[i] in (0xE6, 0xF2) and m[i + 1] in (0xF4, 0xF5, 0xF8, 0xF9):
            v = m[i + 2] | (m[i + 3] << 8)
            if v in mm_build.CAL_PAGES:
                kept += 1
                if b[i:i + 4] != m[i:i + 4]:
                    bad.append(hex(CPU + i))
    ok(not bad, f"{kept} r4/r5/r8/r9 calibration pointers unchanged"
       + (f" (CHANGED: {bad[:4]})" if bad else ""))
else:
    print("3) far hooks (discovered by scanning for CALLS to the stub range)")

    def calls_to(img, lo, hi):
        hits = {}
        for i in range(0, len(img) - 4, 2):
            if img[i] == 0xDA:
                t = (img[i + 1] << 16) | img[i + 2] | (img[i + 3] << 8)
                if lo <= t < hi:
                    hits.setdefault(t, []).append(CPU + i)
        return hits

    far = [int(k, 16) for k in hm["far"]["targets"]]
    sites_far = calls_to(b, FAR0, FAR0 + len(far) * STRIDE)
    fo = 0
    for i in range(len(far)):
        stub = FAR0 + i * STRIDE
        got = sites_far.get(stub, [])
        if len(got) != 1:
            fail.append(f"far stub {i} @0x{stub:06X}: sites={[hex(x) for x in got]}")
            continue
        site = got[0]
        if mode == "sel2":
            want = mm_build.sel2_far_stub(m[site - CPU:site - CPU + 4], delta,
                                          far_regs.get(far[i], [13]), off_delta)
        else:
            want = bytearray(m[site - CPU:site - CPU + 4])
            want += bytes([0xE6, 0xF1, delta & 0xFF, delta >> 8])
            for r in far_regs.get(far[i], [13]):
                want += bytes([0x00, ((r & 0x0F) << 4) | 1])
            want += b"\xDB\x00"
        if bytes(b[stub - CPU:stub - CPU + len(want)]) != bytes(want) or len(want) > STRIDE:
            fail.append(f"far stub {i} @0x{stub:06X} regs={far_regs.get(far[i])}")
            continue
        fo += 1
        redirected.update(range(stub - CPU, stub - CPU + STRIDE))
        redirected.update(range(site - CPU, site - CPU + 4))
    ok(fo == len(far), f"{fo}/{len(far)} far stubs replay the displaced bytes and "
                       f"{'switch on the cruise main switch' if mode == 'sel2' else 'shift the page register(s)'}")

    print("4) near hooks")
    near = [int(x, 16) for x in hm["near"]["dpp0_0x204"]]
    near1 = [int(x, 16) for x in hm["near"]["dpp1_0x205"]]
    n_ok = 0
    for site in near:
        blk = b[site - CPU:site - CPU + 4]
        if blk[0] == 0xDA and (blk[1] << 16 | blk[3] << 8 | blk[2]) == NEAR:
            n_ok += 1
    ok(n_ok == len(near), f"{n_ok}/{len(near)} dpp0 sites -> near stub")
    n1 = 0
    for site in near1:
        blk = b[site - CPU:site - CPU + 4]
        if blk[0] == 0xDA and (blk[1] << 16 | blk[3] << 8 | blk[2]) == NEAR_D1:
            n1 += 1
    ok(n1 == len(near1), f"{n1}/{len(near1)} dpp1 sites -> dpp1 stub")
    for site in near + near1:
        redirected.update(range(site - CPU, site - CPU + 4))
    if mode == "sel2":
        exp_near = mm_build.sel2_near_stub(0x00, 0x0204, delta, off_delta)
        exp_d1 = mm_build.sel2_near_stub(0x01, 0x0205, delta, off_delta)
        label = "near stub = switch word -> DPP0 on-page / off-page"
    else:
        exp_near = mm_build.page_imm(0x00, 0x204 + delta) + mm_build.page_imm(0x01, 0x205 + delta) + b"\xDB\x00"
        exp_d1 = mm_build.page_imm(0x01, 0x205 + delta) + b"\xDB\x00"
        label = "near stub = mov dpp0,#page+delta ; mov dpp1,#page+delta ; rets"
    ok(b[NEAR - CPU:NEAR - CPU + len(exp_near)] == exp_near, label)
    ok(b[NEAR_D1 - CPU:NEAR_D1 - CPU + len(exp_d1)] == exp_d1, "dpp1 stub bytes exact")
    redirected.update(range(NEAR - CPU, NEAR - CPU + len(exp_near)))
    redirected.update(range(NEAR_D1 - CPU, NEAR_D1 - CPU + len(exp_d1)))

if mil:
    print("4b) MIL driver")
    hook, stub = mm_build.MIL_HOOK, mm_build.MIL_STUB
    replay = m[hook - CPU:hook - CPU + 4]
    want_stub = mm_build.build_mil_stub(replay, mil_phase)
    ok(bytes(b[hook - CPU:hook - CPU + 4]) == mm_build.calls(stub),
       f"hook at 0x{hook:06X} is calls 0x{stub:06X} (displaced "
       f"{' '.join('%02X' % x for x in replay)})")
    ok(bytes(b[stub - CPU:stub - CPU + len(want_stub)]) == want_stub,
       f"MIL stub @ 0x{stub:06X} is exactly the {len(want_stub)}-byte state machine")
    # the state block must stay inside the free tail of external RAM
    ok(mm_build.MIL_MAGIC >= 0xBF00 and mm_build.MIL_LAMP <= 0xBF4A,
       "state block inside 0x383F42-0x383F48 (tail after the last variable)")
    redirected.update(range(hook - CPU, hook - CPU + 4))
    redirected.update(range(stub - CPU, stub - CPU + len(want_stub)))

print("5) checksums (record map of the unmodified master)")
recs, _meta = mm_seal.load_map(csum_map)
words = array.array("H")
words.frombytes(bytes(b))
bad = []
for rec in recs:
    v = mm_seal.compute(b, words, rec)
    if v is None:                       # constant CRC lookup table
        if b[rec["off"]:rec["end"] + 1] != m[rec["off"]:rec["end"] + 1]:
            bad.append((rec["name"], hex(rec["off"]), "table changed"))
        continue
    if mm_seal.stored_value(b, rec) != v:
        bad.append((rec["name"], hex(rec["off"]),
                    hex(mm_seal.stored_value(b, rec)), hex(v)))
for x in bad:
    print("        ", x)
ok(not bad, f"{len(recs) - len(bad)}/{len(recs)} checksum records verify"
   + (f" ({len(bad)} wrong)" if bad else ""))

print("6) diff whitelist")
allow = set(range(0x888000 - CPU, 0x8A8000 - CPU))       # both bank slots
allow |= redirected
for rec in recs:                                          # every checksum field
    allow.update(range(rec["off"], rec["off"] + (8 if rec["len"] == 8 else 4)))
extra = [i for i in range(len(m)) if m[i] != b[i] and i not in allow]
ok(not extra, f"no unexpected byte changes ({len(extra)} outside the whitelist)"
   + (f", first at 0x{extra[0]:06X}" if extra else ""))

print()
print("RESULT:", "PASS" if not fail else f"FAIL ({len(fail)} item(s))")
sys.exit(0 if not fail else 1)
