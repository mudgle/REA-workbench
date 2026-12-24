import struct, collections

IMG = r"C:\REA\me71\definition\4B0907551G-350241-original.bin"
b = open(IMG, "rb").read()
BASE = 0x800000
LIM = 0x90000
out = []

# CALLS / JMPS with segment 0x81 (absolute code refs into the calibration bank)
segs = collections.Counter()
for i in range(0, LIM - 3, 2):
    if b[i] in (0xDA, 0xEA):   # CALLS / JMPS
        segs[b[i+1]] += 1
out.append("top CALLS/JMPS segments: " + str([(hex(k), v) for k, v in segs.most_common(8)]))

# DPP prologue blocks: E6 00 lo hi E6 01 lo hi E6 02 lo hi E6 03 lo hi
blocks = collections.Counter()
sites = []
for i in range(0, LIM - 8, 2):
    if (b[i] == 0xE6 and b[i+1] == 0x00 and b[i+4] == 0xE6 and b[i+5] == 0x01
            and b[i+8] == 0xE6 and b[i+9] == 0x02 and b[i+12] == 0xE6 and b[i+13] == 0x03):
        v = tuple(struct.unpack_from("<H", b, i + 2 + 4 * k)[0] for k in range(4))
        blocks[v] += 1
        sites.append(i)
out.append(f"full DPP0..3 prologue blocks: {len(sites)}")
for v, c in blocks.most_common(8):
    out.append(f"   DPP0-3 = {[hex(x) for x in v]}  x{c}")

# standalone writes of the near-window pages
for val in (0x0204, 0x0205, 0x0206, 0x0207):
    n0 = sum(1 for i in range(0, LIM - 3, 2) if b[i] == 0xE6 and b[i+1] == 0x00 and struct.unpack_from("<H", b, i+2)[0] == val)
    n1 = sum(1 for i in range(0, LIM - 3, 2) if b[i] == 0xE6 and b[i+1] == 0x01 and struct.unpack_from("<H", b, i+2)[0] == val)
    n12 = sum(1 for i in range(0, LIM - 3, 2) if b[i] == 0xE6 and b[i+1] == 0xFC and struct.unpack_from("<H", b, i+2)[0] % 0x4000 == val % 0x4000)
    n13 = sum(1 for i in range(0, LIM - 3, 2) if b[i] == 0xE6 and b[i+1] == 0xFD and struct.unpack_from("<H", b, i+2)[0] == val)
    out.append(f"page 0x{val:04X}: writes DPP0={n0} DPP1={n1} mov r13,#imm={n13}")

# EXTP register form census (DC 4n)
extp = collections.Counter()
for i in range(0, LIM - 1, 2):
    if b[i] == 0xDC and (b[i+1] & 0x0F) == 0x0D:  # extp r13?
        extp[b[i+1]] += 1
out.append("DC 4D (extp r13) count: " + str(sum(extp.values())))

open(r"C:\REA\me71\work\bankscan.txt", "w").write("\n".join(out))
print("\n".join(out))
