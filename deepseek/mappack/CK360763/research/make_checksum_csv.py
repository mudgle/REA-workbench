import sys, csv, os
sys.path.insert(0, r'C:\REA\deepseek\src')
import edc15p_checksum as ec
buf=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
ends=ec.V41_ENDS
rows=[]
for e in ends:
    tag=ec._u16(buf,e-6); st=ec.stored(buf,e)
    h=ec.hash_block(buf,e,[])
    rows.append(dict(end=f'0x{e:05X}', tag=f'0x{tag:04X}', stored_low=f'0x{st[0]:04X}', stored_high=f'0x{st[1]:04X}', computed_low=f'0x{h[0]:04X}', computed_high=f'0x{h[1]:04X}', match='yes' if h==st else 'no'))
p=r'C:\REA\deepseek\mappack\CK360763\research\checksum_layout.csv'
with open(p,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(open(p).read())
