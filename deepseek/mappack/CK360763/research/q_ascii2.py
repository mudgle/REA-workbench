import re
b=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
rs=[(m.start(),m.group().decode('ascii')) for m in re.finditer(rb'[ -~]{5,}', b)]
for off,s in rs:
    if len(s)>=6:
        print(hex(off), repr(s))
