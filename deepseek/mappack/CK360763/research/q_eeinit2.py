b=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
base=0x10402; srcbase=0x71408
ents=[]
for i in range(0xF3):
    dest=int.from_bytes(b[base+i*4:base+i*4+2],'little')
    flags=int.from_bytes(b[base+i*4+2:base+i*4+4],'little')
    ents.append((i,dest,flags))
print('n',len(ents))
print('dest range', hex(min(d for _,d,_ in ents)), hex(max(d for _,d,_ in ents)))
# print compact list of (dest, flags)
print(' '.join(f'{d:04X}:{f:04X}' for _,d,f in ents))
# source bytes 0x100 at 0xF1408
print('src 0x100:', b[srcbase:srcbase+0x100].hex())
print('src chars:', ''.join(chr(c) if 32<=c<127 else '.' for c in b[srcbase:srcbase+0x100]))
