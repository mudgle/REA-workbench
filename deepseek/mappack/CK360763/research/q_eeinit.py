b=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
base=0x10402
srcbase=0x71408
for i in range(0xF3):
    dest=int.from_bytes(b[base+i*4:base+i*4+2],'little')
    flags=int.from_bytes(b[base+i*4+2:base+i*4+4],'little')
    off=flags & 0x1ff
    src = b[srcbase+off] if srcbase+off < len(b) else None
    if i<80 or i>0xE0:
        print(f'{i:3d} dest={dest:04X} flags={flags:04X} off={off:03X} srcbyte={src}')
