















(function (root) {
  "use strict";

  var VTYPE = { u8: 1, s8: 1, u16: 2, s16: 2, u32: 4, s32: 4 };

  function parse(text) {
    var defs = [], cur = null;
    var lines = text.split(/\r?\n/);
    for (var i = 0; i < lines.length; i++) {
      var line = lines[i];
      if (line.indexOf("#!") === 0) {
        var m = /^#!(\w+)\s*(.*)$/.exec(line);
        if (!m) continue;
        var key = m[1], val = m[2].trim();
        if (key === "ref" && cur && cur.objects.length) {
          cur = { file: key, objects: [], format: cur.format || "edcdef" };
          defs.push(cur);
        }
        if (key === "file") {
          cur = { file: val, objects: [], format: "edcdef" };
          defs.push(cur);
          continue;
        }
        if (!cur) {
          if (["bmwpack", "bmwdde3"].indexOf(key) >= 0) {
            cur = { file: key, objects: [], format: key };
            defs.push(cur);
            continue;
          }
          continue;
        }
        if (key === "match") { cur.matchProject = val.replace(/^project\s+/, ""); }
        else if (key === "hex") { cur.hex = cur.hex || []; cur.hex.push(val); }
        else if (key === "block") { cur.block = val; }
        else if (key === "objects" || key === "end") { continue; }
        else if (["bmwpack", "bmwdde3"].indexOf(key) >= 0) { cur.format = key; }
        else cur[key] = val;
        continue;
      }
      if (!cur) continue;
      if (/^addr\tkind/.test(line)) continue;
      var f = line.split("\t");
      if (f.length < 11) continue;
      var addr = parseInt(f[0], 16);
      if (isNaN(addr)) continue;
      cur.objects.push({
        addr: addr, kind: f[1], sym: f[2], label: f[3], cat: f[4],
        nx: parseInt(f[5], 10) || 1, ny: parseInt(f[6], 10) || 1,
        vtype: (f[7] || "u16").toLowerCase(), colmajor: f[8] === "1",
        corr: parseFloat(f[9]), off: parseFloat(f[10]) || 0,
        units: f[11] || "", desc: f[12] || "",
        xaxis: f[13] || "", yaxis: f[14] || ""
      });
    }
    defs.forEach(function (d) {
      if (!d.corr) d.corr = 1;
      if (isNaN(d.corr)) d.corr = 1;
      if (!isFinite(d.off)) d.off = 0;
    });
    return defs;
  }

  function asciiOf(buf) {
    var s = "", step = 0x8000;
    for (var i = 0; i < buf.length; i += step) {
      var end = Math.min(i + step, buf.length);
      for (var j = i; j < end; j++) s += String.fromCharCode(buf[j]);
    }
    return s;
  }

  function score(def, ascii) {
    var sc = 0;
    if (def.software && ascii.indexOf(def.software) >= 0) sc += 5;
    if (def.matchProject && ascii.indexOf(def.matchProject) >= 0) sc += 4;
    if (def.id && ascii.indexOf(def.id) >= 0) sc += 2;
    if (def.name && ascii.indexOf(def.name) >= 0) sc += 2;
    if (def.ref && ascii.indexOf(def.ref) >= 0) sc += 2;
    return sc;
  }

  function match(defs, buf) {
    var ascii = asciiOf(buf), best = null, bestScore = 0;
    defs.forEach(function (d) {
      var sc = score(d, ascii);
      if (sc > bestScore) { bestScore = sc; best = d; }
    });
    return best;
  }

  function sizeOf(o) { return VTYPE[o.vtype] || 2; }

  function rawAt(buf, o, idx) {
    var off = o.addr + sizeOf(o) * idx;
    if (off < 0 || off + sizeOf(o) > buf.length) return 0;
    var v = 0, n = sizeOf(o);
    for (var k = 0; k < n; k++) v |= buf[off + k] << (8 * k);
    if (o.vtype === "s8" && v >= 0x80) v -= 0x100;
    else if (o.vtype === "s16" && v >= 0x8000) v -= 0x10000;
    else if (o.vtype === "s32" && v >= 0x80000000) v -= 0x100000000;
    return v;
  }
  function realAt(buf, o, idx) { return rawAt(buf, o, idx) * o.corr + o.off; }

  function writeAt(buf, o, idx, real) {
    var n = sizeOf(o), off = o.addr + n * idx;
    if (off < 0 || off + n > buf.length) return false;
    var raw = Math.round((real - o.off) / (o.corr || 1));
    var min = 0, max = Math.pow(2, 8 * n) - 1;
    if (o.vtype.charAt(0) === "s") {
      min = -Math.pow(2, 8 * n - 1); max = Math.pow(2, 8 * n - 1) - 1;
    }
    raw = Math.max(min, Math.min(max, raw));
    if (raw < 0) raw += Math.pow(2, 8 * n);
    for (var k = 0; k < n; k++) buf[off + k] = (raw >> (8 * k)) & 0xFF;
    return true;
  }

  function axisOf(def, o) {
    if (!o.xaxis) return null;
    for (var i = 0; i < def.objects.length; i++) if (def.objects[i].sym === o.xaxis) return def.objects[i];
    return null;
  }
  function yaxisOf(def, o) {
    if (!o.yaxis) return null;
    for (var i = 0; i < def.objects.length; i++) if (def.objects[i].sym === o.yaxis) return def.objects[i];
    return null;
  }

  function supported(def) {
    return !!def && def.objects.length > 0;
  }

  root.EDC_DEFS = {
    parse: parse, match: match, score: score, supported: supported,
    rawAt: rawAt, realAt: realAt, writeAt: writeAt, axisOf: axisOf, yaxisOf: yaxisOf,
    sizeOf: sizeOf, VTYPE: VTYPE
  };
  if (typeof module !== "undefined" && module.exports) module.exports = root.EDC_DEFS;
})(typeof window !== "undefined" ? window : this);
