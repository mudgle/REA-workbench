"""Upgrade the A6 partial XDF using the DAMOS-grade G definition: proper names, units and
axis tables located by unique byte-identical match."""
import os, sys, copy
import xml.etree.ElementTree as ET
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf

BASE = r'C:\REA\me71'
GXDF = os.path.join(BASE, 'pack2', '8D0907551G-0002-tuner.xdf')
LXDF = os.path.join(BASE, 'pack', 'me71', '8D0907551L-0001-20261203', '8D0907551L-0001-tuner.xdf')
bL = open(os.path.join(BASE, 'pack', 'me71', '8D0907551L.bin'), 'rb').read()
bA = open(os.path.join(BASE, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()

G = {}
for t in parse_xdf(GXDF):
    G.setdefault(t['title'], t)

# A6 map addresses verified earlier (L/G definition name -> A6 offset)
PORT = {
 'KFLDRL': 0x1D332, 'LDRXN': 0x1D878, 'LDRXNZK': 0x1D8BA, 'KFTARX': 0x1D756,
 'KFLDRQ2': 0x1D472, 'KFFLLDE': 0x1D5D6, 'KFPED': 0x12E36, 'KFDLULS': 0x19793,
 'KFLDHBN': 0x196A4, 'KFLDRAPP': 0x1970E, 'LDORXN': 0x196E4, 'LDPBN': 0x196EC,
 'KFTSRL': 0x1A2E9, 'KFPEDR': 0x12FEA, 'KFFWTBR': 0x18832, 'DWKRMSN': 0x19473,
 'LDRQ1ST': 0x1D51E,
}

def axis_bytes(t, name, shift):
    a = t['axes'].get(name)
    if not a or not a.get('addr') or not a.get('count'):
        return None, None
    addr = a['addr'] + shift
    n, bits = a['count'], a['bits']
    sz = bits // 8
    if addr < 0 or addr + n * sz > len(bL):
        return None, None
    return bL[addr:addr + n * sz], a

def locate_axis(t, name):
    for shift in (0, -2, 2, -12, 12, -94, 94, -180, 180):
        blk, a = axis_bytes(t, name, shift)
        if not blk:
            continue
        p = bA.find(blk)
        if p >= 0 and bA.find(blk, p + 1) < 0:
            return p, a
    return None, None

print(f'{"map":<10}{"axis":<3}{"A6 axis":>10}  {"count":>5}  {"unit":<9} values')
axes_found = {}
for title, a6 in PORT.items():
    t = G.get(title)
    if not t:
        print('missing in G:', title); continue
    for name in ('x', 'y'):
        p, a = locate_axis(t, name)
        if p is None:
            continue
        axes_found[(title, name)] = (p, a)
        n = a['count']
        vals = [int.from_bytes(bA[p + k * (a['bits'] // 8): p + (k + 1) * (a['bits'] // 8)], 'little')
                for k in range(min(n, 6))]
        print(f'{title:<10}{name:<3}0x{p:08X}  {n:>5}  {a["unit"]:<9} {vals}')
print('\naxes located:', len(axes_found))
import json
json.dump({f'{k[0]}.{k[1]}': [v[0], v[1]['count'], v[1]['bits'], v[1]['math'], v[1]['unit']]
           for k, v in axes_found.items()}, open(os.path.join(BASE, 'work', 'g_axes.json'), 'w'), indent=1)
