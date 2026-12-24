import os, urllib.request, ssl, zipfile, io

ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
BASE = 'https://files.s4wiki.com/defs/'
OUT = r'C:\REA\me71\pack3'
os.makedirs(OUT, exist_ok=True)
names = ['4B0907551T-0001-20261203.zip', '4B0907551S-0001-20261203.zip',
         '4B0907551S-0001-20261201.zip', '8D0907551M-0002-20261203.zip']
for n in names:
    try:
        req = urllib.request.Request(BASE + n, headers={'User-Agent': 'analysis'})
        d = urllib.request.urlopen(req, timeout=180, context=ctx).read()
        open(os.path.join(OUT, n), 'wb').write(d)
        z = zipfile.ZipFile(io.BytesIO(d))
        print(f'OK  {len(d):>9}  {n}  ->  ' + ', '.join(i.filename for i in z.infolist()))
    except Exception as e:
        print(f'FAIL {n}: {e}')
