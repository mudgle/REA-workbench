import struct, collections

IMG = r"C:\REA\me71\definition\4B0907551G-350241-original.bin"
b = open(IMG, "rb").read()
BASE = 0x800000
out = []

# DPP0=0x204 write sites, with 8 bytes of context
sites = [i for i in range(0, 0x90000 - 3, 2)
         if b[i] == 0xE6 and b[i+1] == 0x00 and struct.unpack_from("<H", b, i+2)[0] == 0x0204]
out.append(f"DPP0=0x204 sites: {len(sites)}")
in_code = [i for i in sites if i < 0x10000 or (0x20000 <= i < 0x856D0)]
out.append(f"  of which inside code regions: {len(in_code)}")
for i in in_code:
    out.append(f"   {BASE+i:06X}  {b[i:i+12].hex(' ')}")

# DPP1=0x205 sites
s1 = [i for i in range(0, 0x90000 - 3, 2)
      if b[i] == 0xE6 and b[i+1] == 0x01 and struct.unpack_from("<H", b, i+2)[0] == 0x0205]
out.append(f"DPP1=0x205 sites: {len(s1)}: " + ", ".join(hex(BASE + i) for i in s1))

# helper entry bytes
helpers = [0x803FCE, 0x8044DE, 0x804042, 0x804566, 0x804540, 0x804504, 0x8043B6,
           0x804598, 0x8041AE, 0x8047EA, 0x804134, 0x804512]
out.append("helper entries (16 bytes):")
for h in helpers:
    i = h - BASE
    out.append(f"   {h:06X}  {b[i:i+16].hex(' ')}")

open(r"C:\REA\me71\work\hooks.txt", "w").write("\n".join(out))
print("\n".join(out))
