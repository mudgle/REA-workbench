import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

D = r'C:\REA\me71\definition'
A = open(os.path.join(D, '4B0907551G-350241-original.bin'), 'rb').read()
T = {t['title']: t for t in parse_xdf(os.path.join(D, '4B0907551G-350241-tuner.xdf'))}

for name in ('KFMIOP', 'KFMI_UM', 'KFMIRL', 'LAMFA', 'KFDLULS', 'KFZW', 'KFLBTS_0_A', 'KFVPDKLD', 'KFPBRK'):
    t = T.get(name)
    if not t:
        print(name, '- not in definition')
        continue
    m = read_cells(A, t['addr'], t['rows'], t['cols'], t['bits'])
    ax = read_axis(A, t['axes'].get('x'))
    ay = read_axis(A, t['axes'].get('y'))
    axm = t['axes']['x']['math']
    aym = t['axes']['y']['math'] if 'y' in t['axes'] else ''
    axp = [round(ev(axm, v), 1) for v in ax] if ax else None
    ayp = [round(ev(aym, v), 1) for v in ay] if ay else None
    signed = False
    print(f'\n{name} 0x{t["addr"]:05X} {t["rows"]}x{t["cols"]} {t["bits"]}b  {t["zmath"]} {t["zunit"]}')
    print(f'   x ({t["axes"]["x"]["unit"]}): {axp[:8] if axp else None} ... {axp[-3:] if axp else ""}')
    print(f'   y ({t["axes"].get("y",{}).get("unit","")}): {ayp[:8] if ayp else None} ... {ayp[-3:] if ayp else ""}')
    # top-right corner block (max rpm row, max load column)
    vals = [[round(ev(t['zmath'], v), 2) for v in row] for row in m]
    print(f'   last row (max rpm): {vals[-1][:12]}')
    print(f'   first row:          {vals[0][:12]}')
