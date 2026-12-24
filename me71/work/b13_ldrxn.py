import os, sys, struct
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev, read_axis

D = r'C:\REA\me71\pack\me71'
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
b4s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()
T = {t['title']: t for t in parse_xdf(os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf'))}

t = T['LDRXN']
print('LDRXN 8D0@0x%05X' % t['addr'], t['rows'], 'x', t['cols'], t['bits'], t['zmath'], t['zunit'])
print('  axes:', {k: (v.get('addr'), v.get('count'), v.get('bits'), v.get('math')) for k, v in t['axes'].items()})
v8 = read_cells(b8, t['addr'], 1, 16, 16)[0]
print('  8D0 raw :', v8)
print('  8D0 phys:', [round(ev(t['zmath'], x), 1) for x in v8])
v4 = read_cells(b4, 0x1D878, 1, 16, 16)[0]
print('  A6  raw :', v4)
print('  A6  phys:', [round(ev(t['zmath'], x), 1) for x in v4])
v4b = read_cells(b4, 0x1D8BA, 1, 16, 16)[0]
print('  A6b raw :', v4b)
print('  A6b phys:', [round(ev(t['zmath'], x), 1) for x in v4b])
ax = read_axis(b4, {'addr': 0x1D858, 'count': 16, 'bits': 16})
print('  axis candidate @0x1D858:', ax)
for off in (0x1D830, 0x1D838, 0x1D840, 0x1D848, 0x1D850, 0x1D858, 0x1D89A, 0x1D8A0):
    print(f'   words @0x{off:05X}:', [struct.unpack_from('<H', b4, off + 2*k)[0] for k in range(8)])

print('\nKFTARX 8D0@0x%05X' % T['KFTARX']['addr'], T['KFTARX']['rows'], 'x', T['KFTARX']['cols'], T['KFTARX']['zmath'])
m8 = read_cells(b8, T['KFTARX']['addr'], 8, 8, 16)
for a6 in (0x1D656, 0x1D756):
    m4 = read_cells(b4, a6, 8, 8, 16)
    print(f'  A6@0x{a6:05X} row0 raw: {m4[0]}   phys: {[round(ev(T["KFTARX"]["zmath"], x), 3) for x in m4[0]]}')
print('  8D0 row0 raw:', m8[0], ' phys:', [round(ev(T['KFTARX']['zmath'], x), 3) for x in m8[0]])
