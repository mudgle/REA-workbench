import urllib.request, ssl, os
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
BASE = 'https://raw.githubusercontent.com/nyetwurk/ME7Sum/master/'
OUT = r'C:\REA\me71\work\me7sum'
os.makedirs(OUT, exist_ok=True)
paths = ['README.md', 'me7x.h', 'image.c', 'image.h', 'me7sum.c', 'csum/common.c', 'csum/common.h',
         'csum/vag-csum.c', 'csum/vag-csum.h', 'csum/page-ends.c', 'csum/page-ends.h', 'csum/reg.c',
         'family/vag-family.c', 'family/vag-family.h', 'range.c', 'range.h', 'mestuff.txt']
for p in paths:
    dst = os.path.join(OUT, p.replace('/', '__'))
    try:
        req = urllib.request.Request(BASE + p, headers={'User-Agent': 'a'})
        d = urllib.request.urlopen(req, timeout=90, context=ctx).read()
        open(dst, 'wb').write(d); print(f'OK  {len(d):7d} {p}')
    except Exception as e:
        print(f'FAIL {p}: {e}')
