import os, sys, hashlib
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

B = r'C:\REA\me71'
T_ = open(os.path.join(B, 'tuner', 'tuner-stage1.bin'), 'rb').read()
A = open(os.path.join(B, 'definition', '4B0907551G-350241-original.bin'), 'rb').read()
V = open(os.path.join(B, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()
T = {t['title']: t for t in parse_xdf(os.path.join(B, 'definition', '4B0907551G-350241-tuner.xdf'))}

print('stock  ', hashlib.md5(A).hexdigest())
print('vendor ', hashlib.md5(V).hexdigest())
print('tuner  ', hashlib.md5(T_).hexdigest())

def runs(x, y):
    out = []; i = 0
    while i < len(x):
        if x[i] != y[i]:
            j = i
            while j < len(x) and x[j] != y[j]:
                j += 1
            out.append((i, j)); i = j
        else:
            i += 1
    return out

for label, other in (('stock', A), ('vendor stage1', V)):
    r = runs(other, T_)
    tot = sum(b - a for a, b in r)
    groups = []
    for a, b in r:
        if groups and a - groups[-1][1] < 0x40:
            groups[-1][1] = b
        else:
            groups.append([a, b])
    print(f'\nvs {label}: {len(r)} runs, {tot} bytes, {len(groups)} groups')
    for a, b in groups:
        hit = [t for t in T.values() if not (b <= t['addr'] or a >= t['addr'] + t['rows']*t['cols']*(t['bits']//8))]
        names = ', '.join(sorted({h['title'] for h in hit})) or ('checksum' if a > 0x1F000 or a in (0x73C78, 0xFFFE0) else 'unnamed block')
        print(f'   0x{a:05X}-0x{b:05X} ({b-a:>4} B)  {names}')
