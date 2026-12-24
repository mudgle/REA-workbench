import struct
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
def w(o): return struct.unpack_from('<H',img,o)[0]
base=0x70288
for i in range(0, 0x380//2):
    off=base+2*i
    if i%8==0: print()
    print('%04X'%w(off), end=' ')
print()
# try triple parse from base
print('\ntriples from 0x70288:')
o=base
n=0
while o < 0x704A4 and n<80:
    a,b,c=w(o),w(o+2),w(o+4)
    print('%05X: %04X %04X %04X' % (o,a,b,c)); o+=6; n+=1
