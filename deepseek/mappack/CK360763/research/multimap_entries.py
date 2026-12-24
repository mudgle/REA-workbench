import json
p=r'C:\REA\deepseek\originals\Mappack work_multimap.json'
d=json.load(open(p,encoding='latin-1'))
maps=d['maps']
for i in (27,28,29,0,1,2):
    m=maps[i]
    print('---',i, m.get('Name'))
    for k,v in m.items():
        if any(s in k.lower() for s in ('address','offset','codeblock','size','start','bits','field')) or 'Address' in k:
            print('   ',k,'=',v)
print('keys of entry 27:', list(maps[27].keys()))
# find keys with numeric-looking addresses
m=maps[27]
for k in m:
    if isinstance(m[k],str) and (m[k].startswith('0x') or (m[k].isdigit() and len(m[k])>2)):
        print('numeric', k, m[k])
