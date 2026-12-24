import os, struct
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

def block(a, n, stride=16):
    print(f'\n### 0x{a:06X} orig (rows of {stride} bytes)')
    for i in range(a, a + n, stride):
        print(f'{i:06X}  ' + ' '.join(f'{x:02X}' for x in o[i:i+stride]))
    print(f'### 0x{a:06X} stage1 (changed bytes marked *)')
    for i in range(a, a + n, stride):
        cells = []
        for k in range(stride):
            if i + k >= len(o): break
            if o[i+k] != s[i+k]:
                cells.append(f'*{s[i+k]:02X}')
            else:
                cells.append(f' {s[i+k]:02X}')
        print(f'{i:06X}  ' + ' '.join(cells))

print('=' * 90)
print('CLUSTER A  axis + table near 0x011A40')
block(0x0119E0, 0x1A0)
print('=' * 90)
print('CLUSTER B near 0x0132D2')
block(0x013280, 0x90)
