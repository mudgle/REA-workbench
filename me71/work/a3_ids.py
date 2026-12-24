import os, re

D = r'C:\REA\me71'
files = {
 'orig': 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original',
 'stage1': 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1',
 'car': 'me7.1-autosta luettu.bin',
 'ecu': 'me7.1-irtoecusta luettu.bin',
}
data = {k: open(os.path.join(D, v), 'rb').read() for k, v in files.items()}

pats = {
 'bosch10': re.compile(rb'0\d{9}'),
 'vag': re.compile(rb'[4-8][A-Z0-9]\d[A-Z0-9]\d{3}\d{2}[A-Z]{0,2}'),
 'me7': re.compile(rb'ME7[\.\d]*'),
 'swver': re.compile(rb'\b\d{6}\b'),
}
for name in ['orig', 'ecu']:
    b = data[name]
    print('=' * 30, name)
    for pn, p in pats.items():
        hits = [(m.start(), m.group().decode('latin1')) for m in p.finditer(b)]
        print(f'-- {pn}: {len(hits)}')
        for off, s in hits[:25]:
            print(f'   {off:06X} {s!r}')
