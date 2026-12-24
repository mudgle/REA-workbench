import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev, read_axis

B = r'C:\REA\me71'
G = os.path.join(B, 'gen')
A = open(os.path.join(G, '4B0907551G-350241.bin'), 'rb').read()
S = open(os.path.join(B, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()
T = parse_xdf(os.path.join(G, '4B0907551G-350241-tuner.xdf'))
print('tables:', len(T))

print('\n--- suspicious tables ---')
for t in T:
    n = t['rows'] * t['cols']
    if n < 6:
        continue
    m = read_cells(A, t['addr'], t['rows'], t['cols'], t['bits'])
    flat = [v for row in m for v in row]
    d = [abs(b - a) for row in m for a, b in zip(row, row[1:])]
    rng = (max(flat) - min(flat)) or 1
    sm = (sum(d) / len(d)) / rng if d else 0
    ph = [ev(t['zmath'], v) for v in flat]
    ph = [p for p in ph if p is not None]
    lo = float(t['zmin']) if t['zmin'] else None
    hi = float(t['zmax']) if t['zmax'] else None
    inside = 1.0
    if lo is not None and hi is not None and hi > lo:
        span = hi - lo
        inside = sum(1 for p in ph if lo - 0.2 * span <= p <= hi + 0.2 * span) / len(ph)
    if sm > 0.2 or inside < 0.9:
        print(f'  {t["title"]:<12} 0x{t["addr"]:05X} {t["rows"]}x{t["cols"]} {t["bits"]}b smooth={sm:.2f} inside={inside:.2f} range={min(flat)}..{max(flat)}')

print('\n--- cross-check with the 17 maps verified earlier ---')
VER = {'KFLDRL': 0x1D332, 'LDRXN': 0x1D878, 'LDRXNZK': 0x1D8BA, 'KFTARX': 0x1D756, 'KFLDRQ2': 0x1D472,
       'KFFLLDE': 0x1D5D6, 'KFPED': 0x12E36, 'KFDLULS': 0x19793, 'KFLDHBN': 0x196A4, 'KFLDRAPP': 0x1970E,
       'LDORXN': 0x196E4, 'LDPBN': 0x196EC, 'KFTSRL': 0x1A2E9, 'KFPEDR': 0x12FEA, 'KFFWTBR': 0x18832,
       'DWKRMSN': 0x19473, 'LDRQ1ST': 0x1D51E}
ok = 0
for name, addr in VER.items():
    hit = [t for t in T if t['title'].split('_')[0] == name]
    if not hit:
        print(f'  {name:<10} not in generated XDF')
        continue
    a = hit[0]['addr']
    same = (a == addr)
    ok += same
    print(f'  {name:<10} generated 0x{a:05X}   mine 0x{addr:05X}   {"MATCH" if same else "DIFF"}')
print(f'  -> {ok}/{len(VER)} agree')

print('\n--- LDRXN dimension check ---')
for name in ('LDRXN', 'LDRXNZK'):
    t = [x for x in T if x['title'].startswith(name)][0]
    ax = t['axes'].get('x')
    vals = read_axis(A, ax) if ax else None
    print(f'  {name}: rows={t["rows"]} cols={t["cols"]}  axis len={len(vals) if vals else None}  axis={vals}')

print('\n--- does the Stage1 file read through the same definition? ---')
for name in ('KFLDRL', 'LDRXN', 'LDRXNZK'):
    t = [x for x in T if x['title'].startswith(name)][0]
    mo = read_cells(A, t['addr'], t['rows'], t['cols'], t['bits'])
    ms = read_cells(S, t['addr'], t['rows'], t['cols'], t['bits'])
    po = [round(ev(t['zmath'], v), 1) for v in mo[0]]
    ps = [round(ev(t['zmath'], v), 1) for v in ms[0]]
    print(f'  {name}: orig row0 {po[:8]}')
    print(f'  {"":8}  stg1 row0 {ps[:8]}')
