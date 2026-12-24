import os, struct
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

def rows16(a, n, cols, label=''):
    print(f'\n--- {label} 0x{a:06X} as {cols} x uint16 LE rows')
    for r in range(n):
        off = a + r*cols*2
        vals = []
        marks = []
        for c in range(cols):
            v = struct.unpack_from('<H', o, off+c*2)[0]
            w = struct.unpack_from('<H', s, off+c*2)[0]
            vals.append(f'{v:5d}')
            marks.append('*' if v != w else ' ')
        print(f'{off:06X} ' + ''.join(f'{m}{v}' for m, v in zip(marks, vals)) +
              '   | s1: ' + ' '.join(f'{struct.unpack_from("<H", s, off+c*2)[0]:5d}' for c in range(cols) if struct.unpack_from('<H', o, off+c*2)[0] != struct.unpack_from('<H', s, off+c*2)[0]))

print('#'*100)
rows16(0x01D2E0, 8, 10, 'D-table base')
rows16(0x01D340, 10, 10, 'D-table changed rows')
print('#'*100)
rows16(0x01D600, 10, 8, 'E-table (8 words/row)')
print('#'*100)
rows16(0x01FC00, 6, 8, 'G cluster 0x1FC00')
print('#'*100)
rows16(0x073C40, 6, 8, 'H cluster 0x73C40')
