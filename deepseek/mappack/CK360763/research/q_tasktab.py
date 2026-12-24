b=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
base=0x704A4
for i in range(83):
    r=b[base+i*12:base+i*12+12]
    w0=int.from_bytes(r[0:2],'little'); w1=int.from_bytes(r[2:4],'little'); main=int.from_bytes(r[4:6],'little'); tag=int.from_bytes(r[6:8],'little'); init=int.from_bytes(r[8:10],'little'); seg=int.from_bytes(r[10:12],'little')
    if i in (62,63,0,82) or (0x5D4E == main) or (0x746A == main):
        print(i, f'w0={w0:04X} w1={w1:04X} main={main:04X} tag={tag:04X} init={init:04X} seg={seg:04X}')
