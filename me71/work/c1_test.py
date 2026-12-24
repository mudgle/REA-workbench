import os, sys, statistics
import numpy as np
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

BASE = r'C:\REA\me71'
D = os.path.join(BASE, 'pack2')
XDF = os.path.join(D, '8D0907551G-0002-tuner.xdf')
BINS = {
 'A6 4B0907551G': os.path.join(BASE, 'pack', 'me71',
     'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'),
 'S4 8D0907551L (other SW)': os.path.join(BASE, 'pack', 'me71', '8D0907551L.bin'),
}
tables = parse_xdf(XDF)
print('tables in 8D0907551G-0002-tuner.xdf:', len(tables))

def score(b, t):
    n = t['rows'] * t['cols']
    if n < 4:
        return None
    try:
        m = read_cells(b, t['addr'], t['rows'], t['cols'], t['bits'])
    except Exception:
        return None
    flat = [v for row in m for v in row]
    if len(set(flat)) < 3:
        return ('const', 0.0)
    ph = [ev(t['zmath'], v) for v in flat]
    ph = [p for p in ph if p is not None]
    if not ph:
        return None
    lo = float(t['zmin']) if t['zmin'] else None
    hi = float(t['zmax']) if t['zmax'] else None
    inside = 1.0
    if lo is not None and hi is not None and hi > lo:
        span = hi - lo
        inside = sum(1 for v in ph if lo - 0.1 * span <= v <= hi + 0.1 * span) / len(ph)
    # smoothness
    d = [abs(b2 - a2) for row in m for a2, b2 in zip(row, row[1:])]
    rng = (max(flat) - min(flat)) or 1
    smooth = (sum(d) / len(d)) / rng if d else 0
    return ('ok', inside, smooth)

for name, path in BINS.items():
    b = open(path, 'rb').read()
    good = bad = const = 0
    for t in tables:
        r = score(b, t)
        if r is None:
            continue
        if r[0] == 'const':
            const += 1
        elif r[1] > 0.95 and r[2] < 0.12:
            good += 1
        else:
            bad += 1
    print(f'{name:<26} plausible {good:3d}   suspect {bad:3d}   constant {const:3d}   (of {len(tables)})')
