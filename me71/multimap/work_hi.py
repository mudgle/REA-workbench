import sys, os, subprocess
sys.path.insert(0, r"C:\REA\me71\multimap\tools\scripts")
import mm_build as M
ROOT = r"C:\REA\me71\multimap"
tests = {"hi_8B": (0x8B0000, 0x8C0000, "0x28"), "mid_8C": (0x8C0000, 0x8D0000, "0x2C")}
for name, (b2, b3, delta) in tests.items():
    M.BPAGE2, M.BPAGE3 = b2, b3
    out = os.path.join(ROOT, "out", f"iso_{name}.bin")
    sys.argv = ["x", "--master", r"C:\REA\me71\definition\4B0907551G-350241-original.bin",
                "--bank2", r"C:\REA\me71\gen\4B0907551G-350241-stage1.bin",
                "--bank3", r"C:\Users\redacted\Downloads\1796672848_me7.1-autosta_luettu_Stage1.bin",
                "--map", os.path.join(ROOT, "out", "map_none.json"), "--delta", delta, "--out", out]
    M.main()
    sealed = out.replace(".bin", "_s.bin")
    r = subprocess.run([r"C:\REA\me71\tools\me7sum\me7sum.exe", out, sealed], capture_output=True, text=True, errors="replace")
    t = (r.stdout + r.stderr)
    print(name, "seal_rc=", r.returncode, "wrote=", os.path.exists(sealed))
    for l in t.splitlines():
        if "UNDEFINED" in l or "ABORTING" in l or "No errors" in l: print("   ", l.strip())
