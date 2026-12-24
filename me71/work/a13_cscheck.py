import os, struct, binascii
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

TBL = 0x01FC00
recs = []
for k in range(34):
    off = TBL + 16*k
    if off + 16 > len(o): break
    x, st_, en, y, z, w = struct.unpack_from('<HIIHHH', o, off)
    if st_ < 0x800000 or st_ > 0x8FFFFF or en < st_: break
    recs.append((off, x, st_, en, y, z, w))
print('records:', len(recs))
for r in recs[:6]:
    print(f'  off=0x{r[0]:06X} X=0x{r[1]:04X} start=0x{r[2]:06X} end=0x{r[3]:06X} Y=0x{r[4]:04X} Z=0x{r[5]:04X} W=0x{r[6]:04X}  Y+W=0x{(r[4]+r[6])&0xFFFF:04X}')

def calcs(b, start, end):
    a = start - 0x800000
    z = end - 0x800000 + 1
    blk = b[a:z]
    bsum = sum(blk)
    wsum = sum(struct.unpack_from('<%dH' % (len(blk)//2), blk, 0)) if len(blk) % 2 == 0 else -1
    crc = binascii.crc32(blk) & 0xFFFFFFFF
    return bsum, wsum, crc

print('\ncheck first record block against candidates:')
off, x, st_, en, y, z, w = recs[0]
bs, ws, crc = calcs(o, st_, en)
print(f'  block 0x{st_:06X}-0x{en:06X} len={en-st_+1}')
print(f'  byte sum={bs} 0x{bs:08X}  low16=0x{bs & 0xFFFF:04X}')
print(f'  word sum={ws} 0x{ws:08X}  low16=0x{ws & 0xFFFF:04X}')
print(f'  crc32=0x{crc:08X}')
print(f'  stored: X=0x{x:04X} Y=0x{y:04X} Z=0x{z:04X} W=0x{w:04X}')
