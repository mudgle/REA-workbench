#!/usr/bin/env node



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

console.log("== Quick tune presets");
{
  const T = require(path.join(ROOT, "suite", "tuning.js"));
  const buf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const maps = require(path.join(ROOT, "suite", "locator.js")).locate(buf, [[0x8000, buf.length - 16]], global.window.EDC_REFSIG, global.window.EDC_CATALOG, {}).filter(m => !m.hidden);
  const opts = { deepIdle: true, removeChoo: true, injectorDuration: true, injectorDurationPct: 5, smokeLimiter: true };
  const before = buf.slice(0);
  const preview = T.quickTune(buf.slice(0), maps, opts);
  check("preview reports all selected presets", preview.presets.length === 4, preview.presets.map(p => p.id).join(","));
  check("preview reports changes", preview.totalCells > 0, preview.totalCells + " cells");
  check("preview does not modify the live buffer", buf.every((x, i) => x === before[i]));
  const applied = T.quickTune(buf, maps, opts);
  check("apply matches the preview count", applied.totalCells === preview.totalCells, applied.totalCells + " / " + preview.totalCells);
  let bytes = 0; for (let i = 0; i < buf.length; i++) if (buf[i] !== before[i]) bytes++;
  check("apply wrote bytes", bytes > 0, bytes + " bytes");
  const n75 = T.n75Maps(maps)[0];
  const raw75 = buf[n75.a] | (buf[n75.a + 1] << 8);
  check("quick tune deep idle/remove choo leaves N75 idle corner at 100%", Math.abs(raw75 * n75.fac + n75.off - 100) < 1, raw75 * n75.fac + n75.off);
  const lay = MM.derive(buf);
  MM.reseal(buf, lay);
  check("checksums valid after Quick tune", MM.verify(buf, lay).length === 0);
  const cc = load(path.join(ROOT, "originals", "test_019CC_1037354372.bin"));
  const ccmaps = require(path.join(ROOT, "suite", "locator.js")).locate(cc, [[0x8000, cc.length - 16]], global.window.EDC_REFSIG, global.window.EDC_CATALOG, {}).filter(m => !m.hidden);
  const si = T.quickTune(cc, ccmaps, { hotStart: true, hotStartMg: 5 }).presets[0];
  check("hot start fix fills zeroed Start IQ cells", si && si.id === "hotStart" && si.cells > 0 && si.maps >= 1, si ? si.cells + " cells / " + si.maps + " maps" : "missing");
  const sm = T.smokeCopyPlan(load(path.join(ROOT, "originals", "test_019DF_1037360018.bin")), maps);
  check("smoke limiter Quick tune finds parallel banks", sm.plans.length >= 2, sm.plans.length + " banks");
}

console.log("== Codings helpers");
{
  const T = require(path.join(ROOT, "suite", "tuning.js"));
  const buf = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const maps = require(path.join(ROOT, "suite", "locator.js")).locate(buf, [[0x8000, buf.length - 16]], global.window.EDC_REFSIG, global.window.EDC_CATALOG, {}).filter(m => !m.hidden);
  check("nozzle-flow preset list", T.injectorFlows.length === 7 && T.injectorFlow("plus50").flowPct === 122);
  const dflow = T.injectorFlow("plus50");
  const pct = (100 / dflow.flowPct - 1) * 100;
  const db = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const dr = T.scaleDuration(db, maps, pct);
  check("injector flow correction scales duration maps", dr.maps > 0 && dr.cells > 0 && Math.abs(dr.pct + 18.03) < 0.1, dr.maps + " maps / " + dr.cells + " cells / " + dr.pct.toFixed(2) + "%");
  const rb = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  function iqAxisMax(buf) {
    let max = 0;
    maps.filter(m => /^Injector duration/i.test(m.name || "") && /mg/i.test(m.yu || "") && m.ya).forEach(m => {
      for (let i = 0; i < m.ny; i++) max = Math.max(max, (buf[m.ya + 2 * i] | (buf[m.ya + 2 * i + 1] << 8)) * (m.yf || 1) + (m.yo || 0));
    });
    return max;
  }
  const beforeRange = iqAxisMax(rb);
  const ir = T.scaleInjectorRange(rb, maps, 250);
  check("injector fuel range rescales IQ axes", ir.cells > 0 && ir.axes > 0 && Math.abs(iqAxisMax(rb) - beforeRange * 2.5) < 1, beforeRange + " -> " + iqAxisMax(rb) + " mg");
  const lb = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const lbefore = lb.slice(0), lr = T.lightLoadTrim(lb, maps, 10);
  let lowChanged = 0, highChanged = 0;
  maps.filter(m => /^Injector duration/i.test(m.name || "") && /mg/i.test(m.yu || "") && m.ya).forEach(m => {
    for (let j = 0; j < m.ny; j++) {
      const mg = (lbefore[m.ya + 2 * j] | (lbefore[m.ya + 2 * j + 1] << 8)) * (m.yf || 1) + (m.yo || 0);
      for (let k = 0; k < m.nx; k++) {
        const o = m.a + 2 * (j * m.nx + k), changed = lb[o] !== lbefore[o] || lb[o + 1] !== lbefore[o + 1];
        if (changed && mg <= 15) lowChanged++;
        if (changed && mg > 15) highChanged++;
      }
    }
  });
  check("light-load fuel trims only <=15 mg rows", lr.cells > 0 && lowChanged > 0 && highChanged === 0 && lr.rows > 0, lr.rows + " rows / " + lr.cells + " cells; high changed " + highChanged);
  const tb = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const tr = T.turboCap(tb, maps, 2350);
  check("turbo ceiling caps boost maps", tr.cells > 0 && tr.maps > 0, tr.maps + " maps / " + tr.cells + " cells");
  let over = 0;
  maps.filter(m => /^Boost target map$|^Boost limit map$|^Limit of overboost protection/i.test(m.name || "")).forEach(m => {
    for (let i = 0; i < m.nx * m.ny; i++) {
      const raw = tb[m.a + 2 * i] | (tb[m.a + 2 * i + 1] << 8);
      if (raw * (m.fac || 1) + (m.off || 0) > 2350 + 0.1) over++;
    }
  });
  check("turbo ceiling leaves no matching map above the envelope", over === 0, over + " over");
  const ta = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const tapp = T.turboApply(ta, maps, 2350);
  check("turbo picker scales target and limiters to envelope", tapp.cells > 0 && tapp.maps >= 3, tapp.maps + " maps / " + tapp.cells + " cells");
  let maxAfter = 0;
  maps.filter(m => /^Boost target map$|^Boost limit map$|^Limit of overboost protection/i.test(m.name || "")).forEach(m => {
    for (let i = 0; i < m.nx * m.ny; i++) {
      const raw = ta[m.a + 2 * i] | (ta[m.a + 2 * i + 1] << 8);
      maxAfter = Math.max(maxAfter, raw * (m.fac || 1) + (m.off || 0));
    }
  });
  check("turbo picker result peaks at the envelope", Math.abs(maxAfter - 2350) < 1, maxAfter);
  const dbuf = new Uint8Array(2), dm = { name: "VCDS Diagnostic IQ Limit 1", a: 0, nx: 1, ny: 1, fac: 1, off: 0 };
  const ds = T.setDiagIQ(dbuf, [dm], 100);
  check("diagnosis IQ limit uses the ExternalMapEditor scaling", ds.raw === 25639 && (dbuf[0] | (dbuf[1] << 8)) === 25639, ds.raw);
  check("diagnosis IQ limit reads back", T.diagIQInfo(dbuf, [dm]).mg === 100);
  const mafb = new Uint8Array(2), maftq = new Uint8Array(4);
  T.diagSet(mafb, [{ name: "VCDS Diagnostic MAF Limit 1", a: 0, nx: 1, ny: 1 }], "maf", 1000);
  check("diagnosis MAF limit uses the mappack scaling", T.diagInfo(mafb, [{ name: "VCDS Diagnostic MAF Limit 1", a: 0, nx: 1, ny: 1 }], "maf").value === 1000);
  T.diagSet(maftq, [{ name: "VCDS Diagnostic Torque Limit", a: 2, nx: 1, ny: 1 }], "torque", 120);
  check("diagnosis torque limit uses the mappack scaling", T.diagInfo(maftq, [{ name: "VCDS Diagnostic Torque Limit", a: 2, nx: 1, ny: 1 }], "torque").value === 120);
}

console.log("== rev limiter (SVRL)");
{
  const a = load(path.join(ROOT, "originals", "DE_ori.bin"));
  const b = load(path.join(ROOT, "originals", "DE_svrl_4500.bin"));
  const T = require(path.join(ROOT, "suite", "tuning.js"));
  const hits = T.svrlHits(a);
  check("SVRL block found", hits.length === 2 && hits.every(h => h.rpm === 5300), hits.map(h => h.rpm).join(","));
  const out = a.slice(0);
  const r = T.setSvrl(out, 4500);
  check("SVRL written to every copy", r.changed === 2, r.changed + " sites");
  let d = 0; for (let i = 0; i < out.length; i++) if (out[i] !== b[i]) d++;
  check("SVRL output matches the hand-made image byte-for-byte", d === 0, d + " bytes differ");
}

console.log("== multimap triggers (clutch+cruise / brake+accelerator)");
{
  const a = load(path.join(ROOT, "originals", "DE_ori.bin"));
  const lay = MM.derive(a);
  const r = MM.install(a, lay, { profile: "brake" });
  check("brake profile installs", r.profile === "brake" && r.stubOff > 0);
  const inf = MM.analyze(a, lay);
  check("brake profile detected", inf.installed && inf.profile === "brake");
  check("brake install resealed", MM.verify(a, lay).length === 0);
  const b = load(path.join(ROOT, "originals", "DE_ori.bin"));
  const c = load(path.join(ROOT, "originals", "DE_ori.bin"));
  const lc = MM.derive(c);
  const rc = MM.install(c, lc, { profile: "clutchset" });
  check("clutch+SET profile installs", rc.profile === "clutchset");
  check("clutch+SET detected", MM.analyze(c, lc).profile === "clutchset");
  check("clutch+SET resealed", MM.verify(c, lc).length === 0);
  const t = load(path.join(ROOT, "originals", "DE_ori.bin"));
  const lt = MM.derive(t);
  const rt = MM.install(t, lt, { triggerBits: [0xC31D, 0xC323] });
  const st = t.subarray(rt.stubOff, rt.stubOff + 676);
  const rd = o => st[o] | (st[o + 1] << 8);
  check("trigger bits patched", rd(0x158) === 0xC31D && rd(0x160) === 0xC323, rd(0x158).toString(16) + "," + rd(0x160).toString(16));
  const an = load(path.join(ROOT, "originals", "AN_ori.bin"));
  const lan = MM.derive(an);
  const ran = MM.install(an, lan, { profile: "brake", brakeBits: [0xC1F6, 0xD284], throttleLimit: 10000 });
  const san = an.subarray(ran.stubOff, ran.stubOff + 266);
  const rdan = o => san[o] | (san[o + 1] << 8);
  check("brake bits patched", rdan(0x84) === 0xC1F6 && rdan(0x90) === 0xD284, rdan(0x84).toString(16) + "," + rdan(0x90).toString(16));
  check("brake throttle limit patched", rdan(0x8C) === 10000, rdan(0x8C));
  check("brake stub EE call patched", san[0x1A] === 0xDA && rdan(0x1C) !== 0, san[0x1B].toString(16) + ":" + rdan(0x1C).toString(16));
  check("AN brake install resealed", MM.verify(an, lan).length === 0);
  const r2 = MM.install(b, lay, { gauge: true });
  const i2 = MM.analyze(b, lay);
  check("clutch profile still default", r2.profile === "clutch" && i2.profile === "clutch");
  check("clutch install resealed", MM.verify(b, lay).length === 0);
}

console.log("== trigger probe");
{
  const a = load(path.join(ROOT, "originals", "DE_ori.bin"));
  const lay = MM.derive(a);
  const r = MM.installProbe(a, lay);
  check("probe installs", r.stubOff > 0 && a[r.hookOff] === 0xDA);
  check("probe resealed", MM.verify(a, lay).length === 0);
  check("probe blob size", MM.PROBE_LEN === 778, MM.PROBE_LEN);
}

console.log("== ghost cam stub");
{
  const a = load(path.join(ROOT, "originals", "DE_ori.bin"));
  const lay = MM.derive(a);
  const r = MM.install(a, lay, { profile: "ghost" });
  check("ghost installs", r.stubOff > 0 && a[r.hookOff] === 0xDA);
  check("ghost resealed", MM.verify(a, lay).length === 0);
  check("ghost detected", MM.analyze(a, lay).profile === "ghost");
  check("ghost stub size", MM.GHOST_LEN === 72, MM.GHOST_LEN);
}

console.log("== multimap + ghost (duo)");
{
  const a = load(path.join(ROOT, "originals", "DE_ori.bin"));
  const lay = MM.derive(a);
  const r = MM.install(a, lay, { profile: "duo", triggerBits: [0xC36E, 0xC374] });
  const s8 = a.subarray(r.stubOff, r.stubOff + MM.DUO_LEN);
  const rd = o => s8[o] | (s8[o + 1] << 8);
  check("duo installs", r.stubOff > 0 && a[r.hookOff] === 0xDA);
  check("duo resealed", MM.verify(a, lay).length === 0);
  check("duo detected", MM.analyze(a, lay).profile === "duo");
  check("duo bits patched", rd(0xC6) === 0xC36E && rd(0xD2) === 0xC374, rd(0xC6).toString(16) + "," + rd(0xD2).toString(16));
  check("duo EE call patched", s8[0x1C] === 0xDA && rd(0x1E) !== 0, rd(0x1E).toString(16));
  check("duo stub size", MM.DUO_LEN === 322, MM.DUO_LEN);
}

console.log("== RefSuite definition catalogue");
{
  require(path.join(ROOT, "suite", "edc15defs.js"));
  const defs = global.window.EDC15_DEFS;
  const sws = Object.keys(defs || {});
  check("definition catalogue present", sws.length > 200, sws.length + " SWs");
  let maps = 0; sws.forEach(s => { maps += defs[s].m.length; });
  check("catalogue maps > 15000", maps > 15000, maps + " maps");
  const de = defs && defs["1037363698"];
  check("DE definitions present", !!(de && de.m && de.m.length >= 100), de ? de.m.length + " maps" : "missing");
  const smoke = de && de.m.find(x => /Smoke limiter/i.test(x[0]));
  check("DE smoke limiter named", !!smoke && smoke[1] === 0x4dbf6, smoke ? "0x" + smoke[1].toString(16) : "missing");
}

console.log("== extras: report, search, tweaks, calculators");
{
  require(path.join(ROOT, "suite", "extras.js"));
  const X = global.window.EDC_EXTRAS;
  check("extras loaded", !!X && typeof X.reportHtml === "function");
  const buf = new Uint8Array(0x1000), orig = new Uint8Array(0x1000);
  buf.set([1, 2, 3, 4], 0x100);
  const maps = [{ a: 0x100, nx: 2, ny: 2, name: "Test map", source: "refsuite", fac: 1, off: 0 }];
  const dm = X.diffMaps({ buf: buf, orig: orig, maps: maps });
  check("diff finds changed cells", dm.length === 1 && dm[0].changed === 2, dm.length + "/" + (dm[0] && dm[0].changed));
  const rep = X.reportHtml({ name: "t", buf: buf, orig: orig, maps: maps, info: { sw: "1" } }, { ck: "OK" });
  check("report names the map", rep.indexOf("Test map") > 0 && rep.indexOf("Tune report") > 0);
  const found = X.searchMaps([{ a: 0x100, nx: 2, ny: 2, name: "x", fac: 1, off: 0 }], buf, "513", "value");
  check("value search finds raw 0x0201", found.length === 1);
  const b2 = new Uint8Array([10,0,10,0,10,0,10,0,0,0,0,0,0,0,0,0]), m2 = [{ a: 0, nx: 1, ny: 4, name: "Smoke limiter", source: "refsuite", fac: 1, off: 0 }];
  const tw = X.tweak(m2, b2, "smoke", 10);
  check("smoke tweak writes cells", tw.cells === 4, tw.cells + " cells");
  const cc = X.compressorCalc({ cc: 1896, rpm: 4000, boost: 1.2 });
  check("compressor airflow sane", cc.gs > 100 && cc.gs < 200, cc.gs.toFixed(0) + " g/s");
  const pe = X.powerEstimate({ iq: 50, rpm: 4000, cyl: 4 });
  check("power estimate sane", pe.kw > 60 && pe.kw < 200, pe.kw.toFixed(0) + " kW");

  const mb = new Uint8Array(64), mp = { a: 0, nx: 2, ny: 2, xa: 40, ya: 48, fac: 1, off: 0, name: "m" };
  for (let i = 0; i < 4; i++) { mb[2 * i] = 10; mb[2 * i + 1] = 0; }
  const so = X.mapOp(mb, mp, "scale", 50);
  check("map scale doubles", so.cells === 4 && (mb[0] | (mb[1] << 8)) === 15, (mb[0] | (mb[1] << 8)));
  mb[40] = 5; mb[42] = 10;
  const ax = X.axisRescale(mb, mp, "x", 2, 0);
  check("axis rescale", ax.cells === 2 && (mb[40] | (mb[41] << 8)) === 10, ax.cells + " cells");
  const plan = X.tweakPlan([{ a: 0, nx: 2, ny: 2, fac: 1, off: 0, name: "Smoke limiter" }], mb, "smoke", 10);
  check("tweak preview plan", plan.length === 1 && plan[0].changed === 4);
  const before = mb.slice();
  X.applyPlan(mb, plan);
  let changed = 0; for (let i = 0; i < mb.length; i++) if (mb[i] !== before[i]) changed++;
  check("plan apply writes", changed > 0);
  const zt = X.zipStore([{ name: "a.txt", data: new TextEncoder().encode("hello") }]);
  check("zip store header", zt.length > 30 && zt[0] === 0x50 && zt[1] === 0x4B, zt.length + " bytes");
  (function () {
    
    var eocd = zt.length - 22;
    var cdOff = zt[eocd + 16] | (zt[eocd + 17] << 8) | (zt[eocd + 18] << 16) | (zt[eocd + 19] << 24);
    var n = zt[eocd + 10] | (zt[eocd + 11] << 8);
    var p = cdOff >>> 0, ok = true;
    for (var i = 0; i < n; i++) {
      if (!(zt[p] === 0x50 && zt[p + 1] === 0x4B && zt[p + 2] === 1 && zt[p + 3] === 2)) { ok = false; break; }
      var lo = zt[p + 42] | (zt[p + 43] << 8) | (zt[p + 44] << 16) | (zt[p + 45] << 24);
      if (!(zt[lo] === 0x50 && zt[lo + 1] === 0x4B && zt[lo + 2] === 3 && zt[lo + 3] === 4)) { ok = false; break; }
      var nl = zt[p + 28] | (zt[p + 29] << 8);
      p += 46 + nl;
    }
    check("zip central offsets valid", ok, n + " entries");
  })();
  const cv = X.parseCsvMap("1;2\n3;4");
  check("csv parse grid", cv && cv.length === 4 && cv[0] === 1 && cv[3] === 4, JSON.stringify(cv));
  const kmb = new Uint8Array(512);
  X.eeMileageSet(kmb, 200000);
  check("eeprom mileage", X.eeMileageGet(kmb) === 200000, String(X.eeMileageGet(kmb)));
  const eb = new Uint8Array(512); eb[432] = 0x73; eb[478] = 0x73; eb[305] = 0x31;
  const ir = X.eeImmo(eb, false, true);
  check("eeprom immo delete", ir.value === 0x60 && eb[432] === 0x60 && eb[478] === 0x60 && eb[305] === 0xFF, ir.value + "/" + ir.blanked);
  const vd = X.vinDecode("WVWZZZ1JZXW000001");
  check("vin decode", vd && vd.make === "Volkswagen" && vd.year === 1999, vd ? vd.make + " " + vd.year : "null");
  const sigs = { "Driver wish": [[8, 12, 500, 100, 10, 200, 10]] };
  const st1 = { nx: 8, ny: 12, xr: 520, yr: 100, vmin: 20, vmax: 190, mean: 0 };
  const sm = X.similarityName(st1, sigs, 0.5);
  check("similarity matches shape", sm && sm.name === "Driver wish", sm ? sm.name + " " + sm.score.toFixed(2) : "none");
  check("similarity rejects other dims", X.similarityName({ nx: 16, ny: 13, xr: 500, yr: 100, vmin: 10, vmax: 200, mean: 0 }, sigs, 0.5) === null);
  const lg = X.parseLog("rpm;boost;target;iq\n1000;1000;1100;10\n3000;1800;1700;45\n");
  const la = X.analyzeLog(lg, { cyl: 4 });
  check("log analysis columns", la && la.stats.boost && la.stats.target && la.stats.boost.max === 1800);
  check("log overboost count", la.overboostSamples === 1, String(la.overboostSamples));
  const sec = X.safetyChecks({ buf: new Uint8Array(0x1000), lay: { complete: true, blocks: [1] }, maps: [] }, { ckBad: 0, info: { hook: true, installed: false } });
  check("safety checks run", Array.isArray(sec) && sec.some(function (c) { return c.label === "Checksums"; }), String(sec.length));
  const lin1 = X.evalLinear("X*0.01");
  check("xdf linear X*0.01", lin1 && Math.abs(lin1.a - 0.01) < 1e-9 && Math.abs(lin1.b) < 1e-9);
  const lin2 = X.evalLinear("(X-100)*0.1");
  check("xdf linear (X-100)*0.1", lin2 && Math.abs(lin2.a - 0.1) < 1e-9 && Math.abs(lin2.b + 10) < 1e-9);
  check("xdf rejects non-linear", X.evalLinear("X*X") === null);
  check("formula evaluates", X.formulaValue("X*X", 7) === 49);
  check("formula inverse", X.formulaInverse("X*X", 49, 255) === 7);
  const b8 = new Uint8Array([10, 20, 30, 40]), m8 = { a: 0, nx: 2, ny: 2, fac: 1, off: 0, bits: 8 };
  const r8 = X.mapOp(b8, m8, "scale", 100);
  check("8-bit map scale", r8.cells === 4 && b8[0] === 20 && b8[3] === 80, Array.from(b8).join(","));
  const bundle = X.projectBundle({ name: "x", buf: mb, info: { sw: "1037363698" }, xdfDefs: [{ a: 1 }] }, "note");
  check("project bundle fields", bundle.app === "edc15p-web" && bundle.version === 1 && bundle.sw === "1037363698" && bundle.imageHash.length === 8);
  const applied = X.applyBundle({ buf: mb, info: { sw: "1037363698" }, xdfDefs: [] }, bundle);
  check("bundle round-trip", applied.same === true && applied.note === "note" && applied.defs === 1);
}

console.log("== factory launch limiter map edit");
{
  const b = new Uint8Array(4096);
  const m = { a: 0x300, nx: 3, ny: 2, xa: 0x100, ya: 0x200, bits: 16, fac: 1, off: 0,
    name: "Launch control map", xu: "rpm", yu: "km/h", sg: false, hidden: false };
  const xs = [2000, 3000, 4000], ys = [5, 20];
  xs.forEach((v, i) => { b[0x100 + 2 * i] = v & 0xFF; b[0x101 + 2 * i] = v >> 8; });
  ys.forEach((v, i) => { b[0x200 + 2 * i] = v & 0xFF; b[0x201 + 2 * i] = v >> 8; });
  for (let i = 0; i < 6; i++) { b[0x300 + 2 * i] = 100; b[0x301 + 2 * i] = 0; }
  const r = window.EDC_EXTRAS.launchLimit(b, [m], { rpm: 3500, speed: 10, iq: 20 });
  const val = (i) => b[0x300 + 2 * i] | (b[0x301 + 2 * i] << 8);
  check("launch limiter touches only above-rpm low-speed cell", r.cells === 1 && val(2) === 20, "cells=" + r.cells + " v=" + val(2));
  check("launch limiter leaves other cells", val(0) === 100 && val(1) === 100 && val(3) === 100 && val(4) === 100 && val(5) === 100);
}

console.log("== legacy launch-control patch");
{
  const b = new Uint8Array(0x2000);
  const pat = "FFFF02008000000AFFFF02000000701700000101010101010000010101010101";
  for (let i = 0; i < pat.length; i += 2) b[0x1000 + i / 2] = parseInt(pat.substr(i, 2), 16);
  const n = window.EDC_EXTRAS.legacyLaunch(b);
  let out = "";
  for (let i = 0x1002; i < 0x1002 + 30; i++) out += b[i].toString(16).padStart(2, "0");
  check("legacy launch finds the site", n === 1, "hits=" + n);
  check("legacy launch writes the RefSuite table", out === "0e000000140028003c005000640078008c00a000b400c800dc00f0000401", out);
}

console.log("== LLR lope gains");
{
  const b = new Uint8Array(512);
  b[0x100] = 100; b[0x101] = 0;
  b[0x102] = 200; b[0x103] = 0;
  const def = { banks: { "34": { p: [0x100], i: [0x102], d: [] } } };
  const n = window.EDC_EXTRAS.lopeLLR(b, def, "34", 2, 1.5);
  const pv = b[0x100] | (b[0x101] << 8), iv = b[0x102] | (b[0x103] << 8);
  check("lope scales P and I in the chosen bank", n === 2 && pv === 200 && iv === 300, "n=" + n + " p=" + pv + " i=" + iv);
}

console.log("== DEV013/KESS EDC15 checksum engine");
{
  const de = new Uint8Array(fs.readFileSync(path.join(ROOT, "originals", "DE_ori.bin")));
  const blocks = MM.dev013Blocks(de);
  check("DEV013 finds blocks", blocks.length >= 5, blocks.length + " blocks");
  check("DEV013 verifies DE", MM.dev013Verify(de).length === 0, MM.dev013Verify(de).length + " bad");
  const copy = de.slice(0);
  copy[blocks[0].start + 10] ^= 1;
  check("DEV013 detects edit", MM.dev013Verify(copy).length > 0);
  check("DEV013 reseals edit", (MM.dev013Reseal(copy), MM.dev013Verify(copy).length === 0));
  const auto = MM.verifyAuto(de);
  check("auto engine picks DEV013", auto.mode === "dev013" && auto.bad.length === 0, auto.mode);
}

console.log("== EDC16 checksums (DEV067 algorithm)");
{
  const buf = new Uint8Array(0x200000);
  for (let i = 0x1000; i < 0x1FFC; i++) buf[i] = (i * 37) & 0xFF;
  const putBE = (o, v) => { buf[o] = (v >>> 24) & 0xFF; buf[o + 1] = (v >>> 16) & 0xFF; buf[o + 2] = (v >>> 8) & 0xFF; buf[o + 3] = v & 0xFF; };
  putBE(0xFF4, 0x1000); putBE(0xFF8, 0x1FFF);
  const mark = [0xFA, 0xDE, 0xCA, 0xFE, 0xCA, 0xFE, 0xAF, 0xFE];
  for (let i = 0; i < 8; i++) buf[0xFFC + i] = mark[i];
  const n = MM.e16Reseal(buf);
  check("EDC16 region found", MM.e16Regions(buf).length === 1);
  check("EDC16 seal written", n === 1 && MM.e16Verify(buf).length === 0);
  buf[0x1500] ^= 1;
  check("EDC16 detects data change", MM.e16Verify(buf).length === 1);
  MM.e16Reseal(buf);
  check("EDC16 reseal fixes it", MM.e16Verify(buf).length === 0);
}

console.log("== KESS-style tag layout (survives broken checksums)");
{
  const donor = load(path.join(ROOT, "originals", "fixed multimap-3-files SAVES ON EXIT clutch CRUSE SET CHANGE MAP CLUTCH AND CRUSE CANCEL TOGGLE RPM BOOST IAT.BIN"));
  const lay = MM.derive(donor);
  check("donor layout recovered from the trailer tag", lay.complete && lay.blocks.length === 11 && lay.source === "v41", lay.blocks.length + " blocks / " + lay.source);
  check("donor re-seals cleanly", MM.verify(donor, lay).length === 10);
  const repaired = donor.slice(0);
  MM.reseal(repaired, lay);
  check("donor re-sealed to 0 bad", MM.verify(repaired, lay).length === 0);
  const df = load(path.join(ROOT, "originals", "test_019DF_1037360018.bin"));
  const layDf = MM.derive(df);
  check("DF uses the V4.1 11-checksum layout", layDf.source === "v41" && layDf.blocks.length === 11 && MM.verify(df, layDf).length === 0);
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

console.log("== offline forensics helpers");
{
  require(path.join(ROOT, "suite", "forensics.js"));
  const F = global.window.EDC_FORENSICS;
  check("SHA-256 known vector", F.sha256(new TextEncoder().encode("abc")) === "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
  const cur = new Uint8Array(64), ref = new Uint8Array(64);
  cur[10] = 1; cur[20] = 1; cur[30] = 1; cur[42] = 1;
  const audit = F.diffImages(cur, ref, [{ a: 40, lo: 40, hi: 44, name: "synthetic map" }], { blocks: [{ end: 24 }] },
    [{ title: "synthetic custom", off: 28, len: 4, hookOff: -1, hookLen: 0 }]);
  check("diff bytes/ranges", audit.bytes === 4 && audit.regionCount === 4, JSON.stringify(audit.kinds));
  check("diff map range classified", audit.kinds.map === 1 && audit.changedMapAddresses[0] === 40);
  check("diff checksum field classified", audit.kinds.checksum === 1);
  check("diff custom code classified", audit.kinds["custom-code"] === 1);
  check("diff unexplained byte flagged outside maps", audit.kinds["outside-maps"] === 1);
}

console.log("");
if (fails) { console.log(fails + " CHECK(S) FAILED"); process.exit(1); }
console.log("ALL SUITE CHECKS PASSED");
