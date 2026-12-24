import sys
sys.path.insert(0, r'C:\REA\deepseek\originals\edcweb')
from _cksum_probe import cksum

img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
def st(end):
    o=end-4
    return img[o]|(img[o+1]<<8), img[o+2]|(img[o+3]<<8)
ends=[0x14000,0x4C000,0x50000,0x50B80,0x5BFFC+4,0x5C000,0x5FFFC+4,0x60000,0x60B80,0x6C000,0x70000,0x70B80,0x7C000,0x80000]
starts=[0,0x10000,0x14000,0x20000,0x2C000,0x30000,0x3C000,0x40000,0x4C000,0x50000,0x5C000,0x60000,0x6C000,0x70000,0x7C000]
for end in ends:
    target=st(end)
    hits=[]
    for s in starts:
        if s>=end-7: continue
        try:
            h=cksum(img,s,end)
        except Exception as e:
            continue
        if h==target:
            hits.append(s)
    print('end 0x%05X stored %04X:%04X  start-hits %s' % (end,target[1],target[0],[hex(h) for h in hits]))
