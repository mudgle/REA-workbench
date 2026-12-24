import os, sys, hashlib, json
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev

B = r'C:\REA\me71'
C = open(os.path.join(B, 'candidate', '4B0907551G-350241-stage1c.bin'), 'rb').read()
S = open(os.path.join(B, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()
T = {t['title']: t for t in parse_xdf(os.path.join(B, 'definition', '4B0907551G-350241-tuner.xdf'))}
print('candidate md5:', hashlib.md5(C).hexdigest())
print('stage1   md5:', hashlib.md5(S).hexdigest())

runs = []
i = 0
while i < len(C):
    if C[i] != S[i]:
        j = i
        while j < len(C) and C[j] != S[j]:
            j += 1
        runs.append((i, j)); i = j
    else:
        i += 1
groups = []
for a, b in runs:
    if groups and a - groups[-1][1] < 0x40:
        groups[-1][1] = b
    else:
        groups.append([a, b])
print(f'\n{len(runs)} runs, {sum(b-a for a,b in runs)} bytes, {len(groups)} groups vs the supplied Stage1:')
for a, b in groups:
    hit = [t for t in T.values() if not (b <= t['addr'] or a >= t['addr'] + t['rows']*t['cols']*(t['bits']//8))]
    tag = ', '.join(sorted({h['title'] for h in hit})) or ('checksum area' if a > 0x1FC00 else '?')
    print(f'   0x{a:05X}-0x{b:05X} ({b-a:>3} B)  {tag}')

print('\n--- values now in the candidate (vs supplied Stage1) ---')
def col(name, buf, r=0, c=None):
    t = T[name]
    m = read_cells(buf, t['addr'], t['rows'], t['cols'], t['bits'])
    return t, m

for name in ('LDRXN', 'LDRXNZK', 'KFLDRL', 'KFMIOP', 'KFMI_UM', 'KFLAMKRL'):
    t, ms = col(name, S); _, mc = col(name, C)
    z = 0.75 if name.startswith('KFZW') else (0.00152587890625 if name == 'KFMIOP' else
        (0.390625 if name == 'KFMI_UM' else (0.005 if name == 'KFLDRL' else
         (0.0234375 if name.startswith('LDRXN') else 0.0078125))))
    print(f'\n{name} ({t["zmath"]} {t["zunit"]})  {t["rows"]}x{t["cols"]}')
    if t['rows'] == 1:
        print('   stage1 :', [round(ev(t['zmath'], v), 1) for v in ms[0]])
        print('   candidate:', [round(ev(t['zmath'], v), 1) for v in mc[0]])
    else:
        for r in range(t['rows']):
            diffs = [(c, round(ev(t['zmath'], ms[r][c]), 2), round(ev(t['zmath'], mc[r][c]), 2))
                     for c in range(t['cols']) if ms[r][c] != mc[r][c]]
            if diffs:
                print(f'   r{r}: ' + ', '.join(f'c{c} {a}->{b}' for c, a, b in diffs))
