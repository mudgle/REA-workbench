














(function (root) {
  "use strict";

  var ROLES = [
    { role: "fuel", cap: "fuel", test: /^(driver wish|torque limiter|smoke limiter|IQ by MAP limiter)$/i },
    { role: "fuel", cap: "fuel", test: /drivers wish limiter line/i },
    { role: "boost", cap: "boost", test: /^boost target map/i },
    { role: "boostLimit", cap: "boostCeiling", test: /^boost limit map$|^limit of overboost protection/i },
    { role: "n75", test: /^N75 duty cycle$/i },
    { role: "duration", test: /^injector duration \d+$/i }
  ];

  function roleOf(name) {
    for (var i = 0; i < ROLES.length; i++) if (ROLES[i].test.test(name || "")) return ROLES[i];
    return null;
  }

  function clamp(v, lo, hi) { return v < lo ? lo : (v > hi ? hi : v); }
  function u16(buf, o) { return buf[o] | (buf[o + 1] << 8); }
  function setU16(buf, o, v) { buf[o] = v & 0xFF; buf[o + 1] = (v >> 8) & 0xFF; }
  function realOf(raw, fac, off, sg) {
    if (sg && raw >= 0x8000) raw -= 0x10000;
    return raw * (fac != null ? fac : 1) + (off || 0);
  }
  function rawOf(real, fac, off, sg) {
    var raw = Math.round((real - (off || 0)) / (fac != null && fac !== 0 ? fac : 1));
    if (sg && raw < 0) raw += 0x10000;
    return clamp(raw, 0, 0xFFFF);
  }

  
  var E = {
    cc: 3, cyl: 4, redline: 15, torqueRpm: 16, hp: 18, nm: 19, stockIq: 20,
    fuelTarget: 23, fuelCap: 24, boostTarget: 25, boostCeiling: 26
  };

  
  function airMg(rpm, boostMbar, cc, cyl) {
    var p = Math.max(200, boostMbar) * 100;            
    var T = 273.15 + 40;
    var rho = p / (287.05 * T);                        
    var vcyl = (cc / Math.max(1, cyl)) * 1e-6;         
    return rho * vcyl * 0.9 * 1e6;                     
  }
  function lambdaAt(iqMg, air) { return iqMg > 0 ? air / (iqMg * 14.5) : Infinity; }

  function targetsFor(engineRow, preset, custom) {
    if (!engineRow) return null;
    var fuel = parseFloat(engineRow[E.fuelTarget]), cap = parseFloat(engineRow[E.fuelCap]);
    var boost = parseFloat(engineRow[E.boostTarget]), ceil = parseFloat(engineRow[E.boostCeiling]);
    var stock = parseFloat(engineRow[E.stockIq]);
    var cc = parseFloat(engineRow[E.cc]) || 1896, cyl = parseFloat(engineRow[E.cyl]) || 4;
    var tq = parseFloat(engineRow[E.torqueRpm]) || 1900, redline = parseFloat(engineRow[E.redline]) || 4700;
    if (!isFinite(fuel)) fuel = stock * 1.15;
    if (!isFinite(cap)) cap = fuel * 1.15;
    if (!isFinite(boost)) boost = 2000;
    if (!isFinite(ceil)) ceil = boost + 150;
    var plateau = null;
    if (preset === "plus") { fuel = cap; boost = ceil; }
    
    
    if (preset === "stage3") {
      fuel = Math.min(cap, (isFinite(stock) ? stock : fuel / 1.23) * 1.55);
      boost = Math.min(ceil, boost * 1.10);
      plateau = Math.round(fuel * 0.93 * 10) / 10;
    }
    
    
    
    if (preset === "stage2") {
      fuel = Math.min(cap, (isFinite(stock) ? stock : fuel / 1.23) * 1.45);
      boost = Math.min(ceil, boost + 50);
      plateau = Math.round(fuel * 0.93 * 10) / 10;
    }
    
    
    
    
    
    
    
    if (preset === "measured") {
      fuel = Math.min(cap, (isFinite(stock) ? stock : fuel / 1.23) * 1.20);
    }
    if (preset === "smoky") {
      boost = Math.max(1200, boost - 300);
      fuel = Math.min(cap, airMg(tq, boost, cc, cyl) / (14.5 * 1.08));
    }
    if (preset === "custom" && custom) {
      if (isFinite(custom.fuel)) fuel = Math.min(cap, Math.max(stock || 0, custom.fuel));
      if (isFinite(custom.boost)) boost = Math.min(ceil, Math.max(1000, custom.boost));
    }
    var nmPerMg = (isFinite(parseFloat(engineRow[E.nm])) && stock > 0) ? parseFloat(engineRow[E.nm]) / stock : 5.0;
    return {
      fuel: fuel, cap: cap, boost: boost, ceiling: ceil, stockIq: stock,
      stockHp: engineRow[E.hp], stockNm: engineRow[E.nm],
      engine: engineRow[0], family: engineRow[1], turbo: engineRow[12],
      cc: cc, cyl: cyl, torqueRpm: tq, redline: redline,
      nmPerMg: nmPerMg,
      fuelGain: isFinite(stock) && stock > 0 ? fuel / stock : null,
      torquePlateau: plateau,
      preset: preset || "stage1"
    };
  }

  
  function lambdaFloor(rpm, t) {
    var x = clamp((rpm - t.torqueRpm) / Math.max(1, t.redline - t.torqueRpm), 0, 1);
    return 1.18 + 0.12 * x;
  }

  
  function fuelCurve(rpm, t) {
    if (rpm <= t.torqueRpm) return t.fuel;
    var per = (rpm - t.torqueRpm) / 100 * 0.004;   
    return t.fuel * Math.max(0.9, 1 - per);
  }

  
  
  function robustPeak(vals) {
    if (!vals.length) return 0;
    vals.sort(function (a, b) { return a - b; });
    return vals[Math.min(vals.length - 1, Math.floor(vals.length * 0.99))];
  }

  function axisVals(buf, addr, n, f, o) {
    var out = [];
    if (!addr) return out;
    for (var i = 0; i < n; i++) out.push(u16(buf, addr + 2 * i) * (f != null ? f : 1) + (o || 0));
    return out;
  }

  
  function rpmAxis(buf, m) {
    function looks(vals) {
      if (!vals.length) return false;
      for (var i = 0; i < vals.length; i++) if (vals[i] < 250 || vals[i] > 8000) return false;
      return vals.length >= 2;
    }
    var xs = axisVals(buf, m.xa, m.nx, m.xf, m.xo);
    if (looks(xs)) return { which: "x", vals: xs };
    var ys = axisVals(buf, m.ya, m.ny, m.yf, m.yo);
    if (looks(ys)) return { which: "y", vals: ys };
    return null;
  }

  function plan(buf, maps, engineRow, opts) {
    opts = opts || {};
    var t = targetsFor(engineRow, opts.preset || "stage1", opts.custom);
    if (!t) return { error: "no engine preset", items: [], skipped: [] };
    var out = { targets: t, items: [], skipped: [], notes: [] };
    var capFor = { fuel: t.cap, boost: t.boost, boostCeiling: t.ceiling };
    var airAtTarget = airMg(t.torqueRpm, t.boost, t.cc, t.cyl);

    maps.forEach(function (m) {
      if (!m.name || m.source === "structural") return;
      var r = roleOf(m.name);
      if (!r) return;
      if (r.role === "n75" && opts.n75 === false) return;
      if (r.role === "duration" && opts.duration === false) return;

      var n = m.nx * m.ny, peak = -Infinity, i, all = [];
      for (i = 0; i < n; i++) {
        var real = realOf(u16(buf, m.a + 2 * i), m.fac, m.off, m.sg);
        all.push(real);
        if (real > peak) peak = real;
      }
      if (!isFinite(peak)) return;
      var peakHi = peak;
      peak = robustPeak(all);
      if (!isFinite(peak) || peak <= 0) return;

      if (r.role === "boost" && t.preset === "stage2") return;
      
      if (r.role === "fuel" && peak > 90) {
        out.skipped.push({ name: m.name, role: r.role, a: m.a, peak: peak, why: "percentage map" });
        return;
      }
      var factor = 1, cap = capFor[r.cap];
      var isTorque = /torque limiter/i.test(m.name || "");
      if (r.role === "fuel") factor = clamp(t.fuel / peak, 1, 1.45);
      else if (r.role === "boost") factor = clamp(t.boost / peak, 1, 1.35);
      else if (r.role === "boostLimit") factor = clamp(t.ceiling / peak, 1, 1.20);
      else if (r.role === "n75") factor = (t.preset === "measured" ? 1 : 1.05);
      else if (r.role === "duration") factor = (t.preset === "stage2" || t.preset === "stage3" ? 1.02 : (t.preset === "measured" ? 1 : 1.05));
      if (r.role === "fuel" && isTorque && t.torquePlateau) cap = t.torquePlateau;
      
      
      if (r.role === "fuel" && isTorque && t.preset === "measured") { factor = 1.30; cap = 95; }
      if (r.role === "fuel" && /driver wish/i.test(m.name || "") && t.preset === "measured") { factor = 1.08; cap = 100; }
      if (r.role === "fuel" && /IQ by MAP/i.test(m.name || "") && t.preset === "stage2") cap = t.fuel * 1.08;
      if (r.role === "boostLimit" && t.preset === "stage2") cap = Math.min(cap, t.boost + 35);

      var lowers = t.torquePlateau != null && cap === t.torquePlateau && peakHi > cap + 1e-6;
      if (factor <= 1.0005 && !lowers) {
        out.skipped.push({ name: m.name, role: r.role, a: m.a, peak: peak, why: "already at/above target" });
        return;
      }

      var rpmA = r.role === "fuel" ? rpmAxis(buf, m) : null;
      var cells = [], newPeak = -Infinity, changed = 0, lam = 0;
      for (var k = 0; k < n; k++) {
        var off = m.a + 2 * k, raw = u16(buf, off);
        var cur = realOf(raw, m.fac, m.off, m.sg);
        
        
        if (Math.abs(cur) > Math.abs(peak) * 3 + 0.5) {
          cells.push({ off: off, old: raw, nu: raw });
          continue;
        }
        var v = cur * factor;
        var isDriver = /driver wish/i.test(m.name || "");
        var isPlateau = !!(t.torquePlateau && isTorque);
        var noTarget = t.preset === "measured" && (isTorque || isDriver);
        if (r.role === "fuel") {
          if (!isPlateau && !noTarget) {
            var rpm = 0;
            if (rpmA) {
              var row = Math.floor(k / m.nx), col = k % m.nx;
              var idx = rpmA.which === "x" ? col : row;
              rpm = rpmA.vals[Math.min(idx, rpmA.vals.length - 1)] || 0;
            }
            var tgt = rpm ? fuelCurve(rpm, t) : t.fuel;
            var lf = rpm ? lambdaFloor(rpm, t) : 1.18;
            var air = rpm ? airMg(rpm, t.boost, t.cc, t.cyl) : airAtTarget;
            var airCap = air / (14.5 * lf);
            v = Math.max(cur, Math.min(v, tgt, airCap));   
          }
        }
        if (cap != null) v = Math.min(v, cap);
        var nr = rawOf(v, m.fac, m.off, m.sg);
        cells.push({ off: off, old: raw, nu: nr });
        if (nr !== raw) changed++;
        var nv = realOf(nr, m.fac, m.off, m.sg);
        if (nv > newPeak) { newPeak = nv; }
        var nlam = lambdaAt(nv, airAtTarget);
        if (nlam < lam || lam === 0) lam = nlam;
      }
      if (!changed) {
        out.skipped.push({ name: m.name, role: r.role, a: m.a, peak: peak, why: "clamped at cap" });
        return;
      }
      out.items.push({
        name: m.name, role: r.role, a: m.a, nx: m.nx, ny: m.ny,
        fac: m.fac, off: m.off, sg: m.sg, peak: peak, newPeak: newPeak,
        factor: factor, cells: cells, changed: changed, cap: cap,
        lambda: r.role === "fuel" ? lam : null,
        nm: r.role === "fuel" ? newPeak * t.nmPerMg : null
      });
    });

    if (!out.items.length) out.notes.push("Every matching limiter is already at or above the preset target.");
    if (t.fuel > t.cap + 1e-6) out.notes.push("Fuel target is above the stock injector cap — clamped to " + t.cap + " mg.");
    if (t.boost > t.ceiling + 1e-6) out.notes.push("Boost target is above the stock turbo ceiling — clamped to " + t.ceiling + " mbar.");
    var lamPeak = lambdaAt(t.fuel, airAtTarget);
    if (lamPeak < 1.15) out.notes.push("λ at peak torque would be " + lamPeak.toFixed(2) + " — below the 1.15 floor; reduce the fuel target.");
    out.review = {
      airMg: airAtTarget,
      lambda: lamPeak,
      torqueNm: t.fuel * t.nmPerMg,
      fuelCurve: [t.torqueRpm, t.redline].map(function (r) {
        return { rpm: r, fuel: fuelCurve(r, t), lambda: lambdaAt(fuelCurve(r, t), airMg(r, t.boost, t.cc, t.cyl)) };
      })
    };
    return out;
  }

  function apply(buf, planObj) {
    var n = 0;
    planObj.items.forEach(function (it) {
      it.cells.forEach(function (c) { setU16(buf, c.off, c.nu); n++; });
    });
    return n;
  }

  root.EDC_STAGE1 = {
    plan: plan, apply: apply, roleOf: roleOf, targetsFor: targetsFor,
    airMg: airMg, lambdaAt: lambdaAt, lambdaFloor: lambdaFloor, fuelCurve: fuelCurve,
    ROLES: ROLES
  };
  if (typeof module !== "undefined" && module.exports) module.exports = root.EDC_STAGE1;
})(typeof window !== "undefined" ? window : this);
