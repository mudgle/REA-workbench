"""Reverse lookup: which XDF map best explains each Stage1-changed block in the A6 image?"""
import os, sys
import numpy as np
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells

D = r'C:\REA\me71\pack\me71'
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
tables = parse_xdf(os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf'))

AREAS = [('A', 0x011A40, '10x12 16b'), ('B', 0x0132D0, 'small'), ('C', 0x014F80, '8-bit'),
         ('D', 0x01D332, 'KFLDRL?'), ('E', 0x01D656, '8x8'), ('F', 0x01D878, '16 pts'),
         ('G', 0x01D8BA, '16 pts')]

for aname, addr, note in AREAS:
    print(f'\n=== area {aname} @0x{addr:05X} ({note}) ===')
    scores = []
    for t in tables:
        n = t['rows'] * t['cols']
        if n < 4:
            continue
        try:
            v8 = np.array([x for row in read_cells(b8, t['addr'], t['rows'], t['cols'], t['bits']) for x in row], dtype=float)
            v4 = np.array([x for row in read_cells(b4, addr, t['rows'], t['cols'], t['bits']) for x in row], dtype=float)
        except Exception:
            continue
        if v8.max() - v8.min() < 3:
            continue
        rel = float(np.sqrt(np.mean((v8 - v4) ** 2)) / (v8.max() - v8.min()))
        scores.append((rel, t['title'], t['rows'], t['cols'], t['bits'], t['addr'], t['zmath'], t['zunit'], t['desc'][:40]))
    scores.sort()
    for s in scores[:5]:
        print(f'   {s[0]:6.3f}  {s[1]:<13} {s[2]}x{s[3]} {s[4]}b  8D0@0x{s[5]:05X}  {s[6]} {s[7]:<9} {s[8]}')
