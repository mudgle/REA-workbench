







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

  
  
  
  function vntZeroLoad(buf, maps, rpmMin, rpmMax, dutyPct) {
    rpmMin = rpmMin == null ? 1150 : rpmMin;
    rpmMax = rpmMax == null ? 3507 : rpmMax;
    dutyPct = dutyPct == null ? 0 : dutyPct;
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
      var raw = rawOf(dutyPct, m.fac, m.off, m.sg);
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
    return { maps: ms.length, cells: cells, rows: rows, duty: dutyPct };
  }
  function vntFlutter(buf, maps, rpmMin, rpmMax) {
    return vntZeroLoad(buf, maps, rpmMin, rpmMax, 0);
  }

  
  
  function hotStartFix(buf, maps, minMg) {
    minMg = Number(minMg);
    if (!isFinite(minMg) || minMg <= 0) minMg = 5;
    minMg = Math.max(0.1, Math.min(20, minMg));
    var ms = roleMaps(maps, /^Start IQ/i), cells = 0, touched = 0;
    ms.forEach(function (m) {
      var targetRaw = rawOf(minMg, m.fac, m.off, m.sg), n = 0;
      var len = m.nx * m.ny;
      for (var i = 0; i < len; i++) {
        var o = m.a + 2 * i, raw = u16(buf, o);
        var real = realOf(raw, m.fac, m.off, m.sg);
        if (real <= 1e-9 && raw !== targetRaw) {
          buf[o] = targetRaw & 0xFF; buf[o + 1] = (targetRaw >> 8) & 0xFF;
          cells++; n++;
        }
      }
      if (n) touched++;
    });
    return { maps: ms.length, touched: touched, cells: cells, mg: minMg };
  }

  
  function scaleDuration(buf, maps, pct) {
    pct = Number(pct);
    if (!isFinite(pct)) pct = 5;
    pct = Math.max(-50, Math.min(50, pct));
    var ms = roleMaps(maps, /^Injector duration/i), cells = 0;
    ms.forEach(function (m) { cells += scaleMap(buf, m, 1 + pct / 100); });
    return { maps: ms.length, cells: cells, pct: pct };
  }

  // VAGTuner's "Fuel delivery" slider: rescale the requested-IQ axis of the
  // Injector duration maps (the mg/st axis, not rpm). This widens or narrows
  // the quantity range the duration maps cover; limiters still decide power.
  function scaleInjectorRange(buf, maps, pct) {
    pct = Number(pct);
    if (!isFinite(pct)) pct = 100;
    pct = Math.max(50, Math.min(300, pct));
    var factor = pct / 100, ms = roleMaps(maps, /^Injector duration/i);
    var axes = 0, cells = 0;
    ms.forEach(function (m) {
      var ax = null;
      if (/mg/i.test(m.yu || "") && m.ya) ax = { addr: m.ya, n: m.ny, f: m.yf, o: m.yo };
      else if (/mg/i.test(m.xu || "") && m.xa) ax = { addr: m.xa, n: m.nx, f: m.xf, o: m.xo };
      if (!ax) return;
      axes++;
      for (var i = 0; i < ax.n; i++) {
        var o = ax.addr + 2 * i, raw = u16(buf, o);
        var real = realOf(raw, ax.f, ax.o, false);
        var nr = rawOf(real * factor, ax.f, ax.o, false);
        if (nr !== raw) { buf[o] = nr & 0xFF; buf[o + 1] = (nr >> 8) & 0xFF; cells++; }
      }
    });
    return { maps: axes, axes: axes, cells: cells, pct: pct };
  }

  // VAGTuner's "Light load fuel": trim only cells whose requested-IQ
  // breakpoint is at or below 15 mg. The ECU still maintains idle speed; this
  // is a light-load duration trim, not an idle-speed change.
  function lightLoadTrim(buf, maps, pct) {
    pct = Number(pct);
    if (!isFinite(pct)) pct = 0;
    pct = Math.max(-30, Math.min(30, pct));
    var maxMg = 15, factor = 1 + pct / 100;
    var ms = roleMaps(maps, /^Injector duration/i), changedMaps = 0, rows = 0, cells = 0;
    ms.forEach(function (m) {
      var ax = null, isY = false;
      if (/mg/i.test(m.yu || "") && m.ya) { ax = { addr: m.ya, n: m.ny, f: m.yf, o: m.yo }; isY = true; }
      else if (/mg/i.test(m.xu || "") && m.xa) { ax = { addr: m.xa, n: m.nx, f: m.xf, o: m.xo }; }
      if (!ax) return;
      var mapRows = 0;
      for (var j = 0; j < ax.n; j++) {
        var mg = realOf(u16(buf, ax.addr + 2 * j), ax.f, ax.o, false);
        if (!(mg > 0) || mg > maxMg + 1e-6) continue;
        var n = isY ? m.nx : m.ny, hit = 0;
        for (var k = 0; k < n; k++) {
          var idx = isY ? j * m.nx + k : k * m.nx + j;
          var o = m.a + 2 * idx, raw = u16(buf, o);
          var v = realOf(raw, m.fac, m.off, m.sg) * factor;
          var nr = rawOf(v, m.fac, m.off, m.sg);
          if (nr !== raw) { buf[o] = nr & 0xFF; buf[o + 1] = (nr >> 8) & 0xFF; cells++; hit++; }
        }
        if (hit) { rows++; mapRows++; }
      }
      if (mapRows) changedMaps++;
    });
    return { maps: changedMaps, rows: rows, cells: cells, pct: pct, maxMg: maxMg };
  }

  
  function smokeCopyPlan(buf, maps) {
    var smoke = maps.filter(function (m) { return m.name === "Smoke limiter"; });
    var src = smoke.filter(function (m) { return m.a >= 0x70000 && m.a < 0x7C000; })[0] ||
              smoke.slice().sort(function (a, b) { return b.a - a.a; })[0];
    var plans = [], skipped = [];
    if (src) {
      var srcBase = src.a - (src.a & 0xFFFF), rel = src.a - srcBase, len = 2 * src.nx * src.ny;
      var known = {};
      smoke.forEach(function (m) { known[m.a] = 1; });
      [0x40000, 0x50000, 0x60000, 0x70000].forEach(function (base) {
        if (base === srcBase) return;
        var dst = base + rel;
        if (dst + len > base + 0x10000 || dst + len > buf.length) return;
        if (known[dst]) { plans.push({ src: src.a, dst: dst, len: len }); return; }
        var empty = true;
        for (var i = 0; i < len; i++) { var b = buf[dst + i]; if (b !== 0xC3 && b !== 0xFF) { empty = false; break; } }
        if (empty) plans.push({ src: src.a, dst: dst, len: len, fill: true });
        else skipped.push(base);
      });
    }
    return { src: src || null, plans: plans, skipped: skipped };
  }
  function smokeCopy(buf, maps) {
    var p = smokeCopyPlan(buf, maps), cells = 0;
    p.plans.forEach(function (it) {
      for (var i = 0; i < it.len; i++) {
        if (buf[it.dst + i] !== buf[it.src + i]) {
          buf[it.dst + i] = buf[it.src + i]; cells++;
        }
      }
    });
    return { maps: p.plans.length, cells: cells, skipped: p.skipped.length };
  }

  // VAGTuner's nozzle-size cards.  The percentage is the fuel a stock duration
  // would deliver with that nozzle; the duration correction is the inverse.
  var INJECTOR_FLOWS = [
    { id: "stock", label: "Stock", flowPct: 100 },
    { id: "plus25", label: "+25 %", flowPct: 112 },
    { id: "plus50", label: "+50 %", flowPct: 122 },
    { id: "plus80", label: "+80 %", flowPct: 134 },
    { id: "plus100", label: "+100 %", flowPct: 141 },
    { id: "plus120", label: "+120 %", flowPct: 148 },
    { id: "plus160", label: "+160 %", flowPct: 161 }
  ];
  function injectorFlow(id) {
    for (var i = 0; i < INJECTOR_FLOWS.length; i++) if (INJECTOR_FLOWS[i].id === id) return INJECTOR_FLOWS[i];
    return INJECTOR_FLOWS[0];
  }

  // VCDS diagnostic limits with the real WinOLS definition scaling recovered
  // from the bundled CC mappack (not guessed from the raw counts).
  var DIAG = {
    iq:     { name: "IQ",      re: /^VCDS Diagnostic IQ Limit \d+$/i,      fac: 0.00390625, off: -0.15234375, sg: true,  min: 10, max: 250, unit: "mg" },
    maf:    { name: "MAF",     re: /^VCDS Diagnostic MAF Limit \d+$/i,     fac: 0.025,      off: -1.225,      sg: false, min: 100, max: 1600, unit: "mg" },
    torque: { name: "Torque",  re: /^VCDS Diagnostic Torque Limit$/i,     fac: 0.00390625, off: -0.203125,   sg: true,  min: 10, max: 127, unit: "Nm" }
  };
  function diagMaps(maps, key) {
    var d = DIAG[key]; return d ? maps.filter(function (m) { return d.re.test(m.name || ""); }) : [];
  }
  function diagInfo(buf, maps, key) {
    var d = DIAG[key]; if (!d) return null;
    var ms = diagMaps(maps, key), val = 0;
    ms.forEach(function (m) {
      for (var i = 0; i < m.nx * m.ny; i++) {
        var v = realOf(u16(buf, m.a + 2 * i), d.fac, d.off, d.sg);
        if (v > val) val = v;
      }
    });
    return { maps: ms.length, value: Math.round(val * 100) / 100, unit: d.unit, min: d.min, max: d.max };
  }
  function diagSet(buf, maps, key, value) {
    var d = DIAG[key]; if (!d) return { maps: 0, cells: 0, raw: null };
    value = Number(value);
    if (!isFinite(value)) value = d.min;
    value = Math.max(d.min, Math.min(d.max, value));
    var raw = rawOf(value, d.fac, d.off, d.sg);
    var ms = diagMaps(maps, key), cells = 0;
    ms.forEach(function (m) {
      for (var i = 0; i < m.nx * m.ny; i++) {
        var o = m.a + 2 * i;
        if (u16(buf, o) !== raw) { buf[o] = raw & 0xFF; buf[o + 1] = (raw >> 8) & 0xFF; cells++; }
      }
    });
    return { maps: ms.length, cells: cells, value: value, raw: raw, unit: d.unit };
  }
  function diagIQInfo(buf, maps) {
    var r = diagInfo(buf, maps, "iq");
    return { maps: r.maps, mg: r.value };
  }
  function setDiagIQ(buf, maps, mg) {
    var r = diagSet(buf, maps, "iq", mg);
    return { maps: r.maps, cells: r.cells, mg: r.value, raw: r.raw };
  }

  // Conservative turbo ceiling helper: cap boost requests and protect maps at
  // the selected turbo's envelope. It never raises a map.
  function turboCap(buf, maps, maxBoost) {
    maxBoost = Number(maxBoost);
    if (!isFinite(maxBoost) || maxBoost < 1000) return { maps: 0, cells: 0, maxBoost: null };
    var ms = roleMaps(maps, /^Boost target map$|^Boost limit map$|^Limit of overboost protection/i);
    var mapsChanged = 0, cells = 0;
    ms.forEach(function (m) {
      var hit = 0, n = m.nx * m.ny;
      for (var i = 0; i < n; i++) {
        var o = m.a + 2 * i, raw = u16(buf, o);
        var v = realOf(raw, m.fac, m.off, m.sg);
        if (v > maxBoost + 1e-6) {
          var nr = rawOf(maxBoost, m.fac, m.off, m.sg);
          if (nr !== raw) { buf[o] = nr & 0xFF; buf[o + 1] = (nr >> 8) & 0xFF; cells++; hit++; }
        }
      }
      if (hit) mapsChanged++;
    });
    return { maps: mapsChanged, cells: cells, maxBoost: maxBoost };
  }

  // Set the boost target and both limiter families so their peaks match the
  // selected turbo envelope. This is the "pick the turbo" side of Codings;
  // it may raise or lower, so the UI always previews it first.
  function turboApply(buf, maps, maxBoost) {
    maxBoost = Number(maxBoost);
    if (!isFinite(maxBoost) || maxBoost < 1000) return { maps: 0, cells: 0, maxBoost: null };
    var ms = roleMaps(maps, /^Boost target map$|^Boost limit map$|^Limit of overboost protection/i);
    var changedMaps = 0, cells = 0, peaks = [];
    ms.forEach(function (m) {
      var n = m.nx * m.ny, peak = -Infinity;
      for (var i = 0; i < n; i++) {
        var v = realOf(u16(buf, m.a + 2 * i), m.fac, m.off, m.sg);
        if (v > peak) peak = v;
      }
      if (!(peak > 0)) return;
      var factor = maxBoost / peak;
      if (Math.abs(factor - 1) < 0.002) return;
      var c = scaleMap(buf, m, factor);
      if (c) {
        changedMaps++; cells += c;
        peaks.push({ name: m.name, before: Math.round(peak), after: maxBoost });
      }
    });
    return { maps: changedMaps, cells: cells, maxBoost: maxBoost, peaks: peaks };
  }

  // Quick tune presets.  The preview path uses a buffer copy; the apply path
  // uses the live S.buf.  All edits are calibration-only and are resealed by
  // the caller before they can be downloaded.
  function quickTune(buf, maps, opts) {
    opts = opts || {};
    var out = [], total = 0;
    function add(id, label, r, detail) {
      out.push({ id: id, label: label, maps: r.maps || 0, cells: r.cells || 0, detail: detail || null });
      total += (r.cells || 0);
    }
    if (opts.deepIdle) add("deepIdle", "Deep idle", deepIdle(buf, maps,
      opts.idleRpm || 1000, opts.idleIq == null ? 15 : opts.idleIq));
    if (opts.removeChoo) add("removeChoo", "Remove turbo choo", vntZeroLoad(buf, maps,
      opts.flutterRpmMin == null ? 1150 : opts.flutterRpmMin,
      opts.flutterRpmMax == null ? 3507 : opts.flutterRpmMax, 100));
    if (opts.enableChoo) add("enableChoo", "Enable turbo choo (VNT flutter)", vntZeroLoad(buf, maps,
      opts.flutterRpmMin == null ? 1150 : opts.flutterRpmMin,
      opts.flutterRpmMax == null ? 3507 : opts.flutterRpmMax, 0));
    if (opts.hotStart) {
      var hs = hotStartFix(buf, maps, opts.hotStartMg);
      add("hotStart", "Hot start fix", hs, hs.mg);
    }
    if (opts.injectorDuration) {
      var sd = scaleDuration(buf, maps, opts.injectorDurationPct);
      add("injectorDuration", "Injector duration", sd, sd.pct);
    }
    if (opts.smokeLimiter) add("smokeLimiter", "Smoke limiter", smokeCopy(buf, maps));
    return { presets: out, totalCells: total };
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

  var VANE_SIG = "e6 f4 08 e9 84 04 be cc";
  var VANE_INSTALLED_SIG = "e6 f4 08 e9 da";
  var VANE_STUB_HEX = "ecf2f3f439c74941ed4df2f236c746f2c012ed4846f24006fd45f3f443c747f41e00ed40f3f42ec847f45a002d0fe6f5d007f6f52cc8e114f7f42bc8e174f7f42ac8e7f45a00f7f42ec80d27f3f42ac82941f7f42ac83d21e174f7f42ac8f2f52cc8f3f42bc849413d0b06f5640046f53421fd10e6f53421e104f7f42bc80d0a26f5640046f5d0079d05e6f5d007e114f7f42bc8f6f52cc80d00f2f52cc8b854fcf2db00f2f2beccb824fcf2db00";
  var VANE_STUB = [];
  VANE_STUB_HEX.replace(/../g, function (x) { VANE_STUB.push(parseInt(x, 16)); });
  var VANE_NEED = Math.max(256, VANE_STUB.length + 32);
  function vaneW16(arr, o, v) { arr[o] = v & 0xFF; arr[o + 1] = (v >> 8) & 0xFF; }
  function vaneInfo(buf, can) {
    var hits = aobFind(buf, VANE_SIG, 0, buf.length);
    if (!hits.length) {
      if (aobFind(buf, VANE_INSTALLED_SIG, 0, buf.length).length) return { ok: false, installed: true, why: "vane sweep already installed" };
      return { ok: false, why: "no N75 output-write signature in this file" };
    }
    if (!can || !can.can280 || !can.can288) return { ok: false, why: "CAN 0x280/0x288 buffers not found" };
    var stubOff = -1;
    for (var i = 0x10000; i < 0x40000 - VANE_NEED; i++) {
      if (buf[i] !== 0xC3) continue;
      var j = i; while (j < 0x40000 && buf[j] === 0xC3) j++;
      if (j - i >= VANE_NEED) { stubOff = i; break; }
      i = j;
    }
    if (stubOff < 0) return { ok: false, why: "no free flash for the 174-byte stub" };
    return { ok: true, hookPos: hits[0], hookOff: hits[0] + 4, stubOff: stubOff };
  }
  function vaneSweep(buf, opts) {
    opts = opts || {};
    var can = opts.can;
    var info = vaneInfo(buf, can);
    if (!info.ok) return info;
    var minPct = Number(opts.minPct), maxPct = Number(opts.maxPct), stepPct = Number(opts.stepPct), calls = Number(opts.callsPerStep);
    if (!isFinite(minPct)) minPct = 20;
    if (!isFinite(maxPct)) maxPct = 85;
    if (!isFinite(stepPct)) stepPct = 1;
    if (!isFinite(calls)) calls = 8;
    minPct = Math.max(0, Math.min(100, minPct));
    maxPct = Math.max(0, Math.min(100, maxPct));
    stepPct = Math.max(0.01, Math.min(100, stepPct));
    calls = Math.round(calls);
    if (calls < 2) calls = 2;
    if (calls > 16) calls = 16;
    if (!(maxPct > minPct)) return { ok: false, why: "max duty must be above min duty" };
    var minRaw = Math.round(minPct * 100), maxRaw = Math.round(maxPct * 100), stepRaw = Math.round(stepPct * 100);
    if (stepRaw < 1) stepRaw = 1;
    var stub = VANE_STUB.slice();
    vaneW16(stub, 0x04, can.can280 + 7);
    vaneW16(stub, 0x0C, can.can280 + 4);
    vaneW16(stub, 0x1C, can.can288 + 5);
    [0x30, 0x86, 0x8C].forEach(function (o) { vaneW16(stub, o, minRaw); });
    [0x70, 0x76].forEach(function (o) { vaneW16(stub, o, maxRaw); });
    [0x6C, 0x82].forEach(function (o) { vaneW16(stub, o, stepRaw); });
    stub[0x3D] = ((calls - 1) << 4) | 0x04;
    stub[0x59] = ((calls - 1) << 4) | 0x04;
    for (var k = 0; k < stub.length; k++) buf[info.stubOff + k] = stub[k];
    var cpu = info.stubOff + 0x80000;
    buf[info.hookOff] = 0xDA;
    buf[info.hookOff + 1] = (cpu >> 16) & 0xFF;
    buf[info.hookOff + 2] = cpu & 0xFF;
    buf[info.hookOff + 3] = (cpu >> 8) & 0xFF;
    return { ok: true, hookOff: info.hookOff, stubOff: info.stubOff, minPct: minPct, maxPct: maxPct, stepPct: stepPct, callsPerStep: calls };
  }

  root.EDC_TUNING = {
    turboLimit: turboLimit, turboCheck: turboCheck,
    vaneInfo: vaneInfo, vaneSweep: vaneSweep,
    airMassMaps: airMassMaps, soiMaps: soiMaps,
    scaleAirMass: scaleAirMass, scaleAxis: scaleAxis,
    syncTargets: syncTargets, syncMaps: syncMaps, smokyTargets: smokyTargets,
    n75Maps: n75Maps, deepIdle: deepIdle, vntFlutter: vntFlutter, vntZeroLoad: vntZeroLoad,
    hotStartFix: hotStartFix, scaleDuration: scaleDuration, scaleInjectorRange: scaleInjectorRange,
    smokeCopyPlan: smokeCopyPlan, smokeCopy: smokeCopy, quickTune: quickTune,
    injectorFlows: INJECTOR_FLOWS, injectorFlow: injectorFlow, lightLoadTrim: lightLoadTrim, diagIQInfo: diagIQInfo,
    setDiagIQ: setDiagIQ, diagInfo: diagInfo, diagSet: diagSet,
    turboCap: turboCap, turboApply: turboApply,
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
