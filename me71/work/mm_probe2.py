import re, os, hashlib

SRC = r"C:\REA\deepseek\src\edc15p_multimap.py"
txt = open(SRC, encoding="utf-8", errors="replace").read()
m = re.search(r"STUB_HEX\s*=\s*\((.*?)\)\s*\n", txt, re.S)
STUB = bytes.fromhex("".join(re.findall(r'"([0-9A-Fa-f]*)"', m.group(1))))
out = []
out.append(f"stub_len={len(STUB)}")

files = {
 "desk_orig": r"C:\Users\redacted\Desktop\VW_Golf4_1.9_TDI_2002_Turbodiesel___74.3KWKW_Siemens_5WS500___03_038906019DF_360447_0CFF.Original",
 "mod":       r"C:\Users\redacted\Desktop\rikumatinsofta_mod.bin",
 "mod_v2":    r"C:\Users\redacted\Desktop\rikumatinsofta_mod_v2.bin",
 "mod_v3":    r"C:\Users\redacted\Desktop\rikumatinsofta_mod_v3.bin",
 "work_mm":   r"C:\REA\work_multimap.bin",
 "work_mm_mod": r"C:\REA\work_multimap_mod.bin",
 "mm_removed": r"C:\REA\edc15p_multimapremoved.bin",
 "kc_donor":  r"C:\REA\fixed multimap-3-files SAVES ON EXIT clutch CRUSE SET CHANGE MAP CLUTCH AND CRUSE CANCEL TOGGLE RPM BOOST IAT.BIN",
}
data = {}
for k, p in files.items():
    if os.path.exists(p):
        b = open(p, "rb").read()
        data[k] = b
        out.append(f"{k:14s} size={len(b):7d} md5={hashlib.md5(b).hexdigest()[:10]} stub_at={b.find(STUB[:20])}")

o = data.get("desk_orig")
for k, b in data.items():
    if k == "desk_orig" or o is None or len(b) != len(o): continue
    n = sum(1 for i in range(len(o)) if o[i] != b[i])
    out.append(f"vs desk_orig  {k:14s} diff_bytes={n}")

open(r"C:\REA\me71\work\mm_probe.txt","w").write("\n".join(out))
print("\n".join(out))
