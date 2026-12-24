import struct, re
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
def find(pat, name):
    hits=[m.start() for m in re.finditer(re.escape(pat), img)]
    print(name, 'hits', [hex(h) for h in hits[:20]])
for cpu in (0xF04A4,0xD04A4,0xF2740,0xD2740,0xF0B80,0xD0B80,0xF0B76,0xD0B76,0xF70288,0xF777E):
    find(struct.pack('<I',cpu), 'u32 %X'%cpu)
    find(struct.pack('<I',cpu|0x0F000000) if False else struct.pack('<I',cpu), '')
# 24-bit pointer encoding maybe 3 bytes?
for cpu in (0xF04A4,0xD04A4,0xF2740,0xD2740):
    find(struct.pack('<I',cpu)[:3], 'u24? %X'%cpu)
# search word 0x04A4 in image
find(struct.pack('<H',0x04A4), 'u16 04A4')
find(struct.pack('<H',0x2740), 'u16 2740')
find(struct.pack('<H',0x0B80), 'u16 0B80')
