/* dtc_harness.js — validate the generic DTC disabler against a vagsuite export.
 *
 * Usage:  node dtc_harness.js <orig.bin> <vagsuite_alloff.bin> [softwareId]
 *
 * It runs the SHIPPED generic disabler (dtc_generic.js + dtc_master.js) on
 * <orig.bin>, applies the discovered records, reseals checksums (checksum.js),
 * and compares byte-for-byte to <vagsuite_alloff.bin> (a file you exported from
 * VAG EDC+ Suite with every DTC disabled). It reports exact-match per
 * confidence tier so you know whether the generic result is safe to flash.
 *
 * Nothing here is sent anywhere; all local. Always bench-test before flashing.
 */
const fs = require("fs");
global.window = {};
const GEN = require("./dtc_generic.js");
require("./dtc_master.js");
const MASTER = global.window.EDC_DTC_MASTER || {};
const CK = require("./checksum.js");

const [, , ORIG, GT] = process.argv;
if (!ORIG || !GT) { console.error("usage: node dtc_harness.js <orig.bin> <vagsuite_alloff.bin>"); process.exit(2); }
const U8 = p => new Uint8Array(fs.readFileSync(p));
const isCk = o => (o & 0x3FFF) >= 0x3FFC;

const orig = U8(ORIG), gt = U8(GT);
if (orig.length !== gt.length) { console.error("size mismatch"); process.exit(2); }

const list = GEN.discover(orig, MASTER);
const tiers = { high: [], review: [], discovered: [] };
for (const e of list) tiers[e.confidence].push(e);

function applyAndDiff(codes, label) {
  const buf = orig.slice();
  let sites = 0;
  for (const e of codes) { GEN.applySites(buf, e.sites); sites += e.sites.length; }
  const L = CK.deriveBlocks(gt);
  if (!L.complete) { console.log(`  (!) checksum layout incomplete on ground-truth; cannot reseal reliably`); }
  CK.reseal(buf, L.blocks);
  let diff = 0, first = -1;
  for (let i = 0; i < buf.length; i++) if (buf[i] !== gt[i]) { diff++; if (first < 0) first = i; }
  console.log(`  ${label}: codes=${codes.length} sites=${sites} -> diff=${diff}${diff ? " @0x" + first.toString(16) : "  BYTE-EXACT"}`);
  return diff;
}

console.log(`master table: ${Object.keys(MASTER).length} codes`);
console.log(`discovered: high=${tiers.high.length} review=${tiers.review.length} discovered=${tiers.discovered.length}`);
console.log(`\nByte-exact comparison vs vagsuite export (${GT}):`);
applyAndDiff(tiers.high, "HIGH only");
applyAndDiff(tiers.high.concat(tiers.review), "HIGH+REVIEW");
applyAndDiff(tiers.high.concat(tiers.review, tiers.discovered), "ALL discovered");

// which codes vagsuite changed that we did not place, and vice versa (localize gaps)
const cover = new Set();
for (const e of list) for (const s of e.sites) for (let j = 0; j < 5; j++) cover.add(s.base + j);
let vagOnly = 0, vagOnlyAt = -1;
for (let i = 0; i < orig.length; i++) if (!isCk(i) && gt[i] !== orig[i] && !cover.has(i)) { vagOnly++; if (vagOnlyAt < 0) vagOnlyAt = i; }
console.log(`\nvagsuite-changed cal bytes NOT covered by any discovered record: ${vagOnly}${vagOnly ? " (first @0x" + vagOnlyAt.toString(16) + ")" : ""}`);
if (tiers.review.length) console.log("review codes (verify manually): " + tiers.review.map(e => e.code + (e.vagEqRaw ? "*" : e.hasDup ? "~" : "")).join(" "));
