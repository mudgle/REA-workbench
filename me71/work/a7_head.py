import os, struct
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()

def hx(b, a, n):
    for i in range(a, a+n, 16):
        print(f'{i:06X}  ' + ' '.join(f'{x:02X}' for x in b[i:i+16]) + '   ' +
              ''.join(chr(x) if 32 <= x < 127 else '.' for x in b[i:i+16]))

print('=== head 0x0000-0x0100 ===')
hx(o, 0, 0x100)
print('\n=== 0x0700-0x0760 (possible romsys?) ===')
hx(o, 0x700, 0x60)
print('\n=== around 0x8000 ===')
hx(o, 0x7FE0, 0x60)
print('\n=== around 0x8038 ===')
hx(o, 0x8020, 0x40)
print('\n=== around 0x1FFE0 ===')
hx(o, 0x1FFD0, 0x30)
print('\n=== around 0xFFFC0 ===')
hx(o, 0xFFF80, 0x80)

# interpret head as 16-bit LE table
print('\nhead 0x0000-0x0060 words LE:')
for off in range(0, 0x60, 4):
    v = struct.unpack_from('<I', o, off)[0]
    print(f'  {off:04X}: 0x{v:08X}  ({v})')
