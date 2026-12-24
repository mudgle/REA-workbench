#!/usr/bin/env node
/* Regression for web/mm_core.js: the browser engine must produce byte-identical
 * images to the validated Python tool (src/edc15p_multimap.py).
 *
 *   node tests/web_test.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
const MM = require("../web/mm_core.js");

const ROOT = path.join(__dirname, "..");
const ORIG = path.join(ROOT, "originals");
const OUT = path.join(ROOT, "out");

let fails = 0;
function check(name, cond, detail) {
  console.log((cond ? "  PASS " : "  FAIL ") + name + (detail ? " - " + detail : ""));
  if (!cond) fails++;
}
function load(p) { return new Uint8Array(fs.readFileSync(p)); }
function same(a, b) {
  if (a.length !== b.length) return false;
  for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return false;
  return true;
}
function diffCount(a, b) {
  let n = 0;
  for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) n++;
  return n;
}

function installTo(src, opts) {
  const buf = load(src);
  const lay = MM.derive(buf);
  const r = MM.install(buf, lay, opts || {});
  return { buf, lay, r };
}

console.log("== JS engine vs Python output");

const cases = [
  ["test_019DF_1037360018.bin", "DF_3map.bin", {}],
  ["test_019CC_1037354372.bin", "CC_3map.bin", {}],
  ["test_019CJ_1037354461.bin", "CJ_3map.bin", {}],
  ["test_019DF_1037360018.bin", "DF_3map_nogauge.bin", { gauge: false }],
];
for (const [fn, outName, opts] of cases) {
  const { buf, lay, r } = installTo(path.join(ORIG, fn), opts);
  const py = load(path.join(OUT, outName));
  check("install " + fn + (opts.gauge === false ? " (no gauge)" : "") + " == " + outName,
        same(buf, py), diffCount(buf, py) + " bytes differ");
  check("  checksums valid", MM.verify(buf, lay).length === 0);
  check("  hook CALLS " + r.target.toString(16), buf[r.hookOff] === 0xDA);
}

console.log("== codeblock unify (DF, stock over all)");
{
  const buf = load(path.join(ORIG, "test_019DF_1037360018.bin"));
  const lay = MM.derive(buf);
  MM.clone(buf, 0x3C, [0x34, 0x38], true);
  MM.install(buf, lay, {});
  const py = load(path.join(OUT, "DF_3map_unified.bin"));
  check("unified image == Python", same(buf, py), diffCount(buf, py) + " bytes differ");
  check("checksums valid", MM.verify(buf, lay).length === 0);
}

console.log("== VIN lock removal on the donor");
{
  const buf = load(path.join(ORIG, "fixed multimap-3-files SAVES ON EXIT clutch CRUSE SET CHANGE MAP CLUTCH AND CRUSE CANCEL TOGGLE RPM BOOST IAT.BIN"));
  const lay = MM.derive(buf);
  MM.stripVin(buf, lay);
  const py = load(path.join(OUT, "KC_multimap_vinfree.bin"));
  check("stripped donor == Python", same(buf, py), diffCount(buf, py) + " bytes differ");
  const a = MM.analyze(buf, lay);
  check("detected as installed", a.installed === true);
  check("VIN gate reported removed", a.vinGate === "removed");
}

console.log("== analysis of stock images");
for (const fn of ["test_019DF_1037360018.bin", "test_019CC_1037354372.bin", "test_019CJ_1037354461.bin"]) {
  const buf = load(path.join(ORIG, fn));
  const lay = MM.derive(buf);
  const a = MM.analyze(buf, lay);
  check(fn + " hook found", !!a.hook && !a.hook.patched);
  check(fn + " EE_WRITE found", a.ee != null);
  check(fn + " checksum layout complete", a.checksum.complete);
  if (a.checksum.bad.length) {
    // stock CJ arrives with one stale block; the canonical layout is adopted
    // and the block is repaired on the first write
    console.log("        (stale stock block: " + a.checksum.bad.map(function (b) { return "0x" + b.end.toString(16); }).join(",") + " - repaired on apply)");
    check(fn + " stale block is the known one", a.checksum.bad.length === 1 && a.checksum.bad[0].end === 0x7C000);
  }
  check(fn + " free space", a.free && a.free.offset != null);
}

console.log("");
if (fails) { console.log(fails + " CHECK(S) FAILED"); process.exit(1); }
console.log("ALL WEB CORE CHECKS PASSED");
