import sys, struct
sys.path.insert(0, r'C:\REA\deepseek\src')
import edc15p_checksum as ec
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
print('tag@0x13FFA = %04X' % (img[0x13FFA]|(img[0x13FFB]<<8)))
print('tag@0x4BFFA = %04X' % (img[0x4BFFA]|(img[0x4BFFB]<<8)))
print('tag@0x6BFFA = %04X' % (img[0x6BFFA]|(img[0x6BFFB]<<8)))
print('tag@0x7BFFA = %04X' % (img[0x7BFFA]|(img[0x7BFFB]<<8)))
for end in ec.V41_ENDS:
    st=ec.stored(img,end)
    h=ec.hash_block(img,end,[])
    print('end 0x%05X stored=%04X:%04X calc=%04X:%04X %s' % (end,st[1],st[0],h[1],h[0], 'OK' if st==h else 'MISMATCH'))
print('derive_blocks:', ec.derive_blocks(img)['source'], 'complete=',ec.derive_blocks(img)['complete'])
for b in ec.derive_blocks(img)['blocks']:
    print('  derived end 0x%05X skips=%s' % (b['end'], b['skips']))
