import json
p=r'C:\REA\deepseek\catalogue\edc15p_maps.json'
d=json.load(open(p,encoding='utf-8'))
k='1037360763'
e=d[k]
print(type(e), list(e)[:30] if isinstance(e,dict) else len(e))
if isinstance(e,dict):
    for kk,v in e.items():
        if isinstance(v,list):
            print(kk, 'list len', len(v), 'first:', json.dumps(v[0],ensure_ascii=False)[:800] if v else None)
        else:
            print(kk, '=', json.dumps(v,ensure_ascii=False)[:400])
