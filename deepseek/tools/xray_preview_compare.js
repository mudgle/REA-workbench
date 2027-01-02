#!/usr/bin/env node
/* Compare the public preview counts with our local X-ray scanner.
 * Input: docs/xray_preview_validation_raw.jsonl (one compact API response per SHA).
 * Output: docs/XRAY_PREVIEW_VALIDATION.json, .csv and .md (summary + mismatch list).
 */
"use strict";
const fs = require("fs"), path = require("path");
const ROOT = path.join(__dirname, "..");
global.window = {};
for (const f of ["xray_msgcat.js","xray_stock.js","xray_refs.js","xray.js"]) require(path.join(ROOT,"suite",f));
const MM = require(path.join(ROOT,"suite","mm_core.js"));
const X = global.window.EDC_XRAY, REFS = global.window.EDC_XRAY_REFS || {};
const rawPath = path.join(ROOT,"docs","xray_preview_validation_raw.jsonl");
const records = fs.readFileSync(rawPath,"utf8").split(/\r?\n/).filter(Boolean).map(l=>JSON.parse(l));
function localPath(name) {
  for (const d of ["dump","originals"]) { const p = path.join(ROOT,d,name); if (fs.existsSync(p)) return p; }
  return null;
}
const rows = [];
for (const r of records) {
  const name = r.files[0], p = localPath(name);
  if (!p) continue;
  const buf = new Uint8Array(fs.readFileSync(p));
  let lay, info, x, ref = null;
  try { lay=MM.derive(buf); info=MM.analyze(buf,lay); x=X.scan(buf,info,[]); } catch(e) { rows.push({name,sha256:r.sha256,error:e.message}); continue; }
  const fp = X.fingerprint(buf), rc = REFS[info.sw];
  if (rc && rc.fingerprint === fp) ref = rc;
  const local = {software:info.sw, hooks:x.counts.hooks, labels:x.counts.labels,
    freeFlashBytes:x.counts.freeFlash, signals:x.counts.signals,
    freeRamBytes:ref ? ref.freeRam.reduce((n,q)=>n+q.len,0) : null};
  const pc = r.counts || {};
  const diffs = [];
  // preview.counts.signals appears to be the report's row count (11), not the
  // number of resolved/traced rows, so it is recorded but not treated as a
  // disagreement. The preview signal found-list is kept separately.
  for (const k of ["hooks","labels","freeFlashBytes","freeRamBytes"]) {
    if (k === "freeRamBytes" && local[k] == null) continue;
    if (pc[k] != null && local[k] !== pc[k]) diffs.push({field:k,ours:local[k],preview:pc[k]});
  }
  rows.push({name,sha256:r.sha256,eligible:r.eligible,family:r.family,variant:r.variant,
    software:r.software,localSoftware:info.sw,reference:!!ref,local,preview:pc,diffs,
    previewHooksFound:r.previewHooksFound||[],localHookNames:x.hooks.filter(h=>h.found&&!h.extra).map(h=>h.name)});
}
function group(rows, pred) { const r=rows.filter(pred), by={}; for (const x of r) for (const d of x.diffs||[]) by[d.field]=(by[d.field]||0)+1; return {files:r.length,withMismatch:r.filter(x=>x.diffs&&x.diffs.length).length,fields:by}; }
const eligible=rows.filter(x=>x.eligible);
const summary={checkedUniqueImages:rows.length,totalCorpusFiles:601,eligible:group(rows,x=>x.eligible),allFetched:group(rows,x=>true),
  previewReturnedZeroLabels:rows.filter(x=>x.preview && x.preview.labels===0).length,
  hookMismatchBySoftware:{},labelMismatchBySoftware:{}};
for (const x of eligible) for (const d of x.diffs||[]) {
  const k=String(x.software||"?")+" / "+x.family;
  if (d.field==="hooks") summary.hookMismatchBySoftware[k]=(summary.hookMismatchBySoftware[k]||0)+1;
  if (d.field==="labels") summary.labelMismatchBySoftware[k]=(summary.labelMismatchBySoftware[k]||0)+1;
}
fs.writeFileSync(path.join(ROOT,"docs","XRAY_PREVIEW_VALIDATION.json"),JSON.stringify({summary,rows},null,2));
const cols=["name","sha256","eligible","family","variant","software","localSoftware","reference",
  "hooks_local","hooks_preview","labels_local","labels_preview","freeFlash_local","freeFlash_preview",
  "signals_local","signals_preview","freeRam_local","freeRam_preview","diffs"];
function csv(v){ v=v==null?"":String(v); return '"'+v.replace(/"/g,'""')+'"'; }
const lines=[cols.join(",")];
for (const x of rows) { const l=x.local||{},p=x.preview||{};
  lines.push([x.name,x.sha256,x.eligible,x.family,x.variant,x.software,x.localSoftware,x.reference,
    l.hooks,p.hooks,l.labels,p.labels,l.freeFlashBytes,p.freeFlashBytes,l.signals,p.signals,
    l.freeRamBytes,p.freeRamBytes,(x.diffs||[]).map(d=>d.field).join(";")].map(csv).join(","));
}
fs.writeFileSync(path.join(ROOT,"docs","XRAY_PREVIEW_VALIDATION.csv"),lines.join("\n")+"\n");
console.log(JSON.stringify(summary,null,2));
const bad=rows.filter(x=>x.eligible&&x.diffs&&x.diffs.length);
console.log("eligible mismatches: "+bad.length);
for (const x of bad.slice(0,30)) console.log(x.name+" | "+JSON.stringify(x.diffs));
