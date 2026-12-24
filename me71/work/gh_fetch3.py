import json, urllib.request, ssl, os

ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
BASE = 'https://raw.githubusercontent.com/nyetlabs/me7-logger/master/'
OUT = r'C:\REA\me71\work\gh\config'
os.makedirs(OUT, exist_ok=True)

shards = ['22m','22n','23g','24bcd-nl-lp-cb','24bcd','24bh','24egks','24m','25a','25c',
          'common','family','me72','me744','me78','s11038','x22','x22ka']
extra = ['config/signatures.yaml','DEVELOPER.md','docs/ghidra/method.md','docs/layout-blocks.md',
         'config/romsys.yaml','config/aliases.yaml']
names = [f'config/mapsigs.d/{s}.yaml' for s in shards] + extra
for p in names:
    dst = os.path.join(OUT, os.path.basename(p))
    try:
        req = urllib.request.Request(BASE + p, headers={'User-Agent': 'a'})
        d = urllib.request.urlopen(req, timeout=90, context=ctx).read()
        open(dst, 'wb').write(d); print(f'OK  {len(d):7d} {p}')
    except Exception as e:
        print(f'FAIL {p}: {e}')
