import json
# catalogue
c=json.load(open(r'C:\REA\deepseek\catalogue\edc15p_maps.json',encoding='utf-8'))['1037360763']['maps']
# ck defs
s=open(r'C:\REA\deepseek\suite\edc15defs.js',encoding='utf-8',errors='ignore').read().strip()
if s.startswith('window.EDC15_DEFS='): s=s[len('window.EDC15_DEFS='):]
if s.endswith(';'): s=s[:-1]
D=json.loads(s)['1037360763']['m']
print('counts',len(c),len(D))
for i in range(min(len(c),len(D))):
    cn=c[i]['n']; dn=D[i][0]
    if (cn!=dn) or any(t in dn.lower() for t in ('4x4','manual','switch','codeblock')) or any(t in cn.lower() for t in ('4x4','manual','switch','codeblock')):
        print(i, 'cat:',repr(cn)[:140], '| defs:',repr(dn)[:140], 'addr',hex(c[i]['a']))
        if i>70: break
print('\n--- maps covering diff offsets ---')
for tgt in (0x52218,0x5221A,0x524A0,0x533A4,0x51B62,0x51B4A,0x51D74,0x71B62):
    covering=[]
    for m in c:
        a=m['a']; l=m['l']
        if a<=tgt<a+l: covering.append((m['n'],hex(a),l,m.get('cb')))
    print(hex(tgt), covering)
print('\n--- all maps 0x51A00-0x52600 ---')
for m in sorted(c,key=lambda m:m['a']):
    if 0x51A00<=m['a']<=0x52600:
        print(hex(m['a']), m['l'], m.get('cb'), m['n'][:80])
