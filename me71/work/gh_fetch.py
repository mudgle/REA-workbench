import json, urllib.request, ssl, os, sys

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
RAW = 'https://raw.githubusercontent.com/nyetlabs/me7-logger/master/'
OUT = r'C:\REA\me71\work\gh'

paths = [
 'config/maps.yaml', 'config/scales.yaml', 'config/units.yaml', 'config/categories.json',
 'config/mapsigs.d/common.yaml', 'config/mapsigs.d/family.yaml', 'config/mapsigs.d/me72.yaml',
 'config/mapsigs.d/22m.yaml', 'config/mapsigs.d/22n.yaml', 'config/mapsigs.d/x22.yaml',
 'config/mapsigs.d/README.md', 'config/mapsig-shards.yaml',
 'docs/tuner-stages.md', 'docs/parity.md',
 'testdata/parity/ecu/me7info/4B0907551S-0001.ecu',
 'testdata/parity/ecu/me7info/8D0907551M-0002.ecu',
 'testdata/parity/names/8N0906018CB.yaml',
 'testdata/parity/images.yaml',
]
os.makedirs(OUT, exist_ok=True)
for p in paths:
    dst = os.path.join(OUT, p.replace('/', '__'))
    try:
        req = urllib.request.Request(RAW + p, headers={'User-Agent': 'analysis'})
        d = urllib.request.urlopen(req, timeout=90, context=ctx).read()
        open(dst, 'wb').write(d)
        print(f'OK   {len(d):8d}  {p}')
    except Exception as e:
        print(f'FAIL {p}: {e}')
