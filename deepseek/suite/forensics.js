// Offline forensic helpers for the EDC15P web suite.
// These routines only inspect the bytes of files already opened in the browser.
(function (global) {
  "use strict";

  // Compact SHA-256 for report fingerprints. Returns lowercase hex.
  function sha256(bytes) {
    var K = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
      0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
      0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
      0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
      0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
      0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
      0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
      0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
    var H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
    var msg = bytes, len = msg.length, bitLen = len * 8;
    var padded = new Uint8Array((((len + 9 + 63) >> 6) << 6));
    padded.set(msg); padded[len] = 0x80;
    for (var i = 0; i < 8; i++) padded[padded.length - 1 - i] = Math.floor(bitLen / Math.pow(2, 8 * i)) & 255;
    var W = new Uint32Array(64);
    for (var off = 0; off < padded.length; off += 64) {
      for (i = 0; i < 16; i++) W[i] = ((padded[off + 4*i] << 24) | (padded[off + 4*i + 1] << 16) | (padded[off + 4*i + 2] << 8) | padded[off + 4*i + 3]) >>> 0;
      for (i = 16; i < 64; i++) {
        var x = W[i - 15], y = W[i - 2];
        var s0 = ((x >>> 7) | (x << 25)) ^ ((x >>> 18) | (x << 14)) ^ (x >>> 3);
        var s1 = ((y >>> 17) | (y << 15)) ^ ((y >>> 19) | (y << 13)) ^ (y >>> 10);
        W[i] = (W[i - 16] + s0 + W[i - 7] + s1) >>> 0;
      }
      var a = H[0], b = H[1], c = H[2], d = H[3], e = H[4], f = H[5], g = H[6], h = H[7];
      for (i = 0; i < 64; i++) {
        var S1 = ((e >>> 6) | (e << 26)) ^ ((e >>> 11) | (e << 21)) ^ ((e >>> 25) | (e << 7));
        var ch = (e & f) ^ (~e & g);
        var t1 = (h + S1 + ch + K[i] + W[i]) >>> 0;
        var S0 = ((a >>> 2) | (a << 30)) ^ ((a >>> 13) | (a << 19)) ^ ((a >>> 22) | (a << 10));
        var maj = (a & b) ^ (a & c) ^ (b & c);
        var t2 = (S0 + maj) >>> 0;
        h = g; g = f; f = e; e = (d + t1) >>> 0; d = c; c = b; b = a; a = (t1 + t2) >>> 0;
      }
      H[0] = (H[0] + a) >>> 0; H[1] = (H[1] + b) >>> 0; H[2] = (H[2] + c) >>> 0; H[3] = (H[3] + d) >>> 0;
      H[4] = (H[4] + e) >>> 0; H[5] = (H[5] + f) >>> 0; H[6] = (H[6] + g) >>> 0; H[7] = (H[7] + h) >>> 0;
    }
    return H.map(function (v) { return ("00000000" + v.toString(16)).slice(-8); }).join("");
  }

  function findSeq(buf, seq, from, to) {
    var end = Math.min(buf.length, to == null ? buf.length : to) - seq.length;
    for (var i = Math.max(0, from || 0); i <= end; i++) {
      var ok = true;
      for (var j = 0; j < seq.length; j++) if (buf[i + j] !== seq[j]) { ok = false; break; }
      if (ok) return i;
    }
    return -1;
  }
  function hex4(n) { return "0x" + (n >>> 0).toString(16).toUpperCase().padStart(4, "0"); }
  function h8(n) { return "0x" + (n >>> 0).toString(16).toUpperCase(); }

  // The CANBOOST V3 4BAR patch is a small C166 routine ending in a visible
  // author tag. Verify its structural bytes before giving it a name; a bare
  // string is not enough evidence for a code finding.
  function scanCustom(buf) {
    var out = [], marker = "MOD.BY.CH4IST0";
    if (!buf || buf.length < 0x20000) return out;
    for (var mi = 0; mi <= buf.length - marker.length; mi++) {
      var hit = true;
      for (var k = 0; k < marker.length; k++) if (buf[mi + k] !== marker.charCodeAt(k)) { hit = false; break; }
      if (!hit) continue;
      var stub = mi - 0x64;
      if (stub < 0x10000 || stub + 0x72 > buf.length ||
          !(buf[stub] === 0xEC && buf[stub + 1] === 0x88 && buf[stub + 2] === 0xEC && buf[stub + 3] === 0xF5)) {
        out.push({ id: "custom-marker", severity: "warn", title: "Custom code marker found",
          marker: marker, off: mi, len: marker.length, detail: "ASCII marker present; routine structure did not match the known CANBOOST signature." });
        continue;
      }
      var a4 = findSeq(buf, [0xF2, 0xF4], stub + 4, stub + 0x20);
      var a5 = findSeq(buf, [0xF2, 0xF5], stub + 8, stub + 0x40);
      var store = findSeq(buf, [0xF7, 0xFA], stub + 0x20, stub + 0x62);
      var inputA = a4 >= 0 ? (buf[a4 + 2] | (buf[a4 + 3] << 8)) : null;
      var inputB = a5 >= 0 ? (buf[a5 + 2] | (buf[a5 + 3] << 8)) : null;
      var output = store >= 0 ? (buf[store + 2] | (buf[store + 3] << 8)) : null;
      var cpu = stub + 0x80000, hook = -1;
      for (var p = 0; p < buf.length - 4; p++) {
        if (buf[p] === 0xDA) {
          var target = (buf[p + 1] << 16) | (buf[p + 3] << 8) | buf[p + 2];
          if (target === cpu) { hook = p; break; }
        }
      }
      var fields = output === 0xCB17 ?
        "CAN 0x380 Motor_3 byte 7 (normally DK / throttle angle)" :
        ("RAM " + (output == null ? "unknown" : h8(output)));
      out.push({
        id: "canboost-v3", severity: "warn", title: "Known custom CAN boost code detected",
        marker: marker, off: stub, len: 0x72, markerOff: mi, markerLen: marker.length,
        hookOff: hook, hookLen: hook >= 0 ? 4 : 0, inputA: inputA, inputB: inputB, output: output,
        detail: "C166 routine at file " + h8(stub) + " computes a byte from RAM " + hex4(inputA || 0) + " and " + hex4(inputB || 0) +
          ", writes it to " + hex4(output || 0) + " (" + fields + "). It returns R4=0x1226 for the original caller." +
          (hook >= 0 ? " Injected CALL at file " + h8(hook) + "." : " No injected CALL was found.")
      });
    }
    return out;
  }

  function checksumFields(lay) {
    if (!lay || !lay.blocks) return [];
    return lay.blocks.map(function (b) { return { start: b.end - 4, end: b.end - 1, blockEnd: b.end }; });
  }
  function overlaps(a, b) { return a.start <= b.end && a.end >= b.start; }

  // Byte-level audit of current image against the loaded reference.
  function diffImages(cur, ref, maps, lay, findings) {
    if (!cur || !ref || cur.length !== ref.length) return null;
    var rawRanges = [], out = [], start = -1;
    for (var i = 0; i <= cur.length; i++) {
      var diff = i < cur.length && cur[i] !== ref[i];
      if (diff && start < 0) start = i;
      if (!diff && start >= 0) { rawRanges.push({ start: start, end: i - 1, len: i - start }); start = -1; }
    }
    var ck = checksumFields(lay), custom = (findings || []).slice();
    var bytes = 0, kinds = { checksum: 0, "custom-code": 0, map: 0, "outside-maps": 0 };
    var changedMaps = {};
    rawRanges.forEach(function (r) {
      bytes += r.len;
      var isCk = ck.some(function (c) { return r.start >= c.start && r.end <= c.end; });
      var customHits = [];
      custom.forEach(function (f) {
        if (f.off != null && f.len && overlaps(r, { start: f.off, end: f.off + f.len - 1 })) customHits.push(f.title + " (stub)");
        if (f.hookOff != null && f.hookOff >= 0 && f.hookLen && overlaps(r, { start: f.hookOff, end: f.hookOff + f.hookLen - 1 })) customHits.push(f.title + " (hook CALL)");
      });
      var mapHits = (maps || []).filter(function (m) { return m.lo != null && m.hi != null && r.end >= m.lo && r.start <= m.hi; });
      var kind, detail;
      if (isCk) { kind = "checksum"; detail = "Stored checksum field"; }
      else if (customHits.length) { kind = "custom-code"; detail = customHits.join(", "); }
      else if (mapHits.length) {
        kind = "map"; detail = mapHits.slice(0, 4).map(function (m) { return m.name; }).join("; ") + (mapHits.length > 4 ? " +" + (mapHits.length - 4) : "");
        mapHits.forEach(function (m) { changedMaps[m.a] = true; });
      } else { kind = "outside-maps"; detail = "Code immediate, injected stub, checksum-adjacent data or unknown region outside identified maps"; }
      kinds[kind] += r.len;
      out.push({ start: r.start, end: r.end, len: r.len, kind: kind, detail: detail });
    });
    return { fileBytes: cur.length, bytes: bytes, regionCount: out.length, ranges: out, kinds: kinds,
      changedMapAddresses: Object.keys(changedMaps).map(Number).sort(function (a, b) { return a - b; }) };
  }

  global.EDC_FORENSICS = { sha256: sha256, scanCustom: scanCustom, diffImages: diffImages, checksumFields: checksumFields };
})(window);
