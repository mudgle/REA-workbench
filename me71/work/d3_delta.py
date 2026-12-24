"""Find the T-layout -> G-file offset for each region by scanning anchor maps."""
import os, sys
import numpy as np
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev

BASE = r'C:\REA\me71'
T = {t['title']: t for t in parse_xdf(os.path.join(BASE, 'pack3', '4B0907551T-0001-20261203', '4B0907551T-0001-tuner.xdf'))}
G = open(os.path.join(BASE, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()

def stats(m):
    flat = [v for row in m for v in row]
    if len(set(flat)) < 3:
        return None
    d = [abs(b - a) for row in m for a, b in zip(row, row[1:])]
    rng = (max(flat) - min(flat)) or 1
    return (sum(d) / len(d)) / rng if d else 0, flat

def score_at(t, addr):
    try:
        m = read_cells(G, addr, t['rows'], t['cols'], t['bits'])
    except Exception:
        return None
    s = stats(m)
    if s is None:
        return None
    sm, flat = s
    ph = [ev(t['zmath'], v) for v in flat]
    ph = [p for p in ph if p is not None]
    lo = float(t['zmin']) if t['zmin'] else None
    hi = float(t['zmax']) if t['zmax'] else None
    inside = 1.0
    if lo is not None and hi is not None and hi > lo:
        span = hi - lo
        inside = sum(1 for v in ph if lo - 0.1 * span <= v <= hi + 0.1 * span) / len(ph)
    return inside, sm

ANCHORS = ['KFZW', 'KFZW2', 'KFMIOP', 'KFMIRL', 'MLHFM', 'KFKHFM', 'KFVPLGU', 'KFPRG',
           'KFMI_UM', 'KFLAMKRL', 'KFNW', 'ESKONF']
print(f'{"map":<10}{"T addr":>9}{"best delta":>11}{"G addr":>9}{"inside":>8}{"smooth":>8}')
found = {}
for name in ANCHORS:
    t = T.get(name)
    if not t:
        print(name, 'not in T'); continue
    best = None
    for d in range(0, 0x4000, 2):
        a = t['addr'] - d
        if a < 0:
            continue
        r = score_at(t, a)
        if not r:
            continue
        inside, sm = r
        if inside < 0.9 or sm > 0.12:
            continue
        sc = sm - 0.001 * inside
        if best is None or sc < best[0]:
            best = (sc, d, a, inside, sm)
    if best is None:
        # try negative deltas (T lower than G)
        for d in range(2, 0x4000, 2):
            a = t['addr'] + d
            r = score_at(t, a)
            if not r:
                continue
            inside, sm = r
            if inside < 0.9 or sm > 0.12:
                continue
            sc = sm - 0.001 * inside
            if best is None or sc < best[0]:
                best = (sc, -d, a, inside, sm)
    if best:
        found[name] = best[1]
        print(f'{name:<10}0x{t["addr"]:07X}{best[1]:>11}{"0x%07X" % best[2]:>9}{best[3]:>8.2f}{best[4]:>8.3f}')
    else:
        print(f'{name:<10}0x{t["addr"]:07X}      no hit')
print('\ndeltas:', {k: hex(v) for k, v in found.items()})
