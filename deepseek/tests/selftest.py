#!/usr/bin/env python3
"""Self-test / regression harness for the EDC15P universal multimap tool.

Runs the complete pipeline on the sample images in ../originals and checks:

  1. every stock image still re-seals to itself (checksum engine regression)
  2. install: hook found, stub placed in erased flash, CALLS written,
     VIN gate gone, checksums valid, and ONLY the intended bytes changed
  3. clone: chosen codeblock copied to the selected slots, checksums valid
  4. a synthetic single-codeblock image is grown to three codeblocks

Usage:  python selftest.py [--originals DIR] [--out DIR]
Exit code 0 = all checks passed.
"""
import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "src"))
import edc15p_checksum as ck
import edc15p_multimap as mm

TOOL = os.path.join(ROOT, "src", "edc15p_multimap.py")

TESTS = [
    ("test_019DF_1037360018.bin", "DF", "Edc15pV41"),
    ("test_019CC_1037354372.bin", "CC", "Edc15pV41V2"),
    ("test_019CJ_1037354461.bin", "CJ", "Edc15pV41V2"),
]

FAIL = []


def check(name, cond, detail=""):
    print(("  PASS " if cond else "  FAIL ") + name + ((" - " + detail) if detail else ""))
    if not cond:
        FAIL.append(name)


def run(*args):
    r = subprocess.run([sys.executable, TOOL, *args], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def diff_runs(a, b):
    """Runs of differing bytes between two images."""
    runs = []
    n = min(len(a), len(b))
    i = 0
    while i < n:
        if a[i] != b[i]:
            j = i
            while j < n and a[j] != b[j]:
                j += 1
            runs.append((i, j))
            i = j
        else:
            i += 1
    return runs


def classify(runs, stub_off, hook, bank_offsets, ck_ends, image_len):
    """Every differing run must be explained by an intended edit."""
    bad = []
    for a, b in runs:
        ok = False
        if stub_off <= a and b <= stub_off + mm.STUB_LEN:
            ok = True
        if a >= hook and b <= hook + 4:
            ok = True
        for bo in bank_offsets:
            if bo <= a and b <= bo + mm.BANK_LEN:
                ok = True
        for e in ck_ends:
            if e - 4 <= a and b <= e:
                ok = True
        if not ok:
            bad.append((a, b))
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--originals", default=os.path.join(ROOT, "originals"))
    ap.add_argument("--out", default=os.path.join(ROOT, "out"))
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    print("== 1. checksum regression on stock images")
    for fn in sorted(os.listdir(args.originals)):
        if not fn.lower().endswith(".bin"):
            continue
        buf = bytearray(open(os.path.join(args.originals, fn), "rb").read())
        if len(buf) != mm.IMAGE_SIZE:
            continue
        lay = ck.derive_blocks(buf)
        if not lay["complete"]:
            print("  SKIP %-55s (no complete checksum layout)" % fn[:55])
            continue
        bad = ck.verify(bytearray(buf), lay["blocks"])
        n = ck.reseal(buf, lay["blocks"])
        if not bad:
            check("re-seal is byte-identical: %s" % fn[:55], n == 0)
        else:
            # a stock image that arrived with a stale block: the tool repairs it
            # (canonical layout fallback) - valid as long as all blocks then verify
            check("stale image repaired (%d block): %s" % (len(bad), fn[:55]),
                  ck.verify(bytearray(buf), lay["blocks"]) == [])

    print("== 1b. tag-derived layout (KESS/DEV013 method)")
    donor = os.path.join(args.originals,
                         "fixed multimap-3-files SAVES ON EXIT clutch CRUSE SET CHANGE MAP CLUTCH AND CRUSE CANCEL TOGGLE RPM BOOST IAT.BIN")
    dbuf = bytearray(open(donor, "rb").read())
    dlay = ck.derive_blocks(dbuf)
    check("donor layout recovered from tag", dlay["complete"] and len(dlay["blocks"]) == 11 and dlay.get("source") == "v41",
          "%d blocks / %s" % (len(dlay["blocks"]), dlay.get("source")))
    repaired = bytearray(dbuf)
    ck.reseal(repaired, dlay["blocks"])
    check("donor re-seals clean", ck.verify(repaired, dlay["blocks"]) == [])
    for fn in ("test_019DF_1037360018.bin", "test_019CC_1037354372.bin"):
        tb = bytearray(open(os.path.join(args.originals, fn), "rb").read())
        tl = ck.tag_layout(tb)
        dl = ck.derive_blocks(tb)
        if dl.get("source") == "v41":
            check("V4.1 11-checksum layout: %s" % fn[:20], len(dl["blocks"]) == 11 and ck.verify(tb, dl["blocks"]) == [])
        elif dl.get("source") == "v2":
            check("V2 layout with codeblock checksums: %s" % fn[:20],
                  len(dl["blocks"]) >= 4 and ck.verify(tb, dl["blocks"]) == [])
        else:
            check("tag layout matches derived: %s" % fn[:20],
                  tl is not None and [b["end"] for b in tl["blocks"]] == [b["end"] for b in dl["blocks"]])

    print("== 2. install on the three software versions")
    for fn, tag, family in TESTS:
        src = os.path.join(args.originals, fn)
        out = os.path.join(args.out, "%s_3map.bin" % tag)
        print("  -- %s" % fn)
        rc, log = run("install", src, out)
        check("install exits 0", rc == 0, log.strip().splitlines()[-1] if log else "")
        if rc != 0:
            continue
        rc, log = run("verify", out)
        check("verify says FLASH-READY", rc == 0)
        a = open(src, "rb").read()
        b = open(out, "rb").read()
        lay = ck.derive_blocks(bytearray(a))
        hook, _ = mm.find_hook(bytearray(b))
        tgt = (b[hook + 1] << 16) | b[hook + 2] | (b[hook + 3] << 8)
        stub_off = tgt - mm.FLASH_BASE
        runs = diff_runs(a, b)
        bad = classify(runs, stub_off, hook, [], [x["end"] for x in lay["blocks"]], len(a))
        check("only intended bytes changed (%d runs)" % len(runs), not bad,
              "unexpected: " + ",".join("0x%X-0x%X" % r for r in bad[:4]))
        check("VIN gate removed", b[stub_off + 0x54:stub_off + 0x58] == mm.VIN_GATE_PATCH)
        # the VIN was stored XOR 0xDA; the locked image contains 8D 8C 8D 80
        check("VIN constant table gone", bytes.fromhex("8D8C8D80") not in b[
            stub_off:stub_off + mm.STUB_LEN])
        check("EE_WRITE call patched",
              b[stub_off + 0x38] == 0xDA and
              ((b[stub_off + 0x39] << 16) | b[stub_off + 0x3A] | (b[stub_off + 0x3B] << 8))
              == mm.find_ee_write(bytearray(a)) + mm.FLASH_BASE)

    print("== 2b. gauge-off variant (tacho always rpm)")
    src = os.path.join(args.originals, TESTS[0][0])
    out = os.path.join(args.out, "DF_3map_nogauge.bin")
    rc, log = run("install", src, out, "--no-gauge")
    check("install --no-gauge exits 0", rc == 0)
    if rc == 0:
        b = open(out, "rb").read()
        hook, _ = mm.find_hook(bytearray(b))
        tgt = (b[hook + 1] << 16) | b[hook + 2] | (b[hook + 3] << 8)
        so = tgt - mm.FLASH_BASE
        check("gauge dispatch patched to the epilogue", b[so + 0x292:so + 0x294] == bytes.fromhex("0D05"))
        check("gauge-off image verifies", run("verify", out)[0] == 0)

    print("== 2b2. boot checksum-verify switch")
    src = os.path.join(args.originals, TESTS[0][0])
    out_ck = os.path.join(args.out, "DF_ckverify_deleted.bin")
    rc, log = run("ckverify", src, out_ck, "--delete")
    check("ckverify --delete exits 0", rc == 0)
    if rc == 0:
        b = open(out_ck, "rb").read()
        check("verify byte flipped to 0x0D", b[0x11554] == 0x0D)
        vrc, vlog = run("verify", out_ck)
        check("verify-deleted image reports FLASH-READY", "FLASH-READY" in vlog)
    out_ck2 = os.path.join(args.out, "DF_ckverify_restored.bin")
    rc, _ = run("ckverify", out_ck, out_ck2, "--restore")
    check("ckverify --restore exits 0", rc == 0 and open(out_ck2, "rb").read()[0x11554] == 0x2D)

    print("== 2c. immobiliser switch")
    donor = os.path.join(args.originals,
                         "fixed multimap-3-files SAVES ON EXIT clutch CRUSE SET CHANGE MAP CLUTCH AND CRUSE CANCEL TOGGLE RPM BOOST IAT.BIN")
    immo_ref = os.path.join(args.originals, "donor_immo_off.bin")
    out = os.path.join(args.out, "KC_immo_off.bin")
    rc, log = run("immo", donor, out, "--off", "--no-reseal")
    check("immo --off exits 0", rc == 0)
    if rc == 0 and os.path.exists(immo_ref):
        check("immo off reproduces the supplied image byte-for-byte",
              open(out, "rb").read() == open(immo_ref, "rb").read())
    out2 = os.path.join(args.out, "KC_immo_off_sealed.bin")
    rc, _ = run("immo", donor, out2, "--off")
    vrc, vlog = run("verify", out2)
    check("immo off with reseal verifies", rc == 0 and "checksums : OK" in vlog)
    out3 = os.path.join(args.out, "KC_immo_restored.bin")
    rc, _ = run("immo", out2, out3, "--on")
    check("immo restore exits 0", rc == 0)
    if rc == 0:
        b = open(out3, "rb").read()
        hits = mm.find_immo(bytearray(b))
        check("immo restored to 0x01", bool(hits) and all(
            b[o + 9] == mm.IMMO_ON for o, _ in hits))
    src = os.path.join(args.originals, TESTS[0][0])
    out4 = os.path.join(args.out, "DF_immo_off.bin")
    rc, log = run("immo", src, out4, "--off")
    check("immo off on DF exits 0", rc == 0)
    if rc == 0:
        b = open(out4, "rb").read()
        check("DF immo records switched", b[0x52FC4 + 9] == 0xFF and b[0x62FC4 + 9] == 0xFF)

    print("== 3. codeblock clone / unify (DF family, 3 populated banks)")
    src = os.path.join(args.originals, TESTS[0][0])
    out = os.path.join(args.out, "DF_unified.bin")
    rc, log = run("install", src, out, "--clone", "stock", "--overwrite")
    check("clone exits 0", rc == 0)
    b = open(out, "rb").read()
    banks = mm.bank_info(bytearray(b))
    check("all three codeblocks identical",
          len({x["sha1"] for x in banks}) == 1, str([x["sha1"] for x in banks]))
    rc, _ = run("verify", out)
    check("unified image FLASH-READY", rc == 0)

    print("== 4. grow a single-codeblock image to three")
    one = bytearray(open(src, "rb").read())
    lay = ck.derive_blocks(one)
    one[0x50000:0x5C000] = b"\xC3" * mm.BANK_LEN
    one[0x60000:0x6C000] = b"\xC3" * mm.BANK_LEN
    ck.reseal(one, lay["blocks"])
    one_path = os.path.join(args.out, "_one_codeblock.bin")
    open(one_path, "wb").write(one)
    out = os.path.join(args.out, "DF_one_to_three.bin")
    rc, log = run("install", one_path, out, "--clone", "stock", "--ensure", "3")
    check("fill exits 0", rc == 0)
    b = open(out, "rb").read()
    banks = mm.bank_info(bytearray(b))
    check("three populated codeblocks", all(not x["empty"] for x in banks))
    check("all equal to the stock block", len({x["sha1"] for x in banks}) == 1)
    rc, _ = run("verify", out)
    check("grown image FLASH-READY", rc == 0)

    print()
    if FAIL:
        print("%d CHECK(S) FAILED: %s" % (len(FAIL), FAIL))
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
