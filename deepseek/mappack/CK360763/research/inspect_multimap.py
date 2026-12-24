import json
p=r'C:\REA\deepseek\originals\Mappack work_multimap.json'
d=json.load(open(p,encoding='latin-1'))
maps=d['maps']
print('maps',len(maps))
print('first', json.dumps(maps[0],ensure_ascii=False)[:600])
def walk(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if isinstance(v,(dict,list)): walk(v,path+'/'+str(k))
            else:
                if isinstance(v,str) and ('4x4' in v.lower() or 'manual' in v.lower() or 'codeblock' in v.lower()):
                    print(path+'/'+str(k),'=',v[:400])
    elif isinstance(o,list):
        for i,v in enumerate(o[:5000]):
            walk(v,path+'[%d]'%i)
walk(maps)
