import os, sys, struct
import xml.etree.ElementTree as ET
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

D = r'C:\REA\me71\pack\me71'
OUT = r'C:\REA\me71\4B0907551G_partial.xdf'
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()

print('=== validating the produced XDF ===')
ts = parse_xdf(OUT)
print('tables:', len(ts))
for t in ts:
    m = read_cells(b4, t['addr'], t['rows'], t['cols'], t['bits'])
    flat = [v for row in m for v in row]
    ph = sorted({round(ev(t['zmath'], v), 2) for v in flat})
    ax = read_axis(b4, t['axes'].get('x'))
    print(f'  {t["title"]:<9} 0x{t["addr"]:05X} {t["rows"]:>2}x{t["cols"]:<2} {t["bits"]}b  '
          f'phys {ph[0]}..{ph[-1]} {t["zunit"]:<9} axis {ax[:4] if ax else "none"}')

# --- which 8D0 bin is the tuned one? MLHFM comparison
a = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b = open(os.path.join(D, '551L Bosch.bin'), 'rb').read()
print('\n=== MLHFM (MAF linearisation) 1x512 @0x14254 ===')
for name, buf in (('8D0907551L.bin', a), ('551L Bosch.bin', b)):
    w = [struct.unpack_from('<H', buf, 0x14254 + 2 * k)[0] for k in range(512)]
    print(f'  {name:<18} first 8 kg/h: {[round(x*0.1,1) for x in w[:8]]}  max: {round(max(w)*0.1,1)}')
    print(f'  {"":18} last 8 kg/h : {[round(x*0.1,1) for x in w[-8:]]}')
