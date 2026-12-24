import os, struct

D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

def w(b, off):
    return struct.unpack_from('>H', b, off)[0]

clusters = [(0x011A40, 0x011B40), (0x0132C0, 0x0132F0), (0x014F80, 0x014FE0),
            (0x01D330, 0x01D480), (0x01D640, 0x01D6E0), (0x01D860, 0x01D8F0),
            (0x01FC00, 0x01FC60), (0x01FD80, 0x01FDB0), (0x073C60, 0x073CA0),
            (0x0FFFD0, 0x0FFFF0)]

for a, b in clusters:
    print('#' * 78)
    print(f'cluster 0x{a:06X} .. 0x{b:06X}')
    for off in range(a, b, 2):
        ov, sv = w(o, off), w(s, off)
        mark = '  <<<' if ov != sv else ''
        print(f'  {off:06X}  {ov:5d} 0x{ov:04X}   {sv:5d} 0x{sv:04X}  {sv-ov:+6d}{mark}')
