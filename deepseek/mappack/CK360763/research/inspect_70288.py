import struct
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
def w(o): return struct.unpack_from('<H',img,o)[0]
print('dump 0x70270..0x704A4')
for o in range(0x70270,0x704A4,16):
    print('%05X'%o, img[o:o+16].hex(' '))
print('words from 0x70288:')
for i in range(0,80,4):
    base=0x70288+2*i
    print('%05X'%base, [hex(w(base+2*k)) for k in range(4)])
