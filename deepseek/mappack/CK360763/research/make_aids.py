import csv, json, struct, os
IMG=r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin'
EX=r'C:\REA\deepseek\mappack\CK360763\ghidra\exports'
OUT=r'C:\REA\deepseek\mappack\CK360763\research'
img=open(IMG,'rb').read()

funcs={}
with open(os.path.join(EX,'functions.csv'),newline='',encoding='utf-8') as f:
    for row in csv.DictReader(f):
        funcs[int(row['entry'],16)]=row['name']

ROLE={
 5:'engine (tag F81A)',7:'engine (tag F81A)',18:'engine (tag F81A)',
 30:'engine (tag F81A)',31:'engine LDR (tag F81A; prior verified)',
 32:'engine (tag F81A)',33:'engine (tag F81A)',34:'engine (tag F81A)',
 35:'engine (tag F81A)',58:'engine (tag F81A)',
 64:'engine (tag F81A); main uses USART S0TBUF/S0RBUF',
 69:'CAN register/driver layer (calls 0x8200E..0x820D8; CAN SFR 0xEF00)',
 70:'CAN message helper user (main calls 0x82132/0x8213C)',
 71:'CAN message transmit (main calls FUN_0825A2; FUN_0825A2 calls 0x820EA/0x82084)',
 38:'CAN message helper caller (calls 0xB51D8 -> 0x82084)',
 62:'CAN message helper caller (calls 0xB51D8 -> 0x82084)',
 59:'USART/KWP serial driver (S0CON 0xFFB0, S0BG 0xFEB4, S0TBUF 0xFEB0, S0RBUF 0xFEB2)',
 6:'ADC fast-fill/sensor scan (init 0xAFD42 includes 0xAFD46 ADC setup)',
 24:'reads MAP/MAF switch 0x71B4A (0x958D0 init, 0x95B6E main, pointer chain via 0xF1000)',
 47:'reads Left Foot Brake switch 0x71D74 (0x9E108, pointer chain via 0xF1220)',
 56:'reads SVBL Boost limiter 0x71B96 (0x83FC8/0x83FD2, pointer chain via 0xF1122)',
 16:'flag/event task (calls FUN_090934/FUN_0909A2); role unconfirmed',
 19:'main entry 0xAF09E lies inside task15_main (alternate entry)',
 60:'main 0xCE5E6 points to erased flash (0xC3); init valid',
 0:'main 0x9C478 is 12 bytes; role unresolved',
 82:'init/main; calls mask-ROM 0x066E and 0x2FAA; role unresolved',
}
EV={
 69:'calls 0x8200E/0x82044/0x8206E/0x82084/0x820BC/0x820C6; low-level funcs access CAN block 0xEF00',
 70:'calls 0x82132/0x8213C (both call 0x82084 CAN)',
 71:'task71_main 0x82680.. calls FUN_0825A2 13x; FUN_0825A2 calls 0x820EA/0x82084',
 38:'calls 0xB51D8 at 0xAD354/0xAD3AA/0xAD51E; 0xB51D8 calls 0x82084',
 62:'calls 0xB51D8 at 0xA761E/0xA76CA',
 59:'task59_init 0xA839A and main 0xA84AA reference S0CON/S0BG/S0TBUF/S0RBUF',
 6:'task6_init 0xAFD42; ADC fast-fill code 0xAFD46; scan 0xB218C; descriptor resolver 0xB1FA4 (prior verified)',
 24:'refs 0x958D0 -> [0xF1000]=0x1B2E +0x1C -> 0xF1B4A; 0x95B6E same',
 47:'ref 0x9E108 -> [0xF1220]=0x1D68 +0xC -> 0xF1D74',
 56:'refs 0x83FC8/0x83FD2 -> [0xF1122]=0x1B94 +0x2 -> 0xF1B96',
 19:'task19_main=0xAF09E inside task15_main (0xAEE56-0xAF782)',
 60:'task60_main=0xCE5E6 -> file 0x4E5E6, all 0xC3; task60_init 0xC0002 valid',
}
rows=[]
for i in range(83):
    off2=0x704A4+i*12; off3=0x504A4+i*12
    r2=struct.unpack_from('<6H',img,off2); r3=struct.unpack_from('<6H',img,off3)
    w0,w1,main,tag,init,seg=r2
    main_cpu=(seg<<16)|main; init_cpu=(seg<<16)|init
    rows.append(dict(index=i,b2_file_off=hex(off2),b3_file_off=hex(off3),
        w0='0x%04X'%w0,w1='0x%04X'%w1,main='0x%04X'%main,init='0x%04X'%init,
        tag='0x%04X'%tag,seg=seg,main_cpu='0x%05X'%main_cpu,init_cpu='0x%05X'%init_cpu,
        main_func=funcs.get(main_cpu,''),init_func=funcs.get(init_cpu,''),
        banks_identical=(r2==r3),role=ROLE.get(i,'unclassified'),
        role_evidence=EV.get(i,'')))
with open(os.path.join(OUT,'tasks_table.csv'),'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# period/schedule triples (verified groups)
def u16(o): return struct.unpack_from('<H',img,o)[0]
groups=[(0x70288,19,'period 0xC350 group'),(0x702FC,40,'period-mixed group'),
        (0x703EE,4,'period 0x1388 group'),(0x70408,11,'F81A engine group'),
        (0x7044C,1,'task82 group'),(0x70454,5,'fast group (0x3E8/0x1F4)'),
        (0x70474,3,'mixed group')]
sched=[]
for start,n,label in groups:
    for k in range(n):
        o=start+6*k
        per,taskoff,flags=u16(o),u16(o+2),u16(o+4)
        sched.append(dict(group=label,group_start=hex(start),entry=hex(o),period='0x%04X'%per,
                          task_record_offset='0x%04X'%taskoff,task_index=(taskoff-0x4A4)//12,
                          flags='0x%04X'%flags))
with open(os.path.join(OUT,'tasks_schedule_70288.csv'),'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(sched[0].keys())); w.writeheader(); w.writerows(sched)

# codeblock diffs
a=img[0x50000:0x5C000]; b=img[0x70000:0x7C000]
diffs=[]
for i in range(len(a)):
    if a[i]!=b[i]:
        diffs.append(dict(file_off_cb3=hex(0x50000+i),file_off_cb2=hex(0x70000+i),cb3_byte='0x%02X'%a[i],cb2_byte='0x%02X'%b[i]))
with open(os.path.join(OUT,'codeblock_diffs.csv'),'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=['file_off_cb3','file_off_cb2','cb3_byte','cb2_byte']); w.writeheader(); w.writerows(diffs)

print('task rows',len(rows),'schedule entries',len(sched),'diffs',len(diffs))
print('identical banks', all(r['banks_identical'] for r in rows))
