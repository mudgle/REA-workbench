b=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
base=0xA814
for i in range(0x18):
    w1=int.from_bytes(b[base+i*4:base+i*4+2],'little'); w2=int.from_bytes(b[base+i*4+2:base+i*4+4],'little')
    print(f'svc {0x10+i:02X} idx {i:02X} off {base+i*4:05X}: {w1:04X} {w2:04X}')
