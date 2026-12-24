import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells

D = r'C:\REA\me71\pack\me71'
XDF = os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf')
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
tables = parse_xdf(XDF)

exact = 0
near = 0
miss = []
for t in tables:
    rows, cols, bits = t['rows'], t['cols'], t['bits']
    sz = bits // 8
    n = rows * cols * sz
    if n < 8:
        continue
    blk = b8[t['addr']: t['addr'] + n]
    pos = b4.find(blk)
    if pos >= 0:
        exact += 1
        print(f'EXACT  {t["title"]:<12} 0x{t["addr"]:05X} -> 0x{pos:05X}  ({rows}x{cols} {bits}b)')
    else:
        miss.append(t)

print(f'\nexact byte-identical block matches: {exact} / {len(tables)}')
print('not found:', len(miss))

# for misses, try matching the first row only
print('\n--- first-row matches for the rest ---')
for t in miss[:40]:
    rows, cols, bits = t['rows'], t['cols'], t['bits']
    sz = bits // 8
    row = cols * sz
    if row < 8:
        continue
    blk = b8[t['addr']: t['addr'] + row]
    pos = b4.find(blk)
    if pos >= 0:
        print(f'ROW    {t["title"]:<12} 0x{t["addr"]:05X} -> 0x{pos:05X}   (first row only)')
