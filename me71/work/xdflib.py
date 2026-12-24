"""Read TunerPro XDF tables out of an ME7 binary and score whether the address fits."""
import os, re, math
import xml.etree.ElementTree as ET

def _txt(el, tag, default=''):
    e = el.find(tag)
    return (e.text or default).strip() if e is not None else default

def _emb(el):
    e = el.find('EMBEDDEDDATA')
    if e is None:
        return {}
    d = {}
    for k, v in e.attrib.items():
        try:
            d[k] = int(str(v), 0)
        except ValueError:
            d[k] = v
    return d

def _math(el):
    m = el.find('MATH') if el is not None else None
    return m.get('equation', 'X') if m is not None else 'X'

def parse_xdf(path):
    root = ET.parse(path).getroot()
    tables = []
    for t in root.iter('XDFTABLE'):
        axes = {}
        for ax in t.findall('XDFAXIS'):
            axes[ax.get('id')] = ax
        z = axes.get('z')
        if z is None:
            continue
        ze = _emb(z)
        if 'mmedaddress' not in ze:
            continue
        rec = {
            'title': _txt(t, 'title'),
            'desc': _txt(t, 'description'),
            'addr': ze['mmedaddress'],
            'bits': ze.get('mmedelementsizebits', 8),
            'rows': ze.get('mmedrowcount', 1),
            'cols': ze.get('mmedcolcount', 1),
            'zmath': _math(z),
            'zunit': _txt(z, 'units'),
            'zmin': _txt(z, 'min'),
            'zmax': _txt(z, 'max'),
            'axes': {},
        }
        for name in ('x', 'y'):
            a = axes.get(name)
            if a is None:
                continue
            ae = _emb(a)
            cnt = _txt(a, 'indexcount', '0')
            rec['axes'][name] = {
                'addr': ae.get('mmedaddress'),
                'bits': ae.get('mmedelementsizebits', 8),
                'count': int(cnt) if cnt.isdigit() else 0,
                'math': _math(a),
                'unit': _txt(a, 'units'),
                'signed': _txt(a, 'datatype') == '1',
            }
        tables.append(rec)
    return tables

def read_cells(buf, addr, rows, cols, bits, base=0):
    """raw integers, row-major, little endian"""
    out = []
    sz = bits // 8
    if sz == 1:
        for r in range(rows):
            out.append(list(buf[addr + r*cols: addr + r*cols + cols]))
    elif sz == 2:
        import struct
        for r in range(rows):
            off = addr + r*cols*2
            out.append([struct.unpack_from('<H', buf, off + 2*c)[0] for c in range(cols)])
    return out

def read_axis(buf, ax):
    if ax is None or ax.get('addr') is None or not ax.get('count'):
        return None
    n, bits = ax['count'], ax['bits']
    sz = bits // 8
    import struct
    if sz == 1:
        return list(buf[ax['addr']: ax['addr'] + n])
    return [struct.unpack_from('<H', buf, ax['addr'] + 2*k)[0] for k in range(n)]

def ev(expr, x):
    e = expr.replace('X', f'({x})')
    try:
        return eval(e, {'__builtins__': {}}, {})
    except Exception:
        return None

def smoothness(m):
    """mean |delta| between horizontally adjacent cells, relative to value range"""
    if not m or not m[0]:
        return None
    flat = [v for row in m for v in row]
    lo, hi = min(flat), max(flat)
    rng = (hi - lo) or 1
    d = 0; n = 0
    for row in m:
        for a, b in zip(row, row[1:]):
            d += abs(b - a); n += 1
    return (d / n) / rng if n else None
