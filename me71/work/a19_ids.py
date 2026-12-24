import os, zlib, hashlib, struct, re
D = r'C:\REA\me71'
files = {
 'Original': 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original',
 'Stage1': 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1',
 'car': 'me7.1-autosta luettu.bin',
 'ecu': 'me7.1-irtoecusta luettu.bin',
}
for k, v in files.items():
    b = open(os.path.join(D, v), 'rb').read()
    crc = zlib.crc32(b) & 0xFFFFFFFF
    s16 = sum(struct.unpack_from('<%dH' % (len(b)//2), b, 0)) & 0xFFFFFFFF
    print(f'{k:<9} md5={hashlib.md5(b).hexdigest()} crc32={crc:08X} wordsum={s16:08X} sum8={sum(b)&0xFFFFFFFF:08X}')

e = open(os.path.join(D, files['ecu']), 'rb').read()
print('\n--- loose ECU identification block 0x011080-0x011140 ---')
for i in range(0x011080, 0x011180, 16):
    txt = ''.join(chr(x) if 32 <= x < 127 else '.' for x in e[i:i+16])
    print(f'{i:06X}  {txt}')
print('\n--- loose ECU 0x0183E0-0x018440 ---')
for i in range(0x0183E0, 0x018440, 16):
    txt = ''.join(chr(x) if 32 <= x < 127 else '.' for x in e[i:i+16])
    print(f'{i:06X}  {txt}')
print('\n--- original identification 0x0143B0-0x0142A0 / 0x015340-0x015380 ---')
o = open(os.path.join(D, files['Original']), 'rb').read()
for a, b in ((0x014250, 0x0142A0), (0x0143C0, 0x014410), (0x015340, 0x015390)):
    for i in range(a, b, 16):
        txt = ''.join(chr(x) if 32 <= x < 127 else '.' for x in o[i:i+16])
        print(f'{i:06X}  {txt}')
