
const fs = require("fs"), path = require("path");
const MM = require("C:/REA/deepseek/suite/mm_core.js");

function hasPin(b, addr) {
  const lo = addr & 0xFF, hi = (addr >> 8) & 0xFF;
  for (let i = 0; i < b.length - 4; i++) {
    if ((b[i] === 0xF3 || b[i] === 0xF7) && (b[i+1] & 0xF0) === 0xF0 && b[i+2] === lo && b[i+3] === hi) return true;
  }
  return false;
}

function canBuffers(b) {
  const out = {};
  for (const mid of [0x280, 0x288, 0x380, 0x480]) {
    const imm = [mid & 0xFF, mid >> 8];
    for (let i = 0; i < b.length - 8; i++) {
      if (b[i] === 0xE6 && (b[i+1] & 0xF0) === 0xF0 && b[i+2] === imm[0] && b[i+3] === imm[1]) {
        const seg = b.slice(i+4, i+12);
        let addr = null;
        for (let k = 0; k < seg.length - 3; k++) {
          if (seg[k] === 0xF6 && (seg[k+1] & 0xF0) === 0xF0) { addr = seg[k+2] | (seg[k+3] << 8); break; }
        }
        if (addr != null) { out["can" + mid.toString(16)] = addr; break; }
      }
    }
  }
  return out;
}

const dir = "C:/REA/deepseek/dump";
const files = [];
(function walk(d) {
  for (const f of fs.readdirSync(d)) {
    const p = path.join(d, f), st = fs.statSync(p);
    if (st.isDirectory()) { if (f.toLowerCase() !== "bmw") walk(p); }
    else if (/\.original$/i.test(f)) files.push(p);
  }
})(dir);

const rows = [];
for (const p of files) {
  if (fs.statSync(p).size !== 524288) continue;
  const b = new Uint8Array(fs.readFileSync(p));
  let inf;
  try { inf = MM.analyze(b, MM.derive(b)); } catch (e) { continue; }
  const can = canBuffers(b);
  if (!Object.keys(can).length) continue;
  const pins = { clutch: hasPin(b, 0xFD02), brake26: hasPin(b, 0xFD26), pin1a: hasPin(b, 0xFD1A) };
  rows.push({ file: path.basename(p), sw: inf.sw, part: inf.part, can, pins });
}
fs.writeFileSync("C:/REA/deepseek/docs/ram_map.json", JSON.stringify(rows, null, 1));
console.log("rows", rows.length);
console.log(rows.slice(0, 3));
