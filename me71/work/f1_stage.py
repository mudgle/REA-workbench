"""Quantitative look at the maps a stage 1 normally touches, in physical units."""
import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

D = r'C:\REA\me71\definition'
A = open(os.path.join(D, '4B0907551G-350241-original.bin'), 'rb').read()
S = open(r'C:\REA\me71\pack\me71\Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1', 'rb').read()
T = {t['title']: t for t in parse_xdf(os.path.join(D, '4B0907551G-350241-tuner.xdf'))}

def table(buf, name, which=0):
    hits = [t for t in [T[name]]] if name in T else []
    t = hits[0]
    m = read_cells(buf, t['addr'], t['rows'], t['cols'], t['bits'])
    ph = [[ev(t['zmath'], v) for v in row] for row in m]
    ax = read_axis(buf, t['axes'].get('x'))
    ay = read_axis(buf, t['axes'].get('y'))
    return t, ph, ax, ay

def nearest(axis_phys, v):
    if not axis_phys:
        return 0
    return min(range(len(axis_phys)), key=lambda i: abs(axis_phys[i] - v))

for name in ('LDRXN', 'KFLDRL', 'KFMIOP', 'KFMIRL', 'LAMFA', 'KFZW', 'KFZW2', 'KFLBTS_0_A', 'KFTARX'):
    if name not in T:
        print(name, 'not in definition'); continue
    t, po, ax, ay = table(A, name)
    _, ps, _, _ = table(S, name)
    print(f'\n=== {name}  @0x{t["addr"]:05X}  {t["rows"]}x{t["cols"]} {t["bits"]}b  {t["zmath"]} {t["zunit"]}')
    print(f'    desc: {t["desc"][:80]}')
    print(f'    x axis: {ax}  {t["axes"]["x"]["unit"]}')
    print(f'    y axis: {(ay[:10] if ay else None)}  {t["axes"]["y"]["unit"] if "y" in t["axes"] else ""}')
    if t['rows'] == 1:
        print('    orig:', [round(v, 1) for v in po[0]])
        print('    stg1:', [round(v, 1) for v in ps[0]])
    else:
        # print the last (highest load) column for each row
        col = t['cols'] - 1
        o = [round(r[col], 1) for r in po]
        s = [round(r[col], 2) for r in ps]
        print(f'    orig (last column = highest load): {o}')
        print(f'    stg1 (last column):                {s}')
