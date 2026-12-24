"""Validate candidate A6 addresses by relocating the axes with the same offset; build the XDF."""
import os, sys, copy, json
import xml.etree.ElementTree as ET
import numpy as np
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev

BASE = r'C:\REA\me71'
SRC = os.path.join(BASE, 'pack3', '4B0907551T-0001-20261203', '4B0907551T-0001-tuner.xdf')
A = open(os.path.join(BASE, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
rows = json.load(open(os.path.join(BASE, 'work', 't_port.json')))
T = {}
for t in parse_xdf(SRC):
    T.setdefault((t['title'], t['addr']), t)

def read_axis(addr, n, bits):
    if addr < 0 or addr + n * (bits // 8) > len(A):
        return None
    if bits == 8:
        return list(A[addr:addr + n])
    return [A[addr + 2 * k] | (A[addr + 2 * k + 1] << 8) for k in range(n)]

out = []
for r in rows:
    if not r['conf']:
        continue
    t = T.get((r['title'], r['t_addr']))
    if t is None:
        continue
    d = r['t_addr'] - r['a6']
    ax_ok, axes = True, {}
    for name in ('x', 'y'):
        a = t['axes'].get(name)
        if not a or not a.get('addr') or not a.get('count'):
            continue
        n, bits = a['count'], a['bits']
        cand = a['addr'] - d
        vals = read_axis(cand, n, bits)
        if vals is None or any(v2 <= v1 for v1, v2 in zip(vals, vals[1:])):
            ax_ok = False
            break
        axes[name] = (cand, n, bits, a['math'], a['unit'], vals[:6])
    out.append(dict(**r, delta=d, axes_ok=ax_ok, axes=axes))

print(f'{"conf":<7}{"map":<13}{"A6":>8}{"axes":>6}  dims')
for r in sorted(out, key=lambda x: x['a6']):
    print(f'{r["conf"]:<7}{r["title"]:<13}0x{r["a6"]:05X}{str(r["axes_ok"]):>6}  '
          f'{r["rows"]}x{r["cols"]} {r["bits"]}b  {r["math"]} {r["unit"]}')
keep = [r for r in out if r['axes_ok'] or r['exact']]
print('\nkept (axes validated or exact):', len(keep))
json.dump(keep, open(os.path.join(BASE, 'work', 't_final.json'), 'w'), indent=1, default=str)
