"""Score the A6 T/S-box definitions against the user's 4B0907551G binary."""
import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev

BASE = r'C:\REA\me71'
A6 = open(os.path.join(BASE, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
A6S = open(os.path.join(BASE, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

DEFS = {
 '4B0907551T-0001 (A6 2.7T, auto)': os.path.join(BASE, 'pack3', '4B0907551T-0001-20261203', '4B0907551T-0001-tuner.xdf'),
 '4B0907551S-0001 (A6 2.7T, EU)':   os.path.join(BASE, 'pack3', '4B0907551S-0001-20261203', '4B0907551S-0001-tuner.xdf'),
 '8D0907551G-0002 (S4)':            os.path.join(BASE, 'pack2', '8D0907551G-0002-tuner.xdf'),
 '8D0907551M-0002 (S4 manual)':     os.path.join(BASE, 'pack3', '8D0907551M-0002-20261203', '8D0907551M-0002-tuner.xdf'),
}

def score(b, t):
    n = t['rows'] * t['cols']
    if n < 4:
        return None
    m = read_cells(b, t['addr'], t['rows'], t['cols'], t['bits'])
    flat = [v for row in m for v in row]
    if len(set(flat)) < 3:
        return ('const',)
    ph = [ev(t['zmath'], v) for v in flat]
    ph = [p for p in ph if p is not None]
    lo = float(t['zmin']) if t['zmin'] else None
    hi = float(t['zmax']) if t['zmax'] else None
    inside = 1.0
    if lo is not None and hi is not None and hi > lo:
        span = hi - lo
        inside = sum(1 for v in ph if lo - 0.1 * span <= v <= hi + 0.1 * span) / len(ph)
    d = [abs(b2 - a2) for row in m for a2, b2 in zip(row, row[1:])]
    rng = (max(flat) - min(flat)) or 1
    sm = (sum(d) / len(d)) / rng if d else 0
    return ('ok' if (inside > 0.95 and sm < 0.12) else 'bad', round(inside, 2), round(sm, 3))

for name, xdf in DEFS.items():
    ts = parse_xdf(xdf)
    good = bad = const = 0
    for t in ts:
        r = score(A6, t)
        if r is None:
            continue
        if r[0] == 'ok':
            good += 1
        elif r[0] == 'const':
            const += 1
        else:
            bad += 1
    print(f'{name:<34} tables {len(ts):3d}   plausible in A6: {good:3d}   suspect: {bad:3d}   const: {const:3d}')
