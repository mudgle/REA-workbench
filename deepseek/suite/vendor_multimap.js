/*
 * Rolling-ALS reference builder, vendored from jumers11-ai/Multimap
 * https://github.com/jumers11-ai/Multimap commit f86fc61d4e15477c5fc17442ebc144e92ece01da
 * Upstream has no licence file. This file is used as an experimental helper only.
 * The GQ 1037366929 row below was added locally after its V4.1 hooks matched pplus.
 */
const PROFILES=[["038906019HJ","0281010977","1037363142","pplus"],["038906019HH","0281010976","1037366661","pplus"],["038906019EP","0281010701","1037362702","pplus"],["038906019FK","0281010687","1037362707","pplus"],["038906019FG","0281010702","1037362796","pplus"],["038906019GL","0281010944","1037362894","pplus"],["038906019GQ","0281010941","1037363213","pplus"],["038906019AT","0281010974","1037366203","pplus"],["038906019FT","0281010981","1037366273","pplus"],["038906019GS","0281010940","1037366946","pplus"],["038906019EP","0281010701","1037362631","ep1442"],["038906019LA","0281011217","1037368941","fgq"],["038906019NE","0281011824","1037371258","fgq"],["038906019NJ","0281011823","1037371530","fgq"],["038906019NJ","0281011823","1037375966","fgq"],["038906019PD","0281011825","1037372304","fgq"],["038906019KE","0281011201","1037366297","fg5"],["038906019KC","0281011204","1037366500","fg5"],["038906019CK","0281001308","1037360044","ck"],["038906019GG","0281010813","1037351908","pplus"],["038906019BS","0281010224","1037360072","ck"],["038906019DS","0281010543","1037360449","ck"],["038906019EH","0281010558","1037360496","ck"],["038906019CK","0281010308","1037360763","ck"],["038906019ER","0281010704","1037362173","ep1442"],["038906019CF","0281010405","1037362175","ep1442"],["038906019GD","0281010844","1037362628","pplus"],["038906019EQ","0281010700","1037362632","ep1442"],["038906019EN","0281010705","1037362701","pplus"],["038906019FP","0281010729","1037362705","pplus"],["038906019FE","0281010744","1037362706","pplus"],["038906019GC","0281010892","1037362795","ck"],["038906019CK","0281010308","1037362845","pplus"],["038906019HK","0281010985","1037363170","pplus"],["038906019GS","0281010940","1037363212","pplus"],["038906019JL","0281011036","1037363230","pplus"],["038906019DQ","0281010891","1037363556","pplus"],["038906019JT","0281011138","1037366048","pplus"],["038906019LJ","0281011222","1037366508","fg5"],["038906019BH","0281011199","1037366689","fg5"],["045906019BA","0281011404","1037367361","fgq"],["038906019LM","0281011213","1037367408","fg5"],["045906019BG","0281011244","1037368177","fgq"],["038906019KG","0281011193","1037368578","fgq"],["045906019F","0281011607","1037368969","fgq"],["038906019NF","0281011825","1037369971","fgq"],["038906019LJ","0281011222","1037370445","fgq"],["038906019MS","0281011852","1037370651","fgq"],["038906019NF","0281011825","1037372304","fgq"],["045906019BS","0281012319","1037375931","fgq"],["045906019BT","0281012321","1037375968","fgq"],["038906019NL","0281012276","1037377186","fgq"],["045906019BQ","0281012708","1037377262","fgq"],["038906019NT","0281012668","1037378813","fgq"],["038906019PA","0281012932","1037378959","fgq"],["038906019PA","0281012932","1037380184","fgq"],["038906019NJ","0281011823","1037389851","fgq"],["045906019AT","0281011100","1037366249","pd14_c1"],["045906019G","0281010220","1037363201","pd14_c1"],["045906019AE","0281010628","1037351992","pd14_c1"],["045906019AE","0281010628","1037363567","pd14_c1"],["045906019G","0281010220","1037360497","pd14_c2"],["045906019K","0281010015","1037354603","pd14_c2"],["038906019FF","0281010662","1037362018","pd14_c2"],["038906019HQ","0281010957","1037363252","pd14_c1"],["038906019HT","0281010947","1037363697","pd14_c1"],["038906019BM","0281010307","1037360022","pd14_c2"],["038906019BM","0281010307","1037360476","pd14_c2"],["038906019BN","0281010404","1037360707","ck"],["038906019CR","0281010663","1037362817","pplus"],["038906019DF","0281010497","1037360018","pd14_c2"],["038906019DL","0281011077","1037363696","pplus"],["038906019DS","0281010543","1037360705","ck"],["038906019EA","0281010554","1037360477","pd14_c2"],["038906019EB","0281010553","1037360009","pd14_c2"],["038906019EG","0281010928","1037351906","pplus"],["038906019EG","0281010928","1037363744","pplus"],["038906019EH","0281010558","1037360706","ck"],["038906019EJ","0281010665","1037362053","pd14_c2"],["038906019EK","0281010667","1037362051","pd14_c2"],["038906019EN","0281010705","1037362633","ep1442"],["038906019ER","0281010704","1037362704","pplus"],["038906019FE","0281010744","1037362470","ep1442"],["038906019FE","0281010744","1037362684","ep1442"],["038906019FF","0281010662","1037362734","pplus"],["038906019FG","0281010702","1037362471","ep1442"],["038906019FH","0281010670","1037363738","pplus"],["038906019FJ","0281010789","1037362146","pd14_c2"],["038906019FK","0281010687","1037362484","ep1442"],["038906019FP","0281010729","1037362614","ep1442"],["038906019FP","0281010729","1037363740","pplus"],["038906019FT","0281010981","1037363228","pplus"],["038906019GF","0281010812","1037362603","ep1442"],["038906019GF","0281010812","1037363743","pplus"],["038906019GK","0281010943","1037362893","pplus"],["038906019HH","0281010976","1037363171","pplus"],["038906019HJ","0281010977","1037366272","pplus"],["038906019JK","0281011075","1037363985","pd14_c1"],["038906019JM","0281011029","1037363220","pd14_c1"],["038906019JP","0281011141","1037366049","pplus"],["038906019JQ","0281011142","1037366047","pplus"],["038906019KD","0281011205","1037366501","fg5"],["038906019KH","0281011195","1037366292","fg5"],["038906019KJ","0281011216","1037368577","fgq"],["038906019KP","0281011191","1037366912","fg5"],["038906019KR","0281011539","1037368191","fgq"],["038906019KT","0281011219","1037368184","fgq"],["038906019LA","0281011217","1037366587","fg5"],["038906019LA","0281011217","1037368406","fgq"],["038906019LF","0281011210","1037366506","fg5"],["038906019LP","0281011196","1037367003","pplus"],["038906019MT","0281011413","1037367412","fg5"],["038906019NC","0281011819","1037371274","fgq"],["038906019NN","0281012391","1037377225","fgq"],["038906019NQ","0281012287","1037372714","fgq"],["038906019NR","0281013081","1037381002","fgq"],["038906019NS","0281013082","1037386363","fgq"],["038906019R","0281010517","1037360060","pd14_c2"],["038906019R","0281010517","1037360480","pd14_c2"],["045906019AB","0281010503","1037354620","pd14_c2"],["045906019AP","0281010865","1037363954","pd14_c1"],["045906019BF","0281011241","1037368175","fgq"],["045906019BL","0281011239","1037366716","fg5"],["045906019BP","0281012194","1037376317","fgq"],["045906019BR","0281012318","1037377261","fgq"],["045906019CC","0281012750","1037381552","fgq"],["045906019CD","0281012749","1037386328","fgq"],["045906019CE","0281013179","1037384844","fgq"],["045906019CJ","0281013180","1037382690","fgq"],["045906019T","0281001804","1037354619","pd14_c2"],["038906019AG","0281010671","1037351990","pd14_c1"],["038906019AT","0281010974","1037363166","pplus"],["038906019BH","0281011199","1037369546","fg5"],["038906019CF","0281010405","1037363742","pplus"],["038906019DD","0281011065","1037363709","pplus"],["038906019DE","0281010469","1037363698","pplus"],["038906019DF","0281010497","1037360447","pd14_c2"],["038906019EM","0281010668","1037362052","pd14_c2"],["038906019FN","0281010669","1037362174","ep1442"],["038906019FS","0281010839","1037362602","pd14_c1"],["038906019GN","0281010946","1037362896","pplus"],["038906019HH","0281010976","1037368597","pplus"],["038906019HJ","0281010977","1037368428","pplus"],["038906019HQ","0281010957","1037351915","pd14_c1"],["038906019JG","0281010982","1037363729","pd14_c2"],["038906019KJ","0281011216","1037368726","fgq"],["038906019LD","0281011198","1037366958","fg5"],["038906019LE","0281011190","1037366577","pplus"],["038906019LL","0281011214","1037367399","fg5"],["038906019NB","0281011821","1037371264","fgq"],["038906019ND","0281011820","1037371260","fgq"],["038906019NP","0281012475","1037374273","fgq"],["038906019PB","0281012920","1037378317","fgq"],["045906019BM","0281011412","1037368178","fgq"],["045906019BP","0281012194","1037378832","fgq"],["045906019C","0281010697","1037362887","pd14_c1"],["045906019G","0281010220","1037354622","pd14_c2"],["045906019S","0281010259","1037354621","pd14_c2"],["038906019FH","0281010670","1037363165","pplus"],["038906019KB","0281011203","1037366299","fg5"],["038906019LD","0281011198","1037369959","fg5"],["038906019LL","0281011214","1037369571","fgq"],["038906019NA","0281011822","1037371263","fgq"],["045906019BB","0281011074","1037366254","pd14_c1"],["045906019BD","0281011245","1037368181","fgq"],["038906019BN","0281010404","1037360448","ck"],["038906019DS","0281010543","1037360037","ck"],["038906019EA","0281010554","1037360008","pd14_c2"],["038906019FB","0281010664","1037360750","pd14_c2"],["038906019FN","0281010669","1037362818","pplus"],["038906019JN","0281011027","1037363227","pd14_c1"],["038906019PA","0281012932","1037381837","fgq"]];
const KNOWN_UNSUPPORTED=[["8E0907401","1037363775"],["8E0907401D","1037363778"],["038906019CJ","1037352930"],["038906012FA","1037360773"],["038906012FB","1037360774"],["038906012K","1037352565"],["038906012M","1037352564"],["038906012GJ","1037363111"],["8E0907401C","1037362493"],["8E0907401T","1037369513"],["4Z7907401B","1037366613"],["038906012AT","1037350161"],["038906012A","1037350848"],["4B1907401D","1037351926"],["038906012AB","1037352258"],["038906012BT","1037352279"],["038906012CA","1037352280"],["038906012L","1037352566"],["038906012AP","1037352577"],["038906019AJ","1037352975"],["038906019BR","1037354265"],["038906019J","1037354462"],["038906019AN","1037354607"],["038906019ET","1037360459"],["038906012FK","1037360530"],["038906012FN","1037360533"],["4B1907401D","1037362486"],["3U0907401","1037363745"],["4B1907401D","1037363776"],["8E0907401D","1037366614"],["4B2907401J","1037367153"],["8E0907401D","1037367154"],["8E0907401","1037531925"],["038906012AF","1037352621"],["038906012AH","1037352636"],["038906012AJ","1037352625"],["038906012AN","1037360551"],["038906012B","1037350849"],["038906012BA","1037352668"],["038906012BB","1037350851"],["038906012C","1037350850"],["038906012CL","1037354322"],["038906012CL","1037362160"],["038906012CP","1037354327"],["038906012DB","1037354379"],["038906012E","1037360446"],["038906012F","1037350855"],["038906012F","1037360546"],["038906012FD","1037362774"],["038906012FH","1037362437"],["038906012G","1037350856"],["038906012G","1037360549"],["038906012GN","1037366234"],["038906012GQ","1037366235"],["038906012H","1037350857"],["038906012H","1037360547"],["038906012Q","1037352571"],["038906012R","1037354413"],["038906019AB","1037354276"],["038906019AJ","1037354614"],["038906019AN","1037354264"],["038906019AQ","1037360004"],["038906019AR","1037354298"],["038906019BK","1037352976"],["038906019CC","1037354372"],["038906019CD","1037352904"],["038906019CJ","1037354461"],["038906019DM","1037354455"],["038906019J","1037360085"],["038906012BS","1037352278"],["038906012CM","1037354651"],["038906012EL","1037362880"],["038906019BF","1037354463"],["038906019CA","1037354347"],["038906019CC","1037354609"],["038906019CE","1037352903"],["038906019CL","1037354301"],["038906019FA","1037360460"],["8E0907401","1037362492"],["8E0907401A","1037372599"],["8E0907401A","1037375555"],["8E0907401H","1037368206"],["8E0907401J","1037367775"],["8E0907401J","1037367927"],["8E0907401J","1037368568"],["8E0907401N","1037367176"],["8E0907401N","1037369512"],["8E0907401S","1037369443"],["8E0907401T","1037367801"],["8E0907401T","1037379039"],["8E0907401C","1037362493"],["8E0907401D","1037367154"],["8E0907401Q","1037366644"],["8E0907401Q","1037367101"],["8E0907401Q","1037367155"],["8E0907401N","1037367176"],["038906012GD","1037362792"],["038906012AM","1037362878"],["038906012BM","1037352624"],["038906012BN","1037352595"],["038906019AR","1037354613"],["038906019BL","1037354312"],["8E0907401D","1037351928"],["038906012HA","1037367046"],["038906012HC","1037367048"],["038906012HD","1037367049"],["038906012HE","1037367050"],["038906012HF","1037367051"],["038906012HL","1037367056"],["038906012HP","1037367057"],["038906012HR","1037367058"],["038906012JJ","1037371261"],["038906019CG","1037362036"],["038906019FA","1037362033"],["038906019FA","1037362698"],["038906019FA","1037362765"],["038906019FA","1037363952"],["038906019FC","1037362699"],["038906019FC","1037362766"],["038906019FC","1037363162"],["038906019FC","1037363953"],["038906019LQ","1037366943"],["038906019LR","1037366045"],["038906019AF","1037352972"],["038906019AF","1037354466"],["038906012CE","1037354367"],["038906012AN","1037354365"],["038906012AH","1037352255"],["038906012AJ","1037352257"],["038906012BL","1037352254"],["038906012AR","1037350846"],["038906012S","1037359845"],["038906012T","1037352232"],["045906019","1037352591"],["045906019L","1037352592"],["045906019M","1037352639"],["074906018BK","1037371961"],["8E0907401B","1037360545"]];
"use strict";
/* ===== 1. Asembler C167 (tylko uÅ¼ywane instrukcje) ===== */
const CC={UC:0,Z:2,NZ:3,N:6,NN:7,C:8,ULT:8,NC:9,UGE:9,SGT:10,SLE:11,SLT:12,SGE:13,UGT:14,ULE:15};
const ALU={ADD:0,SUB:2,CMP:4,XOR:5,AND:6,OR:7};
function assemble(src,sym,base){
  const num=s=>{ // liczby dziesietne, 0x.., symbole, sumy
    let t=0; for(const m of s.replace(/\s/g,"").matchAll(/([+-]?)([^+-]+)/g)){
      const v=m[2] in sym?sym[m[2]]:Number(m[2]); if(!Number.isFinite(v))throw Error("asm: nieznany symbol "+m[2]);
      t+=m[1]==="-"?-v:v;} return t&0xFFFF;};
  const W=s=>{const m=/^R(\d+)$/.exec(s);return m&&+m[1]<16?+m[1]:-1};
  const B=s=>{const m=/^R([LH])([0-7])$/.exec(s);return m?+m[2]*2+(m[1]==="H"?1:0):-1};
  const reg=(s,b)=>{const r=b?B(s):W(s);if(r>=0)return 0xF0|r;const d=/^DPP([0-3])$/.exec(s);if(d&&!b)return +d[1];throw Error("asm: rejestr "+s)};
  const mem=s=>{const m=/^\[(.+)\]$/.exec(s);return m?num(m[1]):-1};
  const okRegs=L=>L.a.every(x=>x[0]==="#"||mem(x)>=0||W(x)>=0||B(x)>=0||/^DPP[0-3]$/.test(x));
  const lines=[];
  for(let raw of src.split("\n")){raw=raw.replace(/;.*/,"").trim();if(!raw)continue;
    const l=/^([\w.$]+):$/.exec(raw);if(l){lines.push({label:l[1]});continue}
    const m=/^(\S+)\s*(.*)$/.exec(raw);lines.push({op:m[1],a:m[2]?m[2].split(",").map(x=>x.trim()):[],src:raw,far:false})}
  const enc=(L)=>{const {op,a}=L,w=v=>[v&255,v>>8&255];
    if(op==="RETS")return[0xDB,0];if(op==="RET")return[0xCB,0];
    if(op==="ATOMIC")return[0xD1,(num(a[0].slice(1))-1)<<4];
    if(op==="PUSH")return[0xEC,reg(a[0])];if(op==="POP")return[0xFC,reg(a[0])];
    if(op==="DB")return a.map(num);
    if(op==="SHL"||op==="SHR"){const s=op==="SHL";const r=W(a[0]);
      return a[1][0]==="#"?[s?0x5C:0x7C,num(a[1].slice(1))<<4|r]:[s?0x4C:0x6C,r<<4|W(a[1])]}
    if(op==="MOVBZ"){return[0xC2,reg(a[0]),...w(mem(a[1]))]}
    const isB=/^(MOV|ADD|SUB|CMP|AND|OR|XOR)B$/.test(op),o=isB?op.slice(0,-1):op,R=isB?B:W,b=isB?1:0;
    if(o==="MOV"){
      if(a[1][0]==="#"){const v=num(a[1].slice(1)),r=R(a[0]);
        if(r>=0&&v<16)return[0xE0|b,v<<4|r];return[0xE6|b,reg(a[0],isB),...(isB?[v&255,0]:w(v))]}
      if(mem(a[0])>=0)return[0xF6|b,reg(a[1],isB),...w(mem(a[0]))];
      if(mem(a[1])>=0)return[0xF2|b,reg(a[0],isB),...w(mem(a[1]))];
      return[0xF0|b,R(a[0])<<4|R(a[1])]}
    if(o in ALU){const h=ALU[o]<<4|b;
      if(a[1][0]==="#"){const v=num(a[1].slice(1)),r=R(a[0]);
        if(r>=0&&v<8)return[h|8,r<<4|v];return[h|6,reg(a[0],isB),...(isB?[v&255,0]:w(v))]}
      if(mem(a[1])>=0)return[h|2,reg(a[0],isB),...w(mem(a[1]))];
      return[h,R(a[0])<<4|R(a[1])]}
    throw Error("asm: "+L.src)};
  let labels={};
  for(let pass=0;;pass++){ let pc=base,chg=false;labels={};
    for(const L of lines){if(L.label){if(L.label in labels)throw Error("asm: etykieta 2x "+L.label);labels[L.label]=pc;continue}
      L.pc=pc; if(L.op==="JMP")pc+=L.far?4:2;else if(L.op==="CALLR")pc+=2;else{L.b=enc(L);if(!L.b.every(x=>Number.isInteger(x)&&x>=0&&x<256)||(L.op!=="DB"&&!okRegs(L)))throw Error("asm: "+L.src);pc+=L.b.length}}
    for(const L of lines)if(L.op==="JMP"&&!L.far){const t=labels[L.a[1]];if(t===undefined)throw Error("asm: brak etykiety "+L.a[1]);
      const d=(t-L.pc-2)/2;if(d<-128||d>127){L.far=true;chg=true}}
    if(!chg)break; if(pass>50)throw Error("asm: relaksacja")}
  const out=[];
  for(const L of lines){if(L.label)continue;
    if(L.op==="JMP"){const c=CC[L.a[0]],t=labels[L.a[1]];if(c===undefined)throw Error("asm: cc "+L.a[0]);
      if(L.far)out.push(0xEA,c<<4,t&255,t>>8&255);else out.push(c<<4|13,(t-L.pc-2)/2&255)}
    else if(L.op==="CALLR"){const d=(labels[L.a[0]]-L.pc-2)/2;if(!(d>=-128&&d<=127))throw Error("asm: CALLR za daleko");out.push(0xBB,d&255)}
    else out.push(...L.b)}
  return{bytes:Uint8Array.from(out),labels}}

/* ===== 2. UkÅ‚ady programÃ³w (adresy) ===== */
const hx=s=>Uint8Array.from(s.match(/../g).map(x=>parseInt(x,16)));
const FILL=[0x1A000,0x1A400];
const STK="c4401c00", CAN="0804f094";
const LAYOUTS={
 pplus:{set:0xC367,ac:0xC35F,lamp:0xC26A,desc:22408,name:"EDC15P+ (ukÅ‚ad A)",tick:[83816,"f7f81acb"],iq:[94422,94444],iqStock:STK,q:"R4",soi:[236012,"f2f5bec4"],
   rpm:0xF964,speed:0xC406,clutch:0xC361,brake:0xC364,brake2:0xC365,esp:0xC2BD,kmh:0xC270,pedal:0xC22C,ram:0xD650,extraFill:[80540,80940]},
 ep1442:{set:0xC367,ac:0xC35F,lamp:0xC26A,desc:22408,name:"EDC15P+ (ukÅ‚ad B)",tick:[83816,"f7f81acb"],iq:[94430,94452],iqStock:STK,q:"R4",soi:[236012,"f2f5bec4"],
   rpm:0xF964,speed:0xC406,clutch:0xC361,brake:0xC364,brake2:0xC365,esp:0xC2BD,kmh:0xC270,pedal:0xC22C,ram:0xD650,extraFill:[80540,80940]},
 fgq:{set:0xC37B,ac:0xC373,lamp:0xC278,desc:22478,name:"EDC15P+ (ukÅ‚ad C)",tick:[83848,"f7f8fcca"],iq:[94224,94246],iqStock:STK,q:"R4",rpm:0xF964,speed:0xC422,clutch:0xC375,brake:0xC378,ram:0xD650},
 fg5:{set:0xC374,ac:0xC36C,lamp:0xC272,desc:22456,name:"EDC15P+ (ukÅ‚ad D)",tick:[83848,"f7f8faca"],iq:[94418,94440],iqStock:STK,q:"R4",rpm:0xF964,speed:0xC41A,clutch:0xC36E,brake:0xC371,ram:0xD650},
 ck:{set:0xC323,ac:0xC31B,lamp:0xC22E,desc:22264,name:"EDC15P (ukÅ‚ad E)",tick:[83486,CAN],iq:[90766],iqStock:"e6f42edb",q:"R6",rpm:0xF962,speed:0xC3BA,clutch:0xC361,brake:0xC364,esp:0xC2BD,ram:0xD410},
 pd14_c1:{set:0xC36A,ac:0xC362,lamp:0xC26A,desc:22418,name:"1.2/1.4 PD (ukÅ‚ad F)",tick:[83830,CAN],iq:[94410,94432],iqStock:STK,q:"R4",rpm:0xF964,speed:0xC40E,clutch:0xC364,brake:0xC367,shadow:0xF8EC,ram:0xD410},
 pd14_c2:{set:0xC323,ac:0xC31B,lamp:0xC22E,desc:22264,name:"1.2/1.4 PD (ukÅ‚ad G)",tick:[83486,CAN],iq:[90766],iqStock:"e6f42edb",q:"R6",rpm:0xF962,speed:0xC3BA,clutch:0xC361,brake:0xC364,shadow:0xF90C,ram:0xD410},
};
const BLOCKS=[0x4C000,0x5C000,0x6C000],BSIZE=0x10000,PAGES=[0x34,0x38,0x3C],SIZE=0x80000;
class BuildError extends Error{}
const fail=m=>{throw new BuildError(m)};

/* ===== 3. Procedury sterownika =====
 RAM (14 bajtÃ³w): +0/+2 znacznik inicjalizacji, +4 LOCK, +6 licznik ALS, +8 stan ALS,
 +9 aktywna mapa, +A poprzedni hamulec, +B licznik hamulca, +C okno gestu, +D wskazÃ³wka
 Stan ALS: 0 gotowy, 1 rolling, 2 stojÄ…cy, 3 blokada (stygniÄ™cie + puszczenie gazu). */
const M1=0x15A7,M2=0xEA58,MARGIN=100,TICK_FB=75,TICK_LAMP=96,TICK_WIN=250;
function makeSource(L,o){
  const r=L.ram,S={...{MAGIC:r,MAGIC2:r+2,LOCK:r+4,ALS_T:r+6,ALS_ST:r+8,MAP:r+9,BR_P:r+10,BR_N:r+11,G_T:r+12,FB:r+13},
    RPM:L.rpm,SPEED:L.speed,CLUTCH:L.clutch,BRAKE:L.brake,BRAKE2:L.brake2||0,ESP:L.esp||0,KMH:L.kmh||0,AC:L.ac,LAMP:L.lamp,TRG:{pedal:L.brake,cruise:L.set,ac:L.ac}[o.sw],PEDAL:L.pedal||0};
  let u=0; const Q=L.q;
  const feat=(mask,no)=>`MOVBZ R2,[MAP]\nCMP R2,#2\nJMP UGT,${no}\nMOV R3,#${mask}\nSHR R3,R2\nAND R3,#1\nJMP Z,${no}\n`;
  const esp=no=>o.espGate&&L.esp?`MOVB RL1,[ESP]\nANDB RL1,#2\nJMP NZ,${no}\n`:"";
  const magic=no=>`MOV R1,[MAGIC]\nCMP R1,#${M1}\nJMP NZ,${no}\nMOV R1,[MAGIC2]\nCMP R1,#${M2}\nJMP NZ,${no}\n`;
  const stock=h=>"DB "+[...hx(h)].join(",")+"\n";
  const pages=i=>{const p=PAGES[i];u++;return `MOVB RL1,#${i}\nMOVB [MAP],RL1\nATOMIC #3\nMOV DPP0,#${p}\nMOV DPP1,#${p+1}\nMOV DPP2,#${p+2}\n`+
    (L.shadow?`MOV R1,#${p}\nMOV [${L.shadow}],R1\n`:"")};
  const gov=o.launch|o.standing, als=o.rolling|o.standing, nls=o.nls|0;
  let t=`TICK:
PUSH R1
PUSH R2
PUSH R3
${magic("t_init")}JMP UC,t_ready
t_init:
MOV R1,#0
MOV [MAGIC],R1
MOV [LOCK],R1
MOV [ALS_T],R1
MOV [G_T],R1
MOV R1,#0xFF00
MOV [ALS_ST],R1
MOV R1,#1
MOV [BR_P],R1
MOV R1,#${M2}
MOV [MAGIC2],R1
MOV R1,#${M1}
MOV [MAGIC],R1
t_ready:
MOVB RL1,#0
CMP DPP0,#${PAGES[0]}
JMP Z,t_idx
MOVB RL1,#1
CMP DPP0,#${PAGES[1]}
JMP Z,t_idx
MOVB RL1,#2
CMP DPP0,#${PAGES[2]}
JMP NZ,t_gest
t_idx:
MOVB [MAP],RL1
t_gest:
MOVB RL1,[CLUTCH]
JMP Z,g_reset
${o.moving&&o.sw==="ac"?"":`MOV R1,[SPEED]
JMP NZ,g_move
MOV R1,[RPM]
CMP R1,#1500
JMP ULE,g_open
g_move:
${o.moving?"MOVB RL1,[AC]\nJMP Z,g_reset\n":"JMP UC,g_reset\n"}g_open:
`}MOVB RL1,[G_T]
JMP Z,g_brake
SUBB RL1,#1
MOVB [G_T],RL1
JMP NZ,g_brake
MOVB [BR_N],RL1
g_brake:
MOVB RL1,[TRG]
JMP Z,g_store
MOVB RL2,[BR_P]
JMP NZ,g_done
MOVB RL1,#1
MOVB [BR_P],RL1
${o.sw==="pedal"?`MOVB RL1,#${TICK_WIN}
MOVB [G_T],RL1
MOVB RL1,[BR_N]
ADDB RL1,#1
MOVB [BR_N],RL1
CMPB RL1,#3
JMP ULT,g_done
`:"MOVB RL1,[FB]\nJMP NZ,g_done\n"}MOVB RL1,#0
MOVB [BR_N],RL1
MOVB RL1,#${o.lamp?TICK_LAMP:TICK_FB}
MOVB [FB],RL1
MOVB RL1,[MAP]
JMP Z,sw_2
${o.count===3?"CMPB RL1,#1\nJMP Z,sw_3\n":""}${pages(0)}JMP UC,g_done
sw_2:
${pages(1)}${o.count===3?"JMP UC,g_done\nsw_3:\n"+pages(2):""}JMP UC,g_done
g_reset:
MOVB RL1,#0
MOVB [BR_N],RL1
MOVB RL1,[TRG]
JMP Z,g_store
MOVB RL1,#1
g_store:
MOVB [BR_P],RL1
g_done:
`;
  if(o.lock)t+=`${feat(o.lock,"l_clr")}MOVB RL1,[BRAKE]
JMP Z,l_clr
MOV R1,[SPEED]
JMP Z,l_clr
MOVB RL1,[CLUTCH]
JMP NZ,l_off
MOV R1,[LOCK]
JMP NZ,l_done
MOV R1,[RPM]
CMP R1,#1500
JMP ULT,l_off
CMP R1,#4000
JMP ULE,l_set
l_off:
MOV R1,#0xFFFF
JMP UC,l_set
l_clr:
MOV R1,#0
l_set:
MOV [LOCK],R1
l_done:
`;
  if(nls)t+=`${feat(nls,"nls_clr")}MOVB RL1,[CLUTCH]
JMP Z,nls_clr
MOV R1,[PEDAL]
CMP R1,#${o.nlsMinPedal}
JMP ULT,nls_clr
MOV R1,[KMH]
CMP R1,#${o.nlsMinKmh*100}
JMP ULT,nls_clr
CMP R1,#${o.nlsMaxKmh*100}
JMP UGT,nls_clr
MOV R1,[LOCK]
JMP NZ,nls_done
MOV R1,[RPM]
CMP R1,#${o.nlsMinRpm}
JMP ULT,nls_clr
CMP R1,#${o.nlsMaxRpm}
JMP UGT,nls_clr
JMP UC,nls_set
nls_clr:
MOV R1,#0
nls_set:
MOV [LOCK],R1
nls_done:
`;
  t+=`MOVB RL1,[FB]
JMP Z,t_out
SUBB RL1,#1
MOVB [FB],RL1
${o.lamp?`MOVBZ R2,[FB]
MOV R1,R2
SHR R2,#5
MOVBZ R3,[MAP]
ADD R2,R3
CMP R2,#2
JMP ULT,n_off
AND R1,#31
CMP R1,#12
JMP ULT,n_off
MOV R1,#10000
JMP UC,n_set
n_off:
MOV R1,#0
n_set:
MOV [LAMP],R1
`:`MOV R4,#4000
MOVB RL1,[MAP]
JMP Z,n_ok
ADD R4,#4000
CMPB RL1,#1
JMP Z,n_ok
ADD R4,#4000
n_ok:
MOV R9,R4
`}t_out:
POP R3
POP R2
POP R1
${stock(L.tick[1])}RETS
`;
  if(gov||o.lock||als||nls){
    t+=`IQ:\nPUSH R1\nPUSH R2\nPUSH R3\n${magic("i_out")}`;
    if(gov)t+=`${feat(gov,"i_nol")}${esp("i_nol")}MOVB RL1,[CLUTCH]
JMP Z,i_nol
MOV R1,[SPEED]
JMP NZ,i_nol
MOV R1,#${o.target+MARGIN}
SUB R1,[RPM]
CALLR GOV
i_nol:
`;
    if(o.lock)t+=`MOV R1,[LOCK]
JMP Z,i_nok
CMP R1,#0xFFFF
JMP Z,i_nok
ADD R1,#${MARGIN}
SUB R1,[RPM]
ADD R1,R1
CALLR GOV
i_nok:
`;
    if(nls)t+=`MOV R1,[LOCK]
JMP Z,i_nlsok
CMP R1,#0xFFFF
JMP Z,i_nlsok
ADD R1,#${MARGIN}
SUB R1,[RPM]
ADD R1,R1
CALLR GOV
i_nlsok:
`;
    if(als){t+=`MOVB RL1,[ALS_ST]\nMOV R2,#${o.rollCap}\nCMPB RL1,#1\nJMP Z,i_cap\nMOV R2,#${o.standCap}\nCMPB RL1,#2\nJMP NZ,i_out\ni_cap:\nCMP ${Q},R2\nJMP SLE,i_out\nMOV ${Q},R2\n`}
    t+=`i_out:\nPOP R3\nPOP R2\nPOP R1\n${stock(L.iqStock)}RETS
GOV:
CMP R1,#0
JMP SGT,v_1
MOV R1,#0
v_1:
CMP R1,#500
JMP SGT,v_ret
SHL R1,#3
CMP ${Q},R1
JMP SLE,v_ret
MOV ${Q},R1
v_ret:
RET
`}
  if(als)t+=`SOI:
PUSH R1
PUSH R2
PUSH R3
${magic("s_stock")}MOVB RL1,[ALS_ST]
CMPB RL1,#3
JMP NZ,s_eval
MOV R1,[ALS_T]
JMP Z,s_rel
SUB R1,#1
MOV [ALS_T],R1
JMP UC,s_stock
s_rel:
MOV R1,[PEDAL]
CMP R1,#5000
JMP UGT,s_stock
MOVB RL1,#0
MOVB [ALS_ST],RL1
JMP UC,s_stock
s_eval:
MOV R1,[PEDAL]
CMP R1,#9000
JMP ULT,s_none
${esp("s_none")}MOVB RL1,[BRAKE]
JMP NZ,s_none
MOVB RL1,[BRAKE2]
JMP NZ,s_none
MOVB RL1,[CLUTCH]
JMP Z,s_roll
${o.standing?`${feat(o.standing,"s_none")}MOV R1,[SPEED]
JMP NZ,s_none
MOV R1,[RPM]
CMP R1,#${o.target-800}
JMP ULT,s_none
MOVB RL1,#2
MOV R2,#${o.standTicks}
JMP UC,s_want
`:"JMP UC,s_none\n"}s_roll:
${o.rolling?`${feat(o.rolling,"s_none")}MOV R1,[KMH]
CMP R1,#${o.rollMinKmh*100}
JMP ULT,s_none
MOV R1,[RPM]
CMP R1,#${o.rollLo}
JMP ULT,s_none
CMP R1,#${o.rollHi}
JMP UGT,s_none
MOVB RL1,#1
MOV R2,#${o.rollTicks}
JMP UC,s_want
`:""}s_none:
MOVB RL1,[ALS_ST]
JMP Z,s_stock
s_lock:
MOV R1,#${o.coolTicks}
MOV [ALS_T],R1
MOVB RL1,#3
MOVB [ALS_ST],RL1
JMP UC,s_stock
s_want:
CMPB RL1,[ALS_ST]
JMP Z,s_run
MOV [ALS_T],R2
MOVB [ALS_ST],RL1
JMP UC,s_act
s_run:
MOV R2,[ALS_T]
SUB R2,#1
MOV [ALS_T],R2
JMP Z,s_lock
s_act:
MOV R5,#${o.soiRaw}
CMP R5,[0xC4BE]
JMP ULE,s_stock
POP R3
POP R2
POP R1
RETS
s_stock:
POP R3
POP R2
POP R1
${stock(L.soi[1])}RETS
`;
  return{src:t,sym:S,gov:!!(gov||o.lock||als||nls),als:!!als}}

/* ===== 4. Sumy kontrolne (wÅ‚asna implementacja) ===== */
const C0=0x8631,D0=0xEFCD;
const rl=(x,n)=>n?((x<<n)|(x>>>(16-n)))&0xFFFF:x;
function mix(b,start,end,a,c){ // rdzeÅ„: sÅ‚owa parami, naprzemiennie dwa typy rund
  for(let p=start,k=0;p<end;p+=4,k^=1){const w0=b[p]|b[p+1]<<8,w1=b[p+2]|b[p+3]<<8;
    if(!k){const n=c&15;a=rl(a^w0,n);const cy=n?a&1:0;c=((c-w1-cy)&0xFFFF)^a}
    else{a=(a-w0+55980)&0xFFFF;c^=w1;c=rl(c,(16-(a&15))&15)}}
  return[a,c]}
const seal=([a,c],[fa,fc])=>[(a-fa+55980)&0xFFFF,c^rl(fc,fa&15)];
const rd=(b,p)=>[b[p]|b[p+1]<<8,b[p+2]|b[p+3]<<8];
const wr=(b,p,[a,c])=>{b[p]=a&255;b[p+1]=a>>8;b[p+2]=c&255;b[p+3]=c>>8};
const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const PROG=[0x14000,0x4C000],K=[C0,D0];
const progSeed=b=>mix(b,PROG[0],PROG[1],C0,D0);
const calSegs=o=>[[o,o+0x4000],[o+0x4000,o+0x4B80],[o+0x4B80,o+0x10000]];
const is2002=(b,o)=>String.fromCharCode(...b.slice(o+0x4008,o+0x400C))==="V4.1";
function csState(b,type){const r=[];const add=(n,p,v)=>r.push({name:n,at:p,val:v,ok:eq(rd(b,p),v)});
  add("identyfikacja",0x13FFC,seal(mix(b,0x10000,0x13FFC,0,0),K));
  const seed=type==="v41"?K:progSeed(b);
  if(type==="v41")add("program",0x4BFFC,seal(mix(b,PROG[0],0x4BFFC,C0,D0),K));
  BLOCKS.forEach((o,i)=>{if(type==="v41_2002"&&!is2002(b,o))return;
    calSegs(o).forEach(([s,e],j)=>add(`MAP${i+1}/${j+1}`,e-4,seal(mix(b,s,e-4,...seed),seed)))});
  return r}
function csDetect(b){
  const v1=csState(b,"v41"); if(v1[0].ok&&v1[1].ok)return"v41";
  const v2=csState(b,"v41_2002"),cal=v2.slice(1); if(v2[0].ok&&cal.length&&cal.some(x=>x.ok))return"v41_2002";
  return null}
/* Po zmianie programu sÅ‚owo kompensacyjne 0x4BFFC jest dobierane tak, aby ziarno programu
   zostaÅ‚o identyczne jak w pliku wejÅ›ciowym (v41_2002). */
function csFix(b,type,orig){
  if(type==="v41_2002")wr(b,0x4BFFC,seal(mix(b,PROG[0],0x4BFFC,C0,D0),progSeed(orig)));
  let n=0;for(const x of csState(b,type))if(!x.ok){wr(b,x.at,x.val);n++}
  if(!csState(b,type).every(x=>x.ok)||type==="v41_2002"&&!eq(progSeed(b),progSeed(orig)))fail("Kontrola sum po naprawie nie przeszÅ‚a. Plik nie zostaÅ‚ utworzony.");
  return n}

/* ===== 5. Rozpoznanie pliku ===== */
const same=(b,off,h)=>hx(h).every((x,i)=>b[off+i]===x);
const ascii=(b,s,e)=>String.fromCharCode(...b.slice(s,e));
function blockInfo(b,off){const part=b.subarray(off,off+BSIZE);
  if(part.every(x=>x===0xC3)||part.every(x=>x===0xFF))return{kind:"PUSTY",ident:""};
  for(let i=0;i<BSIZE-64;i++){if((part[i]===0x30)&&part[i+1]>=0x33&&part[i+1]<=0x34){const s=ascii(part,i,i+64).split("\0")[0];
    if(/^0(38|45)90601[29]/.test(s))return{kind:/ (SG|DS) /.test(s)?"SG":/ AG /.test(s)?"AG":"?",ident:s.replace(/[^\x20-\x7e]/g,"").trim()}}}
  return{kind:"?",ident:""}}
function identify(b){
  if(b.length!==SIZE)fail(`Plik ma ${b.length} bajtÃ³w. Potrzebny jest peÅ‚ny odczyt pamiÄ™ci flash 512 KB (524288 bajtÃ³w).`);
  const sw=ascii(b,0x10046,0x10050);const blocks=BLOCKS.map(o=>blockInfo(b,o));
  const cand=PROFILES.filter(p=>p[2]===sw);
  if(!cand.length){const k=KNOWN_UNSUPPORTED.find(p=>p[1]===sw);
    fail(k?`Sterownik ${k[0]} (SW ${sw}) ma inny ukÅ‚ad programu, ktÃ³rego to narzÄ™dzie nie obsÅ‚uguje.`:/^\d{10}$/.test(sw)?`Oprogramowanie SW ${sw} nie jest na liÅ›cie. AdresÃ³w nie zgadujÄ™, wiÄ™c plik nie zostanie zmieniony.`:"Nie znalazÅ‚em numeru SW. Plik jest zaszyfrowany, niepeÅ‚ny albo pochodzi z innego sterownika.")}
  const p=cand.find(p=>blocks.some(x=>x.kind==="SG"&&x.ident.includes(p[0])&&x.ident.includes(p[1])));
  if(!p)fail(`SW ${sw} jest znane, ale Å¼aden blok map nie ma zgodnego numeru ECU (${cand.map(c=>c[0]).join(", ")}) ze skrzyniÄ… manualnÄ… (SG).`);
  const L=LAYOUTS[p[3]];
  const hooks=[[L.tick[0],L.tick[1]],...L.iq.map(a=>[a,L.iqStock]),...(L.soi?[L.soi]:[])];
  if(!hooks.every(([a,h])=>same(b,a,h)))fail("Program w pliku jest juÅ¼ zmodyfikowany (punkty zaczepienia nie sÄ… fabryczne). Wczytaj plik z fabrycznym programem. Zmienione same mapy nie przeszkadzajÄ….");
  for(const [s,e] of [FILL,...(L.extraFill?[L.extraFill]:[])])if(!b.subarray(s,e).every(x=>x===0xC3))fail("Wolne miejsce w programie jest juÅ¼ zajÄ™te, prawdopodobnie przez inny multimap. Wczytaj plik bez multimapu.");
  return{ecu:p[0],bosch:p[1],sw,family:p[3],L,blocks,cs:csDetect(b)}}

/* ===== 6. Budowa ===== */
const DEFAULTS={count:3,sw:"pedal",moving:false,lamp:false,target:2800,espGate:true,rollCapMg:12,standCapMg:40,soiAtdc:6,rollSec:2,standSec:4,coolSec:15,rollLo:1700,rollHi:3500,rollMinKmh:20};
const range=(n,v,a,b)=>{if(!Number.isFinite(v)||v<a||v>b)fail(`${n}: dozwolony zakres ${a}â€“${b}.`)};
/* WÅ‚Ä…cza wejÅ›cie SET albo klimatyzacji w bloku map. Nieznane wartoÅ›ci = odmowa. */
function enableInput(b,o,L,kind){const nm=kind==="ac"?"klimatyzacji":"tempomatu SET",t=o+L.desc+(kind==="ac"?20:0),a=o+0x4000+(b[t]|b[t+1]<<8);
  const bad=()=>fail(`WejÅ›cie ${nm} nie jest w spodziewanym miejscu w tym pliku. Wybierz zmianÄ™ map hamulcem na postoju.`);
  if(a>o+BSIZE-6)bad();const w=[0,2,4].map(i=>b[a+i]|b[a+i+1]<<8);
  if(![0,1,256,257].includes(w[0])||w[1]>2||w[2]>2)bad();
  const was=w[0]&1;b[a]|=1;for(const i of[2,4])if(!(b[a+i]|b[a+i+1]))b[a+i]=2;return!was}
function idWord(b,o){const t=o+0x5000,end=b[t]|b[t+1]<<8,ptr=b[t+2]|b[t+3]<<8,a=o+0x4000+ptr;
  if(end===0xC3C3||end===0xFFFF||a>=o+BSIZE-1)return null;const v=b[a]|b[a+1]<<8;return v===0xC3C3||v===0xFFFF?null:{at:a,val:v}}
/* cfg.sources[i] = {data,block}; cfg.launch/lock/rolling/standing = maska bitowa map */
function build(orig,cfg){
  const id=identify(orig),L=id.L,c={...DEFAULTS,launch:0,lock:0,rolling:0,standing:0,...cfg};
  if(c.count!==2&&c.count!==3)fail("Liczba map: 2 albo 3.");
  if(!["pedal","cruise","ac"].includes(c.sw))fail("Nieznany sposÃ³b zmiany map.");
  const all=(1<<c.count)-1;for(const k of["launch","lock","rolling","standing"])if(c[k]&~all)fail("Funkcja przypisana do mapy, ktÃ³rej nie ma.");
  if((c.rolling||c.standing)&&!L.soi)fail("ALS nie jest dostÄ™pny dla tego sterownika: w ÅºrÃ³dle nie ma dla niego adresu kÄ…ta wtrysku.");
  if(c.launch||c.standing)range("Obroty startu",c.target,2000,4000);
  if(c.rolling||c.standing){range("KÄ…t wtrysku ALS",c.soiAtdc,0,8);range("StygniÄ™cie",c.coolSec,10,60)}
  if(c.rolling){range("Limit dawki rolling",c.rollCapMg,5,25);range("Czas rolling",c.rollSec,.5,5);range("Rolling od",c.rollLo,1500,3000);range("Rolling do",c.rollHi,2000,4000);range("PrÄ™dkoÅ›Ä‡ rolling",c.rollMinKmh,10,100);if(c.rollHi<=c.rollLo)fail("Rolling: gÃ³rne obroty muszÄ… byÄ‡ wiÄ™ksze od dolnych.")}
  if(c.standing){range("Limit dawki ALS stojÄ…cy",c.standCapMg,10,50);range("Czas ALS stojÄ…cy",c.standSec,.5,8)}
  const out=orig.slice(),src=c.sources||[0,1,2].map(()=>({data:orig,block:id.blocks.findIndex(x=>x.kind==="SG")}));
  const ids=BLOCKS.map(o=>idWord(orig,o)),notes=[];
  const full=[src[0],src[1],c.count===3?src[2]:src[0]];
  full.forEach((s,i)=>{const sb=s.data===orig?id.blocks[s.block]:(()=>{const f=blockInfo(s.data,BLOCKS[s.block]);
      if(s.data.length!==SIZE||ascii(s.data,0x10046,0x10050)!==id.sw)fail(`MAP${i+1}: plik z mapÄ… ma inne oprogramowanie (SW) niÅ¼ plik bazowy.`);return f})();
    if(!sb||sb.kind!=="SG"||!sb.ident.includes(id.ecu)||!sb.ident.includes(id.bosch))fail(`MAP${i+1}: wybrany blok nie jest blokiem SG sterownika ${id.ecu} / ${id.bosch}.`);
    out.set(s.data.subarray(BLOCKS[s.block],BLOCKS[s.block]+BSIZE),BLOCKS[i])});
  const used=new Set();let next=Math.max(0,...ids.map(x=>x?x.val:0));
  BLOCKS.forEach((o,i)=>{const w=idWord(out,o);if(!w){notes.push(`MAP${i+1}: brak czytelnego ID bloku`);return}
    let v=ids[i]?ids[i].val:null;if(v===null||used.has(v))v=++next;used.add(v);out[w.at]=v&255;out[w.at+1]=v>>8});
  const inputs=[...new Set([...(c.sw==="pedal"?[]:[c.sw]),...(c.moving?["ac"]:[])])];
  for(const k of inputs){let on=0;for(const o of BLOCKS)on+=enableInput(out,o,L,k);if(on)notes.push(`WejÅ›cie ${k==="ac"?"klimatyzacji":"tempomatu SET"}: wÅ‚Ä…czone w mapach (byÅ‚o wyÅ‚Ä…czone)`)}
  const sec=x=>Math.round(x*50); // 20 ms na krok
  const o={...c,rollCap:Math.round(c.rollCapMg*100),standCap:Math.round(c.standCapMg*100),soiRaw:Math.round((78+c.soiAtdc)/0.0234375),
    rollTicks:sec(c.rollSec),standTicks:sec(c.standSec),coolTicks:sec(c.coolSec),espGate:c.espGate&&!!L.esp};
  const g=makeSource(L,o),a=assemble(g.src,g.sym,0xA000);
  if(a.bytes.length>FILL[1]-FILL[0])fail(`Procedury zajmujÄ… ${a.bytes.length} B, a wolne jest ${FILL[1]-FILL[0]} B. WyÅ‚Ä…cz jednÄ… z funkcji.`);
  out.set(a.bytes,FILL[0]);
  const hooks=[[L.tick[0],"TICK"]];if(g.gov)L.iq.forEach(x=>hooks.push([x,"IQ"]));if(g.als)hooks.push([L.soi[0],"SOI"]);
  for(const[at,l]of hooks){const t=a.labels[l];out.set([0xDA,0x09,t&255,t>>8],at)}
  // audyt: zmiany tylko w zaplanowanych miejscach
  const ok=[[FILL[0],FILL[0]+a.bytes.length],...hooks.map(([x])=>[x,x+4]),[BLOCKS[0],BLOCKS[2]+BSIZE]];
  let fixed=null;if(id.cs){fixed=csFix(out,id.cs,orig);ok.push([0x13FFC,0x14000],[0x4BFFC,0x4C000])}
  let diff=0;for(let i=0;i<SIZE;i++)if(out[i]!==orig[i]){diff++;if(!ok.some(([s,e])=>i>=s&&i<e))fail(`Audyt: nieplanowana zmiana pod 0x${i.toString(16)}. Plik nie zostaÅ‚ utworzony.`)}
  return{out,id,cfg:c,opt:o,code:a.bytes,labels:a.labels,asm:g.src,hooks,diff,csFixed:fixed,notes}}
if(typeof module!=="undefined")module.exports={assemble,makeSource,LAYOUTS,PAGES,BLOCKS,SIZE,FILL,PROFILES:typeof PROFILES!=="undefined"?PROFILES:null,mix,seal,progSeed,csState,csDetect,csFix,identify,build,idWord,hx,wr,rd,DEFAULTS,BuildError};

if(typeof window!=='undefined'){ try { if(!PROFILES.some(function(p){return p[2]==='1037366929';})) PROFILES.push(['038906019GQ','0281010941','1037366929','pplus']); window.EDC_MULTIMAP_REF={identify:identify,build:build,PROFILES:PROFILES,DEFAULTS:DEFAULTS}; } catch(e) {} }
