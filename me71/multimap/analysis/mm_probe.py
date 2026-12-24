import re, struct, hashlib, os, sys

SRC = r"C:\REA\deepseek\src\edc15p_multimap.py"
txt = open(SRC, encoding="utf-8", errors="replace").read()
m = re.search(r"STUB_HEX\s*=\s*\((.*?)\)\s*\n", txt, re.S)
hexstr = "".join(re.findall(r'"([0-9A-Fa-f]*)"', m.group(1)))
STUB = bytes.fromhex(hexstr)
print(f"stub len {len(STUB)}")

files = {
 "orig": r"C:\Users\redacted\Desktop\VW_Golf4_1.9_TDI_2002_Turbodiesel___74.3KWKW_Siemens_5WS500___03_038906019DF_360447_0CFF.Original",
 "mod":  r"C:\Users\redacted\Desktop\rikumatinsofta_mod.bin",
 "mod_v2": r"C:\Users\redacted\Desktop\rikumatinsofta_mod_v2.bin",
 "mod_v3": r"C:\Users\redacted\Desktop\rikumatinsofta_mod_v3.bin",
 "work_multimap": r"C:\REA\work_multimap.bin",
 "work_multimap_mod": r"C:\REA\work_multimap_mod.bin",
 "mm_removed": r"C:\REA\edc15p_multimapremoved.bin",
 "kc_donor": r"C:\REA\fixed multimap-3-files SAVES ON EXIT clutch CRUSE SET CHANGE MAP CLUTCH AND CRUSE CANCEL TOGGLE RPM BOOST IAT.BIN",
}
data = {}
for k, p in files.items():
    if os.path.exists(p):
        data[k] = open(p, "rb").read()
        print(f"{k:18s} {len(data[k]):8d} {hashlib.md5(data[k]).hexdigest()[:12]}")

# locate stub signature
sig = STUB[:16]
for k, b in data.items():
    idx = b.find(sig)
    print(f"{k:18s} stub@0x{idx:05X}" if idx >= 0 else f"{k:18s} stub not found")

# diff vs orig
if "orig" in data:
    o = data["orig"]
    for k in ("mod", "mod_v2", "mod_v3", "work_multimap", "work_multimap_mod", "mm_removed"):
        if k not in data: continue
        b = data[k]
        if len(b) != len(o):
            print(f"{k}: size mismatch"); continue
        rd = [i for i in range(len(o)) if o[i] != b[i]]
        if not rd:
            print(f"{k}: identical to orig"); continue
        runs = []
        s = rd[0]; p = rd[0]
        for i in rd[1:]:
            if i == p + 1: p = i
            else: runs.append((s, p)); s = i; p = i
        runs.append((s, p))
        print(f"{k}: {len(rd)} bytes differ in {len(runs)} runs")
        for a, c in runs:
            print(f"   0x{a:05X}-0x{c:05X}  len {c-a+1}")
