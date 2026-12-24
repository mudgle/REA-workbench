"""Relocate XDF table addresses from 8D0907551L onto the 4B0907551G image."""
import os, sys, json
import numpy as np
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells

D = r'C:\REA\me71\pack\me71'
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
LIMIT = 0x088000

def flat_cells(t):
    m = read_cells(b8, t['addr'], t['rows'], t['cols'], t['bits'])
    return [v for row in m for v in row]

def search(t, v):
    bits = t['bits']; n = len(v)
    if bits == 8:
        s = np.frombuffer(b4[:LIMIT], dtype=np.uint8).astype(np.float64)
    else:
        s = np.frombuffer(b4[:LIMIT - (LIMIT % 2)], dtype='<u2').astype(np.float64)
    vv = np.array(v, dtype=np.float64)
    # exact byte search first
    if bits == 8:
        blk = bytes(v)
    else:
        blk = np.array(v, dtype='<u2').tobytes()
    pos = b4.find(blk)
    exact = pos
    # sliding SSE
    cs = np.concatenate(([0.0], np.cumsum(s * s)))
    cross = np.correlate(s, vv, 'valid')
    ss = cs[n:] - cs[:-n]
    score = ss - 2 * cross + float(np.dot(vv, vv))
    score = np.maximum(score, 0)
    i = int(np.argmin(score))
    rng = float(vv.max() - vv.min()) or 1.0
    rms = float(np.sqrt(score[i] / n))
    return exact, i, rms / rng

for xdf, label in ((os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf'), 'tuner'),
                   (os.path.join(D, 'Nefmoto stage1.xdf'), 'nefmoto')):
    tables = parse_xdf(xdf)
    print('=' * 100)
    print(label, len(tables), 'tables')
    res = []
    seen = set()
    for t in tables:
        key = (t['title'], t['addr'], t['rows'], t['cols'])
        if key in seen:
            continue
        seen.add(key)
        if t['rows'] * t['cols'] < 6:
            continue
        try:
            v = flat_cells(t)
        except Exception as e:
            continue
        if len(set(v)) < 3:
            continue
        exact, i, rel = search(t, v)
        res.append((rel, t['title'], t['addr'], exact, i, t['rows'], t['cols'], t['bits'], t['zmath'], t['zunit']))
    res.sort()
    for rel, title, a8, exact, pos, rows, cols, bits, math_, unit in res:
        tag = f'EXACT 0x{exact:05X}' if exact >= 0 else ('--' if rel > 0.25 else 'FUZZY')
        if rel <= 0.25 or exact >= 0:
            print(f'{rel:6.3f} {title:<14} 8D0:0x{a8:05X} -> A6:0x{pos:05X}  {rows}x{cols} {bits}b  {math_} {unit}  [{tag}]')
    json.dump([[round(r[0], 4), r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9]] for r in res],
              open(rf'C:\REA\me71\work\reloc_{label}.json', 'w'), indent=1)
    print('saved reloc_%s.json' % label)
