import re
b=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
for m in re.finditer(rb'[ -~]{4,}', b):
    s=m.group().decode('ascii')
    if any(k in s.upper() for k in ('LOGIN','SKC','IMMO','VIN','SEED','KEY','SECUR','WVW','WAU','1J0','CODE')):
        print(hex(m.start()), repr(s[:100]))
