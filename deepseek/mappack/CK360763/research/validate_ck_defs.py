import json,re
s=open(r'C:\REA\deepseek\suite\edc15defs.js',encoding='utf-8',errors='ignore').read().strip()
if s.startswith('window.EDC15_DEFS='): s=s[len('window.EDC15_DEFS='):]
if s.endswith(';'): s=s[:-1]
D=json.loads(s)
print('keys', list(D)[:10], '... total', len(D))
k='1037360763'
e=D[k]
print('CK part',e.get('p'),'maps',len(e['m']))
for i,m in enumerate(e['m']):
    name=m[0]
    if 'MAP/MAF' in name or 'Left Foot' in name or '4x4' in name or 'manual' in name or 'codeblock' in name:
        print(i, m)
