import csv, os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

D = r'C:\REA\me71\pack\me71'
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
ts = {t['title']: t for t in parse_xdf(r'C:\REA\me71\4B0907551G_partial.xdf')}
CONF = {
 'KFLDRL': ('high', 'shape 97% vs S4; x/y axes match; the map the Stage1 edited'),
 'LDRXN': ('high', 'bell-shaped load target, axis 0x1D858; Stage1 edited it'),
 'LDRXNZK': ('high', 'knock variant of LDRXN, gap 0x42; Stage1 edited it separately'),
 'KFTARX': ('medium', 'shape 91% vs S4'),
 'KFLDRQ2': ('medium', 'shape 96%'),
 'KFFLLDE': ('high', 'shape 99.4%'),
 'KFPED': ('high', 'shape 94%, axes match'),
 'KFDLULS': ('certain', 'byte-identical'),
 'KFLDHBN': ('certain', 'byte-identical'),
 'KFLDRAPP': ('certain', 'byte-identical'),
 'LDORXN': ('certain', 'byte-identical'),
 'LDPBN': ('certain', 'byte-identical'),
 'KFTSRL': ('certain', 'byte-identical'),
 'KFPEDR': ('certain', 'byte-identical'),
 'KFFWTBR': ('certain', 'byte-identical'),
 'DWKRMSN': ('certain', 'byte-identical'),
 'LDRQ1ST': ('certain', 'byte-identical'),
}
rows = []
for title, t in ts.items():
    m = read_cells(b4, t['addr'], t['rows'], t['cols'], t['bits'])
    flat = [v for row in m for v in row]
    ph = [ev(t['zmath'], v) for v in flat]
    ph = [p for p in ph if p is not None]
    ax = read_axis(b4, t['axes'].get('x'))
    conf, why = CONF.get(title, ('?', ''))
    rows.append([title, f'0x{t["addr"]:05X}', f'{t["rows"]}x{t["cols"]}', f'{t["bits"]} bit',
                 t['zmath'], t['zunit'], f'{min(ph):.2f}', f'{max(ph):.2f}',
                 f'0x{t["axes"]["x"]["addr"]:05X}' if t['axes'].get('x') and t['axes']['x'].get('addr') else '',
                 conf, why, t['desc'][:80]])

out = r'C:\REA\me71\4B0907551G_ported_maps.csv'
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['map', 'a6_offset', 'dims', 'cell_width', 'conversion', 'unit', 'phys_min', 'phys_max',
                'x_axis_offset', 'confidence', 'evidence', 'bosch_description'])
    w.writerows(sorted(rows))
print('wrote', out, len(rows), 'rows')
for r in sorted(rows):
    print(f'  {r[0]:<10} {r[1]} {r[2]:>6} {r[3]:>7}  {r[6]:>8}..{r[7]:<8} {r[5]:<9} {r[9]}')
