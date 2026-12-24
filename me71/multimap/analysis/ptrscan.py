import struct, collections

IMG = r"C:\REA\me71\definition\4B0907551G-350241-original.bin"
b = open(IMG, "rb").read()
BASE = 0x800000
out = []

def imm_sites(op2, limit=0x90000):
    """word-aligned E6 <op2> lo hi -> (fileoffset, imm)"""
    res = []
    for i in range(0, min(len(b), limit) - 3, 2):
        if b[i] == 0xE6 and b[i+1] == op2:
            res.append((i, struct.unpack_from("<H", b, i+2)[0]))
    return res

# opcode census
cnt = collections.Counter()
for i in range(0, 0x90000, 2):
    if b[i] == 0xE6:
        cnt[b[i+1]] += 1
out.append("E6 xx opcode census (top 12): " + str(cnt.most_common(12)))

r12 = imm_sites(0xFC)
r13 = imm_sites(0xFD)
out.append(f"E6 FC (mov r12,#imm) count={len(r12)}")
out.append(f"E6 FD (mov r13,#imm) count={len(r13)}")

# pairs within 6 bytes
r13map = collections.defaultdict(list)
for off, v in r13:
    r13map[off] = v
pairs = []
for off, v in r12:
    for d in (2, 4, 6):
        if off + d in r13map:
            pairs.append((off, v, r13map[off + d]))
            break
out.append(f"r12/r13 immediate pairs: {len(pairs)}")
hist = collections.Counter(p[2] for p in pairs)
out.append("page(R13) histogram: " + str([(hex(k), v) for k, v in hist.most_common(10)]))

# look for the LDRXN pointer 0xD878 / page 0x81
found = [p for p in pairs if p[1] == 0xD878 or p[2] == 0x81]
out.append(f"pairs involving 0xD878 or page 0x81: {len(found)}")
for off, v, p in found[:15]:
    out.append(f"   {hex(BASE+off)}  r12=0x{v:04X} r13=0x{p:04X}")

open(r"C:\REA\me71\work\ptrscan.txt","w").write("\n".join(out))
print("\n".join(out))
