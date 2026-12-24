import os, sys, struct
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf

D = r'C:\REA\me71\pack\me71'
a = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b = open(os.path.join(D, '551L Bosch.bin'), 'rb').read()
XDF = os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf')
tables = parse_xdf(XDF)

runs = []
i = 0
while i < len(a):
    if a[i] != b[i]:
        j = i
        while j < len(a) and a[j] != b[j]:
            j += 1
        runs.append((i, j)); i = j
    else:
        i += 1
print(f'{len(runs)} diff runs, {sum(e-s for s,e in runs)} bytes')
groups = []
for s, e in runs:
    if groups and s - groups[-1][1] < 0x40:
        groups[-1][1] = e
    else:
        groups.append([s, e])
print(f'{len(groups)} groups')
for gs, ge in groups:
    owner = ''
    for t in tables:
        n = t['rows']*t['cols']*(t['bits']//8)
        if t['addr'] - 0x40 <= gs <= t['addr'] + n + 0x40 or t['addr'] - 0x40 <= ge <= t['addr'] + n + 0x40:
            owner = t['title']
            break
    print(f'  0x{gs:05X}-0x{ge:05X}  ({ge-gs:5d} bytes)  {owner}')
