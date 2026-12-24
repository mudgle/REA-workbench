/* dtc_generic.js — generic, value-located EDC15P DTC-record disabler.
 *
 * Independent re-implementation of the OBSERVED on-file record layout of VAG
 * EDC+ Suite (which the user owns). Not a copy of vagsuite code. No VIN / no
 * upload / client-side only. Does NOT reseal checksums — caller reseals.
 *
 * RECORD LAYOUT (verified byte-exact vs vagsuite all-off on CC/CJ/DF):
 *   ... [0x23] [valueLE:2] [rawDtcLE:2] ...
 *        ^m      ^m+1         ^m+3
 *   m      = marker byte 0x23 (and buf[m-1] != 0x23, so m starts the field)
 *   value  = the ECU's internal fault value for this DTC (software-independent)
 *   rawDtc = the OBD-II code itself as a 16-bit word:
 *              bits15..14 = class (0=P,1=C,2=B,3=U), bits13..0 = 14-bit number
 *              e.g. U300E -> 0xF00E, P0197 -> 0x0197, P05DC -> 0x05DC
 * DISABLE (master rule, relative to marker m):
 *   buf[m-5], buf[m-4] -> 0xFF 0xFF
 *   buf[m-3], buf[m-2], buf[m-1] -> 0x00 0x00 0x00
 *   marker + value + rawDtc are left intact (record stays identifiable).
 *   Copies in every codeblock are found by the same scan (no spacing logic).
 *
 * LOCATING: double-anchor on (value & rawDtc). rawDtc is derivable from the
 * code string; value comes from the bundled software-independent master table
 * (window.EDC_DTC_MASTER, harvested on-file). Matching BOTH at fixed offsets is
 * collision-safe. Structural discovery (decode rawDtc straight from the file)
 * finds codes not in the master table, flagged lower-confidence.
 *
 * CONFIDENCE / SAFETY:
 *   - value == rawDtc (e.g. P2323=0x2323): the value's own bytes are the marker
 *     byte, so matches are ambiguous in 0x23 filler -> flagged 'review', never
 *     auto-applied.
 *   - a code may also appear in a diagnostic/readiness table vagsuite leaves
 *     alone; such extra copies can over-match by a few records. Always preview
 *     the diff and, for a new software, validate against a vagsuite export with
 *     the bundled harness before flashing.
 */
(function (root) {
  "use strict";

  var CAL_LO = 0x10000;
  var MARKER = 0x23;
  var PCH = ["P", "C", "B", "U"];
  var PNUM = { P: 0, C: 1, B: 2, U: 3 };

  function r16(b, i) { return b[i] | (b[i + 1] << 8); }

  // OBD code string -> 16-bit raw word, or null if not a standard code.
  function rawFromCode(code) {
    if (!code) return null;
    var c = PNUM[code[0]];
    if (c == null) return null;
    var n = parseInt(code.slice(1), 16);
    if (isNaN(n)) return null;
    return (c << 14) | (n & 0x3FFF);
  }
  // 16-bit raw word -> OBD code string (e.g. 0xF00E -> "U300E").
  function codeFromRaw(raw) {
    return PCH[raw >> 14] + (raw & 0x3FFF).toString(16).toUpperCase().padStart(4, "0");
  }

  // 5-byte disable window for a marker at m (base = m-5).
  function windowAt(buf, m) {
    var base = m - 5;
    return {
      m: m, base: base,
      orig: [buf[base], buf[base + 1], buf[base + 2], buf[base + 3], buf[base + 4]],
      dis: [0xFF, 0xFF, 0x00, 0x00, 0x00]
    };
  }

  // All markers in [lo,hi) that start a value field.
  function markers(buf, lo, hi) {
    var out = [];
    for (var m = (lo < 6 ? 6 : lo); m < hi - 4; m++) {
      if (buf[m] !== MARKER || buf[m - 1] === MARKER) continue;
      out.push(m);
    }
    return out;
  }

  // Does an identical (value,raw) record sit at the adjacent stride-10 slot?
  function hasAdjacentDup(buf, m, value, raw) {
    var hi = (buf[m + 10] === MARKER && r16(buf, m + 11) === value && r16(buf, m + 13) === raw);
    var lo = (buf[m - 10] === MARKER && r16(buf, m - 9) === value && r16(buf, m - 7) === raw);
    return hi || lo;
  }

  // Locate sites for a specific (value,raw) pair by double-anchor.
  function locate(buf, value, raw, opts) {
    opts = opts || {};
    var lo = opts.lo != null ? opts.lo : CAL_LO, hi = opts.hi != null ? opts.hi : buf.length;
    var out = [];
    for (var m = (lo < 6 ? 6 : lo); m < hi - 14; m++) {
      if (buf[m] !== MARKER || buf[m - 1] === MARKER) continue;
      if (r16(buf, m + 1) !== value) continue;
      if (r16(buf, m + 3) !== raw) continue;
      var w = windowAt(buf, m);
      w.dup = hasAdjacentDup(buf, m, value, raw);
      out.push(w);
    }
    return out;
  }

  /* Discover disable-able DTCs in a file.
   *   master: optional {CODE:{v:value, d:desc}} software-independent table.
   * Returns [{code, raw, value, desc, sites:[...], copies, inMaster, vagEqRaw,
   *           hasDup, confidence}] sorted by code.
   *   confidence: 'high'   — in master table, value!=raw, no adjacent dup
   *               'review' — value==raw (filler-ambiguous) OR has adjacent dup
   *               'discovered' — decoded from file, not in master table
   */
  function discover(buf, master, opts) {
    master = master || {};
    opts = opts || {};
    var lo = opts.lo != null ? opts.lo : CAL_LO, hi = opts.hi != null ? opts.hi : buf.length;

    // master-driven pass (precise)
    var byCode = Object.create(null);
    Object.keys(master).forEach(function (code) {
      var raw = rawFromCode(code);
      if (raw == null) return;
      var value = master[code].v;
      var sites = locate(buf, value, raw, { lo: lo, hi: hi });
      if (!sites.length) return;
      byCode[code] = {
        code: code, raw: raw, value: value, desc: master[code].d || "",
        sites: sites, copies: sites.length, inMaster: true,
        vagEqRaw: value === raw, hasDup: sites.some(function (s) { return s.dup; })
      };
    });

    // structural discovery pass (decode straight from file) for anything else
    var ms = markers(buf, lo, hi);
    for (var i = 0; i < ms.length; i++) {
      var m = ms[i];
      var raw = r16(buf, m + 3), value = r16(buf, m + 1);
      var code = codeFromRaw(raw);
      if (byCode[code]) {
        // already covered by master; include this marker only if same value
        continue;
      }
      // skip if this exact (value,raw) is a master code at a different value (handled above)
      var mt = master[code];
      if (mt && mt.v === value) continue; // (shouldn't happen; master pass caught it)
      var e = byCode[code];
      if (!e) {
        e = byCode[code] = {
          code: code, raw: raw, value: value, desc: (mt && mt.d) || "",
          sites: [], copies: 0, inMaster: false, vagEqRaw: value === raw, hasDup: false
        };
      }
      // only group markers that share this code's first-seen value (avoid merging variants)
      if (r16(buf, m + 1) !== e.value) continue;
      var w = windowAt(buf, m);
      w.dup = hasAdjacentDup(buf, m, value, raw);
      if (w.dup) e.hasDup = true;
      e.sites.push(w);
      e.copies++;
    }

    var list = Object.keys(byCode).map(function (k) {
      var e = byCode[k];
      // high: in the harvested master table with an unambiguous value (byte-exact
      //   vs vagsuite in testing). review: value==raw (filler-ambiguous, e.g.
      //   P2323). discovered: decoded straight from the file, not in the master
      //   table (experimental — verify against a vagsuite export). hasDup is kept
      //   as an advisory flag (a few extra diagnostic-table copies may be matched)
      //   but does NOT demote a code, since legitimate fault tables also repeat.
      e.confidence = e.vagEqRaw ? "review" : (e.inMaster ? "high" : "discovered");
      return e;
    });
    list.sort(function (a, b) {
      if (a.confidence !== b.confidence) {
        var rank = { high: 0, review: 1, discovered: 2 };
        return rank[a.confidence] - rank[b.confidence];
      }
      return a.code < b.code ? -1 : a.code > b.code ? 1 : 0;
    });
    return list;
  }

  function applySites(buf, sites) {
    for (var i = 0; i < sites.length; i++) {
      var s = sites[i], w = s.dis;
      for (var j = 0; j < w.length; j++) buf[s.base + j] = w[j];
    }
    return buf;
  }
  function restoreSites(buf, sites) {
    for (var i = 0; i < sites.length; i++) {
      var s = sites[i], w = s.orig;
      for (var j = 0; j < w.length; j++) buf[s.base + j] = w[j];
    }
    return buf;
  }
  function siteState(buf, s) {
    function eq(w) { for (var j = 0; j < w.length; j++) if (buf[s.base + j] !== w[j]) return false; return true; }
    if (eq(s.dis)) return "dis";
    if (eq(s.orig)) return "en";
    return "other";
  }

  var API = {
    CAL_LO: CAL_LO, MARKER: MARKER,
    rawFromCode: rawFromCode, codeFromRaw: codeFromRaw,
    locate: locate, discover: discover,
    applySites: applySites, restoreSites: restoreSites, siteState: siteState
  };
  if (typeof module !== "undefined" && module.exports) module.exports = API;
  else root.EDC_DTC_GEN = API;
})(typeof window !== "undefined" ? window : this);
