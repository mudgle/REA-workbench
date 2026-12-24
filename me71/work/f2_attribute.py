"""Attribute every Stage1 change to a named map from the generated definition."""
import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

D = r'C:\REA\me71\definition'
A = open(os.path.join(D, '4B0907551G-350241-original.bin'), 'rb').read()
S = open(r'C:\REA\me71\pack\me71\Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1', 'rb').read()
T = parse_xdf(os.path.join(D, '4B0907551G-350241-tuner.xdf'))

# all changed byte runs
runs = []
i = 0
while i < len(A):
    if A[i] != S[i]:
        j = i
        while j < len(A) and A[j] != S[j]:
            j += 1
        runs.append((i, j)); i = j
    else:
        i += 1
print(f'{len(runs)} changed runs')

# map ranges
maps = []
for t in T:
    n = t['rows'] * t['cols'] * (t['bits'] // 8)
    maps.append((t['addr'], t['addr'] + n, t))
maps.sort()

def phys(t, v, signed):
    if signed and t['bits'] == 8 and v > 127:
        v -= 256
    if signed and t['bits'] == 16 and v > 32767:
        v -= 65536
    return ev(t['zmath'], v)

for a, b in runs:
    hit = [m for m in maps if not (b <= m[0] or a >= m[1])]
    names = ', '.join(f'{m[2]["title"]}@{m[0]:05X}' for m in hit) or 'no named map (inside the calibration block)'
    print(f'\n0x{a:05X}-0x{b:05X} ({b-a} B) -> {names}')
    for m in hit:
        t = m[2]
        cols, rows, bits = t['cols'], t['rows'], t['bits']
        width = cols * (bits // 8)
        print(f'   {t["title"]}: {rows}x{cols} {bits}b {t["zmath"]} {t["zunit"]}')
        start = m[0] + ((a - m[0]) // (bits // 8)) * (bits // 8)
        end = min(m[1], b)
        for off in range(start, end, bits // 8):
            row = (off - m[0]) // width
            col = ((off - m[0]) % width) // (bits // 8)
            if row >= rows or col >= cols:
                continue
            ov = A[off] | (A[off + 1] << 8) if bits == 16 else A[off]
            sv = S[off] | (S[off + 1] << 8) if bits == 16 else S[off]
            if ov == sv:
                continue
            print(f'      r{row:<2} c{col:<2}  0x{off:05X}  {phys(t,ov,False):8.2f} -> {phys(t,sv,False):8.2f} {t["zunit"]}')
