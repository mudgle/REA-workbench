import csv, struct, sys
sys.path.insert(0, r'C:\REA\deepseek\src')
import edc15p_checksum as ec
OUT=r'C:\REA\deepseek\mappack\CK360763\research'
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
rows=[]
for end in ec.V41_ENDS:
    o=end-4
    stored=struct.unpack_from('<I',img,o)[0]
    tag=struct.unpack_from('<H',img,end-6)[0]
    calc=None; match=''
    if stored not in (0xC3C3C3C3,):
        h=ec.hash_block(img,end,[])
        calc=(h[1]<<16)|h[0]
        match='yes' if calc==stored else 'no'
    else:
        match='erased (0xC3C3C3C3)'
    comment=''
    if end in (0x60000,0x60B80,0x6C000): comment='inside erased CK codeblock 1'
    if end in (0x70000,0x70B80): comment='equals the 0x50000/0x50B80 value (copy)'
    if end==0x7C000: comment='does not match cumulative V41 hash'
    if end==0x14000: comment='boot region; cumulative V41 hash matches'
    rows.append(dict(boundary='0x%05X'%end,stored_at_end_minus_4='0x%08X'%stored,
                     tag_at_end_minus_6='0x%04X'%tag,
                     suite_hash_0x10000_to_end=('0x%08X'%calc) if calc is not None else '',
                     matches=match,comment=comment))
with open(r'C:\REA\deepseek\mappack\CK360763\research\checksum_boundaries.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
for r in rows: print(r)
