"""Minimal TunerPro XDF parser -> list of tables/constants with addresses and math."""
import os, re, json
import xml.etree.ElementTree as ET

def text(el, tag, default=''):
    e = el.find(tag)
    return (e.text or default).strip() if e is not None else default

def embedded(axis):
    e = axis.find('EMBEDDEDDATA')
    if e is None:
        return None
    d = dict(e.attrib)
    for k in ('mmedaddress', 'mmedelementsizebits', 'mmedmajorstridebits', 'mmedminorstridebits'):
        if k in d:
            try:
                d[k] = int(str(d[k]), 0)
            except ValueError:
                pass
    return d

def parse(path):
    root = ET.parse(path).getroot()
    base = root.find('./XDFHEADER/BASEOFFSET')
    baseoff = int(base.get('offset', '0'), 0) if base is not None else 0
    out = []
    for t in root.iter('XDFTABLE'):
        rec = {'kind': 'table', 'title': text(t, 'title')}
        axes = {}
        for ax in t.findall('XDFAXIS'):
            i = ax.get('id')
            emb = embedded(ax)
            idx = text(ax, 'indexcount', '0')
            rec[i] = {
                'emb': emb,
                'count': int(idx) if idx.isdigit() else None,
                'math': (ax.find('MATH').get('equation') if ax.find('MATH') is not None else 'X'),
                'unit': text(ax, 'unit'),
                'labels': [l.text.strip() for l in ax.findall('LABEL') if l.text],
            }
        out.append(rec)
    for c in root.iter('XDFCONSTANT'):
        rec = {'kind': 'constant', 'title': text(c, 'title')}
        rec['z'] = {'emb': embedded(c.find('XDFAXIS')) if c.find('XDFAXIS') is not None else None}
        ax = c.find('XDFAXIS')
        rec['z']['math'] = (ax.find('MATH').get('equation') if ax is not None and ax.find('MATH') is not None else 'X')
        rec['z']['unit'] = text(ax, 'unit') if ax is not None else ''
        out.append(rec)
    return baseoff, out

if __name__ == '__main__':
    import sys
    p = sys.argv[1]
    bo, items = parse(p)
    print('base offset', hex(bo), 'items', len(items))
    for it in items[:8]:
        print(json.dumps(it, default=str)[:400])
