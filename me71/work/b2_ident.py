import os, re, json, hashlib
D = r'C:\REA\me71\pack\me71'
meta = open(os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001.meta.json'), 'r', encoding='utf-8', errors='replace').read()
print(meta[:1500])

print('\n--- id strings in the candidate binaries ---')
pats = re.compile(rb'[ -~]{6,}')
for name in ('551L Bosch.bin', '8D0907551L.bin',
             'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'):
    b = open(os.path.join(D, name), 'rb').read()
    hits = []
    for m in re.finditer(rb'(?:4B0|8D0|4Z7)\d{7}[A-Z]{0,2}', b):
        hits.append((m.start(), m.group().decode()))
    hw = [(m.start(), m.group().decode()) for m in re.finditer(rb'0261\d{6}', b)]
    sw = [(m.start(), m.group().decode()) for m in re.finditer(rb'1037\d{6}', b)]
    print(f'\n{name}  md5={hashlib.md5(b).hexdigest()}')
    print('   part:', hits[:4])
    print('   hw  :', hw[:4])
    print('   sw  :', sw[:4])
    for m in re.finditer(rb'42/1/ME7[.\d]*/[ -~]{10,60}', b):
        print('   id  :', m.group().decode('latin-1'))
