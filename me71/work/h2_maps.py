import os, sys
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

B = r'C:\REA\me71'
TN = open(os.path.join(B, 'tuner', 'tuner-stage1.bin'), 'rb').read()
A = open(os.path.join(B, 'definition', '4B0907551G-350241-original.bin'), 'rb').read()
V = open(os.path.join(B, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()
T = {t['title']: t for t in parse_xdf(os.path.join(B, 'definition', '4B0907551G-350241-tuner.xdf'))}

def sgn(v, bits):
    return v - 256 if (bits == 8 and v > 127) else (v - 65536 if v > 32767 else v)

def dump(name, signed=False, cols=None, rows=None):
    t = T[name]
    ms = read_cells(A, t['addr'], t['rows'], t['cols'], t['bits'])
    mt = read_cells(TN, t['addr'], t['rows'], t['cols'], t['bits'])
    scale = ev(t['zmath'], 1)  # factor for X=1
    f = lambda x: round(sgn(x, t['bits']) * scale, 2) if signed else round(x * scale, 2)
    print(f'\n{name} @0x{t["addr"]:05X} {t["rows"]}x{t["cols"]} {t["zmath"]} {t["zunit"]}')
    ax = read_axis(A, t['axes'].get('x'))
    print('   x axis:', [round(ev(t['axes']['x']['math'], v), 1) for v in ax] if ax else None)
    rr = rows if rows is not None else range(t['rows'])
    cc = cols if cols is not None else range(t['cols'])
    for r in rr:
        o = [f(ms[r][c]) for c in cc]
        n = [f(mt[r][c]) for c in cc]
        if o != n:
            print(f'   r{r:<2} stock {o}')
            print(f'       tuner {n}')

dump('LDRXN')
dump('KFZW', signed=True, rows=range(8, 16), cols=[7, 8, 9, 10, 11])
dump('KFZW2', signed=True, rows=range(10, 16), cols=[8, 9, 10, 11])
dump('KFMIOP', rows=range(8, 16), cols=[8, 9, 10])
dump('LAMFA')
dump('KFLBTS_0_A', rows=[0, 5, 8, 11])
