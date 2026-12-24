import os, sys, json, statistics
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, smoothness, ev

D = r'C:\REA\me71\pack\me71'
XDF = os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf')
BINS = {
 '8D0907551L': os.path.join(D, '8D0907551L.bin'),
 '551L Bosch': os.path.join(D, '551L Bosch.bin'),
 '4B0 A6 orig': os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'),
 '4B0 A6 stg1': os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'),
}
tables = parse_xdf(XDF)
print('tables:', len(tables))

for name, path in BINS.items():
    b = open(path, 'rb').read()
    good = bad = 0
    smooth_vals = []
    for t in tables:
        rows, cols = t['rows'], t['cols']
        if rows * cols < 4:
            good += 1; continue
        try:
            m = read_cells(b, t['addr'], rows, cols, t['bits'])
        except Exception:
            bad += 1; continue
        s = smoothness(m)
        if s is None:
            continue
        flat = [v for row in m for v in row]
        # plausible map: smooth (small neighbour deltas) and not a constant block of 0xFF/0x00
        if s < 0.10 and len(set(flat)) > 2:
            good += 1
        else:
            bad += 1
        smooth_vals.append(s)
    smooth_vals.sort()
    print(f'{name:<12} plausible {good:3d} / {len(tables)}   median smoothness {statistics.median(smooth_vals):.3f}')

print('\nper-table smoothness (8D0 bin vs 4B0 A6 orig):')
b8 = open(BINS['8D0907551L'], 'rb').read()
b4 = open(BINS['4B0 A6 orig'], 'rb').read()
rows_out = []
for t in tables:
    rows, cols = t['rows'], t['cols']
    if rows * cols < 4:
        continue
    m8 = read_cells(b8, t['addr'], rows, cols, t['bits'])
    m4 = read_cells(b4, t['addr'], rows, cols, t['bits'])
    s8, s4 = smoothness(m8), smoothness(m4)
    rows_out.append((t['title'], t['addr'], rows, cols, t['bits'], s8, s4))
rows_out.sort(key=lambda r: (r[6] if r[6] is not None else 9))
for title, addr, rows, cols, bits, s8, s4 in rows_out[:25]:
    print(f'  {title:<12} @0x{addr:05X} {rows}x{cols} {bits}b  smooth8={s8:.3f}  smooth4={s4:.3f}')
print('  ...')
for title, addr, rows, cols, bits, s8, s4 in rows_out[-8:]:
    print(f'  {title:<12} @0x{addr:05X} {rows}x{cols} {bits}b  smooth8={s8:.3f}  smooth4={s4:.3f}')
