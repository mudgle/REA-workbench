import struct,re,collections
rom=open(r'C:\REA\irom_boot5.bin','rb').read()
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
# scan rom for u16 values within diag table offsets
vals=collections.defaultdict(list)
for i in range(0,len(rom)-1,2):
    v=rom[i]|(rom[i+1]<<8)
    if 0x2740<=v<=0x30C0:
        vals[v].append(i)
print('ROM u16 offsets in diag range:', sum(len(x) for x in vals.values()), 'distinct', len(vals))
for v,ls in sorted(vals.items()): print(hex(v), [hex(x) for x in ls[:6]])
# scan image outside the table for u16 offsets into the table
vals=collections.defaultdict(list)
for i in range(0,len(img)-1,2):
    v=img[i]|(img[i+1]<<8)
    if 0x2740<=v<=0x30C0:
        vals[v].append(i)
in_table=[(v,ls) for v,ls in vals.items()]
print('image u16 offsets in diag range:', sum(len(x) for x in vals.values()))
# list locations outside 0x72740..0x730cc
for v,ls in sorted(vals.items()):
    out=[x for x in ls if not (0x72740<=x<0x730cc)]
    if out: print(hex(v),[hex(x) for x in out[:8]])
