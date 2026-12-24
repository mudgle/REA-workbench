


































(function (root) {
  "use strict";

  var CAL_LO = 0x10000;
  var MARKER = 0x23;
  var PCH = ["P", "C", "B", "U"];
  var PNUM = { P: 0, C: 1, B: 2, U: 3 };

  function r16(b, i) { return b[i] | (b[i + 1] << 8); }

  
  function rawFromCode(code) {
    if (!code) return null;
    var c = PNUM[code[0]];
    if (c == null) return null;
    var n = parseInt(code.slice(1), 16);
    if (isNaN(n)) return null;
    return (c << 14) | (n & 0x3FFF);
  }
  
  function codeFromRaw(raw) {
    return PCH[raw >> 14] + (raw & 0x3FFF).toString(16).toUpperCase().padStart(4, "0");
  }

  
  function windowAt(buf, m) {
    var base = m - 5;
    return {
      m: m, base: base,
      orig: [buf[base], buf[base + 1], buf[base + 2], buf[base + 3], buf[base + 4]],
      dis: [0xFF, 0xFF, 0x00, 0x00, 0x00]
    };
  }

  
  function markers(buf, lo, hi) {
    var out = [];
    for (var m = (lo < 6 ? 6 : lo); m < hi - 4; m++) {
      if (buf[m] !== MARKER || buf[m - 1] === MARKER) continue;
      out.push(m);
    }
    return out;
  }

  
  function hasAdjacentDup(buf, m, value, raw) {
    var hi = (buf[m + 10] === MARKER && r16(buf, m + 11) === value && r16(buf, m + 13) === raw);
    var lo = (buf[m - 10] === MARKER && r16(buf, m - 9) === value && r16(buf, m - 7) === raw);
    return hi || lo;
  }

  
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

  







  function discover(buf, master, opts) {
    master = master || {};
    opts = opts || {};
    var lo = opts.lo != null ? opts.lo : CAL_LO, hi = opts.hi != null ? opts.hi : buf.length;

    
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

    
    var ms = markers(buf, lo, hi);
    for (var i = 0; i < ms.length; i++) {
      var m = ms[i];
      var raw = r16(buf, m + 3), value = r16(buf, m + 1);
      var code = codeFromRaw(raw);
      if (byCode[code]) {
        
        continue;
      }
      
      var mt = master[code];
      if (mt && mt.v === value) continue; 
      var e = byCode[code];
      if (!e) {
        e = byCode[code] = {
          code: code, raw: raw, value: value, desc: (mt && mt.d) || "",
          sites: [], copies: 0, inMaster: false, vagEqRaw: value === raw, hasDup: false
        };
      }
      
      if (r16(buf, m + 1) !== e.value) continue;
      var w = windowAt(buf, m);
      w.dup = hasAdjacentDup(buf, m, value, raw);
      if (w.dup) e.hasDup = true;
      e.sites.push(w);
      e.copies++;
    }

    var list = Object.keys(byCode).map(function (k) {
      var e = byCode[k];
      
      
      
      
      
      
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
