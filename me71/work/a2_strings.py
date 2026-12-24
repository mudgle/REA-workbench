import os, re, struct

D = r'C:\REA\me71'
files = {
 'orig': 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original',
 'stage1': 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1',
 'car': 'me7.1-autosta luettu.bin',
 'ecu': 'me7.1-irtoecusta luettu.bin',
}
data = {k: open(os.path.join(D, v), 'rb').read() for k, v in files.items()}

def strings(b, minlen=4):
    out = []
    for m in re.finditer(rb'[ -~]{%d,}' % minlen, b):
        out.append((m.start(), m.group().decode('latin1')))
    return out

so = strings(data['orig'], 6)
se = strings(data['ecu'], 6)
print('orig strings:', len(so), ' ecu strings:', len(se))
print('\n--- orig strings (first 40, offset) ---')
for off, s in so[:40]:
    print(f'  {off:06X}  {s}')
print('\n--- strings that differ between orig and ecu ---')
eo = {s for _, s in so}
ee = {s for _, s in se}
for s in sorted(eo - ee)[:60]:
    print('  ONLY-ORIG:', s)
for s in sorted(ee - eo)[:60]:
    print('  ONLY-ECU :', s)

# ECU: figure out what's going on. Compare halves, word swap, offset shift
o = data['orig']; e = data['ecu']
print('\necu[:512k]==ecu[512k:]:', e[:524288] == e[524288:])
print('orig[:512k]==orig[512k:]:', o[:524288] == o[524288:])
# byte swap within words
sw = bytearray(e)
sw[0::2], sw[1::2] = e[1::2], e[0::2]
def ndiff(a, b, n=200000):
    return sum(1 for i in range(n) if a[i] != b[i])
print('orig vs ecu (first 200k diff bytes):', ndiff(o, e))
print('orig vs byteswapped ecu           :', ndiff(o, bytes(sw)))
# try shifting
for sh in (-8, -4, -2, 2, 4, 8, 0x10, -0x10):
    if sh > 0:
        eq = sum(1 for i in range(0, 100000) if o[i] == e[i + sh])
    else:
        eq = sum(1 for i in range(-sh, 100000) if o[i] == e[i + sh])
    print(f'shift {sh:+4}: equal bytes in 100k = {eq}')
