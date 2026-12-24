const fs = require("fs");
const L = require("./locator.js");
const defs = JSON.parse(fs.readFileSync("C:/REA/edcweb/defs.json", "utf8"));
const catalog = JSON.parse(fs.readFileSync("C:/REA/edcweb/vag_catalog.json", "utf8"));
const FILES = {
  DF: "C:/REA/test_019DF_1037360018.bin",
  CC: "C:/REA/test_019CC_1037354372.bin",
  CJ: "C:/REA/test_019CJ_1037354461.bin",
};
const PART = { DF: "038906019DF", CC: "038906019CC", CJ: "038906019CJ" };
const bufs = {};
for (const k in FILES) bufs[k] = new Uint8Array(fs.readFileSync(FILES[k]));

function sym(n){ const m=/\(([a-zA-Z0-9_]+)\)/.exec(n); return m?m[1]:null; }
function refDefs(k){
  return defs.filter(d=>d.p===PART[k]).map(d=>({
    n:d.n, sym:sym(d.n), fac:d.fac, off:d.off, u:d.u, xu:d.xu, yu:d.yu,
    xf:d.xf, xo:d.xo, yf:d.yf, yo:d.yo, sg:d.sg,
    c:d.c, r:d.r, a:d.a, xa:d.xa, ya:d.ya
  }));
}
// known maps per file, keyed by (a,c,r), deduped
function known(k){
  const s=new Map();
  for(const d of defs) if(d.p===PART[k]){ s.set(d.a+":"+d.c+":"+d.r, d); }
  return s;
}
const REGIONS=[[0x8000,0x7FFF0]];

// ---- 1. structural axis recall (signed-aware) ----
console.log("=== axis-block recall (signed-aware) ===");
for(const k in bufs){
  const axes=L.scanAxisBlocks(bufs[k],0x8000,0x7FFF0,{});
  const starts=new Set(axes.map(a=>a.start));
  const kY=new Set(), kX=new Set();
  for(const d of defs) if(d.p===PART[k]){ if(d.ya>0)kY.add(d.ya); if(d.xa>0)kX.add(d.xa); }
  let fy=0,fx=0; kY.forEach(v=>{if(starts.has(v))fy++;}); kX.forEach(v=>{if(starts.has(v))fx++;});
  console.log(`${k}: axisBlocks=${axes.length}  Y ${fy}/${kY.size}  X ${fx}/${kX.size}`);
}

// ---- 2. assembled-map correctness vs known (self, using same-file refs) ----
console.log("\n=== assembled maps: match known (a,xa,ya,nx,ny) ===");
for(const k in bufs){
  const refIdx=L.buildRefIndex([{buf:bufs[k],defs:refDefs(k)}]);
  const maps=L.locate(bufs[k],REGIONS,refIdx,catalog,{});
  const kn=known(k);
  let exact=0,good=0;
  const foundKey=new Set(maps.map(m=>m.a+":"+m.nx+":"+m.ny));
  let knownFound=0;
  kn.forEach((d,key)=>{ if(foundKey.has(key)) knownFound++; });
  for(const m of maps){ if(m.source==="exact")exact++; }
  const named=maps.filter(m=>m.source!=="structural").length;
  console.log(`${k}: assembled=${maps.length}  exactNamed=${exact}  auto=${maps.filter(m=>m.source==="auto").length}  structural=${maps.filter(m=>m.source==="structural").length}  | knownMapsLocated=${knownFound}/${kn.size}`);
}

// ---- 3. CROSS-FILE: references = DF+CJ, locate on CC ----
console.log("\n=== cross-file: refs=DF+CJ, target=CC ===");
{
  const refIdx=L.buildRefIndex([{buf:bufs.DF,defs:refDefs("DF")},{buf:bufs.CJ,defs:refDefs("CJ")}]);
  const maps=L.locate(bufs.CC,REGIONS,refIdx,catalog,{});
  const kn=known("CC");
  // how many CC-known maps did we locate at correct address, and did exact naming agree?
  const byAddr=new Map(maps.map(m=>[m.a+":"+m.nx+":"+m.ny,m]));
  let located=0, namedExact=0, nameMatch=0, nameWrong=0;
  kn.forEach((d,key)=>{
    const m=byAddr.get(key);
    if(m){ located++;
      if(m.source==="exact"){ namedExact++;
        if(sym(m.name)===sym(d.n) || m.name===d.n) nameMatch++; else nameWrong++;
      }
    }
  });
  console.log(`CC known maps: ${kn.size}  located(struct)=${located}  exactNamedFromDF/CJ=${namedExact}  nameAgrees=${nameMatch}  WRONG=${nameWrong}`);
  console.log(`CC total assembled=${maps.length}  exact=${maps.filter(m=>m.source==="exact").length}  auto=${maps.filter(m=>m.source==="auto").length}  structural=${maps.filter(m=>m.source==="structural").length}`);
  // show a few exact cross-file hits
  const hits=maps.filter(m=>m.source==="exact").slice(0,8);
  for(const m of hits) console.log(`   EXACT @0x${m.a.toString(16)} ${m.nx}x${m.ny}  ${m.name}`);
}
