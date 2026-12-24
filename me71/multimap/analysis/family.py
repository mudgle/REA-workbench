import struct, collections, os

imgs = {
 "4B0907551G (yours)": r"C:\REA\me71\definition\4B0907551G-350241-original.bin",
 "4B0907551T (A6 auto)": r"C:\REA\me71\stock\4B0907551T.bin",
 "8D0907551L (S4 auto, verified)": r"C:\REA\me71\pack\me71\8D0907551L.bin",
}
LIM = 0x90000
out = []
helpers = [0x803FCE, 0x8044DE, 0x804042, 0x804566, 0x804540, 0x804504]

for name, p in imgs.items():
    if not os.path.exists(p):
        out.append(f"== {name}: MISSING {p}"); continue
    b = open(p, "rb").read()
    out.append(f"== {name}  size=0x{len(b):X}")
    # content end / big erased run
    last = max(i for i in range(len(b)) if b[i] != 0xFF)
    out.append(f"   last non-FF: CPU 0x{0x800000+last:06X}")
    # DPP writes
    d0 = collections.Counter(); d1 = collections.Counter()
    for i in range(0, min(len(b), LIM) - 3, 2):
        if b[i] == 0xE6:
            v = struct.unpack_from("<H", b, i + 2)[0]
            if b[i+1] == 0x00: d0[v] += 1
            elif b[i+1] == 0x01: d1[v] += 1
    out.append(f"   DPP0 writes: {d0.most_common(3)}")
    out.append(f"   DPP1 writes: {d1.most_common(3)}")
    # cal pointer pairs
    r12 = [(i, struct.unpack_from('<H', b, i+2)[0]) for i in range(0, min(len(b), LIM)-3, 2) if b[i] == 0xE6 and b[i+1] == 0xFC]
    r13 = {i: struct.unpack_from('<H', b, i+2)[0] for i in range(0, min(len(b), LIM)-3, 2) if b[i] == 0xE6 and b[i+1] == 0xFD}
    pairs = []
    for off, v in r12:
        for d in range(2, 22, 2):
            if off + d in r13:
                pairs.append((off, v, r13[off+d])); break
    cal = [(o, v, pg) for o, v, pg in pairs if 0x810000 <= ((pg << 14) | (v & 0x3FFF)) <= 0x81FFFF]
    pages = collections.Counter(pg for _, _, pg in cal)
    out.append(f"   pointer pairs={len(pairs)}  in cal bank={len(cal)}  pages={[(hex(k), v) for k, v in pages.most_common(4)]}")
    # helper signatures present at same addresses?
    same = 0
    for h in helpers:
        i = h - 0x800000
        if b[i:i+8] in (bytes.fromhex("f03edc4d992cf02c"), bytes.fromhex("f03ec07200c2dc4d"),
                        bytes.fromhex("f0aedc4d98ece004"), bytes.fromhex("f03ec0725c1200c2")):
            same += 1
    out.append(f"   helper signatures at 0x803FCE.. match: {same}/6")

open(r"C:\REA\me71\work\family.txt", "w").write("\n".join(out))
print("\n".join(out))
