// Build refsig.json: unambiguous axis-signature -> compact named def, from all
// three reference files. Also report coverage. Shipped in the app for cross-file
// exact naming without shipping the .bin files.
const fs=require("fs"); const L=require("./locator.js");
const defs=JSON.parse(fs.readFileSync("C:/REA/edcweb/defs.json","utf8"));
const PART={DF:"038906019DF",CC:"038906019CC",CJ:"038906019CJ"};
const F={DF:"C:/REA/test_019DF_1037360018.bin",CC:"C:/REA/test_019CC_1037354372.bin",CJ:"C:/REA/test_019CJ_1037354461.bin"};
const bufs={}; for(const k in F) bufs[k]=new Uint8Array(fs.readFileSync(F[k]));
function sym(n){const m=/\(([a-zA-Z0-9_]+)\)/.exec(n);return m?m[1]:null;}
function refDefs(k){return defs.filter(d=>d.p===PART[k]).map(d=>({n:d.n,sym:sym(d.n),fac:d.fac,off:d.off,u:d.u,xu:d.xu,yu:d.yu,xf:d.xf,xo:d.xo,yf:d.yf,yo:d.yo,sg:d.sg,c:d.c,r:d.r,a:d.a,xa:d.xa,ya:d.ya}));}

// collision-aware index across all three
const sets=[{buf:bufs.DF,defs:refDefs("DF")},{buf:bufs.CC,defs:refDefs("CC")},{buf:bufs.CJ,defs:refDefs("CJ")}];
const idx=L.buildRefIndex(sets);
const out={};
let total=0,amb=0;
for(const key in idx){
  total++;
  if(idx[key].ambiguous){ amb++; continue; }
  const d=idx[key].def;
  out[key]={n:d.n,sym:d.sym,fac:d.fac,off:d.off,u:d.u,xu:d.xu,yu:d.yu,xf:d.xf,xo:d.xo,yf:d.yf,yo:d.yo,sg:d.sg,nx:d.c,ny:d.r};
}
fs.writeFileSync("C:/REA/edcweb/refsig.json",JSON.stringify(out));
console.log(`signatures total=${total} unambiguous(named)=${Object.keys(out).length} ambiguous(shared-axis)=${amb}`);
console.log("refsig.json bytes:",fs.statSync("C:/REA/edcweb/refsig.json").size);
