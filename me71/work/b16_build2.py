"""Rebuild the partial XDF with verified axis fixes and an LDRXN copy."""
import os, sys, copy, struct
import xml.etree.ElementTree as ET
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf

D = r'C:\REA\me71\pack\me71'
SRC = os.path.join(D, '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf')
b4 = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()

def w16(off, n):
    return [struct.unpack_from('<H', b4, off + 2 * k)[0] for k in range(n)]

print('axis check 0x1D858:', w16(0x1D858, 16))
print('axis check 0x1D89A:', w16(0x1D89A, 16))
print('axis check 0x1007A:', w16(0x1007A, 16))

root = ET.parse(SRC).getroot()
out_root = ET.Element('XDFFORMAT', {'version': root.get('version', '1.80')})
hdr = copy.deepcopy(root.find('XDFHEADER'))
d = hdr.find('description')
if d is not None:
    d.text = 'Partial definition for 4B0907551G (A6 2.7T, 0261206380, SW 1037350241) ported from 8D0907551L-0001.'
out_root.append(hdr)

# (title, source 8D0 addr, A6 map addr, A6 x-axis or None, A6 y-axis or None, note)
SEL = [
 ('KFLDRL',   0x1D7AE, 0x1D332, 0x1D540, 0x1007A, 'boost pressure linearisation - the map the Stage1 raised to ~99.8%'),
 ('LDRXN',    0x1DCF4, 0x1D878, 0x1D858, None,    'boost/load target curve'),
 ('KFTARX',   0x1DBD2, 0x1D756, 0x14358, None,    'IAT load correction factor'),
 ('KFLDRQ2',  0x1D8EE, 0x1D472, 0x142BC, None,    'LDR control parameter Q2'),
 ('KFFLLDE',  0x1DA52, 0x1D5D6, None,    None,    'slow LDR intervention factor'),
 ('KFPED',    0x15E34, 0x12E36, 0x12E1E, None,    'pedal torque request'),
 ('KFDLULS',  0x19905, 0x19793, 0x1978B, None,    'overboost diagnosis threshold'),
 ('KFLDHBN',  0x19816, 0x196A4, 0x14358, None,    'altitude boost limit'),
 ('KFLDRAPP', 0x19880, 0x1970E, 0x19706, None,    'LDR application map'),
 ('LDORXN',   0x19856, 0x196E4, None,    None,    'max load at LDR overshoot'),
 ('LDPBN',    0x1985E, 0x196EC, None,    None,    'LDR pressure limit at high temperature'),
 ('KFTSRL',   0x1A474, 0x1A2E9, 0x1A2DF, 0x1A2D6, 'closing time map'),
 ('KFPEDR',   0x15FE8, 0x12FEA, 0x12FDA, None,    'pedal torque request reverse'),
 ('KFFWTBR',  0x1888C, 0x18832, 0x1882A, 0x18820, 'combustion temperature weighting'),
 ('DWKRMSN',  0x195E4, 0x19473, None,    None,    'knock retard offset'),
 ('LDRQ1ST',  0x1D99A, 0x1D51E, 0x142FD, None,    'LDR controller Q1'),
]
uid = 0x200
made = []
for title, a8, a4, ax, ay, note in SEL:
    src_el = None
    for el in root.iter('XDFTABLE'):
        z = el.find('./XDFAXIS[@id="z"]/EMBEDDEDDATA')
        if (el.findtext('title') or '').strip() == title and z is not None and int(z.get('mmedaddress'), 0) == a8:
            src_el = el
            break
    if src_el is None:
        print('missing', title); continue
    el = copy.deepcopy(src_el)
    uid += 1
    el.set('uniqueid', hex(uid))
    el.find('./XDFAXIS[@id="z"]/EMBEDDEDDATA').set('mmedaddress', hex(a4))
    for name, addr in (('x', ax), ('y', ay)):
        ae = el.find(f'./XDFAXIS[@id="{name}"]/EMBEDDEDDATA')
        if ae is None:
            continue
        if addr:
            ae.set('mmedaddress', hex(addr))
        else:
            ae.attrib.pop('mmedaddress', None)
    desc = el.find('description')
    if desc is not None:
        desc.text = (desc.text or '').strip() + f'  [A6 port 0x{a4:05X}: {note}]'
    made.append((title, a4))
    out_root.append(el)

    if title == 'LDRXN':   # second copy in the A6 image
        el2 = copy.deepcopy(el)
        uid += 1
        el2.set('uniqueid', hex(uid))
        el2.find('title').text = 'LDRXN_2'
        el2.find('./XDFAXIS[@id="z"]/EMBEDDEDDATA').set('mmedaddress', hex(0x1D8BA))
        xe = el2.find('./XDFAXIS[@id="x"]/EMBEDDEDDATA')
        if xe is not None:
            xe.set('mmedaddress', hex(0x1D89A))
        desc2 = el2.find('description')
        if desc2 is not None:
            desc2.text = 'Second LDRXN copy in the A6 image (Stage1 edited it separately). [A6 port 0x1D8BA]'
        made.append(('LDRXN_2', 0x1D8BA))
        out_root.append(el2)

out_path = r'C:\REA\me71\4B0907551G_partial.xdf'
ET.ElementTree(out_root).write(out_path, encoding='UTF-8', xml_declaration=True)
print(f'wrote {out_path} ({os.path.getsize(out_path)} bytes, {len(made)} tables)')
for t, a in made:
    print(f'  {t:<10} 0x{a:05X}')
