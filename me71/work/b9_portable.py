"""Strict list of 8D0 XDF maps that exist byte-identically (and uniquely) in the A6 image."""
import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev

D = r'C:\REA\me71\pack\me71'
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
XDF = os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf')
tables = parse_xdf(XDF)

found, rejected = [], []
seen = set()
for t in tables:
    key = (t['title'], t['addr'])
    if key in seen:
        continue
    seen.add(key)
    n = t['rows'] * t['cols'] * (t['bits'] // 8)
    if n < 12:
        continue
    blk = b8[t['addr']: t['addr'] + n]
    pos = b4.find(blk)
    if pos < 0:
        continue
    if b4.find(blk, pos + 1) >= 0:      # not unique -> ambiguous
        rejected.append((t['title'], 'ambiguous'))
        continue
    if len(set(blk)) < 4:
        rejected.append((t['title'], 'constant'))
        continue
    found.append((t['title'], t['addr'], pos, t['rows'], t['cols'], t['bits'], t['zmath'], t['zunit'], t['desc'][:70]))

print(f'portable (unique, byte-identical): {len(found)}')
for title, a8, a4, r, c, bits, math_, unit, desc in sorted(found):
    print(f'  {title:<12} 8D0:0x{a8:05X} -> A6:0x{a4:05X}  {r}x{c} {bits}b  {math_} {unit:<10} {desc}')
print('\nrejected:', len(rejected))
for t, why in rejected:
    print('  ', t, why)

print('\n--- sanity: physical values of a few portable maps (A6 addresses) ---')
for title in ('KFDLULS', 'LDORXN', 'LDPBN', 'KFLDRAPP', 'KFTSRL', 'DWKRMSN', 'TVUB', 'KFVPLGU'):
    for t in tables:
        if t['title'] != title:
            continue
        n = t['rows'] * t['cols'] * (t['bits'] // 8)
        blk = b8[t['addr']: t['addr'] + n]
        pos = b4.find(blk)
        if pos < 0:
            continue
        m = read_cells(b4, pos, t['rows'], t['cols'], t['bits'])
        vals = [ev(t['zmath'], v) for v in m[0]]
        vals = [round(v, 2) if isinstance(v, float) else v for v in vals]
        print(f'  {title:<10} A6:0x{pos:05X}  {t["rows"]}x{t["cols"]}  {vals[:10]} {t["zunit"]}')
        break
