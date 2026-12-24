import sys
sys.stdout.reconfigure(encoding="utf-8",errors="replace")

def rotl16(v,s):
    v&=0xffff; s&=0xf
    return (((v<<s)|(v>>(16-s)))&0xffff) if s else v
def rotr16(v,s):
    v&=0xffff; s&=0xf
    return (((v>>s)|(v<<(16-s)))&0xffff) if s else v

def cksum(buf, start, end, A=0, B=0, s6=0x8631, s7=0xefcd):
    M=0xffffffff
    p=start; guard=end-8
    A&=M; B&=M
    while True:
        w0=buf[p]|(buf[p+1]<<8)
        A=(A ^ w0)&M
        shift=B&0xf
        uV10=rotl16(A,shift)
        if shift!=0:
            A=uV10; carry=uV10&1
        else:
            carry=0
        w1=buf[p+2]|(buf[p+3]<<8)
        B=(A ^ ((B-(carry+w1))&M))&M
        if guard<=p+4: break
        w2=buf[p+4]|(buf[p+5]<<8); w3=buf[p+6]|(buf[p+7]<<8)
        A=((A-w2-0x2554))&M
        uV10b=(w3 ^ (B&0xffff))&0xffff
        B=rotr16(uV10b, A&0xf)
        p+=8
        if not (p<guard): break
    w7=buf[guard]|(buf[guard+1]<<8)
    shift=B&0xf
    uV8=(w7 ^ A)&0xffff
    uV10=rotl16(uV8,shift)
    if shift!=0:
        uV8v=uV10; uV6=uV10&1
    else:
        uV6=0; uV8v=uV8
    w7b=buf[end-6]|(buf[end-5]<<8)
    bsh=s6&0xf
    low=((uV8v - s6 - 0x2554))&0xffff
    high=(rotl16(s7,bsh) ^ uV8v ^ ((B-(uV6+w7b))&0xffff))&0xffff
    return low, high

def scan(path, END, label):
    buf=open(path,"rb").read()
    tgt=buf[END-4:END]; tl=tgt[0]|(tgt[1]<<8); th=tgt[2]|(tgt[3]<<8)
    print(f"[{label}] target@0x{END-4:X} low=0x{tl:04X} high=0x{th:04X}")
    inits=[(0,0),(0x8631,0xefcd),(0xefcd,0x8631),(0xffff,0xffff),(0xff67,0),(0x67f9,0)]
    # coarse: page-aligned then 0x100 then 0x10
    for step in (0x4000,0x400,0x40,0x4):
        for A,B in inits:
            s=0
            while s<END-8:
                low,high=cksum(buf,s,END,A,B)
                if low==tl and high==th:
                    print(f"  HIT start=0x{s:X} A=0x{A:X} B=0x{B:X} (step 0x{step:X})")
                    return (s,A,B)
                s+=step
        print(f"  no hit at step 0x{step:X}")
    return None

if __name__=="__main__":
    r=scan(r"C:\REA\work_multimap_mod.bin",0x4C000,"MOD sealed")
    if r:
        s,A,B=r
        # verify same start reproduces the UNMODIFIED file's stored checksum too
        for f in [r"C:\REA\work_multimap.bin",r"C:\REA\edc15p_multimapremoved.bin"]:
            buf=open(f,"rb").read(); low,high=cksum(buf,s,0x4C000,A,B)
            st=buf[0x4BFFC:0x4C000]; sl=st[0]|(st[1]<<8); sh=st[2]|(st[3]<<8)
            print(f"  cross {f.split(chr(92))[-1]}: computed 0x{low:04X}/0x{high:04X} stored 0x{sl:04X}/0x{sh:04X} {'OK' if (low==sl and high==sh) else 'DIFF'}")
