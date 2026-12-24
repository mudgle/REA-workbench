#!/usr/bin/env node
/*
 * stage_stats.js — what real Stage 1/2/3 files change, measured across the dump.
 *
 * For every (original, stage) pair it locates the maps on the original and
 * reports the peak ratios per role (fuel, boost target, boost limit, duration),
 * so the suite's presets can be calibrated on many tuners instead of two files.
 *
 *   node tools/stage_stats.js <dump dir> <index.tsv> [out.tsv]
 */
"use strict";
const fs = require("fs");
const path = require("path");

const ROOT = path.join(__dirname, "..");
global.window = {};
require(path.join(ROOT, "suite", "data.js"));
const LOC = require(path.join(ROOT, "suite", "locator.js"));
const S1 = require(path.join(ROOT, "suite", "stage1.js"));

const dir = process.argv[2], indexFile = process.argv[3], outFile = process.argv[4];
if (!dir || !indexFile) { console.error("usage: node tools/stage_stats.js <dump dir> <index.tsv> [out.tsv]"); process.exit(1); }

const rows = fs.readFileSync(indexFile, "utf8").split(/\r?\n/).slice(1).filter(Boolean).map(l => {
  const f = l.split("\t");
  return { file: f[0], part: f[2], sw: f[3], family: f[4], stage: f[10] };
});
const groups = new Map();
for (const r of rows) {
  if (r.family !== "EDC15P") continue;
  const key = r.part + "|" + r.sw;
  if (!groups.has(key)) groups.set(key, { part: r.part, sw: r.sw, orig: null, stages: {} });
  const g = groups.get(key);
  if (r.stage === "Original") g.orig = r.file;
  else if (r.stage) g.stages[r.stage] = r.file;
}

function u16(b, o) { return b[o] | (b[o + 1] << 8); }
function peaks(buf, maps) {
  const out = [];
  for (const m of maps) {
    if (!m.name) continue;
    const role = S1.roleOf(m.name);
    if (!role) continue;
    let p = -Infinity, area = 0;
    for (let i = 0; i < m.nx * m.ny; i++) {
      const raw = u16(buf, m.a + 2 * i);
      const v = (m.sg && raw >= 0x8000 ? raw - 0x10000 : raw) * (m.fac != null ? m.fac : 1) + (m.off || 0);
      area += v;
      if (v > p) p = v;
    }
    out.push({ role: role.role, name: m.name, a: m.a, peak: p, area: area });
  }
  return out;
}

const lines = ["file\tstage\tpart\tsw\tfuel_ratio\tboost_ratio\tboostlimit_ratio\tduration_ratio\tcells\tmaps"];
const mapLines = [];
const summary = {};
let done = 0;
for (const g of groups.values()) {
  if (!g.orig || !Object.keys(g.stages).length) continue;
  const orig = new Uint8Array(fs.readFileSync(path.join(dir, g.orig)));
  if (orig.length !== 524288) continue;
  const maps = LOC.locate(orig, [[0x8000, orig.length - 16]], global.window.EDC_REFSIG, global.window.EDC_CATALOG, {}).filter(m => !m.hidden);
  const base = peaks(orig, maps);
  const baseFuel = base.filter(x => x.role === "fuel" && x.peak < 90 && x.peak > 5);
  const areaOf = (x) => x.area;
  const baseBoost = base.filter(x => x.role === "boost");
  const baseLim = base.filter(x => x.role === "boostLimit");
  const baseDur = base.filter(x => x.role === "duration");
  const sum = a => a.reduce((s, x) => s + x.peak, 0);
  for (const [stg, file] of Object.entries(g.stages)) {
    const buf = new Uint8Array(fs.readFileSync(path.join(dir, file)));
    if (buf.length !== orig.length) continue;
    const cur = peaks(buf, maps);
    const byAddr = new Map(cur.map(x => [x.a, x]));
    const ratio = list => {
      let a = 0, b = 0;
      list.forEach(x => { const c = byAddr.get(x.a); if (c) { a += areaOf(x); b += areaOf(c); } });
      return a > 0 ? b / a : 0;
    };
    let cells = 0;
    for (let i = 0; i < buf.length; i++) if (buf[i] !== orig[i]) cells++;
    const fr = ratio(baseFuel), br = ratio(baseBoost), lr = ratio(baseLim), dr = ratio(baseDur);
    lines.push([file, stg, g.part, g.sw, fr.toFixed(3), br.toFixed(3), lr.toFixed(3), dr.toFixed(3), cells, maps.length].join("\t"));
    // per-map detail for the named objects that matter
    for (const x of base) {
      const c = byAddr.get(x.a);
      if (!c) continue;
      if (x.peak < 3 || x.peak > 120) continue;
      mapLines.push([file, stg, x.role, x.name, x.peak.toFixed(2), c.peak.toFixed(2), (c.peak / x.peak).toFixed(3), (x.area > 0 ? (c.area / x.area) : 0).toFixed(3)].join("\t"));
    }
    (summary[stg] = summary[stg] || []).push({ fr, br, lr, dr, cells });
  }
  done++;
  if (done % 10 === 0) console.error("groups done: " + done);
}

function med(a) { if (!a.length) return 0; const b = [...a].sort((x, y) => x - y); return b[Math.floor(b.length / 2)]; }
const out = lines.join("\n") + "\n";
if (outFile) {
  fs.writeFileSync(outFile, out);
  fs.writeFileSync(outFile.replace(/\.tsv$/, "_maps.tsv"), "file\tstage\trole\tname\tpeak_old\tpeak_new\tpeak_ratio\tarea_ratio\n" + mapLines.join("\n") + "\n");
} else console.log(out);
console.log("pairs: " + (lines.length - 1));
for (const stg of Object.keys(summary)) {
  const s = summary[stg];
  console.log(stg + ": n=" + s.length +
    "  fuel x" + med(s.map(x => x.fr)).toFixed(2) +
    "  boost x" + med(s.map(x => x.br)).toFixed(2) +
    "  limit x" + med(s.map(x => x.lr)).toFixed(2) +
    "  dur x" + med(s.map(x => x.dr)).toFixed(2) +
    "  cells " + med(s.map(x => x.cells)));
}
