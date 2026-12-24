import os, struct
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

stored = {
    'orig': [0xCB14, 0xC09A],
    'stage1': [0xCC40, 0xC09B],
}
print('stored words at 0xFFFE0:', stored)

def sums(b, a, z):
    w = struct.unpack_from('<%dH' % ((z - a) // 2), b, a)
    s16 = sum(w) & 0xFFFF
    # ones complement
    s = 0
    for x in w:
        s += x
        if s > 0xFFFF:
            s = (s & 0xFFFF) + 1
    oc = s & 0xFFFF
    return s16, oc

starts = [0, 0x40, 0x8000, 0x10000, 0x18000, 0x20000, 0x40000, 0x80000, 0x81000, 0xF0000]
ends = [0xFFFE0, 0x100000, 0xFFFFE]
for name, b in (('orig', o), ('stage1', s)):
    print('\n==', name)
    for a in starts:
        for z in ends:
            if z <= a or (z - a) % 2:
                continue
            s16, oc = sums(b, a, z)
            hits = []
            for tgt in stored[name]:
                for label, v in (('sum16', s16), ('oc', oc), ('~sum16', (~s16) & 0xFFFF),
                                 ('~oc', (~oc) & 0xFFFF), ('neg', (-s16) & 0xFFFF)):
                    if v == tgt:
                        hits.append(f'{label}=0x{v:04X}~target0x{tgt:04X}')
            if hits:
                print(f'  range 0x{a:06X}-0x{z:06X}: {hits}')
    # just show a few values for reference
    for a, z in ((0x8000, 0x100000), (0, 0x100000), (0, 0xFFFE0)):
        print(f'  ref 0x{a:06X}-0x{z:06X} sum16=0x{sums(b,a,z)[0]:04X} oc=0x{sums(b,a,z)[1]:04X}')
