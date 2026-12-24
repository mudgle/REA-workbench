"""Check which 8D0 XDF axis arrays appear verbatim in the A6 image."""
import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf

D = r'C:\REA\me71\pack\me71'
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
XDF = os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf')
tables = parse_xdf(XDF)

tot = hit = 0
rows = []
for t in tables:
    for name in ('x', 'y'):
        a = t['axes'].get(name)
        if not a or not a.get('addr') or not a.get('count'):
            continue
        n, bits = a['count'], a['bits']
        if n < 4 or n > 64:
            continue
        sz = bits // 8
        blk = b8[a['addr']: a['addr'] + n * sz]
        if len(blk) < n * sz:
            continue
        tot += 1
        pos = b4.find(blk)
        if pos >= 0:
            hit += 1
            rows.append((t['title'], name, a['addr'], pos, n, bits, t['addr']))
print(f'axis arrays found verbatim in A6: {hit}/{tot}')
for r in rows[:40]:
    title, ax, a8, a4, n, bits, maddr = r
    print(f'  {title:<14} {ax}-axis 0x{a8:05X} -> 0x{a4:05X}  n={n} bits={bits}  map@0x{maddr:05X} (gap 0x{maddr-a8:X})')
