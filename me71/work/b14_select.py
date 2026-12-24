"""Score every 8D0 XDF table at each candidate delta and validate with min/max + axes."""
import os, sys, json
import numpy as np
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

D = r'C:\REA\me71\pack\me71'
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
tables = parse_xdf(os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf'))

DELTAS = [0x5A, 0x171, 0x172, 0x18B, 0x47C, 0x2FFE]

def phys(t, m):
    return [[ev(t['zmath'], v) for v in row] for row in m]

def inrange(t, pm):
    lo = float(t['zmin']) if t['zmin'] else None
    hi = float(t['zmax']) if t['zmax'] else None
    if lo is None or hi is None:
        return True
    vals = [v for row in pm for v in row if v is not None]
    if not vals:
        return False
    span = (hi - lo) or 1
    inside = sum(1 for v in vals if lo - 0.15 * span <= v <= hi + 0.15 * span)
    return inside / len(vals) > 0.95

out = []
seen = set()
for t in tables:
    if (t['title'], t['addr']) in seen:
        continue
    seen.add((t['title'], t['addr']))
    n = t['rows'] * t['cols']
    if n < 4:
        continue
    try:
        m8 = read_cells(b8, t['addr'], t['rows'], t['cols'], t['bits'])
    except Exception:
        continue
    v8 = np.array([v for row in m8 for v in row], float)
    if v8.max() - v8.min() < 2:
        continue
    best = None
    for d in DELTAS:
        a6 = t['addr'] - d
        if a6 < 0:
            continue
        try:
            c = np.array([v for row in read_cells(b4, a6, t['rows'], t['cols'], t['bits']) for v in row], float)
        except Exception:
            continue
        rel = float(np.sqrt(np.mean((c - v8) ** 2)) / (v8.max() - v8.min()))
        if best is None or rel < best[0]:
            best = (rel, d, a6, c)
    if not best:
        continue
    rel, d, a6, c = best
    m4 = read_cells(b4, a6, t['rows'], t['cols'], t['bits'])
    ok_range = inrange(t, phys(t, m4))
    # axis check
    ax_ok = True
    for name in ('x', 'y'):
        a = t['axes'].get(name)
        if not a or not a.get('addr') or not a.get('count'):
            continue
        delta_axis = a['addr'] - (t['addr'] - a6)
        ax = read_axis(b4, {'addr': delta_axis, 'count': a['count'], 'bits': a['bits']})
        if ax is None or any(b <= aa for aa, b in zip(ax, ax[1:])):
            ax_ok = False
    out.append(dict(title=t['title'], addr8=t['addr'], addr4=a6, delta=d, rel=round(rel, 4),
                    bits=t['bits'], rows=t['rows'], cols=t['cols'], math=t['zmath'], unit=t['zunit'],
                    rng_ok=ok_range, ax_ok=ax_ok, desc=t['desc'][:60]))

out.sort(key=lambda r: (not (r['rng_ok'] and r['ax_ok']), r['rel']))
print(f'{"title":<14}{"8D0":>8}{"A6":>8}{"d":>7}{"rel":>7}  rng ax  dims   math')
for r in out:
    flag = 'OK ' if (r['rng_ok'] and r['ax_ok'] and r['rel'] < 0.12) else '   '
    print(f'{flag}{r["title"]:<14}0x{r["addr8"]:05X} 0x{r["addr4"]:05X} {r["delta"]:+6d} {r["rel"]:6.3f}  '
          f'{int(r["rng_ok"])}   {int(r["ax_ok"])}   {r["rows"]}x{r["cols"]} {r["bits"]}b {r["math"]} {r["unit"]}')
json.dump(out, open(r'C:\REA\me71\work\reloc_scored.json', 'w'), indent=1)
