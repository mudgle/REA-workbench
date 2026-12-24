import struct, collections, sys

IMG = r"C:\REA\me71\definition\4B0907551G-350241-original.bin"
b = open(IMG, "rb").read()
BASE = 0x800000
out = []

# 1. DPP writes:  E6 0n lo hi  (MOV DPPn,#imm16), word aligned
hist = {0: collections.Counter(), 1: collections.Counter(), 2: collections.Counter(), 3: collections.Counter()}
sites = {0: [], 1: [], 2: [], 3: []}
for i in range(0, len(b) - 3, 2):
    if b[i] == 0xE6 and 0x00 <= b[i + 1] <= 0x03:
        n = b[i + 1]
        v = struct.unpack_from("<H", b, i + 2)[0]
        hist[n][v] += 1
        sites[n].append((i, v))

for n in range(4):
    out.append(f"DPP{n}: {len(sites[n])} writes; distinct values {len(hist[n])}")
    for v, c in hist[n].most_common(12):
        out.append(f"   0x{v:04X}  x{c}   -> page 0x{v<<14:08X}")

# 2. free (erased) runs >= 0x1000
runs = []
i = 0
n = len(b)
while i < n:
    if b[i] == 0xFF:
        j = i
        while j < n and b[j] == 0xFF:
            j += 1
        if j - i >= 0x800:
            runs.append((i, j - 1, j - i))
        i = j
    else:
        i += 1
out.append(f"erased runs >=0x800: {len(runs)}")
for a, e, l in runs[-12:]:
    out.append(f"   file 0x{a:06X}-0x{e:06X} ({l} bytes) = CPU 0x{BASE+a:06X}")

# 3. where does non-FF content end?
last = max(i for i in range(n) if b[i] != 0xFF)
out.append(f"last non-FF byte at file 0x{last:06X} (CPU 0x{BASE+last:06X})")

# 4. sampling: for LDRXN @ CPU 0x81D878 (page 0x207, off 0xD878) look for
#    MOV Rn,#0xD878 immediates  (E6 Fn 78 D8)
targets = 0xD878
hits = []
for i in range(0, len(b) - 3, 2):
    if b[i] == 0xE6 and 0xF0 <= b[i + 1] <= 0xFF and struct.unpack_from("<H", b, i + 2)[0] == targets:
        hits.append(i)
out.append(f"MOV Rn,#0xD878 immediates: {len(hits)} at " + ", ".join(hex(BASE + h) for h in hits[:20]))

open(r"C:\REA\me71\work\dppscan.txt", "w").write("\n".join(out))
print("\n".join(out[:60]))
