"""Build a partial TunerPro XDF for 4B0907551G from the 8D0907551L definition, using
content-verified map/axis relocations."""
import os, sys, copy, json
import xml.etree.ElementTree as ET
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf

D = r'C:\REA\me71\pack\me71'
SRC = os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf')
b8 = open(os.path.join(D, '8D0907551L.bin'), 'rb').read()
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()

# (title, 8D0 map address, A6 map address, confidence note)
SEL = [
 ('KFLDRL',   0x1D7AE, 0x1D332, 'shape match 97% - boost pressure linearisation (this is the map the Stage1 raised)'),
 ('LDRXN',    0x1DCF4, 0x1D878, 'boost/load target curve - same shape as S4, lower level'),
 ('LDRXN_2',  0x1DCF4, 0x1D8BA, 'second identical copy in the A6 file (edited separately by the Stage1)'),
 ('KFTARX',   0x1DBD2, 0x1D756, 'IAT load correction factor'),
 ('KFLDRQ2',  0x1D8EE, 0x1D472, 'LDR control parameter Q2'),
 ('KFFLLDE',  0x1DA52, 0x1D5D6, 'slow LDR intervention factor'),
 ('KFPED',    0x15E34, 0x12E36, 'pedal torque request'),
 ('KFDLULS',  0x19905, 0x19793, 'byte-identical'),
 ('KFLDHBN',  0x19816, 0x196A4, 'byte-identical'),
 ('KFLDRAPP', 0x19880, 0x1970E, 'byte-identical'),
 ('LDORXN',   0x19856, 0x196E4, 'byte-identical'),
 ('LDPBN',    0x1985E, 0x196EC, 'byte-identical'),
 ('KFTSRL',   0x1A474, 0x1A2E9, 'byte-identical'),
 ('KFPEDR',   0x15FE8, 0x12FEA, 'byte-identical'),
 ('KFFWTBR',  0x1888C, 0x18832, 'byte-identical'),
 ('DWKRMSN',  0x195E4, 0x19473, 'byte-identical'),
 ('LDRQ1ST',  0x1D99A, 0x1D51E, 'byte-identical'),
]
BY_TITLE = {}
for t in parse_xdf(SRC):
    BY_TITLE.setdefault((t['title'], t['addr']), t)

root = ET.parse(SRC).getroot()
header = root.find('XDFHEADER')

def axis_bytes(t, name):
    a = t['axes'].get(name)
    if not a or not a.get('addr') or not a.get('count'):
        return None, None
    n, bits = a['count'], a['bits']
    sz = bits // 8
    blk = b8[a['addr']: a['addr'] + n * sz]
    return blk, a

out_root = ET.Element('XDFFORMAT', {'version': root.get('version', '1.80')})
hdr = copy.deepcopy(header)
d = hdr.find('description')
if d is not None:
    d.text = ('Partial definition for Audi A6 2.7T 4B0907551G / 0261206380 / SW 1037350241, '
              'derived from the 8D0907551L-0001 XDF by content relocation. Only maps that could be '
              'verified against the A6 binary are included. Not a substitute for a full DAMOS.')
out_root.append(hdr)

made = []
uid = 0x100
for title, a8, a4, note in SEL:
    t = BY_TITLE.get((title, a8))
    if t is None:
        print('missing table', title, hex(a8))
        continue
    # find source element
    src_el = None
    for el in root.iter('XDFTABLE'):
        if (el.findtext('title') or '').strip() == title and int(el.find('./XDFAXIS[@id="z"]/EMBEDDEDDATA').get('mmedaddress'), 0) == a8:
            src_el = el
            break
    if src_el is None:
        print('element not found', title)
        continue
    el = copy.deepcopy(src_el)
    uid += 1
    el.set('uniqueid', hex(uid))
    # z address
    z = el.find('./XDFAXIS[@id="z"]/EMBEDDEDDATA')
    z.set('mmedaddress', hex(a4))
    # axes
    ax_note = []
    for name in ('x', 'y'):
        ae = el.find(f'./XDFAXIS[@id="{name}"]/EMBEDDEDDATA')
        if ae is None:
            continue
        a = t['axes'].get(name)
        if not a or not a.get('addr'):
            continue
        blk, meta = axis_bytes(t, name)
        pos = b4.find(blk) if blk else -1
        if pos >= 0 and b4.find(blk, pos + 1) < 0:
            ae.set('mmedaddress', hex(pos))
            ax_note.append(f'{name}=0x{pos:05X}')
        else:
            del ae.attrib['mmedaddress']
            ax_note.append(f'{name}=not-found')
    desc = el.find('description')
    if desc is not None:
        desc.text = (desc.text or '') + f'  [A6 port: map 0x{a4:05X}; {note}; axes {",".join(ax_note)}]'
    made.append((title, a8, a4, note, ','.join(ax_note)))
    out_root.append(el)

out_path = r'C:\REA\me71\4B0907551G_partial.xdf'
ET.ElementTree(out_root).write(out_path, encoding='UTF-8', xml_declaration=True)
print(f'wrote {out_path}  ({os.path.getsize(out_path)} bytes, {len(made)} tables)')
for m in made:
    print(f'  {m[0]:<10} 8D0:0x{m[1]:05X} -> A6:0x{m[2]:05X}  {m[4]:<26} {m[3]}')
