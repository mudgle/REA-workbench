import csv, collections, struct, os
EX=r'C:\REA\deepseek\mappack\CK360763\ghidra\exports'
tasks=[]
with open(os.path.join(EX,'functions.csv'),newline='',encoding='utf-8') as f:
    for row in csv.DictReader(f):
        n=row['name']
        if n.startswith('task') and ('_main' in n or '_init' in n):
            tasks.append(row)
# funcs by entry/body for lookup
funcs={}
with open(os.path.join(EX,'functions.csv'),newline='',encoding='utf-8') as f:
    for row in csv.DictReader(f):
        funcs[int(row['entry'],16)]=row
# refs
refs=collections.defaultdict(list)
with open(os.path.join(EX,'references.csv'),newline='',encoding='utf-8') as f:
    for row in csv.DictReader(f):
        try:
            fa=int(row['from'],16); ta=int(row['to'],16)
        except: continue
        refs[fa].append((ta,row['type'],row['instruction']))

def summarize(row):
    lo=int(row['body_min'],16); hi=int(row['body_max'],16)
    cats=collections.Counter()
    targets=[]
    for fa in sorted(refs):
        if lo<=fa<=hi:
            for ta,ty,ins in refs[fa]:
                if 0xEF00<=ta<=0xEFFF: cats['CAN_EF']+=1
                elif 0xFE00<=ta<=0xFFFF: cats['SFR']+=1
                elif 0xE000<=ta<=0xE7FF: cats['XRAM']+=1
                elif 0xF600<=ta<=0xFDFF: cats['IRAM']+=1
                elif 0xF000<=ta<=0xF5FF: cats['ESFR_ADC']+=1
                elif 0xF0000<=ta<=0xFFFFF: cats['FLASH_HIGH']+=1
                elif 0xD0000<=ta<=0xEFFFF: cats['FLASH_CB']+=1
                elif 0x80000<=ta<=0xCFFFF: cats['FLASH_MAINCODE']+=1
                targets.append((fa,ta,ty,ins))
    return cats,len(targets),targets

out=[]
for row in tasks:
    cats,n,targets=summarize(row)
    out.append((row['name'],int(row['entry'],16),int(row['size_bytes']),cats,n))
for name,addr,size,cats,n in sorted(out,key=lambda x:x[1]):
    if name.endswith('_main'):
        print('%-14s %06X size=%5d refs=%4d  %s' % (name,addr,size,n,dict(cats)))
