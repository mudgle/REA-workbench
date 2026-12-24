import json, collections
p=r'C:\REA\deepseek\catalogue\edc15p_maps.json'
d=json.load(open(p,encoding='utf-8'))
e=d['1037360763']
maps=e['maps']
print('part', e['part'], 'n', len(maps))
print('cb counts:', collections.Counter(m.get('cb') for m in maps))
print('categories:', collections.Counter(m.get('c') for m in maps))
# keys union
ks=set()
for m in maps: ks.update(m.keys())
print('keys', sorted(ks))
print('\n--- maps with cb or codeblock in n ---')
for i,m in enumerate(maps):
    n=m.get('n','')
    if 'codeblock' in n.lower() or 'switch' in n.lower() or 'variant' in n.lower():
        print(i, json.dumps(m,ensure_ascii=False))
print('\n--- first 20 for cb per bank ---')
for m in maps[:20]:
    print(json.dumps(m,ensure_ascii=False))
