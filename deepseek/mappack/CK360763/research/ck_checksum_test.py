import struct

IMG=r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin'
img=open(IMG,'rb').read()

def word(off):
    return struct.unpack_from('<H',img,off)[0]

def rol16(v,n):
    n&=15
    return ((v<<n)|(v>>(16-n)))&0xFFFF if n else v&0xFFFF
def ror16(v,n):
    n&=15
    return ((v>>n)|(v<<(16-n)))&0xFFFF if n else v&0xFFFF

def rom1584(r1,r6,r3,r0,verbose=False):
    # emulates 0x1584; memory read is word at logical R3 with current segment/page.
    # For our checksum, page base given separately: emulate by absolute addresses.
    pass

# Implement with absolute start address mapping: logical R3 in 0x8000..0xBFFF, page = DPP2.
# We'll pass a reader function.

def rom1584_reader(r1,r6,r3,r0,readw,verbose=False):
    guard=0
    while True:
        guard+=1
        if guard>10_000_000: raise RuntimeError('loop')
        # 1584 XOR R1,[R3+]
        r1 ^= readw(r3); r3=(r3+2)&0xFFFF
        # 1586 ROL R1,R6  (count = r6 & 0xF likely)
        r1 = rol16(r1, r6 & 0xF)
        # 1588 SUBC R6,[R3+]  (R6 = R6 - mem - C)
        m=readw(r3); r3=(r3+2)&0xFFFF
        # carry from ROL? C167 ROL sets carry = last bit rotated out
        c = 0
        res = r6 - m - c
        r6 = res & 0xFFFF
        # 158A XOR R6,R1
        r6 ^= r1
        # 158C CMP R3,R0 ; JMPR cc_NC, 159E
        # carry = 1 if R3 < R0 (borrow). NC => R3 >= R0 -> exit.
        if not (r3 < r0):
            return r1,r6
        # 1590 SUBC R1,[R3+]
        m=readw(r3); r3=(r3+2)&0xFFFF
        r1 = (r1 - m + (0) - 0) & 0xFFFF
        # 1592 ADD R1,#0xDAAD
        r1 = (r1 + 0xDAAD) & 0xFFFF
        # 1596 XOR R6,[R3+]
        r6 ^= readw(r3); r3=(r3+2)&0xFFFF
        # 1598 ROR R6,R1
        r6 = ror16(r6, r1 & 0xF)
        # 159A CMP R3,R0 ; JMPR cc_C,1584  (C if R3<R0)
        if not (r3 < r0):
            return r1,r6

def checksum_region(start, end_exclusive, page):
    # R3=0 (start of page), R0=<end bound>; reads mapping: logical addr a -> page*0x4000 + (a & 0x3fff)
    def readw(a):
        phys = (page<<14) | (a & 0x3FFF)
        return struct.unpack_from('<H',img,phys)[0]
    r1,r6 = rom1584_reader(0x8631,0xEFCD,0,0,None) if False else (None,None)
    return None

# Let's more carefully emulate with parameters. R3 starts logical 0, R0=0x??; page from DPP2.
# Physical mapping for R3 in 0..0x3FFF with page DPP2 -> page<<14 + R3.
# But boot uses r3=0x8000..0xBFFF with DPP2; physical = DPP2<<14 + (R3 & 0x3FFF).
# We'll define readw(a, page) -> image[(page<<14) | (a & 0x3FFF)]

def run(r1,r6,r3,r0,page):
    def readw(a):
        phys=((page<<14)|(a&0x3FFF)) 
        return struct.unpack_from('<H',img,phys)[0]
    return rom1584_reader(r1,r6,r3,r0,readw)

# Test the second-smallest sequence: at 0x914AE DPP0=0x3C, r3=0,r0=0xB80 call 0x1584
# physical = 0x3C<<14 | r3 = 0xF0000+r3 = file 0x70000+r3
print('test [0x70000,0x70B80):')
r1,r6=run(0x8631,0xEFCD,0,0xB80,0x3C)
print('  result r6:r1 = %04X:%04X' % (r6,r1))
print('  stored at 0x70B7C =', hex(struct.unpack_from('<I',img,0x70B7C)[0]), ' as r6:r1 =', hex(struct.unpack_from('<H',img,0x70B7E)[0]),hex(struct.unpack_from('<H',img,0x70B7C)[0]))

# print a few boundary stored values
for end in (0x14000,0x4C000,0x50000,0x50B80,0x5C000,0x60000,0x60B80,0x6C000,0x70000,0x70B80,0x7C000,0x80000):
    v=struct.unpack_from('<I',img,end-4)[0]
    print(hex(end), 'stored@end-4 =',hex(v), 'words', hex(v&0xFFFF), hex(v>>16))
