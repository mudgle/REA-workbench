import csv
rows=list(csv.DictReader(open(r'C:\REA\deepseek\mappack\CK360763\research\immo_record_readers.csv')))
seen={}
for r in rows:
    k=(r['function_entry'],r['function_name'])
    seen.setdefault(k,[]).append((r['reference_from'],r['target'],r['instruction']))
for k,v in sorted(seen.items()):
    print(k[0],k[1],len(v))
    for x in v[:3]: print('   ',x)
