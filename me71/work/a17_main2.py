import os, struct, itertools
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

def wsum(b, a, e):
    i = a - 0x800000
    n = (e - a + 1) // 2
    return sum(struct.unpack_from('<%dH' % n, b, i)) & 0xFFFFFFFF

bounds = [0x800000, 0x800040, 0x801000, 0x804000, 0x808000, 0x80C000, 0x810000,
          0x81C000, 0x81FE00, 0x820000, 0x870000, 0x880000, 0x8FFFFF, 0x8FFFE0,
          0x8FFFE8, 0x900000]
target = struct.unpack_from('<I', o, 0xFFFE0)[0]
print('target', hex(target))
found = 0
for a in bounds:
    for b in bounds:
        if b <= a: continue
        for c in bounds:
            for d in bounds:
                if d <= c or c < b: continue
                t = (wsum(o, a, b - 1) + wsum(o, c, d - 1)) & 0xFFFFFFFF
                if t == target:
                    print(f'MATCH 0x{a:06X}-0x{b-1:06X} + 0x{c:06X}-0x{d-1:06X}')
                    found += 1
print('matches:', found)
