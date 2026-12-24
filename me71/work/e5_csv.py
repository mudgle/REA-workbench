import os, sys, csv
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

A = open(r'C:\REA\me71\definition\4B0907551G-350241-original.bin', 'rb').read()
T = parse_xdf(r'C:\REA\me71\definition\4B0907551G-350241-tuner.xdf')
rows = []
for t in T:
    m = read_cells(A, t['addr'], t['rows'], t['cols'], t['bits'])
    flat = [v for row in m for v in row]
    ph = [ev(t['zmath'], v) for v in flat]
    ph = [p for p in ph if p is not None]
    ax = t['axes'].get('x')
    axv = read_axis(A, ax) if ax and ax.get('count') else None
    rows.append([t['title'], f'0x{t["addr"]:05X}', t['rows'], t['cols'], t['bits'],
                 t['zmath'], t['zunit'],
                 f'{min(ph):.3g}' if ph else '', f'{max(ph):.3g}' if ph else '',
                 (f'0x{ax["addr"]:05X}' if ax and ax.get('addr') else ''),
                 (f'{axv[0]}..{axv[-1]}' if axv else ''),
                 t['desc'][:70]])

out = r'C:\REA\me71\definition\4B0907551G-350241-maps.csv'
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['map', 'offset', 'rows', 'cols', 'bits', 'conversion', 'unit', 'phys_min', 'phys_max',
                'x_axis_offset', 'x_axis_range', 'description'])
    w.writerows(sorted(rows))
print('wrote', out, len(rows), 'maps')
