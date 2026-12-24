import json, collections
p=r'C:\REA\deepseek\catalogue\edc15p_maps.json'
d=json.load(open(p,encoding='utf-8'))
maps=d['1037360763']['maps']
by=collections.defaultdict(list)
for m in maps: by[m.get('cb')].append(m)
for cb,lst in by.items():
    addrs=sorted(m['a'] for m in lst)
    print('cb',cb,'n',len(lst),'min',hex(addrs[0]),'max',hex(addrs[-1]))
    # bucket by 0x10000
    c=collections.Counter(a>>16 for a in addrs)
    print('  pages', {hex(k<<16):v for k,v in sorted(c.items())})
# entries around the switch maps
for m in maps:
    if m['a'] in (0x51B4A,0x51D74,0x71B4A,0x71D74):
        print('SWITCH', m)
# list cb=null
print('cb null:')
for m in maps:
    if m.get('cb') is None: print(m)
# show first/last few for cb2 and cb3
for cb in (2,3):
    lst=sorted(by[cb], key=lambda m:m['a'])
    print('cb',cb,'first',[(hex(m['a']),m['n'],m['l']) for m in lst[:3]])
    print('cb',cb,'last',[(hex(m['a']),m['n'],m['l']) for m in lst[-3:]])
