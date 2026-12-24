"""Assemble the final definition folder: patched tuner + full XDF, model, ecu."""
import os, shutil, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, r'C:\REA\me71\work')

SRC = r'C:\REA\me71\gen'
OUT = r'C:\REA\me71\definition'
os.makedirs(OUT, exist_ok=True)

fixes = {'LDRXN': (0x1D858, 16), 'LDRXNZK': (0x1D89A, 16)}

for src_name, dst_name in (('4B0907551G-350241-tuner.xdf', '4B0907551G-350241-tuner.xdf'),
                           ('4B0907551G-350241.xdf', '4B0907551G-350241-full.xdf')):
    root = ET.parse(os.path.join(SRC, src_name)).getroot()
    for el in root.iter('XDFTABLE'):
        title = (el.findtext('title') or '').strip()
        if title not in fixes:
            continue
        addr, cnt = fixes[title]
        x = el.find('./XDFAXIS[@id="x"]')
        x.find('EMBEDDEDDATA').set('mmedaddress', hex(addr))
        x.find('indexcount').text = str(cnt)
        el.find('./XDFAXIS[@id="z"]/EMBEDDEDDATA').set('mmedcolcount', str(cnt))
    ET.ElementTree(root).write(os.path.join(OUT, dst_name), encoding='UTF-8', xml_declaration=True)
    print('wrote', dst_name, os.path.getsize(os.path.join(OUT, dst_name)))

for f in ('4B0907551G-350241.json', '4B0907551G-350241.ecu'):
    shutil.copy2(os.path.join(SRC, f), os.path.join(OUT, f))
    print('copied', f)
shutil.copy2(os.path.join(SRC, '4B0907551G-350241.bin'), os.path.join(OUT, '4B0907551G-350241-original.bin'))
print('copied original bin')
print(sorted(os.listdir(OUT)))
