// Mirrors the app's data path: locate() -> detectedToDefs() -> check named maps
// resolve to the same address & factor as the baked CC definitions.
const fs=require("fs"); const LOC=require("./locator.js");
const REFSIG=JSON.parse(fs.readFileSync("C:/REA/edcweb/refsig.json","utf8"));
const CATALOG=JSON.parse(fs.readFileSync("C:/REA/edcweb/vag_catalog.json","utf8"));
const defs=JSON.parse(fs.readFileSync("C:/REA/edcweb/defs.json","utf8"));
const buf=new Uint8Array(fs.readFileSync("C:/REA/test_019CC_1037354372.bin"));

function detectedToDefs(maps){
  const groups={};
  for(const m of maps){
    const key=(m.source==="structural")?("s:"+m.a+":"+m.nx+"x"+m.ny):((m.sym||m.name)+"|"+m.nx+"x"+m.ny);
    (groups[key]=groups[key]||[]).push(m);
  }
  const out=[];
  for(const k in groups){ const g=groups[k].sort((a,b)=>a.a-b.a);
    g.forEach((m,idx)=>out.push({n:m.name,cb:idx+1,c:m.nx,r:m.ny,sg:!!m.sg,fac:(m.fac!=null?m.fac:1),off:(m.off!=null?m.off:0),u:m.u||"",a:m.a,xa:m.xa>0?m.xa:null,ya:m.ya>0?m.ya:null,_src:m.source}));
  }
  return out;
}

const maps=LOC.locate(buf,[[0x8000,buf.length-16]],REFSIG,CATALOG,{});
const visible=maps.filter(m=>!m.hidden);
const ad=detectedToDefs(visible);
console.log(`detected visible=${visible.length} -> defs=${ad.length}`);
console.log(`  exact=${ad.filter(d=>d._src==="exact").length} auto=${ad.filter(d=>d._src==="auto").length} structural=${ad.filter(d=>d._src==="structural").length}`);
const cbs=[...new Set(ad.map(d=>d.cb))].sort(); console.log("  codeblocks:",cbs.join(","));

// Spot-check named maps vs baked CC defs (match by symbol/name + dims -> same address+factor)
function sym(n){const m=/\(([a-zA-Z0-9_]+)\)/.exec(n);return m?m[1]:null;}
const baked=defs.filter(d=>d.p==="038906019CC"&&d.cb===1);
const checks=["IQ by MAP limiter","Boost target map","Boost limit map","Driver wish","Acceleration limitation map (mrwBdn_KF)"];
let okc=0;
for(const name of checks){
  const b=baked.find(d=>d.n===name);
  const got=ad.find(d=>d.n===name && d.c===(b&&b.c));
  if(!b){console.log(`  [skip] ${name} not in baked`);continue;}
  if(got && got.a===b.a && Math.abs(got.fac-b.fac)<1e-6){ okc++; console.log(`  OK   ${name}: @0x${got.a.toString(16)} ${got.c}x${got.r} fac=${got.fac} src=${got._src}`); }
  else console.log(`  FAIL ${name}: got=${got?("@0x"+got.a.toString(16)+" fac="+got.fac+" src="+got._src):"(missing/not-named)"}  baked=@0x${b.a.toString(16)} fac=${b.fac}`);
}
console.log(`spot-checks passed ${okc}/${checks.length}`);
