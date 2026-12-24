import os, sys
import numpy as np
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev

BASE = r'C:\REA\me71'
T_XDF = os.path.join(BASE, 'pack3', '4B0907551T-0001-20261203', '4B0907551T-0001-tuner.xdf')
T_bin = open(os.path.join(BASE, 'stock', '4B0907551T.bin'), 'rb').read()
A = open(os.path.join(BASE, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
T = parse_xdf(T_XDF)

def quality(buf, t):
    n = t['rows'] * t['cols']
    if n < 4:
        return None
    m = read_cells(buf, t['addr'], t['rows'], t['cols'], t['bits'])
    flat = [v for row in m for v in row]
    if len(set(flat)) < 3:
        return None
    ph = [ev(t['zmath'], v) for v in flat]
    ph = [p for p in ph if p is not None]
    lo = float(t['zmin']) if t['zmin'] else None
    hi = float(t['zmax']) if t['zmax'] else None
    inside = 1.0
    if lo is not None and hi is not None and hi > lo:
        span = hi - lo
        inside = sum(1 for v in ph if lo - 0.1 * span <= v <= hi + 0.1 * span) / len(ph)
    d = [abs(b - a) for row in m for a, b in zip(row, row[1:])]
    rng = (max(flat) - min(flat)) or 1
    sm = (sum(d) / len(d)) / rng if d else 0
    return inside, sm

# 1. sanity: definition on its own image
ok = sum(1 for t in T if (quality(T_bin, t) or (0, 1))[0] > 0.95 and (quality(T_bin, t) or (0, 1))[1] < 0.12)
print(f'T definition on T binary: {ok}/{len(T)} plausible')

DELTAS = [0x5A, 0x173, 0x174, 0x18D, 0x47E, 0x30B2]
print('\nporting to your 4B0907551G file using known A6 offsets:')
hits = []
for t in T:
    best = None
    for d in DELTAS:
        a = t['addr'] - d
        if a < 0:
            continue
        q = quality(A, t)
        q = quality_at = None
        try:
            m = read_cells(A, a, t['rows'], t['cols'], t['bits'])
        except Exception:
            continue
        flat = [v for row in m for v in row]
        if len(set(flat)) < 3:
            continue
        ph = [ev(t['zmath'], v) for v in flat]
        ph = [p for p in ph if p is not None]
        lo = float(t['zmin']) if t['zmin'] else None
        hi = float(t['zmax']) if t['zmax'] else None
        inside = 1.0
        if lo is not None and hi is not None and hi > lo:
            span = hi - lo
            inside = sum(1 for v in ph if lo - 0.1 * span <= v <= hi + 0.1 * span) / len(ph)
        dd = [abs(b - a2) for row in m for a2, b in zip(row, row[1:])]
        rng = (max(flat) - min(flat)) or 1
        sm = (sum(dd) / len(dd)) / rng if dd else 0
        if inside < 0.95 or sm > 0.12:
            continue
        if best is None or sm < best[0]:
            best = (sm, d, a, inside)
    if best:
        hits.append((t['title'], t['addr'], best[1], best[2], best[3], best[0]))
print(f'matched: {len(hits)}/{len(T)}')
for h in sorted(hits, key=lambda x: x[2]):
    print(f'  {h[0]:<12} T:0x{h[1]:05X} -0x{h[2]:04X} -> A6:0x{h[3]:05X}  inside={h[4]:.2f} smooth={h[5]:.3f}')
