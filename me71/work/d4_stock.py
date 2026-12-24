import os, urllib.request, ssl, hashlib

ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
BASE = 'https://files.s4wiki.com/stock/'
OUT = r'C:\REA\me71\stock'
os.makedirs(OUT, exist_ok=True)
for n in ['4B0907551G.bin', '4B0907551T.bin', '4B0907551S.bin', '4B0907551R.bin', '4B0907551M.bin']:
    try:
        req = urllib.request.Request(BASE + n, headers={'User-Agent': 'analysis'})
        d = urllib.request.urlopen(req, timeout=240, context=ctx).read()
        open(os.path.join(OUT, n), 'wb').write(d)
        print(f'OK  {len(d):>9}  {n}  md5={hashlib.md5(d).hexdigest()}')
    except Exception as e:
        print(f'FAIL {n}: {e}')
