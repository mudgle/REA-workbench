import json, urllib.request, ssl, os, sys

ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
repo = 'nyetwurk/ghidra-me7-analyzer'
RAW = f'https://raw.githubusercontent.com/{repo}/main/'
OUT = r'C:\REA\me71\work\gh2'
os.makedirs(OUT, exist_ok=True)
paths = ['README.md', 'docs/me7-memory-map.md', 'tools/me7tools/me7tools/maps.py',
         'tools/me7tools/me7tools/patterns.py', 'tools/me7tools/me7tools/layout.py',
         'tools/me7tools/me7tools/__init__.py', 'tools/me7tools/pyproject.toml',
         'patterns/me7-core.yaml', 'example-corpus/corpus.tsv', 'example-corpus/README.md']
for p in paths:
    dst = os.path.join(OUT, p.replace('/', '__'))
    for base in (RAW, f'https://raw.githubusercontent.com/{repo}/master/'):
        try:
            req = urllib.request.Request(base + p, headers={'User-Agent': 'analysis'})
            d = urllib.request.urlopen(req, timeout=90, context=ctx).read()
            open(dst, 'wb').write(d); print(f'OK   {len(d):8d}  {p}'); break
        except Exception as e:
            last = e
    else:
        print(f'FAIL {p}: {last}')
