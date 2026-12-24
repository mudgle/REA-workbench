import struct
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
def w(cpu):
    off=cpu-0x80000
    return struct.unpack_from('<H',img,off)[0]
for cpu in (0xF1000,0xF1122,0xF1220,0xF1B2E,0xF1B94,0xF1D68,0xF1FAA):
    print(hex(cpu),'word=',hex(w(cpu)))
# resolve from pointers
print('ptr@F1000 ->',hex(w(0xF1000)), 'plus 0x1c =', hex((w(0xF1000)+0x1c)))
print('ptr@F1122 ->',hex(w(0xF1122)), 'plus 0x2 =', hex((w(0xF1122)+2)))
print('ptr@F1220 ->',hex(w(0xF1220)), 'plus 0xc =', hex((w(0xF1220)+0xc)))
# where do those point
for cpu in (0xF1B4A,0xF1D74,0xF1B96):
    print(hex(cpu), 'bytes', img[cpu-0x80000:cpu-0x80000+8].hex(' '))
