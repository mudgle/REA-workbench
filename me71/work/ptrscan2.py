import struct, collections

IMG = r"C:\REA\me71\definition\4B0907551G-350241-original.bin"
b = open(IMG, "rb").read()
BASE = 0x800000
LIM = 0x90000
out = []

def sites(op2):
    return [(i, struct.unpack_from("<H", b, i+2)[0]) for i in range(0, LIM-3, 2)
            if b[i] == 0xE6 and b[i+1] == op2]

r12 = sites(0xFC)
r13d = dict(sites(0xFD))

pairs = []
for off, v in r12:
    for d in range(2, 22, 2):
        if (off + d) in r13d:
            pairs.append((off, v, r13d[off + d], d))
            break

out.append(f"pairs (window 20B): {len(pairs)}")
phys = collections.Counter()
cal = []
for off, lo, page, d in pairs:
    p = (page << 14) | (lo & 0x3FFF)
    phys[p >> 16] += 1
    if 0x810000 <= p <= 0x81FFFF:
        cal.append((off, lo, page, p))
out.append(f"pairs whose pointer lands in 0x810000-0x81FFFF: {len(cal)} of {len(pairs)}")
pagehist = collections.Counter(c[2] for c in cal)
out.append("page histogram of cal pointers: " + str([(hex(k), v) for k, v in pagehist.most_common()]))

# LDRXN
hit = [c for c in cal if c[3] == 0x81D878]
out.append(f"pointers to 0x81D878 (LDRXN): {len(hit)} " + str([(hex(BASE+h[0])) for h in hit]))
hit2 = [c for c in cal if c[3] in (0x81D332, 0x812E36, 0x819473)]
out.append(f"pointers to KFLDRL/KFPED/DWKRMSN: {[(hex(h[3]), hex(BASE+h[0])) for h in hit2]}")

# CALLS following a pointer pair -> interpolation helpers
calls = collections.Counter()
for off, lo, page, p in cal:
    for d in range(2, 16, 2):
        j = off + d
        if j + 3 < len(b) and b[j] == 0xDA:
            tgt = (b[j+1] << 16) | struct.unpack_from("<H", b, j+2)[0]
            calls[tgt] += 1
            break
out.append(f"distinct CALLS targets right after a cal-pointer load: {len(calls)}")
for t, c in calls.most_common(12):
    out.append(f"   CALLS {t:06X}  x{c}")

open(r"C:\REA\me71\work\ptrscan2.txt", "w").write("\n".join(out))
print("\n".join(out))
