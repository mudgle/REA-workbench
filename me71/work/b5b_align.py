"""Faster piecewise offset map: sample distinctive anchors in A6, locate them in 8D0 with bytes.find."""
import os
import numpy as np

D = r'C:\REA\me71\pack\me71'
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()

ANCH = 48
pairs = []
step = 0x400
for off in range(0, len(b4) - ANCH, step):
    slice_ = b4[off:off + ANCH]
    if slice_.count(0xFF) > ANCH * 0.7:
        continue
    pos = b8.find(slice_)
    if pos >= 0 and b8.find(slice_, pos + 1) < 0:
        pairs.append((off, pos))

pairs = np.array(pairs)
print('anchors:', len(pairs))
delta = pairs[:, 0].astype(np.int64) - pairs[:, 1].astype(np.int64)
vals, counts = np.unique(delta, return_counts=True)
order = np.argsort(-counts)
print('\ntop deltas (a6_off - 8d0_off):')
for i in order[:20]:
    print(f'  {vals[i]:+8d}  {counts[i]:4d} anchors')

# piecewise: print runs of consecutive equal delta
print('\nanchor sequence (a6_off -> 8d0_off, delta), first 60:')
for off, p in pairs[:60]:
    print(f'  0x{off:05X} -> 0x{p:05X}  {off-p:+8d}')

np.save(r'C:\REA\me71\work\anchors.npy', pairs)
print('\nsaved anchors.npy')
