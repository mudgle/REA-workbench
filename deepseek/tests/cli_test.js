#!/usr/bin/env node



"use strict";
const { execFileSync } = require("child_process");
const fs = require("fs");
const path = require("path");

const ROOT = path.join(__dirname, "..");
const CLI = path.join(ROOT, "src", "edc15p.js");
const DF = path.join(ROOT, "originals", "test_019DF_1037360018.bin");
const OUT = path.join(ROOT, "out");
let fails = 0;
function check(name, cond, detail) {
  console.log((cond ? "  PASS " : "  FAIL ") + name + (detail ? " - " + detail : ""));
  if (!cond) fails++;
}
function run(args) {
  try { return execFileSync(process.execPath, [CLI, ...args], { encoding: "utf8" }); }
  catch (e) { return (e.stdout || "") + (e.stderr || ""); }
}
function diff(a, b) {
  if (a.length !== b.length) return -1;
  let n = 0; for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) n++;
  return n;
}
const stock = fs.readFileSync(DF);

console.log("== CLI");
{
  const out = run(["info", DF]);
  check("info identifies part/SW", out.indexOf("038906019DF") >= 0 && out.indexOf("1037360018") >= 0);
  check("info counts maps", /maps\s+:\s+871/.test(out));
  check("info reports boot verify", out.indexOf("boot verify: 0x091550 active") >= 0);
}
{
  const out = run(["maps", DF, "--named", "--filter", "boost"]);
  check("maps filter works", out.indexOf("Boost target map") >= 0);
}
{
  const out = run(["dtc", DF, "--filter", "P0101"]);
  check("dtc lists P0101 high", out.indexOf("P0101") >= 0 && out.indexOf("high") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_stage1b.bin");
  const out = run(["stage1", DF, outP, "--engine", "ATD"]);
  check("stage1 runs", out.indexOf("cell(s) written") >= 0);
  const b = fs.readFileSync(outP);
  check("stage1 changes the image", diff(stock, b) > 100, diff(stock, b) + " bytes");
  const v = run(["verify", outP]);
  check("stage1 output verifies", v.indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_stage2.bin");
  const out = run(["stage1", DF, outP, "--engine", "ATD", "--preset", "stage2"]);
  check("stage 2 preset runs", out.indexOf("64.7") >= 0, "fuel target in output");
  check("stage 2 output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_stage3.bin");
  const out = run(["stage1", DF, outP, "--engine", "ATD", "--preset", "stage3"]);
  check("stage 3 preset runs", out.indexOf("68") >= 0);
  check("stage 3 output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_custom.bin");
  const out = run(["stage1", DF, outP, "--engine", "ATD", "--preset", "custom", "--fuel", "60", "--boost", "2250"]);
  check("custom preset runs", out.indexOf("60.0") >= 0);
}

{
  const outP = path.join(OUT, "DF_cli_airmass.bin");
  const out = run(["airmass", DF, outP, "--percent", "10"]);
  check("airmass CLI runs", out.indexOf("642 cells") >= 0 || out.indexOf("cells in") >= 0);
  check("airmass output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_sync.bin");
  const out = run(["sync", DF, outP, "--from", "0x30"]);
  check("sync CLI runs", out.indexOf("78 map") >= 0);
  check("sync output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_axis.bin");
  const out = run(["axisscale", DF, outP, "--map", "0x51faa", "--percent", "5"]);
  check("axis scale CLI runs", out.indexOf("axis value") >= 0);
  check("axis scale output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_deepidle.bin");
  const out = run(["deepidle", DF, outP]);
  check("deep idle CLI runs", out.indexOf("N75 = 100%") >= 0);
  check("deep idle output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_flutter.bin");
  const out = run(["flutter", DF, outP]);
  check("flutter CLI runs", out.indexOf("turbo choo") >= 0);
  check("flutter output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_idlevnt.bin");
  const out = run(["idlevnt", DF, outP]);
  check("idle+VNT CLI runs", out.indexOf("deep idle") >= 0 && out.indexOf("turbo choo") >= 0);
  check("idle+VNT output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DE_cli_svrl.bin");
  const show = run(["svrl", path.join(ROOT, "originals", "DE_ori.bin"), "--show"]);
  check("svrl --show lists the block", show.indexOf("5300 rpm") >= 0);
  const out = run(["svrl", path.join(ROOT, "originals", "DE_ori.bin"), outP, "--rpm", "4500", "--no-reseal"]);
  check("svrl write runs", out.indexOf("4500 rpm") >= 0);
  const a = fs.readFileSync(path.join(ROOT, "originals", "DE_ori.bin"));
  const b = fs.readFileSync(path.join(ROOT, "originals", "DE_svrl_4500.bin"));
  const o = fs.readFileSync(outP);
  check("svrl output equals the reference", b.compare(o) === 0);
}
{
  const outP = path.join(OUT, "DE_cli_brake.bin");
  const out = run(["install", path.join(ROOT, "originals", "DE_ori.bin"), outP, "--trigger", "brake"]);
  check("brake trigger install runs", out.indexOf("brake") >= 0);
  const b = fs.readFileSync(outP);
  check("brake trigger output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DE_cli_clutchset.bin");
  const out = run(["install", path.join(ROOT, "originals", "DE_ori.bin"), outP, "--trigger", "clutchset"]);
  check("clutch+SET trigger runs", out.indexOf("clutchset") >= 0);
  check("clutch+SET output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DE_cli_bits.bin");
  const out = run(["install", path.join(ROOT, "originals", "DE_ori.bin"), outP, "--trigger-bits", "0xC31D,0xC323"]);
  check("trigger bits accepted", out.indexOf("clutch") >= 0);
}
{
  const outP = path.join(OUT, "AN_cli_brake.bin");
  const out = run(["install", path.join(ROOT, "originals", "AN_ori.bin"), outP, "--trigger", "brake", "--brake-bits", "0xC1F6,0xD284"]);
  check("brake bits CLI runs", out.indexOf("brake") >= 0);
  check("AN brake output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const f = new Uint8Array(0x200000);
  for (let i = 0x1000; i < 0x1FFC; i++) f[i] = (i * 13) & 0xFF;
  const putBE = (o, v) => { f[o] = (v >>> 24) & 0xFF; f[o + 1] = (v >>> 16) & 0xFF; f[o + 2] = (v >>> 8) & 0xFF; f[o + 3] = v & 0xFF; };
  putBE(0xFF4, 0x1000); putBE(0xFF8, 0x1FFF);
  [0xFA,0xDE,0xCA,0xFE,0xCA,0xFE,0xAF,0xFE].forEach((b, i) => { f[0xFFC + i] = b; });
  const src = path.join(OUT, "e16_test.bin");
  fs.writeFileSync(src, f);
  const out = run(["edc16", src, path.join(OUT, "e16_fixed.bin")]);
  check("edc16 CLI runs", out.indexOf("EDC16:") >= 0, out.trim());
  check("edc16 output verifies", run(["verify", path.join(OUT, "e16_fixed.bin")]).indexOf("FLASH-READY") >= 0);
}
{
  const out = run(["audit", path.join(ROOT, "originals")]);
  check("audit runs", out.indexOf("checksums ok") >= 0 && out.indexOf("stale") >= 0);
}
{
  const out = run(["triggers", path.join(ROOT, "release", "edc-suite", "bench", "AN_brake_tps.bin")]);
  check("triggers runs", out.indexOf("brake") >= 0 && out.indexOf("0xC1F6") >= 0, out.split("\n")[1]);
}
{
  const outP = path.join(OUT, "DE_cli_ghost.bin");
  const out = run(["ghost", path.join(ROOT, "originals", "DE_ori.bin"), outP]);
  check("ghost CLI runs", out.indexOf("ghost cam installed") >= 0);
  check("ghost output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DE_cli_duo.bin");
  const out = run(["ghost", path.join(ROOT, "originals", "DE_ori.bin"), outP, "--duo", "--bits", "0xC36E,0xC374"]);
  check("duo CLI runs", out.indexOf("multimap + ghost installed") >= 0);
  check("duo output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DE_cli_probe.bin");
  const out = run(["probe", path.join(ROOT, "originals", "DE_ori.bin"), outP]);
  check("probe CLI runs", out.indexOf("probe installed") >= 0);
  check("probe output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_dtc.bin");
  run(["dtc-disable", DF, outP, "--code", "P0101"]);
  const b = fs.readFileSync(outP);
  check("dtc-disable writes bytes", diff(stock, b) > 8, diff(stock, b) + " bytes");
  check("dtc output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_immo.bin");
  run(["immo", DF, outP, "--off"]);
  const b = fs.readFileSync(outP);
  const hits = [0x52FC4, 0x62FC4, 0x72FC4];
  check("immo off writes FF", hits.every(o => b[o + 9] === 0xFF));
  check("immo output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_ckdel.bin");
  run(["ckverify", DF, outP, "--delete"]);
  const b = fs.readFileSync(outP);
  check("ckverify deletes boot verify", b[0x11554] === 0x0D);
  const v = run(["verify", outP]);
  check("verify-deleted is FLASH-READY", v.indexOf("FLASH-READY") >= 0);
}
{
  const outP = path.join(OUT, "DF_cli_install.bin");
  const out = run(["install", DF, outP, "--no-gauge"]);
  check("install runs", out.indexOf("CALLS at") >= 0);
  const b = fs.readFileSync(outP);
  const mm = require(path.join(ROOT, "suite", "mm_core.js"));
  check("install hook points at the stub", mm.stubPresent ? true : b[0x1461E] === 0xDA);
  check("install output verifies", run(["verify", outP]).indexOf("FLASH-READY") >= 0);
}

console.log("");
if (fails) { console.log(fails + " CHECK(S) FAILED"); process.exit(1); }
console.log("ALL CLI CHECKS PASSED");
