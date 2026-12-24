b=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
base=0x71380
for i in range(0x30):
    off=base+i*2
    v=int.from_bytes(b[off:off+2],'little')
    print(f'{off:05X} idx {i:02X}: {v:04X}')
