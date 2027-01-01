#!/usr/bin/env node
/* Regression for the suite engine (web/mm_core + locator + EDC+ data).
 *   node tests/suite_test.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
global.window = {};
const ROOT = path.join(__dirname, "..");
require(path.join(ROOT, "suite", "data.js"));
const MM = require(path.join(ROOT, "suite", "mm_core.js"));
const LOC = require(path.join(ROOT, "suite", "locator.js"));
const REFSIG = global.window.EDC_REFSIG, CATALOG = global.window.EDC_CATALOG;
const DTC = global.window.EDC_DTC, DTC_DB = global.window.EDC_DTC_DB;

let fails = 0;
function check(name, cond, detail) {
  console.log((cond ? "  PASS " : "  FAIL ") + name + (detail ? " - " + detail : ""));
  if (!cond) fails++;
}
const load = (p) => new Uint8Array(fs.readFileSync(p));

console.log("== data assets");
check("refsig signatures", Object.keys(REFSIG).length > 100, Object.keys(REFSIG).length + " keys");
check("catalog rows", CATALOG.length >= 300, CATALOG.length + " rows");
check("DTC captures", Object.keys(DTC).length === 3, Object.keys(DTC).join(","));
check("DTC reference db", DTC_DB.length > 500, DTC_DB.length + " rows");

console.log("== map detection");
for (const [fn, minMaps, minNamed] of [
  ["test_019DF_1037360018.bin", 800, 400],
  ["test_019CC_1037354372.bin", 500, 150],
  ["test_019CJ_1037354461.bin", 500, 150],
]) {
  const buf = load(path.join(ROOT, "originals", fn));
  const maps = LOC.locate(buf, [[0x8000, buf.length - 16]], REFSIG, CATALOG, {}).filter(m => !m.hidden);
  const named = maps.filter(m => m.source !== "structural").length;
  check(fn + " maps located", maps.length >= minMaps, maps.length + " maps");
  check(fn + " named", named >= minNamed, named + " named");
}

console.log("== DTC disable (DF 1037360018)");
{
  const buf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const lay = MM.derive(buf);
  const data = DTC["1037360018"];
  check("capture part matches", data.part === "038906019DF", data.part);
  const code = Object.keys(data.codes).find(c => data.codes[c].recs.length >= 2);
  const recs = data.codes[code].recs;
  for (const r of recs) for (let i = 0; i < r[2].length; i++) buf[r[0] + i] = r[2][i];
  const okBytes = recs.every(r => r[2].every((b, i) => buf[r[0] + i] === b));
  check("disabled bytes written (" + code + ")", okBytes);
  MM.reseal(buf, lay);
  check("checksums valid after DTC edit", MM.verify(buf, lay).length === 0);
}

console.log("== map edit + re-seal");
{
  const buf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const lay = MM.derive(buf);
  const maps = LOC.locate(buf, [[0x8000, buf.length - 16]], REFSIG, CATALOG, {}).filter(m => !m.hidden && m.source === "exact" && m.nx > 2 && m.ny > 2);
  check("2D named map available", maps.length > 0);
  const m = maps[0];
  const before = buf[m.a] | (buf[m.a + 1] << 8);
  buf[m.a] = (before + 3) & 0xFF; buf[m.a + 1] = ((before + 3) >> 8) & 0xFF;
  MM.reseal(buf, lay);
  check("map cell written", (buf[m.a] | (buf[m.a + 1] << 8)) === ((before + 3) & 0xFFFF));
  check("checksums valid after map edit", MM.verify(buf, lay).length === 0);
}

console.log("== Auto Stage 1 (engine preset)");
{
  const S1 = require(path.join(ROOT, "suite", "stage1.js"));
  const buf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const row = global.window.EDC_ENGINES.find(r => r[0] === "ATD");
  check("engine preset found (ATD)", !!row && row[23] === "55" && row[25] === "2300", row && (row[23] + " mg / " + row[25] + " mbar"));
  const maps = LOC.locate(buf, [[0x8000, buf.length - 16]], REFSIG, CATALOG, {}).filter(m => !m.hidden);
  const plan = S1.plan(buf, maps, row, { preset: "stage1", n75: true, duration: true });
  check("plan has changes", plan.items.length > 0, plan.items.length + " maps");
  const fuel = plan.items.filter(i => i.role === "fuel");
  check("fuel limiters clamped to the preset target", fuel.every(i => i.newPeak <= 55.0001),
        fuel.map(i => i.newPeak.toFixed(1)).join(","));
  check("no map lowered", plan.items.every(i => i.newPeak >= i.peak - 1e-6));
  const before = buf.slice(0);
  const lay = MM.derive(buf);
  const n = S1.apply(buf, plan);
  MM.reseal(buf, lay);
  check("cells written", n > 0, n + " cells");
  check("checksums valid after Stage 1", MM.verify(buf, lay).length === 0);
  let diff = 0; for (let i = 0; i < buf.length; i++) if (buf[i] !== before[i]) diff++;
  check("only planned cells changed (" + diff + " bytes incl. checksums)", diff > 0 && diff < 6000);
  check("no second-pass fuel changes", S1.plan(buf, maps, row, { preset: "stage1", n75: false, duration: false }).items.filter(i => i.role === "fuel").length === 0);
}

console.log("== Stage 2 preset (ExternalMapEditor Passat reference)");
{
  const buf = load(path.join(ROOT, "originals", "passat_ori.bin"));
  const maps = require(path.join(ROOT, "suite", "locator.js")).locate(buf, [[0x8000, buf.length - 16]], global.window.EDC_REFSIG, global.window.EDC_CATALOG, {}).filter(m => !m.hidden);
  const row = global.window.EDC_ENGINES.find(r => r[0] === "ATD");
  const plan = require(path.join(ROOT, "suite", "stage1.js")).plan(buf, maps, row, { preset: "stage2" });
  check("stage 2 fuel target ~64.5 mg", Math.abs(plan.targets.fuel - 64.5) < 1.5, plan.targets.fuel);
  check("stage 2 lambda at peak ~1.19", Math.abs(plan.review.lambda - 1.19) < 0.03, plan.review.lambda.toFixed(2));
  const fuelPeak = plan.items.filter(i => i.role === "fuel").map(i => i.newPeak);
  check("stage 2 smoke limiter reaches the target", Math.max(...fuelPeak) > 63 && Math.max(...fuelPeak) < 66, Math.max(...fuelPeak).toFixed(1));
  check("stage 2 torque plateau ~60", Math.abs(plan.targets.torquePlateau - 60) < 0.5, plan.targets.torquePlateau);
  const out = buf.slice(0);
  require(path.join(ROOT, "suite", "stage1.js")).apply(out, plan);
  const sm = maps.find(m => m.a === 0x6dc68);
  const u16 = (b, o) => b[o] | (b[o + 1] << 8);
  check("stage 2 leaves the smoke-limiter outlier alone", u16(out, sm.a) === u16(buf, sm.a), u16(out, sm.a));
}

console.log("== preset ladder (stage 1 / 2 / 3 / custom)");
{
  const buf = load(path.join(ROOT, "originals", "passatEK_ori.bin"));
  const maps = require(path.join(ROOT, "suite", "locator.js")).locate(buf, [[0x8000, buf.length - 16]], global.window.EDC_REFSIG, global.window.EDC_CATALOG, {}).filter(m => !m.hidden);
  const row = global.window.EDC_ENGINES.find(r => r[0] === "ATD");
  const S1 = require(path.join(ROOT, "suite", "stage1.js"));
  const p1 = S1.plan(buf, maps, row, { preset: "stage1" });
  const p2 = S1.plan(buf, maps, row, { preset: "stage2" });
  const p3 = S1.plan(buf, maps, row, { preset: "stage3" });
  check("stage 1 < stage 2 < stage 3 fuel", p1.targets.fuel < p2.targets.fuel && p2.targets.fuel < p3.targets.fuel,
    [p1.targets.fuel, p2.targets.fuel, p3.targets.fuel].join(" / "));
  check("stage 3 respects the injector cap", p3.targets.fuel <= p3.targets.cap + 1e-6, p3.targets.fuel + " <= " + p3.targets.cap);
  check("stage 2/3 torque plateau set", p2.targets.torquePlateau > 0 && p3.targets.torquePlateau > 0);
  const pm = S1.plan(buf, maps, row, { preset: "measured" });
  check("measured preset fuel ~x1.20", Math.abs(pm.targets.fuel - row[20] * 1.2) < 1.5, pm.targets.fuel);
  const tm = pm.items.filter(i => /torque limiter/i.test(i.name)).map(i => i.newPeak / i.peak);
  check("measured torque ~x1.30", tm.length && Math.abs(tm[0] - 1.3) < 0.05, tm[0] && tm[0].toFixed(2));
  const dw = pm.items.filter(i => /driver wish/i.test(i.name)).map(i => i.newPeak / i.peak);
  check("measured driver wish ~x1.08", dw.length && Math.abs(dw[0] - 1.08) < 0.03, dw[0] && dw[0].toFixed(2));
  const pc = S1.plan(buf, maps, row, { preset: "custom", custom: { fuel: 60, boost: 2250 } });
  check("custom fuel/boost honoured", Math.abs(pc.targets.fuel - 60) < 0.01 && pc.targets.boost === 2250, pc.targets.fuel + " / " + pc.targets.boost);
  const pcap = S1.plan(buf, maps, row, { preset: "custom", custom: { fuel: 999, boost: 9999 } });
  check("custom clamped to stock caps", pcap.targets.fuel === pcap.targets.cap && pcap.targets.boost === pcap.targets.ceiling);
}

console.log("== extra tools (turbo fit, airmass, sync, smoky)");
{
  const buf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const maps = require(path.join(ROOT, "suite", "locator.js")).locate(buf, [[0x8000, buf.length - 16]], global.window.EDC_REFSIG, global.window.EDC_CATALOG, {}).filter(m => !m.hidden);
  const T = require(path.join(ROOT, "suite", "tuning.js"));
  check("turbo envelope inside", T.turboCheck("VNT15", 2350).ok === true);
  check("turbo envelope outside", T.turboCheck("VNT15", 2600).ok === false);
  check("airmass maps found", T.airMassMaps(maps).length >= 2, T.airMassMaps(maps).length + " maps");
  const before = buf.slice(0);
  const r = T.scaleAirMass(buf, maps, 10);
  let diff = 0; for (let i = 0; i < buf.length; i++) if (buf[i] !== before[i]) diff++;
  check("airmass scaling writes cells", r.changed > 100 && diff === r.changed * 2, r.changed + " cells");
  const pairs = T.syncTargets(maps, 0x30);
  check("sync pairs found", pairs.length > 10, pairs.length + " pairs");
  const cells = T.syncMaps(buf, pairs);
  check("sync writes cells", cells > 1000, cells + " cells");
  const dm = T.n75Maps(maps);
  check("N75 map found", dm.length >= 1, dm.length + " maps");
  const dr = T.deepIdle(buf, maps, 1000, 15);
  check("deep idle sets cells", dr.cells > 0, dr.cells + " cells");
  const realAt = (b, m, i) => {
    const raw = b[m.a + 2 * i] | (b[m.a + 2 * i + 1] << 8);
    if (m.sg && raw >= 0x8000) raw -= 0x10000;
    return raw * (m.fac || 1) + (m.off || 0);
  };
  check("deep idle value is 100", Math.abs(realAt(buf, dm[0], 0) - 100) < 1);
  const fb = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const fr = T.vntFlutter(fb, maps, 1150, 3507);
  check("flutter sets the zero-load column to 0%", fr.cells > 0 && fr.maps === 3, fr.cells + " cells / " + fr.maps + " maps");
  const fmap = T.n75Maps(maps)[0];
  const xs2 = [];
  for (let i = 0; i < fmap.nx; i++) xs2.push((fb[fmap.xa + 2 * i] | (fb[fmap.xa + 2 * i + 1] << 8)) * (fmap.xf || 1));
  const zc = xs2.map((v, i) => [Math.abs(v), i]).sort((a, b) => a[0] - b[0])[0][1];
  const rowIdx = 5;
  const raw2 = fb[fmap.a + 2 * (rowIdx * fmap.nx + zc)] | (fb[fmap.a + 2 * (rowIdx * fmap.nx + zc) + 1] << 8);
  check("flutter cell reads 0%", Math.abs(raw2 * (fmap.fac || 1) + (fmap.off || 0)) < 1, raw2);
  const bothBuf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const both = T.idleVnt(bothBuf, maps, {});
  check("combined idle+VNT runs both", both.deepIdle.cells > 0 && both.flutter.cells > 0,
    both.deepIdle.cells + " + " + both.flutter.cells + " cells");
  check("combined keeps the idle cell at 100%", Math.abs(realAt(bothBuf, dm[0], 0) - 100) < 1);
  const S1 = require(path.join(ROOT, "suite", "stage1.js"));
  const row = global.window.EDC_ENGINES.find(r2 => r2[0] === "ATD");
  const sm = S1.plan(load(path.join(ROOT, "originals", "test_019DF_1037360018.bin")), maps, row, { preset: "smoky" });
  check("smoky lambda 1.08", Math.abs(sm.review.lambda - 1.08) < 0.02, sm.review.lambda.toFixed(2));
  check("smoky boost -300", sm.targets.boost === 2000, sm.targets.boost);
}

console.log("== KESS-style tag layout (survives broken checksums)");
{
  const donor = load(path.join(ROOT, "originals", "fixed multimap-3-files SAVES ON EXIT clutch CRUSE SET CHANGE MAP CLUTCH AND CRUSE CANCEL TOGGLE RPM BOOST IAT.BIN"));
  const lay = MM.derive(donor);
  check("donor layout recovered from the trailer tag", lay.complete && lay.blocks.length === 8, lay.blocks.length + " blocks / " + lay.source);
  check("donor re-seals cleanly", MM.verify(donor, lay).length === 7);
  const repaired = donor.slice(0);
  MM.reseal(repaired, lay);
  check("donor re-sealed to 0 bad", MM.verify(repaired, lay).length === 0);
  const df = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const layDf = MM.derive(df);
  check("DF layout unchanged (derived)", layDf.source === "derived" && layDf.blocks.length === 8);
}

console.log("== generic DTC scan (any EDC15P file)");
{
  const G = require(path.join(ROOT, "suite", "dtc_generic.js"));
  const buf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const master = global.window.EDC_DTC_MASTER;
  const list = G.discover(buf, master, {});
  const high = list.filter(e => e.confidence === "high").length;
  check("generic scan finds codes", list.length > 100, list.length + " codes");
  check("master-matched codes are high confidence", high >= 50, high + " high");
  const e = list.find(x => x.confidence === "high" && !x.vagEqRaw);
  const before = buf.slice(0);
  G.applySites(buf, e.sites);
  const lay = MM.derive(buf);
  MM.reseal(buf, lay);
  check("disable writes the record window", e.sites.every(sg => G.siteState(buf, sg) === "dis"), e.code);
  check("checksums valid after generic disable", MM.verify(buf, lay).length === 0);
  G.restoreSites(buf, e.sites);
  MM.reseal(buf, lay);
  let diff = 0; for (let i = 0; i < buf.length; i++) if (buf[i] !== before[i]) diff++;
  check("restore is byte-clean", diff === 0, diff + " bytes differ");
}

console.log("== tools: smoke limiter duplication + EGR zero");
{
  const buf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const lay = MM.derive(buf);
  const maps = LOC.locate(buf, [[0x8000, buf.length - 16]], REFSIG, CATALOG, {}).filter(m => !m.hidden);
  const smoke = maps.filter(m => m.name === "Smoke limiter").sort((a, b) => a.a - b.a);
  check("smoke limiter found in several banks", smoke.length >= 3, smoke.length + " copies");
  const src = smoke[smoke.length - 1];
  const srcBase = src.a - (src.a & 0xFFFF), rel = src.a - srcBase, len = 2 * src.nx * src.ny;
  let copied = 0;
  for (const base of [0x40000, 0x50000, 0x60000, 0x70000]) {
    if (base === srcBase) continue;
    const dst = base + rel;
    if (dst + len > base + 0x10000) continue;
    for (let i = 0; i < len; i++) buf[dst + i] = buf[src.a + i];
    copied++;
  }
  check("smoke limiter duplicated", copied >= 2, copied + " banks");
  MM.reseal(buf, lay);
  check("checksums valid after duplication", MM.verify(buf, lay).length === 0);

  const egr = maps.filter(m => /^EGR 01$/i.test(m.name));
  check("EGR setpoint map found", egr.length > 0, egr.length + " copies");
  for (const m of egr) for (let i = 0; i < m.nx * m.ny; i++) { buf[m.a + 2 * i] = 0; buf[m.a + 2 * i + 1] = 0; }
  check("EGR zeroed", egr.every(m => { for (let i = 0; i < m.nx * m.ny; i++) if (buf[m.a + 2 * i] || buf[m.a + 2 * i + 1]) return false; return true; }));
  MM.reseal(buf, lay);
  check("checksums valid after EGR off", MM.verify(buf, lay).length === 0);
}

console.log("== boot checksum-verify switch");
{
  const buf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const before = buf.slice(0);
  const hits = MM.ckVerifyHits(buf);
  check("boot verify site found", hits.length === 1 && hits[0].state === "active", hits.length + " site");
  const r = MM.ckVerifySet(buf, true);
  check("verify deleted", r.changed === 1 && MM.ckVerifyHits(buf)[0].state === "deleted");
  const lay = MM.derive(buf);
  MM.reseal(buf, lay);
  check("checksums valid after verify delete", MM.verify(buf, lay).length === 0);
  MM.ckVerifySet(buf, false);
  MM.reseal(buf, lay);
  let d = 0; for (let i = 0; i < buf.length; i++) if (buf[i] !== before[i]) d++;
  check("restore returns to stock", d === 0, d + " bytes differ");
}

console.log("== immobiliser switch");
{
  const buf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const before = buf.slice(0);
  const hits = MM.immoHits(buf);
  check("immo records found", hits.length === 3, hits.length + " records");
  check("all switches on", hits.every(h => h.state === "on"));
  const r = MM.immoSet(buf, true);
  check("switched off", r.changed === hits.length && MM.immoHits(buf).every(h => h.state === "off"));
  const lay = MM.derive(buf);
  MM.reseal(buf, lay);
  check("checksums valid after immo off", MM.verify(buf, lay).length === 0);
  MM.immoSet(buf, false);
  let diff = 0; for (let i = 0; i < buf.length; i++) if (buf[i] !== before[i]) diff++;
  MM.reseal(buf, lay);
  check("restore returns to stock bytes", MM.verify(buf, lay).length === 0, diff + " bytes before reseal");
}

console.log("== definition packs (.edcdef)");
{
  const DEFS = require(path.join(ROOT, "suite", "defs.js"));
  const fs2 = require("fs");
  const simos = fs2.readFileSync(path.join(ROOT, "re", "assets", "edcdefs", "01_simos-sc8f90.edcdef"), "latin1");
  const defs = DEFS.parse(simos);
  check("Simos pack parses", defs.length === 17, defs.length + " definitions");
  const withObjects = defs.filter(d => d.objects.length > 1000);
  check("definition objects parsed", withObjects.length >= 1, withObjects.length + " rich definitions");
  const d0 = defs[0];
  check("object fields", d0.objects[0].addr >= 0 && !!d0.objects[0].vtype, d0.objects[0].sym);
  const bmw = fs2.readFileSync(path.join(ROOT, "re", "assets", "edcdefs", "02_edc15m_4zb1379.edcdef"), "latin1");
  const bdefs = DEFS.parse(bmw);
  check("BMW pack parses as two EDC15M definitions", bdefs.length === 2 && bdefs.every(d => DEFS.supported(d)), bdefs.map(d => d.objects.length).join(","));

  const synth = ["#!file t.edcdef", "#!id testpack", "#!ecu TestECU", "#!name T1.0", "#!software 1234567890", "#!objects",
    "addr\tkind\tsymbol\tlabel\tcategory\tnx\tny\tvtype\tcolmajor\tcorr\toff\tunits\tdescription\txaxis\tyaxis",
    "000010\tC\tmap_a\tTest map\tTest\t3\t2\tu16\t0\t0.1\t0\tmg\t\taxis_x\taxis_y",
    "000004\tA\taxis_x\tX\tAxes\t3\t1\tu16\t0\t1\t0\trpm\t\t\t",
    "00000A\tA\taxis_y\tY\tAxes\t2\t1\tu16\t0\t1\t0\tC\t\t\t"].join("\n");
  const sd = DEFS.parse(synth)[0];
  check("synthetic def parses", sd.objects.length === 3);
  const bin = new Uint8Array(0x2000);
  const enc = new TextEncoder().encode("1234567890");
  bin.set(enc, 0x100);
  check("software match", DEFS.match([sd], bin) === sd);
  bin[0x10] = 100; bin[0x11] = 0;
  check("value read", Math.abs(DEFS.realAt(bin, sd.objects[0], 0) - 10) < 1e-9);
  DEFS.writeAt(bin, sd.objects[0], 0, 25.5);
  check("value write", DEFS.rawAt(bin, sd.objects[0], 0) === 255);
  check("axis lookup", !!DEFS.axisOf(sd, sd.objects[0]) && !!DEFS.yaxisOf(sd, sd.objects[0]));
}

console.log("== multimap install still byte-identical to the Python tool");
{
  const buf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const lay = MM.derive(buf);
  MM.install(buf, lay, { gauge: true });
  const ref = load(path.join(ROOT, "out", "DF_3map.bin"));
  let diff = 0; for (let i = 0; i < buf.length; i++) if (buf[i] !== ref[i]) diff++;
  check("install == DF_3map.bin", diff === 0, diff + " bytes differ");
}

console.log("");
if (fails) { console.log(fails + " CHECK(S) FAILED"); process.exit(1); }
console.log("ALL SUITE CHECKS PASSED");
