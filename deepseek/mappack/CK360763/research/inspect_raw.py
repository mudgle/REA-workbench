import struct
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
def words(off,n):
    return [struct.unpack_from('<H',img,off+2*i)[0] for i in range(n)]
for name,off in [('taskbank2',0x704A4),('taskbank3',0x504A4)]:
    end=off+83*12
    print(name, hex(end), img[end:end+64].hex(' '))
print('after task2 words:', [hex(x) for x in words(0x704A4+996,24)])
print('after table region bytes 0x70500..0x70600:')
print(img[0x70500:0x70600].hex(' '))
print('diag head:', [hex(x) for x in words(0x72740,80)])
