b=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
i=0
while True:
    i=b.find(b'038906019CK',i)
    if i<0: break
    print(hex(i), repr(b[i:i+100]))
    i+=1
