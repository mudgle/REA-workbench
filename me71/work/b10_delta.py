"""Delta-constrained relocation: A6 layout is the 8D0 layout with piecewise shifts."""
import os, sys, json
import numpy as np
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells

D = r'C:\REA\me71\pack\me71'
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
XDF = os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf')
tables = parse_xdf(XDF)

# anchors verified by byte-identical match (8d0 addr, a6 addr, delta)
ANCH = [(0x1888C, 0x18832), (0x195E4, 0x19473), (0x19816, 0x196A4), (0x19880, 0x1970E),
        (0x19905, 0x19793), (0x1A474, 0x1A2E9), (0x15FE8, 0x12FEA), (0x1D99A, 0x1D51E)]
deltas = sorted({a - b for a, b in ANCH})
print('anchor deltas:', [hex(d & 0xFFFFF) for d in deltas])

def cells(t):
    m = read_cells(b8, t['addr'], t['rows'], t['cols'], t['bits'])
    return np.array([v for row in m for v in row], dtype=np.float64)

def read_at(addr, n, bits):
    if addr < 0 or addr + n * (bits // 8) > len(b4):
        return None
    if bits == 8:
        return np.frombuffer(b4, dtype=np.uint8, count=n, offset=addr).astype(np.float64)
    return np.frombuffer(b4, dtype='<u2', count=n, offset=addr).astype(np.float64)

res = []
seen = set()
for t in tables:
    if (t['title'], t['addr']) in seen:
        continue
    seen.add((t['title'], t['addr']))
    n = t['rows'] * t['cols']
    if n < 6:
        continue
    v = cells(t)
    if v.max() - v.min() < 3 or len(set(v.tolist())) < 3:
        continue
    best = None
    for d in deltas:
        c = read_at(t['addr'] - d, n, t['bits'])
        if c is None:
            continue
        rng = v.max() - v.min()
        rel = float(np.sqrt(np.mean((c - v) ** 2)) / rng)
        if best is None or rel < best[0]:
            best = (rel, d)
    if best and best[0] < 0.10:
        res.append((best[0], t['title'], t['addr'], t['addr'] - best[1], best[1], t['rows'], t['cols'],
                    t['bits'], t['zmath'], t['zunit'], t['desc'][:60]))

res.sort()
print(f'\nrelocated with delta constraint (rel<0.10): {len(res)}')
for rel, title, a8, a4, d, r, c, bits, math_, unit, desc in res:
    print(f'{rel:6.3f} {title:<13} 8D0:0x{a8:05X} -> A6:0x{a4:05X} (d={d:+6d})  {r}x{c} {bits}b {math_} {unit:<10} {desc[:40]}')
json.dump([[round(r[0], 4)] + list(r[1:]) for r in res], open(r'C:\REA\me71\work\reloc_delta.json', 'w'), indent=1)
