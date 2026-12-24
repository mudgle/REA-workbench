import os, struct
D = r'C:\REA\me71'
files = {
 'orig': 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original',
 'stage1': 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1',
}
buf = {k: open(os.path.join(D, v), 'rb').read() for k, v in files.items()}
TBL = 0x01FC00

def records(b):
    out = []
    for k in range(48):
        off = TBL + 16*k
        x, a, e, y, z, w = struct.unpack_from('<HIIHHH', b, off)
        if not (0x800000 <= a <= 0x8FFFFF and a < e):
            break
        out.append((off, x, a, e, y, z, w))
    return out

def wsum(b, a, e):
    i = a - 0x800000
    n = e - a + 1
    vals = struct.unpack_from('<%dH' % (n // 2), b, i)
    return sum(vals)

for name, b in buf.items():
    recs = records(b)
    bad = []
    print(f'== {name}: {len(recs)} blocks')
    for off, x, a, e, y, z, w in recs:
        t = wsum(b, a, e)
        ok = ((t & 0xFFFF) == y) and (((t >> 16) & 0xFFFF) == z)
        compl_ok = (w == ((~y) & 0xFFFF))
        if not (ok and compl_ok):
            bad.append((off, a, e, y, z, w, t, ok, compl_ok))
            print(f'   BAD 0x{off:06X} block 0x{a:06X}-0x{e:06X} stored 0x{z:04X}{y:04X} '
                  f'calc 0x{t:08X} sumok={ok} complok={compl_ok}')
    print(f'   bad blocks: {len(bad)}')

# is the table inside any block?
r = records(buf['orig'])
for off, x, a, e, y, z, w in r:
    if a - 0x800000 <= off <= e - 0x800000:
        print(f'\ntable entry 0x{off:06X} lies inside block 0x{a:06X}-0x{e:06X}')
