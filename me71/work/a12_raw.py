import os
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()
a, b = 0x01D640, 0x01D720
for i in range(a, b, 16):
    print(f'{i:06X} o: ' + ' '.join(f'{x:02X}' for x in o[i:i+16]))
    print(f'{"":6}  s: ' + ' '.join(f'{x:02X}' for x in s[i:i+16]))
print()
a, b = 0x01FC00, 0x01FDB0
for i in range(a, b, 16):
    mark = '  <changed>' if o[i:i+16] != s[i:i+16] else ''
    print(f'{i:06X} o: ' + ' '.join(f'{x:02X}' for x in o[i:i+16]))
    if mark:
        print(f'{"":6}  s: ' + ' '.join(f'{x:02X}' for x in s[i:i+16]))
