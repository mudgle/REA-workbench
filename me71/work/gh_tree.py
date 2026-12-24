import json, urllib.request, ssl, os, sys

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def get(url, raw=False):
    req = urllib.request.Request(url, headers={'User-Agent': 'analysis'})
    d = urllib.request.urlopen(req, timeout=60, context=ctx).read()
    return d if raw else json.loads(d)

repo = sys.argv[1] if len(sys.argv) > 1 else 'nyetlabs/me7-logger'
for br in ('master', 'main'):
    try:
        t = get(f'https://api.github.com/repos/{repo}/git/trees/{br}?recursive=1')
        break
    except Exception as e:
        print('branch', br, 'failed', e)
        t = None
print('truncated:', t.get('truncated'))
paths = [x['path'] for x in t['tree'] if x['type'] == 'blob']
print('files:', len(paths))
for p in paths:
    print(p)
