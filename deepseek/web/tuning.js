







(function (root) {
  "use strict";

  function u16(buf, o) { return buf[o] | (buf[o + 1] << 8); }
  function aobFind(buf, hexsig, from, to) {
    var pat = [];
    hexsig.split(/\s+/).forEach(function (h) { if (h) pat.push(parseInt(h, 16)); });
    var out = [];
    for (var i = from || 0; i <= (to || buf.length) - pat.length; i++) {
      var ok = true;
      for (var j = 0; j < pat.length; j++) if (buf[i + j] !== pat[j]) { ok = false; break; }
      if (ok) { out.push(i); i += pat.length - 1; }
    }
    return out;
  }
  function realOf(raw, fac, off, sg) {
    if (sg && raw >= 0x8000) raw -= 0x10000;
    return raw * (fac != null ? fac : 1) + (off || 0);
  }
  function rawOf(real, fac, off, sg) {
    var raw = Math.round((real - (off || 0)) / (fac != null && fac !== 0 ? fac : 1));
    if (sg && raw < 0) raw += 0x10000;
    return Math.max(0, Math.min(0xFFFF, raw));
  }

  
  
  var TURBO_LIMIT = {
    "VNT15": 1.35, "VNT17": 1.55, "VNT20": 1.75, "VNT22": 1.9,
    "GT1749": 1.5, "GT1752": 1.6, "GTB1756": 1.75, "K03": 1.0, "K04": 1.3
  };
  function turboLimit(name) {
    if (!name) return null;
    var k = String(name).toUpperCase().replace(/[^A-Z0-9]/g, "");
    for (var t in TURBO_LIMIT) {
      
      if (k.indexOf(t.replace(/[^A-Z0-9]/g, "")) >= 0) return { turbo: t, maxBoost: 1000 + TURBO_LIMIT[t] * 1000 };
    }
    return null;
  }
  function turboCheck(turboName, boostMbar) {
    var lim = turboLimit(turboName);
    if (!lim) return { known: false, turbo: turboName, maxBoost: null, ok: true };
    return { known: true, turbo: lim.turbo, maxBoost: lim.maxBoost, ok: boostMbar <= lim.maxBoost + 1e-6 };
  }

  function axisVals(buf, addr, n, f, o) {
    var out = [];
    if (!addr) return out;
    for (var i = 0; i < n; i++) out.push(u16(buf, addr + 2 * i) * (f != null ? f : 1) + (o || 0));
    return out;
  }
  function n75Maps(maps) { return roleMaps(maps, /^N75 duty cycle$/i); }

  
  
  function deepIdle(buf, maps, rpmMax, iqMax) {
    rpmMax = rpmMax || 1000; iqMax = iqMax == null ? 15 : iqMax;
    var ms = n75Maps(maps), cells = 0, region = null;
    ms.forEach(function (m) {
      var xs = axisVals(buf, m.xa, m.nx, m.xf, m.xo);
      var ys = axisVals(buf, m.ya, m.ny, m.yf, m.yo);
      function isRpm(v) { return v >= 300 && v <= 7000; }
      var rpmIsX = xs.length && ys.length ? (isRpm(xs[0]) && !isRpm(ys[0])) : isRpm(xs[0] || 0);
      var rpms = rpmIsX ? xs : ys, iqs = rpmIsX ? ys : xs;
      for (var r = 0; r < m.ny; r++) {
        for (var c = 0; c < m.nx; c++) {
          var rpm = rpms[rpmIsX ? c : r], iq = iqs[rpmIsX ? r : c];
          if (rpm == null || iq == null) continue;
          if (rpm <= rpmMax && iq <= iqMax) {
            var o = m.a + 2 * (r * m.nx + c);
            
            var raw = Math.round((100 - (m.off || 0)) / (m.fac || 1));
            if (raw < 0) raw += 0x10000;
            if (u16(buf, o) !== raw) { buf[o] = raw & 0xFF; buf[o + 1] = (raw >> 8) & 0xFF; cells++; }
            region = region || { rpm: Math.round(rpm), iq: Math.round(iq * 100) / 100 };
          }
        }
      }
    });
    return { maps: ms.length, cells: cells, region: region };
  }

  
  
  
  function vntFlutter(buf, maps, rpmMin, rpmMax) {
    rpmMin = rpmMin == null ? 1150 : rpmMin;
    rpmMax = rpmMax == null ? 3507 : rpmMax;
    var ms = n75Maps(maps), cells = 0, rows = null;
    ms.forEach(function (m) {
      var xs = axisVals(buf, m.xa, m.nx, m.xf, m.xo);
      var ys = axisVals(buf, m.ya, m.ny, m.yf, m.yo);
      function isRpm(v) { return v >= 300 && v <= 7000; }
      var rpmIsX = xs.length && ys.length ? (isRpm(xs[0]) && !isRpm(ys[0])) : isRpm(xs[0] || 0);
      var rpms = rpmIsX ? xs : ys, iqs = rpmIsX ? ys : xs;
      
      var z = -1, best = Infinity;
      iqs.forEach(function (v, i) { if (Math.abs(v) < best) { best = Math.abs(v); z = i; } });
      if (z < 0) return;
      var raw = Math.round((0 - (m.off || 0)) / (m.fac || 1));
      if (raw < 0) raw += 0x10000;
      var n = 0;
      rpms.forEach(function (rpm, ri) {
        if (rpm < rpmMin || rpm > rpmMax) return;
        var r = rpmIsX ? z : ri;      
        var c = rpmIsX ? ri : z;      
        var o = m.a + 2 * (r * m.nx + c);
        if (u16(buf, o) !== raw) { buf[o] = raw & 0xFF; buf[o + 1] = (raw >> 8) & 0xFF; cells++; n++; }
      });
      rows = rows == null ? n : Math.max(rows, n);
    });
    return { maps: ms.length, cells: cells, rows: rows };
  }

  
  
  
  var SVRL_SIG = "40 42 27 07 00 0E";
  function svrlHits(buf) {
    var out = [], offs = aobFind(buf, SVRL_SIG, 0x40000, 0x78000);
    offs.forEach(function (o) {
      if (o + 8 > buf.length) return;
      out.push({ off: o, addr: o + 6, rpm: u16(buf, o + 6), hyst: u16(buf, o + 8), next: u16(buf, o + 10) });
    });
    return out;
  }
  function setSvrl(buf, rpm) {
    var hits = svrlHits(buf), n = 0;
    rpm = Math.max(1500, Math.min(8000, Math.round(rpm)));
    hits.forEach(function (h) {
      if (u16(buf, h.addr) === rpm) return;
      buf[h.addr] = rpm & 0xFF; buf[h.addr + 1] = (rpm >> 8) & 0xFF; n++;
    });
    return { sites: hits.length, changed: n, rpm: rpm };
  }

  function roleMaps(maps, re) {
    return maps.filter(function (m) { return !m.hidden && m.name && re.test(String(m.name).trim()); });
  }
  function airMassMaps(maps) { return roleMaps(maps, /airmass|air mass/i); }
  function soiMaps(maps) { return roleMaps(maps, /^(SOI|start of injection)/i); }

  function scaleMap(buf, m, factor, cap) {
    var n = m.nx * m.ny, changed = 0;
    for (var i = 0; i < n; i++) {
      var o = m.a + 2 * i, raw = u16(buf, o);
      var v = realOf(raw, m.fac, m.off, m.sg) * factor;
      if (cap != null) v = Math.min(v, cap);
      var nr = rawOf(v, m.fac, m.off, m.sg);
      if (nr !== raw) { buf[o] = nr & 0xFF; buf[o + 1] = (nr >> 8) & 0xFF; changed++; }
    }
    return changed;
  }

  function scaleAirMass(buf, maps, pct) {
    var ms = airMassMaps(maps), out = { maps: ms.length, changed: 0 };
    ms.forEach(function (m) { out.changed += scaleMap(buf, m, 1 + pct / 100); });
    return out;
  }

  function axisRef(m) {
    return m.nx > 1 ? { addr: m.xa, n: m.nx, f: m.xf, label: "X" } : { addr: m.ya, n: m.ny, f: m.yf, label: "Y" };
  }
  function scaleAxis(buf, m, pct) {
    var ax = axisRef(m);
    if (!ax || !ax.addr) return 0;
    var changed = 0;
    for (var i = 0; i < ax.n; i++) {
      var o = ax.addr + 2 * i, raw = u16(buf, o);
      if (!raw) continue;               
      var nr = Math.round(raw * (1 + pct / 100));
      if (nr !== raw) { buf[o] = nr & 0xFF; buf[o + 1] = (nr >> 8) & 0xFF; changed++; }
    }
    return changed;
  }

  
  
  function syncTargets(maps, srcDp) {
    
    var bankOf = function (m) { var hi = m.a >> 16; return hi >= 4 ? 0x30 + (hi - 4) * 4 : 0x30; };
    var src = maps.filter(function (m) { return bankOf(m) === srcDp; });
    var out = [];
    src.forEach(function (m) {
      var twins = maps.filter(function (x) {
        return x !== m && x.name === m.name && x.nx === m.nx && x.ny === m.ny && bankOf(x) !== srcDp;
      });
      twins.forEach(function (t) { out.push({ from: m, to: t }); });
    });
    return out;
  }
  function syncMaps(buf, pairs) {
    var cells = 0;
    pairs.forEach(function (p) {
      var n = p.from.nx * p.from.ny;
      for (var i = 0; i < n; i++) {
        buf[p.to.a + 2 * i] = buf[p.from.a + 2 * i];
        buf[p.to.a + 2 * i + 1] = buf[p.from.a + 2 * i + 1];
        cells++;
      }
    });
    return cells;
  }

  
  
  
  function smokyTargets(t, airMgFn) {
    var boost = Math.max(1200, t.boost - 300);
    var lam = 1.08;
    var air = airMgFn(t.torqueRpm, boost, t.cc, t.cyl);
    var fuel = Math.min(t.cap, air / (14.5 * lam));
    return { fuel: fuel, boost: boost, lambda: lam };
  }

  root.EDC_TUNING = {
    turboLimit: turboLimit, turboCheck: turboCheck,
    airMassMaps: airMassMaps, soiMaps: soiMaps,
    scaleAirMass: scaleAirMass, scaleAxis: scaleAxis,
    syncTargets: syncTargets, syncMaps: syncMaps, smokyTargets: smokyTargets,
    n75Maps: n75Maps, deepIdle: deepIdle, vntFlutter: vntFlutter,
    svrlHits: svrlHits, setSvrl: setSvrl,
    idleVnt: function (buf, maps, o) {
      o = o || {};
      var d = deepIdle(buf, maps, o.idleRpm || 1000, o.idleIq == null ? 15 : o.idleIq);
      var f = vntFlutter(buf, maps, o.flutterRpmMin == null ? 1150 : o.flutterRpmMin,
        o.flutterRpmMax == null ? 3507 : o.flutterRpmMax);
      return { maps: Math.max(d.maps, f.maps), deepIdle: d, flutter: f, cells: d.cells + f.cells };
    }
  };
  if (typeof module !== "undefined" && module.exports) module.exports = root.EDC_TUNING;
})(typeof window !== "undefined" ? window : this);
