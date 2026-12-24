import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

B = r'C:\REA\me71'
TN = open(os.path.join(B, 'tuner', 'tuner-stage1.bin'), 'rb').read()
A = open(os.path.join(B, 'definition', '4B0907551G-350241-original.bin'), 'rb').read()
out = []
for a, b in ((0x15340, 0x153A0), (0x14900, 0x14940), (0x19A80, 0x19AB0)):
    out.append(f'--- 0x{a:05X} stock ---')
    out.append(' ' + ''.join(chr(c) if 32 <= c < 127 else '.' for c in A[a:b]))
    out.append(f'--- 0x{a:05X} tuner ---')
    out.append(' ' + ''.join(chr(c) if 32 <= c < 127 else '.' for c in TN[a:b]))

T = {t['title']: t for t in parse_xdf(os.path.join(B, 'definition', '4B0907551G-350241-tuner.xdf'))}
for name in ('KFLBTS_0_A', 'KFMLDMX'):
    t = T[name]
    ms = read_cells(A, t['addr'], t['rows'], t['cols'], t['bits'])
    mt = read_cells(TN, t['addr'], t['rows'], t['cols'], t['bits'])
    out.append(f'\n{name} 0x{t["addr"]:05X} {t["rows"]}x{t["cols"]} {t["zmath"]} {t["zunit"]}')
    for r in range(t['rows']):
        o = [round(ev(t['zmath'], v), 2) for v in ms[r]]
        n = [round(ev(t['zmath'], v), 2) for v in mt[r]]
        if o != n:
            out.append(f'  r{r} stock {o}')
            out.append(f'      tuner {n}')
open(r'C:\REA\me71\work\h3_out.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('\n'.join(out)[:3000])
