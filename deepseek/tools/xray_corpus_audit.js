#!/usr/bin/env node
/* SPDX-License-Identifier: GPL-3.0-only
 * Offline X-ray audit over the local EDC15 dump root.
 * Usage: node xray_corpus_audit.js [dumpDir] [outJson]
 * The bmw subdirectory and non-EDC15 root files are excluded.
 */
"use strict";
var fs = require("fs"), path = require("path"), crypto = require("crypto");
var here = __dirname, suite = path.join(here, "..", "suite");
global.window = {};
require(path.join(suite, "xray_msgcat.js"));
require(path.join(suite, "xray_refs.js"));
require(path.join(suite, "xray.js"));
var MM = require(path.join(suite, "mm_core.js"));
var X = window.EDC_XRAY;
var dir = process.argv[2] || path.join(here, "..", "dump");
var all = fs.readdirSync(dir, { withFileTypes: true }).filter(function (d) { return d.isFile(); }).map(function (d) { return d.name; });
// EDC15P part numbers are 0389060…; six older EDC15 images carry 045/028/074 and one synthetic test carries no part in its filename but identifies as 038906019DE.
function isEdc15(name) { return /0389060|0459060|0289060|0749060/.test(name) || name === "SVRL test.bin"; }
var files = all.filter(isEdc15);
var out = { scope: dir, rootFiles: all.length, selectedEdc15: files.length, excludedRoot: all.length - files.length, bmwDirectoryExcluded: true,
  originals: 0, derivatives: 0, uniqueSha256: 0, duplicateContentNames: 0, mapFound: 0, mapMissing: 0,
  labelCounts: {}, mapRows: {}, hookCounts: {}, signalLabelCoverage: { dzmNmit: 0, fgmFGAKT: 0, mrmPWGPBM: 0 }, missing: [] };
var hashes = {};
files.forEach(function (name) {
  var buf = fs.readFileSync(path.join(dir, name)), h = crypto.createHash("sha256").update(buf).digest("hex");
  if (hashes[h]) out.duplicateContentNames++; hashes[h] = true;
  if (/\.Original$/.test(name)) out.originals++; else out.derivatives++;
  var u = new Uint8Array(buf), mm = X.messageMap(u);
  if (!mm) {
    out.mapMissing++; out.missing.push(name);
  } else {
    out.mapFound++;
    out.mapRows[mm.size] = (out.mapRows[mm.size] || 0) + 1;
    var ls = X.derivedLabels(u);
    out.labelCounts[ls.length] = (out.labelCounts[ls.length] || 0) + 1;
    ["dzmNmit", "fgmFGAKT", "mrmPWGPBM"].forEach(function (k) { if (ls.some(function (q) { return q.label === k; })) out.signalLabelCoverage[k]++; });
  }
  var info = null, lay = null;
  try { lay = MM.derive(u); info = MM.analyze(u, lay); } catch (e) {}
  var x = X.scan(u, info || {}, []);
  out.hookCounts[x.counts.hooks] = (out.hookCounts[x.counts.hooks] || 0) + 1;
});
out.uniqueSha256 = Object.keys(hashes).length;
var text = JSON.stringify(out, null, 2);
if (process.argv[3]) fs.writeFileSync(process.argv[3], text + "\n");
console.log(text);
