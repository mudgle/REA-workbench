import sys
sys.path.insert(0, r'C:\REA\deepseek\src')
import edc15p_checksum as ec
buf = open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
print('len', hex(len(buf)))
print('tag0', hex(ec._u16(buf, 0x13FFA)))
print('derive', {k:(v if k!='blocks' else [hex(b['end']) for b in v]) for k,v in ec.derive_blocks(buf).items()})
blocks = ec.derive_blocks(buf)['blocks']
for b in blocks:
    h = ec.hash_block(buf, b['end'], b['skips'])
    s = ec.stored(buf, b['end'])
    print(hex(b['end']), 'tag', hex(ec._u16(buf, b['end']-6)), 'stored', hex(s[0]), hex(s[1]), 'hash', hex(h[0]), hex(h[1]), 'OK' if h==s else 'BAD')
print('bad', [(hex(x['end']), hex(x['computed'][0]), hex(x['computed'][1]), hex(x['stored'][0]), hex(x['stored'][1])) for x in ec.verify(buf, blocks)])
# v41 list
for e in ec.V41_ENDS:
    print('v41', hex(e), 'tag', hex(ec._u16(buf, e-6)), 'stored', [hex(x) for x in ec.stored(buf,e)])
