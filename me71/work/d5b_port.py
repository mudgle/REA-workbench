import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev

BASE = r'C:\REA\me71'
T = parse_xdf(os.path.join(BASE, 'pack3', '4B0907551T-0001-20261203', '4B0907551T-0001-tuner.xdf'))
T_bin = open(os.path.join(BASE, 'stock', '4B0907551T.bin'), 'rb').read()
A = open(os.path.join(BASE, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()

def q(buf, t, addr=None):
    a = t['addr'] if addr is None else addr
    try:
        m = read_cells(buf, a, t['rows'], t['cols'], t['bits'])
    except Exception:
        return None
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
    d = [abs(y - x) for row in m for x, y in zip(row, row[1:])]
    rng = (max(flat) - min(flat)) or 1
    sm = (sum(d) / len(d)) / rng if d else 0
    return inside, sm

ok = 0
for t in T:
    r = q(T_bin, t)
    if r and r[0] > 0.95 and r[1] < 0.12:
        ok += 1
print(f'T definition on its own (T) binary: {ok}/{len(T)} plausible')

DELTAS = [0x5A, 0x173, 0x174, 0x18D, 0x47E, 0x30B2]
hits = []
for t in T:
    best = None
    for d in DELTAS:
        a = t['addr'] - d
        if a < 0:
            continue
        r = q(A, t, a)
        if not r or r[0] < 0.95 or r[1] > 0.12:
            continue
        if best is None or r[1] < best[0]:
            best = (r[1], d, a, r[0])
    if best:
        hits.append((t['title'], t['addr'], best[1], best[2], best[3], best[0]))
print(f'\nportable to your file with the known A6 offsets: {len(hits)}/{len(T)}')
for h in sorted(hits, key=lambda x: x[2]):
    print(f'  {h[0]:<12} T:0x{h[1]:05X} -0x{h[2]:04X} -> A6:0x{h[3]:05X}  inside={h[4]:.2f} smooth={h[5]:.3f}')
