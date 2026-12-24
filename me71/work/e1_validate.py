import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev, read_axis

B = r'C:\REA\me71'
G = os.path.join(B, 'gen')
A = open(os.path.join(G, '4B0907551G-350241.bin'), 'rb').read()
A2 = open(os.path.join(B, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

for xdf in ('4B0907551G-350241-tuner.xdf', '4B0907551G-350241.xdf'):
    T = parse_xdf(os.path.join(G, xdf))
    good = bad = none = 0
    names = []
    for t in T:
        n = t['rows'] * t['cols']
        if n < 2:
            continue
        m = read_cells(A, t['addr'], t['rows'], t['cols'], t['bits'])
        flat = [v for row in m for v in row]
        ph = [ev(t['zmath'], v) for v in flat]
        ph = [p for p in ph if p is not None]
        lo = float(t['zmin']) if t['zmin'] else None
        hi = float(t['zmax']) if t['zmax'] else None
        ok = True
        if lo is not None and hi is not None and hi > lo and ph:
            span = hi - lo
            ok = sum(1 for p in ph if lo - 0.2 * span <= p <= hi + 0.2 * span) / len(ph) > 0.9
        if n >= 6:
            d = [abs(b - a) for row in m for a, b in zip(row, row[1:])]
            rng = (max(flat) - min(flat)) or 1
            sm = (sum(d) / len(d)) / rng if d else 0
            ok = ok and sm < 0.2
        good += ok
        bad += (not ok)
        names.append(t['title'])
    print(f'{xdf}: {len(T)} tables, {good} plausible, {bad} suspicious')
    print('   sample names:', sorted(set(names))[:18])
    for want in ('KFLDRL', 'LDRXN', 'LDRXNZK', 'KFZW', 'KFZW2', 'KFMIOP', 'KFMIRL', 'LAMFA', 'KFTARX', 'MLHFM', 'KFPED'):
        hit = [t for t in T if t['title'].startswith(want)]
        if hit:
            t = hit[0]
            print(f'   {want:<8} @0x{t["addr"]:05X} {t["rows"]}x{t["cols"]} {t["bits"]}b {t["zmath"]} {t["zunit"]}')
