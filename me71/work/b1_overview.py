import os, hashlib, glob, json, re
import xml.etree.ElementTree as ET

D = r'C:\REA\me71\pack\me71'
for p in sorted(glob.glob(os.path.join(D, '**', '*'), recursive=True)):
    if os.path.isfile(p) and os.path.getsize(p) > 4096:
        b = open(p, 'rb').read()
        print(f'{os.path.getsize(p):>9}  {hashlib.md5(b).hexdigest()}  {os.path.relpath(p, D)}')

print('\n--- XDF headers ---')
for p in sorted(glob.glob(os.path.join(D, '**', '*.xdf'), recursive=True)):
    raw = open(p, 'rb').read()
    print(f'\n{os.path.relpath(p, D)}  ({len(raw)} bytes)')
    txt = raw.decode('latin-1', 'replace')
    for tag in ('BASEOFFSET', 'XDFFORMATVERSION', 'REGION'):
        m = re.search(rf'<{tag}[^>]*>([^<]*)<', txt)
        if m: print(f'   {tag}: {m.group(1).strip()}')
    m = re.search(r'<deftitle>(.*?)</deftitle>', txt, re.S)
    if m: print('   deftitle:', m.group(1).strip()[:120])
    m = re.search(r'<description>(.*?)</description>', txt, re.S)
    if m: print('   desc:', re.sub(r'\s+', ' ', m.group(1))[:400])
    print('   XDFTABLE count :', txt.count('<XDFTABLE'))
    print('   XDFCONSTANT cnt:', txt.count('<XDFCONSTANT'))
    print('   XDFFLAG count  :', txt.count('<XDFFLAG'))
