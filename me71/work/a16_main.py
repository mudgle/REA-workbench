import os, struct
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

cands = []
for off in range(0, 0x10000, 2):
    v = struct.unpack_from('<4I', o, off)
    if all(0x800000 <= x <= 0x900000 for x in v) and v[0] < v[1] and v[2] < v[3] and v[1] < v[2]:
        cands.append((off, v))
print('descriptor candidates:', len(cands))
for off, v in cands[:20]:
    print(f'  0x{off:05X} r0=0x{v[0]:06X}-0x{v[1]:06X} r1=0x{v[2]:06X}-0x{v[3]:06X}')

def wsum(b, a, e):
    i = a - 0x800000
    n = (e - a + 1) // 2
    return sum(struct.unpack_from('<%dH' % n, b, i))

for name, b in (('orig', o), ('stage1', s)):
    target = struct.unpack_from('<I', b, 0xFFFE0)[0]
    print(f'\n{name}: stored main sum = 0x{target:08X}')
    for off, v in cands:
        t = wsum(b, v[0], v[1]) + wsum(b, v[2], v[3])
        if (t & 0xFFFFFFFF) == target:
            print(f'   MATCH descriptor 0x{off:05X}: 0x{v[0]:06X}-0x{v[1]:06X} + 0x{v[2]:06X}-0x{v[3]:06X} = 0x{t:08X}')
