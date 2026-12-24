import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

D = r'C:\REA\me71\definition'
A = open(os.path.join(D, '4B0907551G-350241-original.bin'), 'rb').read()
S = open(r'C:\REA\me71\pack\me71\Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1', 'rb').read()
T = {t['title']: t for t in parse_xdf(os.path.join(D, '4B0907551G-350241-tuner.xdf'))}

def grid(name, buf=A, signed=False):
    t = T[name]
    m = read_cells(buf, t['addr'], t['rows'], t['cols'], t['bits'])
    if signed:
        m = [[(v - 256 if (t['bits'] == 8 and v > 127) else (v - 65536 if v > 32767 else v)) for v in row] for row in m]
    ax = read_axis(buf, t['axes'].get('x'))
    ay = read_axis(buf, t['axes'].get('y'))
    axm = t['axes']['x']['math']
    aym = t['axes']['y']['math'] if 'y' in t['axes'] else 'X'
    return t, m, [round(ev(axm, v), 1) for v in ax] if ax else None, [round(ev(aym, v), 1) for v in ay] if ay else None

for name, sg in (('KFZW', True), ('KFZW2', True), ('KFMIOP', False), ('KFMI_UM', False),
                 ('KFMPED_UM', False), ('KFLAMKR', False), ('KFLAMKRL', False)):
    if name not in T:
        print(name, 'NOT IN DEFINITION'); continue
    t, m, ax, ay = grid(name, A, sg)
    print(f'\n{name} 0x{t["addr"]:05X} {t["rows"]}x{t["cols"]} {t["bits"]}b {t["zmath"]} {t["zunit"]}')
    print(f'   x: {ax}')
    print(f'   y: {ay}')
    for r, row in enumerate(m):
        print(f'   r{r:<2} {[round(v * (0.75 if name.startswith("KFZW") else (0.00152587890625 if name=="KFMIOP" else 0.390625)), 1) for v in row]}')
