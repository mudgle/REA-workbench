import struct,re
rom=open(r'C:\REA\irom_boot5.bin','rb').read()
for val in (0x2740,0x6740,0xA740,0xE740,0x72740,0x04A4,0x44A4,0x84A4,0xC4A4):
    pats=[struct.pack('<I',val), struct.pack('<I',val)[:3]]
    if val<0x10000: pats.append(struct.pack('<H',val))
    for p in pats:
        hits=[hex(m.start()) for m in re.finditer(re.escape(p),rom)]
        if hits: print(hex(val),'len',len(p),hits[:12])
# also scan flash image for 0x2740 variants
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
print('--- image ---')
for val in (0x2740,0x6740,0xA740,0xE740,0xF2740,0x72740):
    pats=[struct.pack('<I',val), struct.pack('<I',val)[:3]]
    if val<0x10000: pats.append(struct.pack('<H',val))
    for p in pats:
        hits=[hex(m.start()) for m in re.finditer(re.escape(p),img)]
        if hits: print(hex(val),'len',len(p),'hits',len(hits),hits[:12])
