import os, sys, struct
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev

D = r'C:\REA\me71\pack\me71'
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
b4s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()
tables = {t['title']: t for t in parse_xdf(os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf'))}

def show(name, a6addr, src=b4):
    t = tables[name]
    r, c, bits, math_ = t['rows'], t['cols'], t['bits'], t['zmath']
    m8 = read_cells(b8, t['addr'], r, c, bits)
    m6 = read_cells(src, a6addr, r, c, bits)
    print(f'\n{name}  8D0@0x{t["addr"]:05X}  {r}x{c} {bits}b  {math_} {t["zunit"]}  -> A6@0x{a6addr:05X}')
    print('   row  raw(8D0) -> raw(A6)   phys(8D0) -> phys(A6)')
    for k in range(min(4, r)):
        print(f'   {k:2d}  {m8[k]}')
        print(f'       {m6[k]}')
    # relative error
    flat8 = [v for row in m8 for v in row]
    flat6 = [v for row in m6 for v in row]
    err = sum(abs(a-b) for a, b in zip(flat8, flat6)) / max(1, len(flat8))
    print(f'   mean abs diff {err:.1f} counts; 8D0 range {min(flat8)}..{max(flat8)}')
    print('   phys 8D0 row0:', [round(ev(math_, v), 2) if v is not None else None for v in m8[0]])
    print('   phys A6  row0:', [round(ev(math_, v), 2) if v is not None else None for v in m6[0]])

show('KFLDRL', 0x1D332)
show('KFLDRL', 0x1D340)
show('KFLDIMX', 0x1D332 - (tables['KFLDIMX']['addr'] - tables['KFLDRL']['addr']))
show('KFLDRAPP', 0x1970E)
