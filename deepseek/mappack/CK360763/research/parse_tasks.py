import struct, csv, json, os

IMG = r"C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin"
EXPORTS = r"C:\REA\deepseek\mappack\CK360763\ghidra\exports"
OUT = r"C:\REA\deepseek\mappack\CK360763\research"

with open(IMG, "rb") as f:
    img = f.read()

# load function names
funcs = {}
with open(os.path.join(EXPORTS, "functions.csv"), newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        funcs[int(row["entry"], 16)] = row["name"]

def u16(off):
    return struct.unpack_from("<H", img, off)[0]

def u32(off):
    return struct.unpack_from("<I", img, off)[0]

TASK_BASE = {2: 0x704A4, 3: 0x504A4}
N = 83

rows = []
for idx in range(N):
    rec = {}
    for bank, base in TASK_BASE.items():
        off = base + idx * 12
        w0, w1, main, tag, init, seg = struct.unpack_from("<6H", img, off)
        main_addr = (seg << 16) | main
        init_addr = (seg << 16) | init
        rec[f"b{bank}_off"] = off
        rec[f"b{bank}_w0"] = w0
        rec[f"b{bank}_w1"] = w1
        rec[f"b{bank}_main_off"] = main
        rec[f"b{bank}_init_off"] = init
        rec[f"b{bank}_seg"] = seg
        rec[f"b{bank}_main"] = main_addr
        rec[f"b{bank}_init"] = init_addr
        rec[f"b{bank}_main_name"] = funcs.get(main_addr, "")
        rec[f"b{bank}_init_name"] = funcs.get(init_addr, "")
        rec[f"b{bank}_tag"] = tag
    rows.append(rec)

# Compare banks
same = sum(1 for r in rows if all(r[f"b2_{k}"] == r[f"b3_{k}"] for k in ("w0","w1","main_off","init_off","seg","tag")))
print(f"records={len(rows)} identical_fields_between_banks={same}")

# print table
print(f"{'i':>3} {'w0':>6} {'w1':>6} {'main':>7} {'init':>7} {'tag':>6} {'seg':>4}  main_name / init_name")
for i, r in enumerate(rows):
    main = r["b2_main"]
    init = r["b2_init"]
    tag = r["b2_tag"]
    print(f"{i:3d} {r['b2_w0']:04X} {r['b2_w1']:04X} {main:06X} {init:06X} {tag:04X} {r['b2_seg']:3d}  {r['b2_main_name']} / {r['b2_init_name']}")

with open(os.path.join(OUT, "tasks_raw.csv"), "w", newline="", encoding="utf-8") as f:
    fields = ["index"]
    for bank in (2,3):
        fields += [f"b{bank}_{k}" for k in ("off","w0","w1","main_off","init_off","seg","tag","main","init","main_name","init_name")]
    w = csv.writer(f)
    w.writerow(fields)
    for i, r in enumerate(rows):
        w.writerow([i] + [r[k] for k in fields[1:]])

# stats
from collections import Counter
print("distinct main addrs:", len(set(r["b2_main"] for r in rows)), "distinct init addrs:", len(set(r["b2_init"] for r in rows)))
print("segments:", Counter(r["b2_seg"] for r in rows))
print("tags:", Counter(hex(r["b2_tag"]) for r in rows))
print("w0:", Counter(hex(r["b2_w0"]) for r in rows))
print("w1:", Counter(hex(r["b2_w1"]) for r in rows))
# unseeded
for i,r in enumerate(rows):
    if not r["b2_main_name"] or not r["b2_init_name"]:
        print("UNSEEDED", i, hex(r["b2_main"]), hex(r["b2_init"]), r["b2_main_name"], r["b2_init_name"])
