"""work_isolate.py - sealing / isolation matrix.

Shows two independent things:

  1. me7sum cannot seal ANY image that contains a cloned calibration block.  The
     calibration block carries 68 of the 74 checksum fields, so cloning it makes
     every descriptor ambiguous and me7sum aborts with UNDEFINED - even for the
     banks-only image that has no other patch at all.
  2. mm_seal seals all of them from the master's record map, and ME7Check agrees.

Run from C:\\REA\\me71\\multimap:  python work_isolate.py
"""
import contextlib
import io
import json
import os
import subprocess
import sys

ROOT = r"C:\REA\me71\multimap"
sys.path.insert(0, os.path.join(ROOT, "tools", "scripts"))
import mm_build as M
import mm_seal

MASTER = r"C:\REA\me71\definition\4B0907551G-350241-original.bin"
B2 = r"C:\REA\me71\gen\4B0907551G-350241-stage1.bin"
B3 = r"C:\Users\redacted\Downloads\1796672848_me7.1-autosta_luettu_Stage1.bin"
ME7CHECK = r"C:\REA\me71\tools\me7sum\ME7Check.exe"
ME7SUM = r"C:\REA\me71\tools\me7sum\me7sum.exe"
OUT = os.path.join(ROOT, "out")
recs, _ = mm_seal.load_map(os.path.join(OUT, "checksums.json"))

variants = [
    # name                extra flags
    ("banks_only", ["--no-redirect"]),
    ("redirect_only", ["--no-banks"]),
    ("banks+redirect", []),
]

rows = []
for name, extra in variants:
    out = os.path.join(OUT, f"mx_{name.replace('+', '_')}.bin")
    argv = sys.argv
    sys.argv = ["mm_build", "--master", MASTER, "--bank2", B2, "--bank3", B3,
                "--delta", "0x1E", "--out", out] + extra
    with contextlib.redirect_stdout(io.StringIO()):
        rc = M.main()
    sys.argv = argv

    img = bytearray(open(out, "rb").read())
    passes, bad = mm_seal.seal(img, recs)
    open(out, "wb").write(img)

    chk = subprocess.run([ME7CHECK, out], capture_output=True, text=True, errors="replace")
    chk_ok = "No errors found" in (chk.stdout + chk.stderr)
    sm = subprocess.run([ME7SUM, out], capture_output=True, text=True, errors="replace")
    sm_txt = sm.stdout + sm.stderr
    rows.append((name, rc, len(bad), chk_ok, "No errors were found" in sm_txt,
                 "UNDEFINED" in sm_txt))

print(f"{'variant':16s} {'build':6s} {'seal_bad':8s} {'ME7Check':9s} me7sum")
for n, rc, nb, chk, sm, und in rows:
    print(f"{n:16s} {rc:<6d} {nb:<8d} {'PASS' if chk else 'FAIL':9s} "
          f"{'clean' if sm else 'fails (UNDEFINED)' if und else 'fails'}")

with open(os.path.join(ROOT, "analysis", "seal_matrix.txt"), "w") as fh:
    fh.write("sealing matrix - delta 0x1E, lit mode, mm_seal + ME7Check vs me7sum\n\n")
    fh.write(f"{'variant':16s} {'ME7Check':9s} {'me7sum':20s} {'seal_bad'}\n")
    for n, rc, nb, chk, sm, und in rows:
        fh.write(f"{n:16s} {'PASS' if chk else 'FAIL':9s} "
                 f"{'clean' if sm else 'fails (UNDEFINED)' if und else 'fails':20s} {nb}\n")
print("\nwrote analysis/seal_matrix.txt")
