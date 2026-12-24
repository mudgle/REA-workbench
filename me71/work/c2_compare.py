import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf

G = parse_xdf(r'C:\REA\me71\pack2\8D0907551G-0002-tuner.xdf')
L = parse_xdf(r'C:\REA\me71\pack\me71\8D0907551L-0001-20261203\8D0907551L-0001-tuner.xdf')
g = {}
for t in G:
    g.setdefault(t['title'], []).append(t)
l = {}
for t in L:
    l.setdefault(t['title'], []).append(t)

common = sorted(set(g) & set(l))
print(f'G tables {len(G)} ({len(g)} names), L tables {len(L)} ({len(l)} names), common names {len(common)}')
same = diff = 0
print('\nname            G addr     L addr    delta   dims(G)      dims(L)')
for n in common:
    a = g[n][0]['addr']; b = l[n][0]['addr']
    d = a - b
    if d == 0:
        same += 1
    else:
        diff += 1
        print(f'{n:<15} 0x{a:05X}  0x{b:05X}  {d:+7d}  {g[n][0]["rows"]}x{g[n][0]["cols"]} {g[n][0]["bits"]}b   '
              f'{l[n][0]["rows"]}x{l[n][0]["cols"]} {l[n][0]["bits"]}b')
print(f'\nidentical address: {same}, shifted: {diff}')

print('\nG-only names (first 40):', sorted(set(g) - set(l))[:40])
print('\nL-only names:', sorted(set(l) - set(g))[:20])
print('\nsample key maps in G:')
for n in ('KFLDRL', 'LDRXN', 'LDRXNZK', 'KFZW', 'KFMIOP', 'KFMIRL', 'MLHFM', 'KFKHFM', 'KFTARX'):
    if n in g:
        t = g[n][0]
        print(f'  {n:<9} 0x{t["addr"]:05X} {t["rows"]}x{t["cols"]} {t["bits"]}b  {t["zmath"]} {t["zunit"]}')
