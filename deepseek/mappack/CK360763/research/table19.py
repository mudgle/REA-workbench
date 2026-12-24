import struct
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
def w(o): return struct.unpack_from('<H',img,o)[0]
base=0x70288
entries=[]
for i in range(19):
    o=base+6*i
    entries.append((w(o),w(o+2),w(o+4)))
print('19 triples:')
for i,(a,b,c) in enumerate(entries):
    idx=(b-0x4A4)//12 if b>=0x4A4 else None
    print(i,hex(a),hex(b),'task',idx,hex(c))
# next data
print('after 19 entries at',hex(base+19*6), img[base+19*6:base+19*6+32].hex(' '))
# task table
TB=0x704A4
print('task indices in 19-table:', [ (b-0x4A4)//12 for a,b,c in entries])
