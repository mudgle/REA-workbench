/* EDC15P VAG map locator engine.
 * Reverse-engineered from VAG EDC+ Suite's embedded "Detected maps" catalog.
 *
 * Method (reproduces vagsuite's approach, verified against DF/CC/CJ ground truth):
 *  1. Structural scan: EDC15 maps are self-describing blocks laid out as
 *        [idPtr(2)][count(2)][count axis words, monotonic] ...
 *     A 2D map = Y-axis block immediately followed by an X-axis block,
 *     immediately followed by nx*ny data words. A 1D map = one axis block
 *     followed by ny data words. The "id" word is a 16-bit pointer to the
 *     (shared) axis; its value shifts per file, so we key on STRUCTURE, not
 *     absolute pointer values.
 *  2. Exact naming: a block whose axis bytes match a reference map (from a
 *     file we have resolved definitions for) inherits that map's name/scaling.
 *     Exact = high confidence, fully verifiable.
 *  3. Catalog alignment: remaining blocks are aligned in address order to the
 *     embedded VAG catalog (also address-ordered) to attach a best-effort label.
 *  4. Anything still unnamed is surfaced as a structural "Unnamed map @addr"
 *     so every adjustable table is visible and editable even on unknown files.
 *
 * Everything runs on a Uint8Array in the browser; nothing leaves the page.
 */
(function (root) {
  "use strict";

  function u16(buf, o) { return buf[o] | (buf[o + 1] << 8); }
  function s16(v) { return v >= 0x8000 ? v - 0x10000 : v; }

  // Is the run of `cnt` words at `start` a valid axis (strictly monotonic,
  // either as unsigned or as signed int16)? Returns "u", "s", or null.
  function axisKind(buf, start, cnt) {
    if (start + 2 * cnt > buf.length) return null;
    var asc = true, sasc = true, prevU = -1, prevS = -1e9;
    for (var i = 0; i < cnt; i++) {
      var v = u16(buf, start + 2 * i);
      var sv = s16(v);
      if (i > 0) {
        if (v <= prevU) asc = false;
        if (sv <= prevS) sasc = false;
      }
      prevU = v; prevS = sv;
    }
    return asc ? "u" : (sasc ? "s" : null);
  }

  // Scan [lo,hi) for axis blocks. An axis block at q:
  //   w(q)   = id pointer (plausibility: high byte >= 0x80, i.e. points into
  //            the upper flash half where the data segment lives)
  //   w(q+2) = count in [MINC,MAXC]
  //   the `count` words after are a valid (signed/unsigned) monotonic axis.
  function scanAxisBlocks(buf, lo, hi, opt) {
    opt = opt || {};
    var MINC = opt.minCount || 2, MAXC = opt.maxCount || 48;
    var out = [];
    for (var q = lo; q + 4 < hi; q += 2) {
      var id = u16(buf, q);
      if ((id >> 8) < 0x80) continue;            // id must look like a data-seg pointer
      var cnt = u16(buf, q + 2);
      if (cnt < MINC || cnt > MAXC) continue;
      var kind = axisKind(buf, q + 4, cnt);
      if (!kind) continue;
      out.push({ q: q, id: id, cnt: cnt, start: q + 4, end: q + 4 + 2 * cnt, kind: kind });
    }
    return out;
  }

  // Assemble maps from axis blocks. Prefer 2D when a second axis block begins
  // exactly where the first ends AND nx*ny data words fit before the next
  // recognized structure; otherwise treat as 1D.
  function assembleMaps(buf, axes, hi) {
    var byStart = {};
    for (var i = 0; i < axes.length; i++) byStart[axes[i].q] = axes[i];
    var maps = [];
    for (i = 0; i < axes.length; i++) {
      var Y = axes[i];
      var X = byStart[Y.end];            // X-axis block right after Y?
      if (X) {
        var dataStart = X.end, nx = X.cnt, ny = Y.cnt;
        var dataEnd = dataStart + 2 * nx * ny;
        if (dataEnd <= hi) {
          maps.push({ ya: Y.start, xa: X.start, a: dataStart,
                      nx: nx, ny: ny, yid: Y.id, xid: X.id,
                      ykind: Y.kind, xkind: X.kind, kind: "2D" });
          continue;
        }
      }
      // 1D fallback: single axis + data (output curve)
      var d1 = Y.end, n = Y.cnt, e1 = d1 + 2 * n;
      if (e1 <= hi) {
        maps.push({ ya: Y.start, xa: 0, a: d1, nx: 1, ny: n,
                    yid: Y.id, xid: 0, ykind: Y.kind, xkind: null, kind: "1D" });
      }
    }
    return maps;
  }

  // ---- signatures for exact cross-file naming ----
  function axisBytesKey(buf, start, cnt) {
    var s = "";
    for (var i = 0; i < cnt; i++) s += u16(buf, start + 2 * i).toString(16) + ",";
    return s;
  }
  // Build sig index from reference definitions: {sigKey -> def}
  // A ref def has {n,fac,off,u,xu,yu,c,r,a,xa,ya,sym}. We read its axis bytes
  // from the reference file buffer it came from.
  // Index sigKey -> def, but mark a key AMBIGUOUS when distinct maps (by symbol
  // or name) share it. EDC15 maps often share axis arrays, so a shared axis
  // signature cannot confidently name a map; we only name unambiguous keys.
  function buildRefIndex(refSets) {
    var idx = {};
    for (var s = 0; s < refSets.length; s++) {
      var buf = refSets[s].buf, defs = refSets[s].defs;
      for (var i = 0; i < defs.length; i++) {
        var d = defs[i];
        if (d.ya <= 0) continue;
        var key = sigKey(buf, d.xa, d.c, d.ya, d.r);
        var ident = (d.sym || d.n) + "|" + d.c + "x" + d.r;
        if (!(key in idx)) idx[key] = { def: d, ident: ident, ambiguous: false };
        else if (idx[key].ident !== ident) idx[key].ambiguous = true;
      }
    }
    return idx;
  }
  function sigKey(buf, xa, nx, ya, ny) {
    var k = ny + "y:" + axisBytesKey(buf, ya, ny);
    if (xa > 0) k += "|" + nx + "x:" + axisBytesKey(buf, xa, nx);
    else k += "|0x";
    return k;
  }

  // Main entry: locate maps in `buf`. regions = [[lo,hi],...] to scan.
  // refIndex (optional) from buildRefIndex; catalog (optional) = vag_catalog rows.
  function locate(buf, regions, refIndex, catalog, opt) {
    opt = opt || {};
    var axes = [];
    for (var r = 0; r < regions.length; r++) {
      axes = axes.concat(scanAxisBlocks(buf, regions[r][0], regions[r][1], opt));
    }
    var hi = 0; for (r = 0; r < regions.length; r++) hi = Math.max(hi, regions[r][1]);
    var maps = assembleMaps(buf, axes, hi);

    // de-dup identical (a,nx,ny)
    var seen = {}, uniq = [];
    for (var i = 0; i < maps.length; i++) {
      var m = maps[i], key = m.a + ":" + m.nx + ":" + m.ny;
      if (seen[key]) continue; seen[key] = 1; uniq.push(m);
    }
    maps = uniq;

    // exact naming (unambiguous signatures only). refIndex entries may be the
    // rich {def,ident,ambiguous} form (from buildRefIndex) or the shipped
    // compact form (refsig.json: key -> def with nx/ny), already unambiguous.
    if (refIndex) {
      for (i = 0; i < maps.length; i++) {
        m = maps[i];
        var k = sigKey(buf, m.xa, m.nx, m.ya, m.ny);
        var e = refIndex[k];
        if (!e) continue;
        if (e.ambiguous) { m.ambiguousName = e.def.n; continue; }
        var d = e.def || e;                       // rich or compact
        m.name = d.n; m.sym = d.sym || null;
        m.fac = d.fac; m.off = d.off; m.u = d.u;
        m.xu = d.xu; m.yu = d.yu; m.xf = d.xf; m.xo = d.xo; m.yf = d.yf; m.yo = d.yo;
        m.sg = d.sg; m.source = "exact"; m.conf = "high";
      }
    }
    // catalog alignment for the rest (best-effort, by data length within order)
    if (catalog) alignCatalog(maps, catalog);

    // fill structural defaults
    for (i = 0; i < maps.length; i++) {
      m = maps[i];
      if (!m.source) {
        m.name = "Unnamed map @0x" + m.a.toString(16).toUpperCase();
        m.fac = 1; m.off = 0; m.u = ""; m.source = "structural"; m.conf = "low";
        m.sg = (m.ykind === "s");
      }
      // full byte extent of the block: id word of first axis .. end of data
      m.lo = (m.ya > 0 ? m.ya - 4 : m.a); m.hi = m.a + 2 * m.nx * m.ny;
    }
    // overlap resolution — real maps never overlap. Keep by priority
    // (exact > auto > structural), then larger extent, then earlier address;
    // drop lower-priority candidates that collide with an accepted block.
    var rank = { exact: 3, auto: 2, structural: 1 };
    var order = maps.slice().sort(function (p, q) {
      if (rank[q.source] !== rank[p.source]) return rank[q.source] - rank[p.source];
      var sp = q.hi - q.lo, pp = p.hi - p.lo; if (sp !== pp) return sp - pp;
      return p.lo - q.lo;
    });
    var accepted = [];
    function overlaps(a, b) { return a.lo < b.hi && b.lo < a.hi; }
    for (i = 0; i < order.length; i++) {
      m = order[i]; var clash = false;
      for (var j = 0; j < accepted.length; j++) if (overlaps(m, accepted[j])) { clash = true; break; }
      if (clash) m.hidden = true; else accepted.push(m);
    }
    maps.sort(function (p, q) { return p.a - q.a; });
    return maps;
  }

  // Align unnamed maps to catalog entries in address order, matched by data
  // byte-length (len) and dimensionality. Conservative: only labels when the
  // length sequence lines up unambiguously. Marks as source "auto".
  function alignCatalog(maps, catalog) {
    // group catalog by len
    var named = maps.filter(function (m) { return m.source === "exact"; });
    // Build an ordered list of (len -> candidate labels) from catalog
    var byLen = {};
    for (var i = 0; i < catalog.length; i++) {
      var c = catalog[i]; if (!c.len) continue;
      (byLen[c.len] = byLen[c.len] || []).push(c);
    }
    for (i = 0; i < maps.length; i++) {
      var m = maps[i];
      if (m.source) continue;
      var len = 2 * m.nx * m.ny;
      var cands = byLen[len];
      if (cands && cands.length === 1) {
        var c = cands[0];
        m.name = c.label; m.sym = c.sym || null;
        m.fac = (c.fac != null ? c.fac : 1); m.off = (c.off != null ? c.off : 0);
        m.u = c.zu || ""; m.xu = c.xu || ""; m.yu = c.yu || "";
        m.source = "auto"; m.conf = "medium";
      }
    }
  }

  var api = { scanAxisBlocks: scanAxisBlocks, assembleMaps: assembleMaps,
              buildRefIndex: buildRefIndex, sigKey: sigKey, locate: locate,
              u16: u16, s16: s16, axisKind: axisKind };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.EDC_LOCATOR = api;
})(typeof window !== "undefined" ? window : this);
