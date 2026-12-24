"""Fix the two off-by-one curve dimensions in the generated tuner XDF."""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

SRC = r'C:\REA\me71\gen\4B0907551G-350241-tuner.xdf'
DST = r'C:\REA\me71\4B0907551G-350241-tuner-fixed.xdf'
A = open(r'C:\REA\me71\gen\4B0907551G-350241.bin', 'rb').read()

root = ET.parse(SRC).getroot()
fixes = {
    'LDRXN':   dict(axis_addr=0x1D858, count=16),
    'LDRXNZK': dict(axis_addr=0x1D89A, count=16),
}
done = {}
for el in root.iter('XDFTABLE'):
    title = (el.findtext('title') or '').strip()
    if title not in fixes:
        continue
    f = fixes[title]
    x = el.find('./XDFAXIS[@id="x"]')
    xe = x.find('EMBEDDEDDATA')
    xe.set('mmedaddress', hex(f['axis_addr']))
    x.find('indexcount').text = str(f['count'])
    z = el.find('./XDFAXIS[@id="z"]/EMBEDDEDDATA')
    z.set('mmedcolcount', str(f['count']))
    done[title] = (z.get('mmedaddress'), f['count'])

ET.ElementTree(root).write(DST, encoding='UTF-8', xml_declaration=True)
print('wrote', DST, 'fixed:', done)

# validate
T = {t['title']: t for t in parse_xdf(DST)}
for name in ('LDRXN', 'LDRXNZK'):
    t = T[name]
    m = read_cells(A, t['addr'], t['rows'], t['cols'], t['bits'])
    ax = read_axis(A, t['axes']['x'])
    print(f'{name}: {t["rows"]}x{t["cols"]}  phys {[round(ev(t["zmath"], v), 1) for v in m[0]][:8]}')
    print(f'   axis ({len(ax)}): {ax}')
