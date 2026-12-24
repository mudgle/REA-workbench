const fs=require("fs"), path=require("path");
const MM=require(require("path").join(__dirname,"..","suite","mm_core.js"));
const ROOT=require("path").join(__dirname,"..","dump");
const files=[];
function walk(d){ for(const f of fs.readdirSync(d)){ const p=path.join(d,f); const st=fs.statSync(p); if(st.isDirectory()){ if(f.toLowerCase()==="bmw") continue; walk(p); } else if(/\.original$/i.test(f)) files.push(p); } }
walk(ROOT);
function fam(name){ const m=name.match(/(0[0-9A-Z]{2}9060\d{2,3}[A-Z]{0,2})/); const part=m?m[1]:"";
  if(/^03[GL]/.test(part)) return "EDC16/17";
  if(/^0389060|^0459060|^0289060/.test(part)) return "EDC15P";
  return "unknown"; }
const triggers={"1037366500":[0xC36E,0xC374],"1037363162":[0xC349,0xC34F],"1037360018":[0xC370,0xC379],"1037360447":[0xC31D,0xC323],"1037363166":[0xC361,0xC364]};
const rows=[]; let n=0;
for(const p of files){
  const name=path.basename(p), f=fam(name), size=fs.statSync(p).size;
  const row={file:name,family:f,size:size,result:"",profiles:"",detail:""};
  if(f!=="EDC15P"||size!==524288){ row.result="skip"; row.detail=f+" "+(size/1024)+"KB"; rows.push(row); continue; }
  const buf=new Uint8Array(fs.readFileSync(p));
  const lay=MM.derive(buf), inf=MM.analyze(buf,lay);
  if(!inf.hook){ row.result="no_hook"; rows.push(row); continue; }
  const res=[];
  function trial(profile, expect, extra){
    const b=buf.slice(0);
    try{
      const opts=Object.assign({profile:profile}, extra||{});
      const r=MM.install(b,lay,opts);
      MM.resealAuto(b);
      const a=MM.analyze(b,lay);
      const va=MM.verifyAuto(b);
      const bad=va.bad?va.bad.length:null;
      if(a.profile!==expect) throw new Error("profile "+a.profile);
      if(bad!==0) throw new Error("checksums "+bad+" bad ("+va.mode+")");
      if(a.stubOff!==r.stubOff) throw new Error("stub offset mismatch");
      res.push(profile+":ok");
    }catch(e){ res.push(profile+":FAIL("+e.message+")"); }
  }
  trial("ghost","ghost");
  trial("clutchset","clutchset");
  if(inf.eeCpu!=null) trial("clutch","clutch",{triggerBits:triggers[inf.sw]||null});
  const fails=res.filter(x=>/:FAIL/.test(x));
  row.result = fails.length? (res.length===fails.length?"ALL_FAIL":"PART_FAIL") : "ok";
  row.profiles=res.join(" ");
  if(fails.length) row.detail=fails.join(" ");
  rows.push(row);
  if(++n%25===0) console.log("done",n);
}
const OUTDIR=require("path").join(__dirname,"..","docs","parity"); fs.mkdirSync(OUTDIR,{recursive:true});
fs.writeFileSync(require("path").join(OUTDIR,"multimap_sanity.csv"),"file|family|size|result|profiles|detail\n"+rows.map(r=>[r.file,r.family,r.size,r.result,r.profiles,r.detail].join("|")).join("\n"));
const c={}; rows.forEach(r=>c[r.result]=(c[r.result]||0)+1);
fs.writeFileSync(require("path").join(OUTDIR,"multimap_nohook.txt"), rows.filter(r=>r.result==="no_hook").map(r=>r.file).join("\n"));
fs.writeFileSync(require("path").join(OUTDIR,"multimap_skipped.txt"), rows.filter(r=>r.result==="skip").map(r=>r.file+" | "+r.family+" | "+r.size).join("\n"));
console.log("files",rows.length, c);
console.log("failures:");
rows.filter(r=>/FAIL/.test(r.result)).slice(0,25).forEach(r=>console.log(" ",r.file,"|",r.profiles,"|",r.detail));
