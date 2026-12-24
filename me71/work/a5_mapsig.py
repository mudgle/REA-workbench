import re, os, glob, sys, itertools
sys.path.insert(0, r'C:\REA\me71\work')
from yamlparse import load_rows

BIN = r'C:\REA\me71\Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'
orig = r'C:\REA\me71\Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'
img = open(orig, 'rb').read()

# changed regions (union of diff runs, padded)
o = img
s = open(BIN, 'rb').read()
runs = []
i = 0
n = len(o)
while i < n:
    if o[i] != s[i]:
        j = i
        while j < n and o[j] != s[j]:
            j += 1
        runs.append([i, j]); i = j
    else:
        i += 1
# merge runs closer than 0x200
merged = []
for a, b in runs:
    if merged and a - merged[-1][1] < 0x200:
        merged[-1][1] = b
    else:
        merged.append([a, b])
print('diff regions:')
for a, b in merged:
    print(f'  0x{a:06X}-0x{b:06X}  ({b-a} bytes)')

def expand_pat(p):
    """return list of nibble strings with alternatives expanded"""
    p = p.strip().strip("'\"")
    p = p.replace(' ', '').upper()
    p = re.sub(r'\{[^}]*\}', lambda m: 'X' * len(m.group(0).replace('{', '').replace('}', '').split(':')[-1]), p)
    # alternatives [AA/BB]
    m = re.search(r'\[([0-9A-FX/]+)\]', p)
    if m:
        opts = m.group(1).split('/')
        out = []
        for opt in opts:
            out.extend(expand_pat(p[:m.start()] + opt + p[m.end():]))
        return out
    return [p]

def pat_to_regex(p):
    if len(p) % 2:
        p = p + 'X'
    out = []
    for i in range(0, len(p), 2):
        a, b = p[i], p[i+1]
        if a == 'X' and b == 'X':
            out.append(b'.')
        elif 'X' in (a, b):
            out.append(b'.')
        else:
            out.append(re.escape(bytes([int(a+b, 16)])))
    return re.compile(b''.join(out), re.S)

rows = []
for f in ['common.yaml', 'family.yaml', 'x22.yaml', 'x22ka.yaml', '23g.yaml', '24bcd.yaml',
          '24bcd-nl-lp-cb.yaml', '24bh.yaml', '24egks.yaml', '24m.yaml', '25a.yaml', '25c.yaml',
          '22m.yaml', '22n.yaml']:
    rows.extend(load_rows(os.path.join(r'C:\REA\me71\work\gh\config', f)))
print('rows loaded:', len(rows))

def as_int(v, default=0):
    if v is None: return default
    if isinstance(v, list): v = v[0]
    try:
        return int(str(v), 0)
    except Exception:
        return default

results = []
npat = 0
for r in rows:
    name = r.get('name')
    pat = r.get('pattern')
    if not pat or not name:
        continue
    pats = pat if isinstance(pat, list) else [pat]
    ats = r.get('at', 2)
    ats = ats if isinstance(ats, list) else [ats]
    add = as_int(r.get('add'), 0)
    for p in pats:
        for pp in expand_pat(str(p)):
            if len(pp) < 8:
                continue
            npat += 1
            rx = pat_to_regex(pp)
            for m in rx.finditer(img):
                for at in ats:
                    try:
                        at = int(str(at), 0)
                    except Exception:
                        continue
                    pos = m.start() + at
                    if pos < 0 or pos + 2 > len(img):
                        continue
                    w = img[pos] | (img[pos+1] << 8)
                    low14 = w & 0x3FFF
                    for a, b in merged:
                        lo = max(0, a - 0x80); hi = b + 0x80
                        cands = [l for l in range(lo, hi + 1) if (l & 0x3FFF) == low14]
                        if cands:
                            results.append(dict(name=name, hit=m.start(), at=at, w=w,
                                                src=r.get('_src'), rows=r.get('rows'), cols=r.get('cols'),
                                                bits=r.get('bits'), xbits=r.get('xbits'), ybits=r.get('ybits'),
                                                add=add, cands=cands[:3], region=(a, b)))
for res in results:
    print(f"{res['name']:<12} hit=0x{res['hit']:06X} at={res['at']} w=0x{res['w']:04X} "
          f"rows={res['rows']} cols={res['cols']} bits={res['bits']} add={res['add']} "
          f"cand={[hex(c) for c in res['cands']]} region={hex(res['region'][0])} {res['src']}")
print('patterns searched:', npat, 'results:', len(results))
