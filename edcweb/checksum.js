/* EDC15P (Edc15pV41 / V2) checksum — reseal & verify, with per-file block layout.
 *
 * The rolling-hash worker is a faithful, byte-exact reimplementation of VAG
 * EDC+ Suite's checksum.rs (FUN_140250f40), reversed from vagsuite.exe and
 * validated against real vagsuite-sealed images.
 *
 * IMPORTANT: the set of checksum BLOCKS is NOT the same across files. DF-family
 * images use 8 nested blocks ending at {0x14000,0x4C000,0x50000,0x5C000,0x60000,
 * 0x6C000,0x70000,0x7C000}; the V2 images (e.g. 019CC/019CJ) use 4 blocks ending
 * at {0x14000,0x58000,0x64000,0x7C000} where the last block SKIPS the all-0xC3
 * gap [0x64000,0x70000). Hard-coding one layout corrupts the other. So we DERIVE
 * each file's exact layout from its own valid stored checksums (real ECU reads
 * are sealed), then re-seal with that same layout after edits.
 *
 * Each block is a nested cumulative hash over [0x10000, end) — optionally minus
 * all-0xC3 "gap" pages — seeded 0x8631/0xEFCD, with the 32-bit result stored in
 * the block's last 4 bytes [end-4 .. end-1]. State resets to a fixed target at
 * each block end, so a map edit only disturbs blocks whose end is past it.
 */
(function (root) {
  "use strict";
  var START = 0x10000, S6 = 0x8631, S7 = 0xEFCD, PAGE = 0x4000;

  function rotl16(v, s) { v &= 0xffff; s &= 0xf; return s ? (((v << s) | (v >> (16 - s))) & 0xffff) : v; }
  function rotr16(v, s) { v &= 0xffff; s &= 0xf; return s ? (((v >>> s) | (v << (16 - s))) & 0xffff) : v; }

  // Build the logical byte list for a block: [START,end) minus the skip ranges.
  // skips = array of [s,e) (page-aligned), may be empty/undefined.
  function regionBytes(buf, end, skips) {
    if (!skips || !skips.length) return buf.subarray(START, end);
    var parts = [], p = START;
    var sorted = skips.slice().sort(function (a, b) { return a[0] - b[0]; });
    for (var i = 0; i < sorted.length; i++) {
      if (sorted[i][0] > p) parts.push(buf.subarray(p, sorted[i][0]));
      p = Math.max(p, sorted[i][1]);
    }
    if (p < end) parts.push(buf.subarray(p, end));
    var n = 0, k; for (k = 0; k < parts.length; k++) n += parts[k].length;
    var out = new Uint8Array(n), o = 0;
    for (k = 0; k < parts.length; k++) { out.set(parts[k], o); o += parts[k].length; }
    return out;
  }

  // Rolling hash over a contiguous byte array `a`. Returns [lowWord, highWord].
  function hashBytes(a) {
    var M = 0xffffffff, A = 0, B = 0, N = a.length, p = 0, guard = N - 8, carry, w0, w1, w2, w3, uV10, uV10b;
    while (true) {
      w0 = a[p] | (a[p + 1] << 8);
      A = (A ^ w0) >>> 0;
      var sh = B & 0xf;
      uV10 = rotl16(A, sh);
      if (sh !== 0) { A = uV10; carry = uV10 & 1; } else { carry = 0; }
      w1 = a[p + 2] | (a[p + 3] << 8);
      B = (A ^ (((B - (carry + w1)) & M) >>> 0)) >>> 0;
      if (guard <= p + 4) break;
      w2 = a[p + 4] | (a[p + 5] << 8); w3 = a[p + 6] | (a[p + 7] << 8);
      A = ((A - w2 - 0x2554) & M) >>> 0;
      uV10b = (w3 ^ (B & 0xffff)) & 0xffff;
      B = rotr16(uV10b, A & 0xf);
      p += 8;
      if (!(p < guard)) break;
    }
    var w7 = a[guard] | (a[guard + 1] << 8);
    var sh2 = B & 0xf;
    var uV8 = (w7 ^ A) & 0xffff;
    var r = rotl16(uV8, sh2), uV8v, uV6;
    if (sh2 !== 0) { uV8v = r; uV6 = r & 1; } else { uV6 = 0; uV8v = uV8; }
    var w7b = a[N - 6] | (a[N - 5] << 8);
    var low = ((uV8v - S6 - 0x2554) & 0xffff);
    var high = ((rotl16(S7, S6 & 0xf) ^ uV8v ^ (((B - (uV6 + w7b)) & 0xffff))) & 0xffff);
    return [low & 0xffff, high & 0xffff];
  }

  function hashBlock(buf, end, skips) { return hashBytes(regionBytes(buf, end, skips)); }
  function stored(buf, end) { return [buf[end - 4] | (buf[end - 3] << 8), buf[end - 2] | (buf[end - 1] << 8)]; }

  // Find maximal all-0xC3 page runs within [START,end): returns [[s,e),...].
  function c3Gaps(buf, end) {
    var runs = [], p = START;
    while (p + PAGE <= end) {
      var all = true;
      for (var i = 0; i < PAGE; i++) { if (buf[p + i] !== 0xC3) { all = false; break; } }
      if (all) { var s = p; while (p + PAGE <= end && allC3(buf, p)) p += PAGE; runs.push([s, p]); }
      else p += PAGE;
    }
    return runs;
  }
  function allC3(buf, p) { for (var i = 0; i < PAGE; i++) if (buf[p + i] !== 0xC3) return false; return true; }

  // Canonical layouts for the two known families. A block "end" that is unique to one
  // family (its `specific` list) can only validate on a genuine member of that family,
  // so a file whose OWN valid checksums include such an end is positively identified —
  // even when one or more blocks arrived stale/broken. DF uses no skips; the V2 top
  // block skips the structural all-0xC3 gap in the upper region (>=0x60000). These were
  // confirmed byte-exact: on good files the canonical layout re-seals with ZERO changes,
  // and it reproduces a deliberately-broken block's original checksum exactly.
  var CANON = [
    { family: "Edc15pV41",
      ends: [0x14000, 0x4C000, 0x50000, 0x5C000, 0x60000, 0x6C000, 0x70000, 0x7C000],
      specific: [0x4C000, 0x50000, 0x5C000, 0x60000, 0x6C000, 0x70000], v2: false },
    { family: "Edc15pV41V2",
      ends: [0x14000, 0x58000, 0x64000, 0x7C000],
      specific: [0x58000, 0x64000], v2: true }
  ];
  function ruleSkip(canon, buf, end) {
    if (!canon.v2) return [];
    if (end >= 0x70000) return c3Gaps(buf, end).filter(function (g) { return g[0] >= 0x60000; });
    return [];
  }
  // When derivation is incomplete, try to adopt a full canonical layout so a file that
  // arrived with one (or a few) stale checksum block(s) can still be re-sealed. Only
  // adopts a family that the file's OWN surviving valid checksums positively identify;
  // returns null (caller keeps withholding) when the family is ambiguous or conflicting.
  function canonicalLayout(buf, vmap) {
    var df = CANON[0], v2 = CANON[1], e;
    var dfSpec = df.specific.filter(function (x) { return (x in vmap); });
    var v2Spec = v2.specific.filter(function (x) { return (x in vmap); });
    var hit = null;
    if (dfSpec.length && !v2Spec.length) hit = df;
    else if (v2Spec.length && !dfSpec.length) hit = v2;
    else return null;
    for (e in vmap) { if (hit.ends.indexOf(+e) < 0) return null; } // stray match -> distrust
    var blocks = hit.ends.map(function (end) {
      return (end in vmap) ? { end: end, skips: vmap[end] } : { end: end, skips: ruleSkip(hit, buf, end) };
    });
    var broken = hit.ends.filter(function (end) { return !(end in vmap); });
    if (!broken.length) return null;
    return { blocks: blocks, complete: true, source: "canonical", family: hit.family, broken: broken };
  }

  // Derive this file's checksum block layout. First read it from the file's OWN valid
  // stored checksums (real ECU reads are fully sealed). If that is incomplete — a file
  // that arrived with a stale/broken block — fall back to the canonical layout of the
  // family the surviving valid blocks positively identify, so it can be re-sealed; the
  // broken blocks are listed in `.broken` and `.source` is "canonical". Returns
  // {blocks:[{end,skips}], complete, source?, family?, broken?}. complete=false means
  // neither path could be trusted (ambiguous family) — caller should not reseal.
  function deriveBlocks(buf) {
    var blocks = [], vmap = {};
    for (var end = 0x14000; end <= 0x80000; end += PAGE) {
      var st = stored(buf, end);
      if ((st[0] === 0xC3C3 && st[1] === 0xC3C3) || (st[0] === 0 && st[1] === 0)) continue;
      var gaps = c3Gaps(buf, end);
      // candidate skip-sets: none, each single gap, all gaps
      var cands = [[]];
      for (var i = 0; i < gaps.length; i++) cands.push([gaps[i]]);
      if (gaps.length > 1) cands.push(gaps.slice());
      for (var c = 0; c < cands.length; c++) {
        var h = hashBlock(buf, end, cands[c]);
        if (h[0] === st[0] && h[1] === st[1]) { blocks.push({ end: end, skips: cands[c] }); vmap[end] = cands[c]; break; }
      }
    }
    // "complete" heuristic: at least the 0x14000 header block plus one more validated,
    // and the last block reaches the top of the calibration (>=0x7C000) OR 0x14000-only
    var complete = blocks.length >= 2 && blocks[blocks.length - 1].end >= 0x7C000;
    if (complete) return { blocks: blocks, complete: true, source: "derived" };
    var canon = canonicalLayout(buf, vmap);
    if (canon) return canon;
    return { blocks: blocks, complete: false, source: "derived" };
  }

  function verify(buf, blocks) {
    var bad = [];
    for (var i = 0; i < blocks.length; i++) {
      var b = blocks[i], h = hashBlock(buf, b.end, b.skips), s = stored(buf, b.end);
      if (h[0] !== s[0] || h[1] !== s[1]) bad.push({ end: b.end, store: b.end - 4, computed: h, stored: s });
    }
    return bad;
  }

  // Recompute & write all checksums in ascending-end order. Returns #changed.
  function reseal(buf, blocks) {
    var changed = 0;
    var ordered = blocks.slice().sort(function (a, b) { return a.end - b.end; });
    for (var i = 0; i < ordered.length; i++) {
      var b = ordered[i], h = hashBlock(buf, b.end, b.skips), old = stored(buf, b.end);
      buf[b.end - 4] = h[0] & 0xff; buf[b.end - 3] = (h[0] >> 8) & 0xff;
      buf[b.end - 2] = h[1] & 0xff; buf[b.end - 1] = (h[1] >> 8) & 0xff;
      if (old[0] !== h[0] || old[1] !== h[1]) changed++;
    }
    return changed;
  }

  var api = { START: START, deriveBlocks: deriveBlocks, verify: verify, reseal: reseal,
              hashBlock: hashBlock, stored: stored, c3Gaps: c3Gaps };
  // bank regions the multimap selects via DPP 34/38/3C (file offsets, 0xC000 each)
  api.BANKS = [{ cb: 2, dpp: 0x34, off: 0x50000 }, { cb: 3, dpp: 0x38, off: 0x60000 }, { cb: 1, dpp: 0x3C, off: 0x70000 }];
  api.BANKLEN = 0xC000;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.EDC_CKSUM = api;
})(typeof window !== "undefined" ? window : this);
