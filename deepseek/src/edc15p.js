#!/usr/bin/env node


















"use strict";
const fs = require("fs");
const path = require("path");

const ROOT = path.join(__dirname, "..");
global.window = {};
require(path.join(ROOT, "suite", "data.js"));
const MM = require(path.join(ROOT, "suite", "mm_core.js"));
const LOC = require(path.join(ROOT, "suite", "locator.js"));
const S1 = require(path.join(ROOT, "suite", "stage1.js"));
const GEN = require(path.join(ROOT, "suite", "dtc_generic.js"));
const TUN = require(path.join(ROOT, "suite", "tuning.js"));
const REFSIG = global.window.EDC_REFSIG, CATALOG = global.window.EDC_CATALOG;
const DTC_DB = global.window.EDC_DTC_DB, MASTER = global.window.EDC_DTC_MASTER;
const ENGINES = global.window.EDC_ENGINES;

function load(p) { return new Uint8Array(fs.readFileSync(p)); }
function hex(n, w) { return "0x" + (n >>> 0).toString(16).toUpperCase().padStart(w || 6, "0"); }
function fail(msg) { console.error("error: " + msg); process.exit(1); }
function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith("--")) {
      const k = a.slice(2), next = argv[i + 1];
      if (next === undefined || next.startsWith("--")) out[k] = true;
      else { out[k] = next; i++; }
    } else out._.push(a);
  }
  return out;
}
function swId(buf) {
  let txt = "";
  for (let i = 0; i < buf.length; i += 0x4000) {
    const end = Math.min(i + 0x4000, buf.length), seg = Buffer.from(buf.subarray(i, end));
    txt += seg.toString("latin1");
  }
  const pm = txt.match(/(0[0-9A-Z]{2}9060\d{2,3}[A-Z]{0,2})\s+\d,\dl/) ||
    txt.match(/(0(?:3G|38|3L|4L|6L)9060\d{2,3}[A-Z]{0,2})/);
  const sm = txt.match(/1037\d{6}/);
  return { part: pm ? pm[1] : null, sw: sm ? sm[0] : null };
}
function engineRow(code) {
  if (!code) return null;
  return ENGINES.find(r => r[0] === code) || null;
}
function locateMaps(buf) {
  return LOC.locate(buf, [[0x8000, buf.length - 16]], REFSIG, CATALOG, {}).filter(m => !m.hidden);
}
function reseal(buf) {
  const lay = MM.derive(buf);
  if (lay.complete) return MM.resealAuto(buf);
  return 0;
}
function writeOut(p, buf) {
  fs.writeFileSync(p, Buffer.from(buf));
  console.log("output: " + path.resolve(p));
}

function cmdInfo(args) {
  const p = args._[0] || fail("usage: info <bin>");
  const buf = load(p);
  const id = swId(buf), lay = MM.derive(buf), a = MM.analyze(buf, lay);
  console.log("file       : " + path.resolve(p) + "  (" + buf.length + " bytes)");
  const fam = id.part && /^03G/.test(id.part) ? "EDC16" : (id.part && /^03L|^04L|^06L/.test(id.part) ? "EDC17" : (buf.length === MM.IMAGE_SIZE ? "EDC15P" : "unknown"));
  var famNote = fam !== "EDC15P" ? "  (identification only - maps via a .edcdef pack, checksums external)" : "";
  if ((fam === "EDC16" || fam === "EDC17") && buf.length === MM.IMAGE_SIZE) famNote += "  [512 KB image: full EDC16/17 images are 1-2 MB, this is probably a truncated half]";
  console.log("family     : " + fam + famNote);
  console.log("part / sw  : " + (id.part || "-") + " / " + (id.sw || "-"));
  console.log("hook       : " + (a.hook ? hex(a.hook.off + MM.FLASH_BASE) + (a.hook.patched ? " (installed)" : "") : "not found"));
  console.log("ee_write   : " + (a.eeCpu != null ? hex(a.eeCpu) : "not found"));
  console.log("checksums  : " + (lay.complete ? lay.blocks.length + " blocks, " + MM.verify(buf, lay).length + " bad (" + (lay.family || lay.source) + ")" : "incomplete"));
  const ck = MM.ckVerifyHits(buf);
  console.log("boot verify: " + (ck.length ? ck.map(x => hex(x.off + MM.FLASH_BASE) + " " + x.state).join(", ") : "not found"));
  console.log("immo       : " + (MM.immoHits(buf).map(x => x.state).join(", ") || "not found"));
  if (fam === "EDC15P" && lay.complete) {
    try {
      const maps = locateMaps(buf);
      console.log("maps       : " + maps.length + " (" + maps.filter(m => m.source !== "structural").length + " named)");
    } catch (e) { console.log("maps       : not scanned (" + e.message + ")"); }
  }
}

function cmdMaps(args) {
  const p = args._[0] || fail("usage: maps <bin>");
  const buf = load(p), maps = locateMaps(buf);
  const f = (args.filter || "").toLowerCase();
  let list = maps.filter(m => !f || (m.name || "").toLowerCase().indexOf(f) >= 0 || (m.sym || "").toLowerCase().indexOf(f) >= 0);
  if (args.named) list = list.filter(m => m.source !== "structural");
  if (args.json) { console.log(JSON.stringify(list, null, 1)); return; }
  for (const m of list) console.log(hex(m.a) + "  " + String(m.nx + "x" + m.ny).padEnd(7) + " " + String(m.source).padEnd(10) + " " + (m.name || "Unnamed"));
  console.log(list.length + " map(s)");
}

function cmdStage1(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: stage1 <in> <out> [--engine ATD] [--preset stage1|plus]");
  const buf = load(inP);
  if (buf.length !== MM.IMAGE_SIZE) fail("stage 1 needs a 512 KB EDC15P image");
  const id = swId(buf);
  const engs = ENGINES.filter(r => /EDC15/.test(r[1] || "") && /PD|VE/i.test(r[2] || ""));
  let row = args.engine ? engineRow(args.engine) : null;
  if (!row) {
    
    fail("pass --engine <code> (e.g. ATD); known: " + engs.slice(0, 12).map(r => r[0]).join(","));
  }
  const maps = locateMaps(buf);
  const custom = { fuel: args.fuel != null ? parseFloat(args.fuel) : null, boost: args.boost != null ? parseFloat(args.boost) : null };
  const plan = S1.plan(buf, maps, row, { preset: args.preset || "stage1", n75: !args["no-n75"], duration: !args["no-duration"], custom: custom });
  console.log("engine " + row[0] + ": fuel " + plan.targets.fuel + " mg (cap " + plan.targets.cap + "), boost " + plan.targets.boost + " mbar (ceiling " + plan.targets.ceiling + ")");
  for (const it of plan.items) console.log("  " + it.role.padEnd(10) + " " + it.name + "  " + it.peak.toFixed(1) + " -> " + it.newPeak.toFixed(1) + " (" + it.changed + " cells)");
  for (const s of plan.skipped) console.log("  skip       " + s.name + " (" + s.why + ")");
  if (plan.review) {
    console.log("air model : " + plan.review.airMg.toFixed(0) + " mg/stroke at " + plan.targets.boost + " mbar");
    console.log("lambda    : " + plan.review.lambda.toFixed(2) + " at " + plan.targets.fuel.toFixed(1) + " mg (floor " + S1.lambdaFloor(plan.targets.torqueRpm, plan.targets).toFixed(2) + ")");
    console.log("torque    : ~" + plan.review.torqueNm.toFixed(0) + " Nm (" + plan.targets.nmPerMg.toFixed(2) + " Nm/mg)");
    console.log("curve     : " + plan.review.fuelCurve.map(x => x.rpm + "rpm " + x.fuel.toFixed(1) + "mg λ" + x.lambda.toFixed(2)).join(" | "));
  }
  (plan.notes || []).forEach(n => console.log("note      : " + n));
  if (!plan.items.length) fail("nothing to change");
  const n = S1.apply(buf, plan);
  if (args["no-reseal"] !== true) reseal(buf);
  console.log(n + " cell(s) written" + (args["no-reseal"] ? " (not resealed)" : ", checksums resealed"));
  writeOut(outP, buf);
}

function cmdDtc(args) {
  const p = args._[0] || fail("usage: dtc <bin>");
  const buf = load(p);
  const list = GEN.discover(buf, MASTER, {});
  const f = (args.filter || "").toLowerCase();
  const rows = list.filter(e => !f || e.code.toLowerCase().indexOf(f) >= 0);
  if (args.json) { console.log(JSON.stringify(rows, null, 1)); return; }
  for (const e of rows) console.log(e.code + "  " + String(e.copies).padEnd(3) + " " + String(e.confidence).padEnd(11) + " " + (e.desc || ""));
  console.log(rows.length + " code(s) — " + list.filter(e => e.confidence === "high").length + " high confidence");
}

function cmdDtcDisable(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: dtc-disable <in> <out> --code P0101[,P0116]");
  const buf = load(inP);
  const list = GEN.discover(buf, MASTER, {});
  const codes = String(args.code || "").split(",").map(s => s.trim()).filter(Boolean);
  if (!codes.length) fail("pass --code P0101[,P0116]");
  let n = 0;
  for (const c of codes) {
    const e = list.find(x => x.code === c);
    if (!e) fail("code " + c + " not found in this file");
    GEN.applySites(buf, e.sites);
    n += e.sites.length;
    console.log("disabled " + c + " (" + e.sites.length + " site(s))");
  }
  if (args["no-reseal"] !== true) reseal(buf);
  writeOut(outP, buf);
}

function cmdImmo(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: immo <in> <out> --off|--on");
  const buf = load(inP);
  const off = args.off === true;
  if (!off && args.on !== true) fail("pass --off or --on");
  const r = MM.immoSet(buf, off);
  if (!r.records) fail("no immobiliser switch record in this file");
  if (args["no-reseal"] !== true) reseal(buf);
  console.log("immobiliser " + (off ? "off" : "on") + ": " + r.changed + " of " + r.records + " record(s)");
  writeOut(outP, buf);
}

function cmdCkverify(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP) fail("usage: ckverify <in> <out> --delete|--restore");
  const buf = load(inP);
  if (args.state === true) {
    const hits = MM.ckVerifyHits(buf);
    hits.forEach(h => console.log(hex(h.off + MM.FLASH_BASE) + "  " + h.state));
    if (!hits.length) console.log("boot verify switch not found");
    return;
  }
  if (!outP) fail("pass an output file");
  const del = args.delete === true;
  if (!del && args.restore !== true) fail("pass --delete or --restore");
  const r = MM.ckVerifySet(buf, del);
  if (!r.sites) fail("boot verify switch not found");
  if (args["no-reseal"] !== true) reseal(buf);
  console.log("boot verify " + (del ? "deleted" : "restored") + " at " + r.changed + " site(s)");
  writeOut(outP, buf);
}

function cmdVerify(args) {
  const p = args._[0] || fail("usage: verify <bin>");
  const buf = load(p);
  const e16 = MM.e16Regions(buf);
  if (e16.length) {
    const bad = MM.e16Verify(buf);
    console.log("family    : EDC16/17 (" + buf.length + " bytes)");
    console.log("regions   : " + e16.map(r => hex(r.start) + "-" + hex(r.end)).join(", "));
    console.log("checksums : " + (bad.length ? bad.length + " bad (" + e16.length + " regions)" : "OK (" + e16.length + " regions)"));
    console.log("result    : " + (bad.length ? "NOT READY" : "FLASH-READY"));
    process.exit(bad.length ? 1 : 0);
  }
  const auto = MM.verifyAuto(buf);
  const lay = auto.mode === "dev013" || auto.mode === "none" ? { complete: auto.mode !== "none", blocks: [] } : MM.derive(buf);
  const bad = auto.bad;
  const ck = MM.ckVerifyHits(buf);
  if (auto.mode === "dev013") {
    console.log("layout    : DEV013/KESS, " + auto.blocks + " block(s)");
    console.log("checksums : " + (bad.length ? bad.length + " bad" : "OK"));
  } else {
    console.log("checksums : " + (lay.complete ? (bad.length ? bad.length + " bad (" + auto.blocks + " blocks)" : "OK (" + auto.blocks + " blocks)") : "incomplete"));
  }
  console.log("boot verify: " + (ck.length ? ck.map(x => x.state).join(", ") : "not found"));
  const ready = (lay.complete && !bad.length) || ck.some(x => x.state === "deleted");
  console.log("result    : " + (ready ? "FLASH-READY" : "NOT READY"));
  process.exit(ready ? 0 : 1);
}

function cmdAirmass(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: airmass <in> <out> --percent 10 [--no-reseal]");
  const buf = load(inP), maps = locateMaps(buf);
  const pct = parseFloat(args.percent || "10");
  const r = TUN.scaleAirMass(buf, maps, pct);
  if (!r.maps) fail("no airmass maps found");
  if (args["no-reseal"] !== true) reseal(buf);
  console.log("airmass scaled " + pct + "%: " + r.changed + " cells in " + r.maps + " map(s)");
  writeOut(outP, buf);
}

function cmdDeepIdle(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: deepidle <in> <out> [--rpm 1000] [--iq 15] [--no-reseal]");
  const buf = load(inP), maps = locateMaps(buf);
  const r = TUN.deepIdle(buf, maps, parseFloat(args.rpm || "1000"), parseFloat(args.iq == null ? "15" : args.iq));
  if (!r.maps) fail("no N75 map found");
  if (args["no-reseal"] !== true) reseal(buf);
  console.log("deep idle: N75 = 100% at " + r.cells + " cell(s) in " + r.maps + " map(s)");
  writeOut(outP, buf);
}

function cmdSvrl(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP) fail("usage: svrl <in> [out] --rpm 4800 | --show");
  const buf = load(inP), hits = TUN.svrlHits(buf);
  if (args.show === true || !outP) {
    if (!hits.length) console.log("no SVRL block found");
    hits.forEach(h => console.log("0x" + h.addr.toString(16).toUpperCase() + "  " + h.rpm + " rpm (hyst " + h.hyst + ")"));
    return;
  }
  if (args.rpm == null) fail("pass --rpm <value>");
  const r = TUN.setSvrl(buf, parseFloat(args.rpm));
  if (!r.sites) fail("no SVRL block found");
  if (args["no-reseal"] !== true) reseal(buf);
  console.log("rev limiter: " + r.rpm + " rpm at " + r.changed + " of " + r.sites + " site(s)");
  writeOut(outP, buf);
}

function cmdIdleVnt(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: idlevnt <in> <out> [--rpm 1000] [--iq 15] [--rpm-min 1150] [--rpm-max 3507]");
  const buf = load(inP), maps = locateMaps(buf);
  const r = TUN.idleVnt(buf, maps, {
    idleRpm: parseFloat(args.rpm || "1000"),
    idleIq: parseFloat(args.iq == null ? "15" : args.iq),
    flutterRpmMin: parseFloat(args["rpm-min"] || "1150"),
    flutterRpmMax: parseFloat(args["rpm-max"] || "3507")
  });
  if (!r.maps) fail("no N75 map found");
  if (args["no-reseal"] !== true) reseal(buf);
  console.log("idle + VNT: deep idle " + r.deepIdle.cells + " cell(s) at 100%, turbo choo " + r.flutter.cells +
    " cell(s) at 0% (" + r.flutter.rows + " rows)");
  writeOut(outP, buf);
}

function cmdFlutter(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: flutter <in> <out> [--rpm-min 1150] [--rpm-max 3507] [--no-reseal]");
  const buf = load(inP), maps = locateMaps(buf);
  const lo = parseFloat(args["rpm-min"] || "1150"), hi = parseFloat(args["rpm-max"] || "3507");
  const r = TUN.vntFlutter(buf, maps, lo, hi);
  if (!r.maps) fail("no N75 map found");
  if (args["no-reseal"] !== true) reseal(buf);
  console.log("turbo choo: N75 0% at " + r.cells + " cell(s) in " + r.maps + " map(s), " + r.rows + " rpm rows");
  writeOut(outP, buf);
}

function cmdAxisScale(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP || args.map == null) fail("usage: axisscale <in> <out> --map 0x52fc4 --percent 5 [--no-reseal]");
  const buf = load(inP), maps = locateMaps(buf);
  const m = maps.find(x => x.a === parseInt(args.map, 0));
  if (!m) fail("no map at that address");
  const pct = parseFloat(args.percent || "5");
  const n = TUN.scaleAxis(buf, m, pct);
  if (args["no-reseal"] !== true) reseal(buf);
  console.log("axis scaled " + pct + "% on " + m.name + ": " + n + " axis value(s)");
  writeOut(outP, buf);
}

function cmdSync(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: sync <in> <out> --from 0x30 [--no-reseal]");
  const buf = load(inP), maps = locateMaps(buf);
  const src = parseInt(args.from || "0x30", 0);
  const pairs = TUN.syncTargets(maps, src);
  if (!pairs.length) fail("no matching maps to sync from that bank");
  const cells = TUN.syncMaps(buf, pairs);
  if (args["no-reseal"] !== true) reseal(buf);
  console.log("codeblock sync from 0x" + src.toString(16) + ": " + pairs.length + " map(s), " + cells + " cells");
  writeOut(outP, buf);
}

function cmdIndex(args) {
  const dir = args._[0];
  if (!dir) fail("usage: index <folder> [--maps] [--out file.tsv]");
  const files = fs.readdirSync(dir).filter(f => fs.statSync(path.join(dir, f)).isFile());
  const rows = [];
  for (const f of files) {
    const p2 = path.join(dir, f);
    const buf = new Uint8Array(fs.readFileSync(p2));
    const id = swId(buf);
    const lay = MM.derive(buf);
    const a = buf.length === MM.IMAGE_SIZE ? MM.analyze(buf, lay) : { hook: null, eeCpu: null };
    const ck = MM.ckVerifyHits(buf), im = MM.immoHits(buf);
    const fpp = /_(0[0-9A-Z]{2}9060\d{2,3}[A-Z]{0,2})_/.exec(f);
    const fpart = id.part || (fpp ? fpp[1] : "");
    const fam = /^03G/.test(fpart) ? "EDC16" : (/^03L|^04L|^06L/.test(fpart) ? "EDC17" : (/^0389060/.test(fpart) ? "EDC15P" : "?"));
    let maps = "";
    if (args.maps === true && buf.length === MM.IMAGE_SIZE) maps = String(locateMaps(buf).length);
    const fp = /_(0[0-9A-Z]{2}9060\d{2,3}[A-Z]{0,2})_/.exec(f);
    const part = id.part || (fp ? fp[1] : "");
    const stg = /\.(Original|Stage[1-4]|weaker)/i.exec(f);
    rows.push([f, buf.length, part, id.sw || "", fam, lay.complete ? lay.blocks.length : 0,
      a.hook ? "0x" + (a.hook.off + MM.FLASH_BASE).toString(16).toUpperCase() + (a.hook.patched ? "+" : "") : "",
      ck.length ? ck.map(x => x.state).join("/") : "", im.length ? im.map(x => x.state).join("/") : "", maps,
      stg ? stg[1] : ""].join("\t"));
  }
  const header = "file\tsize\tpart\tsw\tfamily\tblocks\thook\tckverify\timmo\tmaps\tstage";
  const out = header + "\n" + rows.join("\n") + "\n";
  if (args.out) { fs.writeFileSync(args.out, out); console.log("wrote " + args.out + " (" + rows.length + " rows)"); }
  else console.log(out);
}

function applyOps(buf, ops) {
  const maps = locateMaps(buf);
  const log = [];
  for (const op of ops) {
    const kind = op.op || op;
    if (kind === "stage1") {
      const row = engineRow(op.engine);
      if (!row) throw new Error("unknown engine " + op.engine);
      const plan = S1.plan(buf, maps, row, { preset: op.preset || "stage1", n75: op.n75 !== false, duration: op.duration !== false, custom: op.custom });
      S1.apply(buf, plan);
      log.push("stage1 " + plan.targets.fuel.toFixed(1) + "mg");
    } else if (kind === "immo") {
      const r = MM.immoSet(buf, op.value !== false && op.value !== "on");
      log.push("immo " + r.changed);
    } else if (kind === "svrl") {
      const r = TUN.setSvrl(buf, parseFloat(op.rpm));
      log.push("svrl " + r.rpm);
    } else if (kind === "deepidle") {
      const r = TUN.deepIdle(buf, maps, op.rpm || 1000, op.iq == null ? 15 : op.iq);
      log.push("deepidle " + r.cells);
    } else if (kind === "flutter") {
      const r = TUN.vntFlutter(buf, maps, op.rpmMin == null ? 1150 : op.rpmMin, op.rpmMax == null ? 3507 : op.rpmMax);
      log.push("flutter " + r.cells);
    } else if (kind === "airmass") {
      const r = TUN.scaleAirMass(buf, maps, parseFloat(op.percent));
      log.push("airmass " + r.changed);
    } else if (kind === "ckdelete") {
      const r = MM.ckVerifySet(buf, true);
      log.push("ckverify " + r.changed);
    } else if (kind === "idlevnt") {
      const r = TUN.idleVnt(buf, maps, op);
      log.push("idlevnt " + r.cells);
    } else throw new Error("unknown op " + kind);
  }
  return log;
}

function cmdGhost(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: ghost <in> <out> [--duo] [--bits 0xC36E,0xC374]");
  const buf = load(inP), lay = MM.derive(buf);
  const duo = args.duo === true || args["with-multimap"] === true;
  let bits = null;
  if (args.bits) bits = String(args.bits).split(",").map(x => parseInt(x.trim(), 16)).filter(Number.isFinite);
  const r = MM.install(buf, lay, duo ? { profile: "duo", triggerBits: bits, replace: true } : { profile: "ghost" });
  console.log(duo ? "multimap + ghost installed: stub " + hex(r.stubOff + MM.FLASH_BASE) + " — clutch+SET switching, DPP 0x34 alternation below 1500 rpm"
                 : "ghost cam installed: stub " + hex(r.stubOff + MM.FLASH_BASE) + " — alternates DPP 0x34/0x3C below 1500 rpm");
  writeOut(outP, buf);
}

function cmdProbe(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: probe <in> <out>");
  const buf = load(inP), lay = MM.derive(buf);
  const r = MM.installProbe(buf, lay);
  console.log("probe installed: stub " + hex(r.stubOff + MM.FLASH_BASE) + ", CALLS at " + hex(r.hookOff + MM.FLASH_BASE));
  console.log("flash it, press clutch / SET, read tacho: address = 0xC340 + rpm/100 - 1");
  writeOut(outP, buf);
}

function cmdAudit(args) {
  const dir = args._[0] || fail("usage: audit <dir> [--csv out.csv]");
  const files = fs.readdirSync(dir).filter(f => {
    try { const p = path.join(dir, f); return fs.statSync(p).isFile() && fs.statSync(p).size === MM.IMAGE_SIZE; } catch (e) { return false; }
  });
  const rows = [];
  let ok = 0, stale = 0, staleOff = 0, incomplete = 0;
  for (const f of files) {
    const buf = load(path.join(dir, f));
    let lay;
    try { lay = MM.derive(buf); } catch (e) { incomplete++; rows.push([f, "incomplete", "-", "-", "-"]); continue; }
    if (!lay.complete) { incomplete++; rows.push([f, "incomplete", lay.source || "-", "-", "-"]); continue; }
    const bad = MM.verify(buf, lay).length;
    const ck = MM.ckVerifyHits(buf);
    const off = ck.some(x => x.state === "deleted");
    if (bad === 0) { ok++; rows.push([f, "ok", lay.source, String(lay.blocks.length), ck.map(x => x.state).join("|") || "none"]); }
    else {
      stale++; if (off) staleOff++;
      rows.push([f, off ? "stale-checksum-off" : "stale", lay.source, String(lay.blocks.length), bad + "/" + lay.blocks.length]);
    }
  }
  console.log("files      : " + files.length);
  console.log("checksums ok: " + ok);
  console.log("stale      : " + stale + "  (" + staleOff + " with boot verify already deleted)");
  console.log("incomplete : " + incomplete);
  if (args.csv) {
    fs.writeFileSync(args.csv, "file,status,layout,blocks,detail\n" + rows.map(r => r.join(",")).join("\n"));
    console.log("csv        : " + path.resolve(args.csv));
  }
  return 0;
}

function cmdTriggers(args) {
  const p = args._[0] || fail("usage: triggers <bin> [--json]");
  const buf = load(p), lay = MM.derive(buf);
  const t = MM.triggersOf(buf, lay);
  if (!t) { console.log("no multimap/probe stub installed"); return 0; }
  const bits = t.bits ? t.bits.map(x => "0x" + x.toString(16).toUpperCase()) : null;
  if (args.json) { console.log(JSON.stringify({ profile: t.profile, bits: bits, ee: t.ee, stubOff: t.stubOff }, null, 1)); return 0; }
  console.log("profile    : " + t.profile);
  console.log("trigger    : " + (bits ? bits.join(", ") : "none (probe/ghost)"));
  console.log("ee_write   : " + (t.ee ? "0x" + t.ee.toString(16).toUpperCase() : "not patched"));
  console.log("stub       : file 0x" + t.stubOff.toString(16).toUpperCase());
  return 0;
}

function cmdEdc16(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: edc16 <in> <out>");
  const buf = load(inP);
  const regs = MM.e16Regions(buf);
  if (!regs.length) fail("no EDC16 checksum descriptors found");
  const before = MM.e16Verify(buf).length;
  const n = MM.e16Reseal(buf);
  console.log("EDC16: " + regs.length + " region(s), " + before + " bad, " + n + " corrected");
  writeOut(outP, buf);
}

function cmdBatch(args) {
  const dir = args._[0], outDir = args._[1];
  if (!dir || !outDir) fail("usage: batch <dir> <outdir> --plan plan.json | --stage1 --engine ATD [--preset stage2] [--immo off] [--svrl 4800]");
  const ops = [];
  if (args.plan) ops.push(...JSON.parse(fs.readFileSync(args.plan, "utf8")).ops);
  else {
    if (args.stage1) ops.push({ op: "stage1", engine: args.engine, preset: args.preset || "stage1" });
    if (args.immo) ops.push({ op: "immo", value: args.immo });
    if (args.svrl) ops.push({ op: "svrl", rpm: args.svrl });
    if (args.deepidle) ops.push({ op: "deepidle" });
    if (args.flutter) ops.push({ op: "flutter" });
    if (args.airmass) ops.push({ op: "airmass", percent: args.airmass });
    if (args.ckdelete) ops.push({ op: "ckdelete" });
  }
  if (!ops.length) fail("no operations requested");
  fs.mkdirSync(outDir, { recursive: true });
  let ok = 0, skip = 0;
  for (const f of fs.readdirSync(dir)) {
    const p2 = path.join(dir, f);
    if (!fs.statSync(p2).isFile() || !/\.bin$/i.test(f)) continue;
    const buf = new Uint8Array(fs.readFileSync(p2));
    if (buf.length !== MM.IMAGE_SIZE) { skip++; continue; }
    try {
      const done = applyOps(buf, ops);
      reseal(buf);
      fs.writeFileSync(path.join(outDir, f), Buffer.from(buf));
      ok++;
      console.log(f + " -> " + done.join(", "));
    } catch (e) { skip++; console.error(f + " skipped: " + e.message); }
  }
  console.log("batch: " + ok + " written, " + skip + " skipped");
}

function cmdInstall(args) {
  const inP = args._[0], outP = args._[1];
  if (!inP || !outP) fail("usage: install <in> <out> [--no-gauge] [--clone stock]");
  const buf = load(inP);
  const lay = MM.derive(buf);
  if (!lay.complete) fail("checksum layout incomplete");
  if (args.clone && args.clone !== true) {
    const src = String(args.clone) === "stock" ? 0x3C : parseInt(args.clone, 0);
    const r = MM.clone(buf, src, [0x34, 0x38].filter(d => d !== src), true);
    r.forEach(l => console.log(l));
  }
  let instOpts;
  if (args.trigger === "brake") {
    const bb = args["brake-bits"] ? String(args["brake-bits"]).split(",").map(x => parseInt(x.trim(), 16)) : null;
    instOpts = { profile: "brake", brakeBits: bb && bb.length === 2 && bb.every(isFinite) ? bb : null,
      throttleLimit: args.throttle != null ? parseFloat(args.throttle) : 10000 };
  }
  else if (args.trigger === "clutchset") instOpts = { profile: "clutchset" };
  else {
    instOpts = { gauge: args["no-gauge"] !== true };
    if (args["trigger-bits"]) {
      const bb = String(args["trigger-bits"]).split(",").map(x => parseInt(x.trim(), 16));
      if (bb.length === 2 && bb.every(isFinite)) instOpts.triggerBits = bb;
    }
  }
  const res = MM.install(buf, lay, instOpts);
  if (args["no-reseal"] !== true) reseal(buf);
  console.log("stub " + hex(res.stubOff + MM.FLASH_BASE) + ", CALLS at " + hex(res.hookOff + MM.FLASH_BASE) + ", trigger " + res.profile);
  writeOut(outP, buf);
}

function main() {
  const argv = process.argv.slice(2);
  const cmd = argv.shift();
  const args = parseArgs(argv);
  switch (cmd) {
    case "info": return cmdInfo(args);
    case "maps": return cmdMaps(args);
    case "stage1": return cmdStage1(args);
    case "dtc": return cmdDtc(args);
    case "dtc-disable": return cmdDtcDisable(args);
    case "immo": return cmdImmo(args);
    case "ckverify": return cmdCkverify(args);
    case "verify": return cmdVerify(args);
    case "airmass": return cmdAirmass(args);
    case "sync": return cmdSync(args);
    case "axisscale": return cmdAxisScale(args);
    case "deepidle": return cmdDeepIdle(args);
    case "flutter": return cmdFlutter(args);
    case "idlevnt": return cmdIdleVnt(args);
    case "svrl": return cmdSvrl(args);
    case "index": return cmdIndex(args);
    case "probe": return cmdProbe(args);
    case "ghost": return cmdGhost(args);
    case "audit": return cmdAudit(args);
    case "edc16": return cmdEdc16(args);
    case "triggers": return cmdTriggers(args);
    case "batch": return cmdBatch(args);
    case "install": return cmdInstall(args);
    default:
      console.log("commands: info maps stage1 dtc dtc-disable immo ckverify verify airmass sync axisscale deepidle flutter idlevnt svrl probe ghost batch audit triggers edc16 index install");
      process.exit(cmd ? 1 : 0);
  }
}
main();
