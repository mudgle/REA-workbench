/*
 * EDC15P universal multimap — shared core (browser + Node)
 * =======================================================
 * Pure functions over a 512 KB EDC15P image (Uint8Array). No DOM, no network.
 *
 *   MM.derive(buf)        checksum block layout from the file's own valid sums
 *   MM.verify(buf, lay)   list of bad blocks
 *   MM.reseal(buf, lay)   rewrite all checksum words, returns #changed
 *   MM.analyze(buf, lay)  SW id, hook, EE_WRITE, codeblocks, free space, state
 *   MM.install(buf, lay, opts)   place the VIN-free stub + hook CALLS
 *   MM.clone(buf, src, targets, overwrite)   copy a codeblock bank
 *   MM.stripVin(buf, lay) remove the VIN gate from an installed donor stub
 *
 * The byte-exact stub and the checksum engine are the same ones validated in
 * src/edc15p_multimap.py and edcweb/checksum.js.
 */
(function (root) {
  "use strict";

  var FLASH_BASE = 0x80000, IMAGE_SIZE = 0x80000, BANK_LEN = 0xC000;
  var CODEBLOCKS = [
    { name: "cb1", dpp: 0x3C, off: 0x70000, note: "start codeblock (ECU boots on this bank)" },
    { name: "cb2", dpp: 0x34, off: 0x50000, note: "alternate dataset" },
    { name: "cb3", dpp: 0x38, off: 0x60000, note: "alternate dataset" }
  ];

  // reference catalog/EDC15P Web codeblock IDs -> map/gearbox variant.
  // The ID is a file byte at the codeblock's AddressID, not a fixed absolute offset.
  // CODEBLOCKS[].off is the last-48KB bank start, so the ID offsets relative to it are:
  //   1037360018 (DF) and 1037360763 (CK 360763): +0x1B62
  //   1037366500 (KC): +0x1CB8
  // Absolute AddressID values are 0x51B62/0x61B62/0x71B62 or 0x51CB8/0x61CB8/0x71CB8.
  // ID 1 = automatic, ID 2 = manual, ID 3 = 4x4.
  var CB_TYPES = { 1: "automatic", 2: "manual", 3: "4x4" };
  var CB_ID_OFFSETS = {
    "1037360018": 0x1B62,
    "1037360763": 0x1B62,
    "1037366500": 0x1CB8
  };

  /* ---------------------------------------------------------------- stub -- */
  var STUB_HEX =
    "E6F1FFFF42F124C83D05E001F6F124C8F6F126C8E00142F124C82D1CECF0ECF2ECF3ECF5ECF6E6F30080E6070800F2F1" +
    "24C8F051E6F22000DA096A0306F200C8B9A2E001F6F124C8FCF6FCF5FCF3FCF2FCF0007FF3F226C88AF17D00F3F240C9" +
    "57F2DA0047F28D003D75F3F241C957F2DA0047F28C003D6EF3F242C957F2DA0047F28D003D67F3F243C957F2DA0047F2" +
    "80003D60F3F244C957F2DA0047F280003D59F3F245C957F2DA0047F280003D52F3F246C957F2DA0047F2E9003D4BF3F2" +
    "47C957F2DA0047F298003D44F3F248C957F2DA0047F280003D3DF3F249C957F2DA0047F2EE003D36F3F24AC957F2DA00" +
    "47F29F003D2FF3F24BC957F2DA0047F2E9003D28F3F24CC957F2DA0047F2EA003D21F3F24DC957F2DA0047F2ED003D1A" +
    "F3F24EC957F2DA0047F2EE003D13F3F24FC957F2DA0047F2E9003D0CF3F250C957F2DA0047F2E3003D05E112F7F226C8" +
    "0D1C0D5D0D2AF3F26EC39AF15800F3F274C39AF10400E112F7F220CB0D50F3F220CB2D4DE102F7F220CBF3F221CB3D24" +
    "E7F2FF00F7F221CB0D42F3F220C849212D0549222D0B49232D100DDDE6003400E6013500E60236000DD60D79E6003800" +
    "E6013900E6023A000DCEE6003C00E6013D00E6023E000DC7460034002D0D460038002D14E112F7F224C8E6003400E601" +
    "3500E60236000D13E122F7F224C8E6003800E6013900E6023A000D09E132F7F224C8E6003C00E6013D00E6023E00F3F2" +
    "21CB2D122921F7F221CB460034003D03E6F4A00F0D3C460038003D03E6F4401F0D36E6F4E02E0D33F3F26EC39AF12900" +
    "F3F277C39AF10400E112F7F222CB0D21F3F222CB2D1EE102F7F222CBF3F223CB0921F7F223CB49232D100D13F2F436C0" +
    "5C240D15C2F111CBE6F94B000B19F2F40EFE26F4C0125C240D0AE102F7F223CB0D06F3F223CB49212DE949222DEB0804" +
    "F094DB00";
  // Brake + accelerator trigger profile, extracted from a user-installed image
  // (038906019DF family). Its carlock/VIN abort was neutralised (jmpr cc_UC at
  // stub+0x8C). No EEPROM persistence and no boost/IAT gauge in this profile.
  var BRAKE_HEX = "0D303FF1F2F240C946F257563D29F2F242C946F2575A3D24F2F244C946F25A5A3D1FF2F246C946F2314A3D1AF2F248C946F241533D15F2F24AC946F244323D10F2F24CC946F233323D0BF2F24EC946F231323D06F3F450C947F433003D013EF1CB00F3F2CEE5F3F420C39AF22A00F2F2F2C346F210278D022FF10D249AF122202EF1BBBFE7F42800F7F4CFE50D010000460034002D09460038002D0CD130E6003400E60135000D0CD130E6003800E60139000D06D130E6003C00E6013D000D000D012EF1F3F4CFE52D172941F7F4CFE59AF10330E6F4007D0D0F460038002D0646003C002D06E6F4401F0D06E6F4A00F0D03E6F4E02E0D00F7F2CEE50804F094DB00";
  var BRAKE_STUB = hexToBytes(BRAKE_HEX);
  // Clutch + SET trigger profile (142 B) from a user image: reads 0xC31D.0 and
  // 0xC323.0, no carlock, no EEPROM, tacho 8000/4000/12000.
  var CLUTCHSET_HEX = "F3F2CEE5F3F41DC39AF22600F3F423C39AF202002FF10D219AF11F202EF1E7F42800F7F4CFE5460034002D09460038002D0CD130E6003400E60135000D0CD130E6003800E60139000D06D130E6003C00E6013D000D000D012EF1F3F4CFE52D122941F7F4CFE5460038002D0646003C002D06E6F4401F0D06E6F4A00F0D03E6F4E02E0D00F7F2CEE50804F094DB00";
  var CLUTCHSET_STUB = hexToBytes(CLUTCHSET_HEX);
  // Generated brake + full-throttle stub (c166asm): 5 s startup guard, tacho
  // 1000/2000/3000 rpm, no EEPROM. Operands: +0x5A brake byte, +0x66 throttle
  // word, +0x62 throttle threshold.
  var BRAKE2_HEX = "F3F223C849203D08E7F27F00F7F222C8E7F20100F7F223C8F3F220C849212D0849222D0D49232D12E7F20100F7F220C8E6003400E6013500E60236000D0DE6003800E6013900E6023A000D06E6003C00E6013D00E6023E00F3F220C349202D28E6F1102742F1F2C33D23F3F222C849203D1FF3F221C849202D05E7F20100F7F221C80D16F3F221C849202D12E7F20000F7F221C8F3F220C849232D0208110D02E7F20100F7F220C8E7F27F00F7F222C8F3F222C849202D0F2811F7F222C8F3F220C8E6F4A00F49212D06E6F4401F49222D02E6F4E02E0804F094DB00";
  var BRAKE2_STUB = hexToBytes(BRAKE2_HEX);
  var STUB = hexToBytes(STUB_HEX);
  var STUB_LEN = STUB.length; // 676
  if (STUB_LEN !== 676) throw new Error("stub template corrupt: " + STUB_LEN);

  var OFF_EE_CALLS = 0x38;
  var OFF_VIN_GATE = 0x54;
  var VIN_GATE_PATCH = hexToBytes("E7F20100");   // movb RL1,#1
  var VIN_BLOCK = [0x5C, 0x156];
  var OFF_NOPERSIST = 0x1A;
  var OFF_GAUGE = 0x292;
  var GAUGE_OFF_PATCH = hexToBytes("0D05");       // jmpr cc_UC, stub+0x29E
  var OFF_TACHO = { 0x34: 0x220, 0x38: 0x22C, 0x3C: 0x232 };

  // Encoded GRA SET support (e.g. 1037360018): compare the cruise SET byte
  // against 0x06/0x08 instead of testing bit 0 of a switch flag.
  var ENC_SET_ROUTINE = hexToBytes("49262D7E47F208002D7B0D7E");

  var EEPROM_SLOT = 0x20;

  // Immobiliser switch: 12-byte record once per calibration bank, followed by
  // 0x01 (on) / 0xFF (off) at +9. From the supplied "IMMO OFF FLASH" image.
  var IMMO_SIG = "70 17 70 17 30 75 08 00 2C";

  // Boot checksum-verify switch: cmpb RL4,#0xD1 ; jmpr cc_EQ -> verify path.
  // 0x2D = verify active, 0x0D = bypassed (as on the KC multimap donor).
  var CK_VERIFY_SIG = "47 F8 D1 00";

  /* ------------------------------------------------------------ patterns -- */
  var HOOK_SIG = "08 04 F0 94 F7 F8 ?? ?? F0 49 BC 84";
  var HOOK_SIG_PATCHED = "DA ?? ?? ?? F7 F8 ?? ?? F0 49 BC 84";
  var EE_SIG =
    "DA ?? ?? ?? 8A F2 15 F0 C0 54 5C 94 76 F4 80 AC " +
    "DA ?? ?? ?? 4D 0E E7 F8 80 00 F1 94 " +
    "DA ?? ?? ?? 4D 08 E7 F8 80 00 F1 9A " +
    "DA ?? ?? ?? 4D 02 DA ?? ?? ?? DB 00";

  /* ------------------------------------------------------------- helpers -- */
  function u16(buf, o) { return buf[o] | (buf[o + 1] << 8); }
  function hexToBytes(s) {
    var out = new Uint8Array(s.length >> 1);
    for (var i = 0; i < out.length; i++) out[i] = parseInt(s.substr(i * 2, 2), 16);
    return out;
  }
  function bytesToHex(b) {
    var s = "";
    for (var i = 0; i < b.length; i++) s += (b[i] < 16 ? "0" : "") + b[i].toString(16);
    return s;
  }
  function parseSig(s) {
    var t = s.trim().split(/\s+/), out = [];
    for (var i = 0; i < t.length; i++) out.push(t[i] === "??" || t[i] === "?" ? -1 : parseInt(t[i], 16));
    return out;
  }
  function aobFind(buf, sig, start, end, limit) {
    var p = parseSig(sig), n = p.length, out = [];
    start = start || 0;
    end = end == null ? buf.length - n : end;
    for (var i = start; i <= end; i++) {
      var ok = true;
      for (var k = 0; k < n; k++) { if (p[k] >= 0 && buf[i + k] !== p[k]) { ok = false; break; } }
      if (ok) { out.push(i); if (limit && out.length >= limit) break; i += n - 1; }
    }
    return out;
  }
  function callsBytes(target) {
    return new Uint8Array([0xDA, (target >> 16) & 0xFF, target & 0xFF, (target >> 8) & 0xFF]);
  }
  function isErased(buf, off, size) {
    for (var i = 0; i < size; i++) if (buf[off + i] !== 0xC3) return false;
    return true;
  }
  function bankEmpty(buf, off) {
    var c3 = 0, ff = 0;
    for (var i = 0; i < BANK_LEN; i++) {
      var v = buf[off + i];
      if (v === 0xC3) c3++; else if (v === 0xFF) ff++;
    }
    return (c3 + ff) >= 0.98 * BANK_LEN;
  }

  /* ------------------------------------------------------------ checksums -- */
  var CK_START = 0x10000, S6 = 0x8631, S7 = 0xEFCD, PAGE = 0x4000;

  function rotl16(v, s) { v &= 0xFFFF; s &= 0xF; return s ? (((v << s) | (v >>> (16 - s))) & 0xFFFF) : v; }
  function rotr16(v, s) { v &= 0xFFFF; s &= 0xF; return s ? (((v >>> s) | (v << (16 - s))) & 0xFFFF) : v; }

  function regionBytes(buf, end, skips) {
    if (!skips || !skips.length) return buf.subarray(CK_START, end);
    var parts = [], p = CK_START, sorted = skips.slice().sort(function (a, b) { return a[0] - b[0]; });
    for (var i = 0; i < sorted.length; i++) {
      if (sorted[i][0] > p) parts.push(buf.subarray(p, sorted[i][0]));
      p = Math.max(p, sorted[i][1]);
    }
    if (p < end) parts.push(buf.subarray(p, end));
    var n = 0, k;
    for (k = 0; k < parts.length; k++) n += parts[k].length;
    var out = new Uint8Array(n), o = 0;
    for (k = 0; k < parts.length; k++) { out.set(parts[k], o); o += parts[k].length; }
    return out;
  }

  function hashBytes(a) {
    var M = 0xFFFFFFFF, A = 0, B = 0, N = a.length, p = 0, guard = N - 8;
    var carry, w0, w1, w2, w3, uV10, uV10b, sh;
    while (true) {
      w0 = a[p] | (a[p + 1] << 8);
      A = (A ^ w0) >>> 0;
      sh = B & 0xF;
      if (sh) { uV10 = rotl16(A, sh); A = uV10; carry = uV10 & 1; } else carry = 0;
      w1 = a[p + 2] | (a[p + 3] << 8);
      B = (A ^ (((B - (carry + w1)) & M) >>> 0)) >>> 0;
      if (guard <= p + 4) break;
      w2 = a[p + 4] | (a[p + 5] << 8);
      w3 = a[p + 6] | (a[p + 7] << 8);
      A = ((A - w2 - 0x2554) & M) >>> 0;
      uV10b = (w3 ^ (B & 0xFFFF)) & 0xFFFF;
      B = rotr16(uV10b, A & 0xF);
      p += 8;
      if (!(p < guard)) break;
    }
    var w7 = a[guard] | (a[guard + 1] << 8);
    var sh2 = B & 0xF;
    var uV8 = (w7 ^ A) & 0xFFFF;
    var r = rotl16(uV8, sh2), uV8v, uV6;
    if (sh2) { uV8v = r; uV6 = r & 1; } else { uV6 = 0; uV8v = uV8; }
    var w7b = a[N - 6] | (a[N - 5] << 8);
    var low = (uV8v - S6 - 0x2554) & 0xFFFF;
    var high = (rotl16(S7, S6 & 0xF) ^ uV8v ^ ((B - (uV6 + w7b)) & 0xFFFF)) & 0xFFFF;
    return [low & 0xFFFF, high & 0xFFFF];
  }

  function hashBlock(buf, end, skips) { return hashBytes(regionBytes(buf, end, skips)); }
  function stored(buf, end) {
    return [buf[end - 4] | (buf[end - 3] << 8), buf[end - 2] | (buf[end - 1] << 8)];
  }
  function allC3(buf, p) {
    for (var i = 0; i < PAGE; i++) if (buf[p + i] !== 0xC3) return false;
    return true;
  }
  function c3Gaps(buf, end) {
    var runs = [], p = CK_START;
    while (p + PAGE <= end) {
      if (allC3(buf, p)) {
        var s = p;
        while (p + PAGE <= end && allC3(buf, p)) p += PAGE;
        runs.push([s, p]);
      } else p += PAGE;
    }
    return runs;
  }

  var CANON = [
    { family: "Edc15pV41", ends: [0x14000, 0x4C000, 0x50000, 0x5C000, 0x60000, 0x6C000, 0x70000, 0x7C000],
      specific: [0x4C000, 0x50000, 0x5C000, 0x60000, 0x6C000, 0x70000], v2: false },
    { family: "Edc15pV41V2", ends: [0x14000, 0x58000, 0x64000, 0x7C000],
      specific: [0x58000, 0x64000], v2: true }
  ];

  function ruleSkip(canon, buf, end) {
    if (!canon.v2) return [];
    if (end >= 0x70000) return c3Gaps(buf, end).filter(function (g) { return g[0] >= 0x60000; });
    return [];
  }
  function canonicalLayout(buf, vmap) {
    var df = CANON[0], v2 = CANON[1];
    var dfSpec = df.specific.filter(function (x) { return x in vmap; });
    var v2Spec = v2.specific.filter(function (x) { return x in vmap; });
    var hit = null;
    if (dfSpec.length && !v2Spec.length) hit = df;
    else if (v2Spec.length && !dfSpec.length) hit = v2;
    else return null;
    for (var e in vmap) if (hit.ends.indexOf(+e) < 0) return null;
    var blocks = hit.ends.map(function (end) {
      return { end: end, skips: (end in vmap) ? vmap[end] : ruleSkip(hit, buf, end) };
    });
    var broken = hit.ends.filter(function (end) { return !(end in vmap); });
    if (!broken.length) return null;
    return { blocks: blocks, complete: true, source: "canonical", family: hit.family, broken: broken };
  }

  // Block layout from the checksum trailer tag (the reference/DEV013 module finds
  // blocks the same way): trailer = filler, 2-byte tag, 32-bit checksum. The tag
  // at 0x13FFA repeats at every block end, so the layout survives broken sums.
  function tagLayout(buf) {
    var tag = u16(buf, 0x13FFA);
    if (tag === 0xC3C3 || tag === 0xFFFF || tag === 0) return null;
    var ends = [];
    for (var e = 0x14000; e <= 0x80000; e += 0x4000) {
      if (u16(buf, e - 6) === tag) ends.push(e);
    }
    if (ends.length < 2 || ends[0] !== 0x14000) return null;
    var fam = null;
    if (ends.indexOf(0x58000) >= 0 || ends.indexOf(0x64000) >= 0) fam = CANON[1];
    else if (ends.indexOf(0x4C000) >= 0 || ends.indexOf(0x5C000) >= 0) fam = CANON[0];
    var blocks = ends.map(function (e) {
      return { end: e, skips: fam ? ruleSkip(fam, buf, e) : [] };
    });
    return { blocks: blocks, complete: true, source: "tag", family: fam ? fam.family : null };
  }

  function derive(buf) {
    var blocks = [], vmap = {};
    for (var end = 0x14000; end <= 0x80000; end += PAGE) {
      var st = stored(buf, end);
      if ((st[0] === 0xC3C3 && st[1] === 0xC3C3) || (st[0] === 0 && st[1] === 0)) continue;
      var gaps = c3Gaps(buf, end);
      var cands = [[]];
      for (var i = 0; i < gaps.length; i++) cands.push([gaps[i]]);
      if (gaps.length > 1) cands.push(gaps.slice());
      for (var c = 0; c < cands.length; c++) {
        var h = hashBlock(buf, end, cands[c]);
        if (h[0] === st[0] && h[1] === st[1]) { blocks.push({ end: end, skips: cands[c] }); vmap[end] = cands[c]; break; }
      }
    }
    var complete = blocks.length >= 2 && blocks[blocks.length - 1].end >= 0x7C000;
    if (complete) return { blocks: blocks, complete: true, source: "derived" };
    var canon = canonicalLayout(buf, vmap);
    if (canon) return canon;
    var tag = tagLayout(buf);
    if (tag) return tag;
    return { blocks: blocks, complete: false, source: "derived" };
  }

  function verify(buf, lay) {
    var bad = [];
    for (var i = 0; i < lay.blocks.length; i++) {
      var b = lay.blocks[i];
      var h = hashBlock(buf, b.end, b.skips), s = stored(buf, b.end);
      if (h[0] !== s[0] || h[1] !== s[1]) bad.push({ end: b.end, computed: h, stored: s });
    }
    return bad;
  }

  function reseal(buf, lay) {
    var changed = 0;
    var ordered = lay.blocks.slice().sort(function (a, b) { return a.end - b.end; });
    for (var i = 0; i < ordered.length; i++) {
      var end = ordered[i].end;
      var h = hashBlock(buf, end, ordered[i].skips), old = stored(buf, end);
      buf[end - 4] = h[0] & 0xFF; buf[end - 3] = (h[0] >> 8) & 0xFF;
      buf[end - 2] = h[1] & 0xFF; buf[end - 1] = (h[1] >> 8) & 0xFF;
      if (old[0] !== h[0] || old[1] !== h[1]) changed++;
    }
    return changed;
  }

  /* ----------------------------------------------------------- analysis -- */
  function swId(buf) {
    var txt = "";
    for (var i = 0; i < buf.length; i += 0x4000) {
      var chunk = buf.subarray(i, Math.min(i + 0x4000, buf.length)), s = "";
      for (var j = 0; j < chunk.length; j++) s += String.fromCharCode(chunk[j]);
      txt += s;
    }
    var pm = txt.match(/(0\d{2}9060\d{2,3}[A-Z]{0,2})\s+\d,\dl/);
    var sm = txt.match(/1037\d{6}/);
    return { part: pm ? pm[1] : null, sw: sm ? sm[0] : null };
  }

  function codeblockType(id) {
    return CB_TYPES[id] || null;
  }

  function codeblockIds(buf) {
    var sw = swId(buf).sw;
    var offsets = CB_ID_OFFSETS[sw] ? [CB_ID_OFFSETS[sw]] : [0x1B62, 0x1CB8];
    var best = null;
    offsets.forEach(function (off) {
      var byDpp = {}, valid = 0, populated = 0;
      CODEBLOCKS.forEach(function (c) {
        var b = buf[c.off + off];
        if (b !== 0xC3 && b !== 0xFF) populated++;
        if (b >= 1 && b <= 3) {
          byDpp[c.dpp] = { id: b, type: CB_TYPES[b], fileOffset: c.off + off };
          valid++;
        }
      });
      var cand = { sw: sw, offset: off, byDpp: byDpp, valid: valid, populated: populated };
      if (!best || valid > best.valid) best = cand;
    });
    return best;
  }

  function bankInfo(buf) {
    var ci = codeblockIds(buf);
    return CODEBLOCKS.map(function (c) {
      var c3 = 0, ff = 0;
      var meta = ci && ci.byDpp[c.dpp] ? ci.byDpp[c.dpp] : null;
      for (var i = 0; i < BANK_LEN; i++) {
        var v = buf[c.off + i];
        if (v === 0xC3) c3++; else if (v === 0xFF) ff++;
      }
      var isEmpty = (c3 + ff) >= 0.98 * BANK_LEN;
      return {
        name: c.name, dpp: c.dpp, off: c.off, note: c.note,
        id: meta ? meta.id : null,
        type: meta ? meta.type : null,
        label: meta ? ("CB" + meta.id + " " + meta.type) : (isEmpty ? "empty" : c.name),
        c3pct: +(100 * c3 / BANK_LEN).toFixed(2),
        ffpct: +(100 * ff / BANK_LEN).toFixed(2),
        empty: isEmpty
      };
    });
  }

  function findHook(buf) {
    var h = aobFind(buf, HOOK_SIG, 0, 0x7C000, 1);
    if (h.length) return { off: h[0], patched: false, target: null };
    h = aobFind(buf, HOOK_SIG_PATCHED, 0, 0x7C000, 1);
    if (h.length && buf[h[0]] === 0xDA) {
      var o = h[0];
      var tgt = (buf[o + 1] << 16) | buf[o + 2] | (buf[o + 3] << 8);
      return { off: o, patched: true, target: tgt };
    }
    return null;
  }

  function findEE(buf) {
    var h = aobFind(buf, EE_SIG, 0, 0x7C000, 1);
    return h.length ? h[0] : null;
  }

  function findFree(buf, size, avoid) {
    var runs = [], i = 0x10000, end = 0x7C000;
    while (i < end) {
      if (buf[i] === 0xC3) {
        var j = i;
        while (j < end && buf[j] === 0xC3) j++;
        if (j - i >= size) runs.push([i, j]);
        i = j;
      } else i++;
    }
    function ov(a, b) { return avoid.some(function (r) { return !(b <= r[0] || a >= r[1]); }); }
    var cand = runs.filter(function (r) { return r[1] <= 0x4C000 && !ov(r[0], r[1]); });
    if (!cand.length) cand = runs.filter(function (r) { return (r[1] <= 0x50000 || r[0] >= 0x7C000) && !ov(r[0], r[1]); });
    if (!cand.length) cand = runs.slice();
    if (!cand.length) return null;
    cand.sort(function (a, b) { return (b[1] - b[0]) - (a[1] - a[0]); });
    var best = cand[0], a = (best[0] + 0xFF) & ~0xFF;
    if (a + size > best[1]) a = best[0] + (best[0] & 1);
    return { offset: a, run: best };
  }

  function stubPresent(buf, off) {
    if (off < 0 || off + 8 > buf.length) return false;
    for (var i = 0; i < 8; i++) if (buf[off + i] !== STUB[i]) return false;
    return true;
  }
  function brake2Present(buf, off) {
    if (off < 0 || off + 8 > buf.length) return false;
    for (var i = 0; i < 8; i++) if (buf[off + i] !== BRAKE2_STUB[i]) return false;
    return true;
  }
  function clutchSetPresent(buf, off) {
    if (off < 0 || off + 8 > buf.length) return false;
    for (var i = 0; i < 8; i++) if (buf[off + i] !== CLUTCHSET_STUB[i]) return false;
    return true;
  }
  function brakePresent(buf, off) {
    if (off < 0 || off + 8 > buf.length) return false;
    for (var i = 0; i < 8; i++) if (buf[off + i] !== BRAKE_STUB[i]) return false;
    return true;
  }

  function analyze(buf, lay) {
    var id = swId(buf), hook = findHook(buf), ee = findEE(buf);
    var banks = bankInfo(buf);
    var out = {
      size: buf.length,
      part: id.part, sw: id.sw,
      hook: hook,
      ee: ee,
      eeCpu: ee == null ? null : ee + FLASH_BASE,
      banks: banks,
      checksum: {
        complete: lay ? lay.complete : false,
        family: lay ? lay.family : null,
        ends: lay ? lay.blocks.map(function (b) { return b.end; }) : [],
        bad: lay && lay.complete ? verify(buf, lay) : []
      },
      installed: false, stubOff: null, vinGate: null, free: null
    };
    if (hook && hook.patched) {
      var so = hook.target - FLASH_BASE;
      if (brake2Present(buf, so)) {
        out.installed = true; out.stubOff = so; out.profile = "brake"; out.vinGate = "n/a";
      } else if (brakePresent(buf, so)) {
        out.installed = true; out.stubOff = so; out.profile = "brake"; out.vinGate = "n/a";
      } else if (clutchSetPresent(buf, so)) {
        out.installed = true; out.stubOff = so; out.profile = "clutchset"; out.vinGate = "n/a";
      } else if (stubPresent(buf, so)) {
        out.installed = true;
        out.profile = "clutch";
        out.stubOff = so;
        out.vinGate = bytesToHex(buf.subarray(so + OFF_VIN_GATE, so + OFF_VIN_GATE + 4)) === "e7f20100"
          ? "removed" : "present";
        out.gauge = bytesToHex(buf.subarray(so + OFF_GAUGE, so + OFF_GAUGE + 2)) !== "0d05";
        out.encoded = bytesToHex(buf.subarray(so + 0x162, so + 0x166)) === "0d81cc00" &&
          bytesToHex(buf.subarray(so + 0x66, so + 0x72)) === "49262d7e47f208002d7b0d7e";
        if (out.encoded) {
          out.encodedSet = buf[so + 0x160] | (buf[so + 0x161] << 8);
          out.encodedClutch = buf[so + 0x158] | (buf[so + 0x159] << 8);
          out.encodedCancel = buf[so + 0x242] | (buf[so + 0x243] << 8);
        }
      }
    }
    if (!out.installed) out.free = findFree(buf, STUB_LEN, hook ? [[hook.off, hook.off + 12]] : []);
    return out;
  }

  /* ------------------------------------------------------------- patching -- */
  function buildStub(opts) {
    opts = opts || {};
    var s = STUB.slice(0);
    var persist = opts.persist !== false;
    var gauge = opts.gauge !== false;
    if (persist) {
      if (opts.eeCpu == null) throw new Error("EE_WRITE address missing");
      s.set(callsBytes(opts.eeCpu), OFF_EE_CALLS);
    }
    s.set(VIN_GATE_PATCH, OFF_VIN_GATE);
    for (var i = VIN_BLOCK[0]; i < VIN_BLOCK[1]; i++) s[i] = 0;
    if (!persist) s[OFF_NOPERSIST] = 0x0D;
    if (!gauge) s.set(GAUGE_OFF_PATCH, OFF_GAUGE);
    if (opts.triggerBits && opts.triggerBits.length === 2) {
      var tb = opts.triggerBits;
      s[0x158] = tb[0] & 0xFF; s[0x159] = (tb[0] >> 8) & 0xFF;
      s[0x160] = tb[1] & 0xFF; s[0x161] = (tb[1] >> 8) & 0xFF;
    }
    if (opts.encodedSet != null) {
      if (!opts.triggerBits || opts.triggerBits.length !== 2) {
        throw new Error("encoded SET mode needs triggerBits [clutch, cancel]");
      }
      var encTb = opts.triggerBits;
      var cancel = opts.cancelAddress != null ? opts.cancelAddress : encTb[1];
      var encSet = opts.encodedSet;
      s[0x158] = encTb[0] & 0xFF; s[0x159] = (encTb[0] >> 8) & 0xFF;
      s[0x160] = encSet & 0xFF; s[0x161] = (encSet >> 8) & 0xFF;
      s[0x23A] = encTb[0] & 0xFF; s[0x23B] = (encTb[0] >> 8) & 0xFF;
      s[0x242] = cancel & 0xFF; s[0x243] = (cancel >> 8) & 0xFF;
      s[0x162] = 0x0D; s[0x163] = 0x81; s[0x164] = 0xCC; s[0x165] = 0x00;
      s.set(ENC_SET_ROUTINE, 0x66);
    }
    // r4 is the CAN rpm value and the cluster divides it by 4, so a displayed
    // 1000/2000/3000 rpm needs raw 4000/8000/12000.
    var tacho = opts.tacho || [4000, 8000, 12000];
    [0x34, 0x38, 0x3C].forEach(function (d, k) {
      var v = tacho[k] | 0, o = OFF_TACHO[d];
      s[o + 2] = v & 0xFF; s[o + 3] = (v >> 8) & 0xFF;
    });
    return s;
  }

  function install(buf, lay, opts) {
    opts = opts || {};
    if (buf.length !== IMAGE_SIZE) throw new Error("not a 512 KB EDC15P image");
    if (!lay.complete) throw new Error("checksum layout is incomplete - the image is not sealed; cannot patch safely");
    var hook = findHook(buf);
    if (!hook) throw new Error("hook signature not found - unsupported software version");
    if (hook.patched) throw new Error("a multimap is already installed on this image");
    var ee = findEE(buf);
    var prof = opts.profile || "clutch";
    if (ee == null && opts.persist !== false && prof === "clutch") throw new Error("EEPROM write routine not found");
    var brakeStub = BRAKE2_STUB.slice(0);
    if (opts.brakeBits && opts.brakeBits.length === 2) {
      var bb = opts.brakeBits;
      brakeStub[0x5A] = bb[0] & 0xFF; brakeStub[0x5B] = (bb[0] >> 8) & 0xFF;
      brakeStub[0x66] = bb[1] & 0xFF; brakeStub[0x67] = (bb[1] >> 8) & 0xFF;
    }
    if (opts.throttleLimit != null) {
      var tl = opts.throttleLimit | 0;
      brakeStub[0x62] = tl & 0xFF; brakeStub[0x63] = (tl >> 8) & 0xFF;
    }
    var stub = prof === "brake" ? brakeStub : (prof === "clutchset" ? CLUTCHSET_STUB : buildStub({
      eeCpu: ee == null ? null : ee + FLASH_BASE,
      persist: opts.persist !== false,
      gauge: opts.gauge !== false,
      tacho: opts.tacho,
      triggerBits: opts.triggerBits,
      encodedSet: opts.encodedSet,
      cancelAddress: opts.cancelAddress
    }));
    var free = findFree(buf, stub.length, [[hook.off, hook.off + 12]]);
    if (!free) throw new Error("no erased region large enough for the stub (" + stub.length + " bytes)");
    for (var i = 0; i < 4; i++) {
      if (buf[hook.off + i] !== [0x08, 0x04, 0xF0, 0x94][i]) throw new Error("hook bytes changed - refusing");
    }
    buf.set(stub, free.offset);
    var target = free.offset + FLASH_BASE;
    buf.set(callsBytes(target), hook.off);
    var changed = reseal(buf, lay);
    return { stubOff: free.offset, hookOff: hook.off, target: target, checksumChanged: changed, profile: prof };
  }

  function clone(buf, srcDpp, targets, overwrite) {
    var src = CODEBLOCKS.filter(function (c) { return c.dpp === srcDpp; })[0];
    if (!src) throw new Error("unknown source DPP 0x" + srcDpp.toString(16));
    if (bankEmpty(buf, src.off)) throw new Error("source codeblock (DPP 0x" + srcDpp.toString(16) + ") is empty");
    var log = [];
    targets = targets || [];
    var cbi = codeblockIds(buf);
    var used = {};
    if (cbi) CODEBLOCKS.forEach(function (c) {
      var m = cbi.byDpp[c.dpp];
      if (m && !bankEmpty(buf, c.off)) used[m.id] = true;
    });
    for (var i = 0; i < targets.length; i++) {
      var d = targets[i];
      if (d === srcDpp) continue;
      var t = CODEBLOCKS.filter(function (c) { return c.dpp === d; })[0];
      if (!t) continue;
      var empty = bankEmpty(buf, t.off);
      if (!empty && !overwrite) throw new Error("target DPP 0x" + d.toString(16) + " holds data - enable overwrite");
      var targetId = (!empty && cbi && cbi.byDpp[d]) ? cbi.byDpp[d].id : null;
      if (empty) {
        var missing = [1, 2, 3].filter(function (id) { return !used[id]; });
        if (missing.length === 1) targetId = missing[0];
      }
      buf.set(buf.subarray(src.off, src.off + BANK_LEN), t.off);
      if (targetId != null) buf[t.off + cbi.offset] = targetId;
      log.push((empty ? "filled empty " : "OVERWROTE ") + "DPP 0x" + d.toString(16) +
               " (file 0x" + t.off.toString(16) + ") with DPP 0x" + srcDpp.toString(16) +
               (targetId != null ? (empty ? "; assigned codeblock ID 0" : "; kept target codeblock ID 0") + targetId : ""));
      if (targetId != null) used[targetId] = true;
    }
    return log;
  }

  function ckVerifyHits(buf) {
    return aobFind(buf, CK_VERIFY_SIG, 0x8000, 0x7C000).map(function (off) {
      var b = buf[off + 4];
      return { off: off, state: b === 0x2D ? "active" : (b === 0x0D ? "deleted" : "unknown") };
    });
  }
  function ckVerifySet(buf, deleted) {
    var hits = ckVerifyHits(buf), n = 0, v = deleted ? 0x0D : 0x2D;
    hits.forEach(function (h) { if (buf[h.off + 4] !== v) { buf[h.off + 4] = v; n++; } });
    return { sites: hits.length, changed: n };
  }

  function immoHits(buf) {
    return aobFind(buf, IMMO_SIG, 0x40000, 0x7C000).map(function (off) {
      var b = buf[off + 9];
      return { off: off, state: b === 0x01 ? "on" : (b === 0xFF ? "off" : "unknown") };
    });
  }
  function immoSet(buf, wantOff) {
    var hits = immoHits(buf), n = 0;
    hits.forEach(function (h) {
      var v = wantOff ? 0xFF : 0x01;
      if (buf[h.off + 9] !== v) { buf[h.off + 9] = v; n++; }
    });
    return { records: hits.length, changed: n };
  }

  function stripVin(buf, lay) {
    var hook = findHook(buf);
    if (!hook || !hook.patched) throw new Error("no multimap installed on this image");
    var so = hook.target - FLASH_BASE;
    if (!stubPresent(buf, so)) throw new Error("CALLS target does not contain the stub");
    buf.set(VIN_GATE_PATCH, so + OFF_VIN_GATE);
    for (var i = VIN_BLOCK[0]; i < VIN_BLOCK[1]; i++) buf[so + i] = 0;
    var changed = 0;
    if (lay && lay.complete) changed = reseal(buf, lay);
    return { stubOff: so, checksumChanged: changed };
  }

  var API = {
    FLASH_BASE: FLASH_BASE, IMAGE_SIZE: IMAGE_SIZE, BANK_LEN: BANK_LEN,
    CODEBLOCKS: CODEBLOCKS, CB_TYPES: CB_TYPES, CB_ID_OFFSETS: CB_ID_OFFSETS, codeblockIds: codeblockIds, codeblockType: codeblockType, STUB: STUB, STUB_LEN: STUB_LEN,
    OFF_EE_CALLS: OFF_EE_CALLS, OFF_VIN_GATE: OFF_VIN_GATE, OFF_GAUGE: OFF_GAUGE,
    EEPROM_SLOT: EEPROM_SLOT,
    derive: derive, verify: verify, reseal: reseal, hashBlock: hashBlock, tagLayout: tagLayout,
    analyze: analyze, bankInfo: bankInfo, install: install, clone: clone, stripVin: stripVin,
    immoHits: immoHits, immoSet: immoSet,
    ckVerifyHits: ckVerifyHits, ckVerifySet: ckVerifySet,
    buildStub: buildStub, bankEmpty: bankEmpty, hexToBytes: hexToBytes, bytesToHex: bytesToHex
  };
  if (typeof module !== "undefined" && module.exports) module.exports = API;
  else root.MM = API;
})(typeof window !== "undefined" ? window : this);
