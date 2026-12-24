import struct
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
def w(o): return struct.unpack_from('<H',img,o)[0]
S={0x4A4+12*k for k in range(83)}
best=[]
for s in range(0x70288,0x704A4-6,2):
    n=0; o=s
    while o+6<=0x704A4 and w(o+2) in S:
        n+=1; o+=6
    if n>=3: best.append((n,s,o))
best.sort(reverse=True)
seen=set()
for n,s,e in best:
    if s in seen: continue
    print('run start',hex(s),'entries',n,'end',hex(e))
    # print first few
    for i in range(min(n,4)):
        o=s+6*i; print('   ',hex(w(o)),hex(w(o+2)),'task',(w(o+2)-0x4A4)//12,hex(w(o+4)))
    seen.add(s)
