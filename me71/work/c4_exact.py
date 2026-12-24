"""Safe extension: byte-identical maps of the 8D0 G/L calibration that also appear uniquely in the A6."""
import os, sys, json
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf

BASE = r'C:\REA\me71'
G = parse_xdf(os.path.join(BASE, 'pack2', '8D0907551G-0002-tuner.xdf'))
bL = open(os.path.join(BASE, 'pack', 'me71', '8D0907551L.bin'), 'rb').read()
bA = open(os.path.join(BASE, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()

def block(buf, addr, n):
    return buf[addr:addr + n] if 0 <= addr and addr + n <= len(buf) else None

seen, hits = set(), []
for t in G:
    key = (t['title'], t['addr'])
    if key in seen:
        continue
    seen.add(key)
    n = t['rows'] * t['cols'] * (t['bits'] // 8)
    if n < 12:
        continue
    best = None
    for d in (0, 2, 12, 94, 180, -2, -12):
        blk = block(bL, t['addr'] - d, n)
        if blk is None:
            continue
        p = bA.find(blk)
        if p < 0:
            continue
        if bA.find(blk, p + 1) >= 0:
            continue                      # ambiguous in A6
        if len(set(blk)) < 4:
            continue                      # constant filler
        best = (p, t['addr'] - d)
        break
    if best:
        hits.append(dict(title=t['title'], g=t['addr'], l=best[1], a6=best[0], n=n,
                         rows=t['rows'], cols=t['cols'], bits=t['bits'], math=t['zmath'],
                         unit=t['zunit'], desc=t['desc'][:70]))

print(f'unique byte-identical maps found in the A6 image: {len(hits)}')
for h in sorted(hits, key=lambda x: x['a6']):
    print(f"  {h['title']:<13} G:0x{h['g']:05X} A6:0x{h['a6']:05X}  {h['rows']}x{h['cols']} {h['bits']}b "
          f"{h['math']} {h['unit']:<9} {h['desc'][:45]}")
json.dump(hits, open(os.path.join(BASE, 'work', 'g_exact.json'), 'w'), indent=1)
