"""Piecewise offset map between the 8D0907551L image and the 4B0907551G image."""
import os, sys, zlib
import numpy as np

D = r'C:\REA\me71\pack\me71'
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()

BS = 32          # block size
STRIDE = 8       # sample stride

def hashes(b):
    n = (len(b) - BS) // STRIDE
    idx = {}
    for k in range(n):
        off = k * STRIDE
        h = zlib.crc32(b[off:off + BS])
        idx.setdefault(h, []).append(off)
    return idx

h8 = hashes(b8)
print('hashed blocks (8D0):', sum(len(v) for v in h8.values()), 'unique:', len(h8))

pairs = []
for k in range(0, (len(b4) - BS) // STRIDE):
    off = k * STRIDE
    h = zlib.crc32(b4[off:off + BS])
    for o8 in h8.get(h, ()):
        pairs.append((off, o8))
pairs = np.array(pairs)
print('anchor pairs:', len(pairs))

delta = pairs[:, 0].astype(np.int64) - pairs[:, 1].astype(np.int64)
print('delta range:', delta.min(), delta.max())
vals, counts = np.unique(delta, return_counts=True)
order = np.argsort(-counts)
print('\ntop deltas (a6_off - 8d0_off):')
for i in order[:15]:
    print(f'  {vals[i]:+8d} (0x{vals[i] & 0xFFFFF:05X})  {counts[i]:5d} anchors')

# how much of the A6 image is covered by anchors, by region
cover = np.zeros(len(b4) // 0x4000 + 1, dtype=int)
for off, _ in pairs:
    cover[off // 0x4000] += 1
print('\nanchors per 16 KB region of A6 (nonzero only):')
for i, c in enumerate(cover):
    if c:
        print(f'  0x{i*0x4000:05X}: {c}')
