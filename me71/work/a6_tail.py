import os, struct
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

def hx(b, a, n):
    out = []
    for i in range(a, a + n, 16):
        chunk = b[i:i+16]
        out.append(f'{i:06X}  ' + ' '.join(f'{x:02X}' for x in chunk))
    return '\n'.join(out)

print('=== tail 0x0FFF80-0x0FFFFF (orig) ===')
print(hx(o, 0x0FFF80, 0x80))
print('=== tail 0x0FFF80-0x0FFFFF (stage1) ===')
print(hx(s, 0x0FFF80, 0x80))

print('\nwords LE in tail (orig / stage1):')
for off in range(0x0FFF80, 0x100000, 2):
    ov = struct.unpack_from('<H', o, off)[0]
    sv = struct.unpack_from('<H', s, off)[0]
    m = '  <<<' if ov != sv else ''
    print(f'  {off:06X}  {ov:5d} 0x{ov:04X}   {sv:5d} 0x{sv:04X}{m}')

# 32-bit LE interpretation of the last 16 bytes
print('\nlast 16 bytes as 32-bit LE:')
for off in (0x0FFFF0, 0x0FFFF4, 0x0FFFF8, 0x0FFFFC):
    print(hex(off), hex(struct.unpack_from('<I', o, off)[0]), hex(struct.unpack_from('<I', s, off)[0]))
