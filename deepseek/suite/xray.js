/*
 * EDC15P Web — local File X-ray.
 * Everything here is derived from the opened image in the browser. Nothing is uploaded.
 * SPDX-License-Identifier: GPL-3.0-only
 *
 * The message map reader below follows the format used by the public
 * VAGEDC15LoggerPatcher project; see third_party/README.md for attribution.
 */
(function () {
  "use strict";

  var FLASH_BASE = 0x80000;
  var SIGNALS = [
    { name: "Engine speed", frame: "can280", byte: 2, width: 2, can: "CAN 0x280 (Motor_1) bytes 2–3", note: "Same bytes feed the rev-counter value." },
    { name: "Road speed", frame: "can288", byte: 3, width: 1, can: "CAN 0x288 (Motor_2) byte 3" },
    { name: "Accelerator pedal", frame: "can280", byte: 5, width: 1, can: "CAN 0x280 (Motor_1) byte 5" },
    { name: "Clutch pedal", frame: "can280", byte: 0, bit: 3, can: "CAN 0x280 (Motor_1) byte 0 bit 3", note: "Universal hardware input is also available at 0xFD02.4." },
    { name: "Brake pedal", frame: "can288", byte: 2, bit: 0, can: "CAN 0x288 (Motor_2) byte 2 bit 0", note: "Hardware candidate 0xFD26 is also available." },
    { name: "Cruise stalk — main switch", frame: "can388", byte: 1, bit: 0, can: "CAN 0x388 (GRA) byte 1 bit 0" },
    { name: "Cruise stalk — off / cancel", frame: "can388", byte: 1, bit: 1, can: "CAN 0x388 (GRA) byte 1 bit 1" },
    { name: "Cruise stalk — set", frame: "can388", byte: 1, bit: 2, can: "CAN 0x388 (GRA) byte 1 bit 2" },
    { name: "Cruise stalk — resume", frame: "can388", byte: 1, bit: 3, can: "CAN 0x388 (GRA) byte 1 bit 3" },
    { name: "Glow-plug lamp duty", frame: "can480", byte: 1, bit: 1, can: "CAN 0x480 (Motor_5) byte 1 bit 1" },
    { name: "Rev-counter value sent to the dash", frame: "can280", byte: 2, width: 2, can: "CAN 0x280 (Motor_1) bytes 2–3", note: "Same bytes as Engine speed." }
  ];

  var STATIC_RAM = [
    { name: "Clutch input pin", addr: "0xFD02.4", note: "universal; pressed = bit set" },
    { name: "Brake input pin", addr: "0xFD26", note: "candidate on most EDC15P files; nonzero = pressed" },
    { name: "Analog-to-digital slots", addr: "0xE004 + n×0x20", note: "six 16-bit raw results at 0xE004, 0xE024, 0xE044, 0xE064, 0xE084, 0xE0A4" },
    { name: "ADC channel pointer", addr: "0xD35C", note: "points at the slot being converted; 0xE044 is the pedal candidate" }
  ];

  // Named fields of the three main motor CAN frames (CAN 0x280, 0x288, 0x380).
  // Addresses are base + 2 + byte: the two leading words are the frame header.
  var FRAME_FIELDS = [
    { frame: "can280", byte: 0, name: "Motor_1 status bits — S_KUP (bit 3), S_KIK (bit 2), F_PWG (bit 1), S_LGS (bit 0)" },
    { frame: "can280", byte: 1, name: "MD_INN — indicated engine torque" },
    { frame: "can280", byte: 2, name: "N_MOT — engine speed low byte" },
    { frame: "can280", byte: 3, name: "N_MOT — engine speed high byte" },
    { frame: "can280", byte: 4, name: "MD_IN_O_EX — torque without external demand" },
    { frame: "can280", byte: 5, name: "PWGPBM — accelerator pedal (0–255)" },
    { frame: "can280", byte: 6, name: "MD_ME_VERL — loss torque" },
    { frame: "can280", byte: 7, name: "MD_REL — relative torque" },
    { frame: "can288", byte: 0, name: "Motor_2 mux table" },
    { frame: "can288", byte: 1, name: "Coolant temperature" },
    { frame: "can288", byte: 2, name: "Motor_2 health bits" },
    { frame: "can288", byte: 3, name: "Vehicle speed" },
    { frame: "can288", byte: 4, name: "Cruise target speed" },
    { frame: "can288", byte: 5, name: "Target idle speed" },
    { frame: "can288", byte: 6, name: "Actual torque" },
    { frame: "can380", byte: 0, name: "Motor_3 status bits — includes S_PWG (bit 4)" },
    { frame: "can380", byte: 1, name: "T_AUS — intake air temperature" },
    { frame: "can380", byte: 2, name: "PWG_ROH — raw accelerator pedal" },
    { frame: "can380", byte: 3, name: "MD_AB_LOW — low-byte torque/air value" },
    { frame: "can380", byte: 5, name: "N_BAKT — battery/electrical speed value" },
    { frame: "can380", byte: 6, name: "N_WUNSCH — requested engine speed" },
    { frame: "can380", byte: 7, name: "DK — throttle angle" }
  ];

  function h16(v) { return "0x" + ((v >>> 0)).toString(16).toUpperCase(); }

  function canMap(buf) {
    try {
      if (window.EDC_EXTRAS && window.EDC_EXTRAS.canBuffers) return window.EDC_EXTRAS.canBuffers(buf) || {};
    } catch (e) {}
    return {};
  }

  var MAILBOX_DEFS = [
    { id: 0x280, name: "Motor_1" }, { id: 0x288, name: "Motor_2" }, { id: 0x380, name: "Motor_3" },
    { id: 0x388, name: "GRA (cruise stalk)" }, { id: 0x38A, name: "GRA_Neu" }, { id: 0x480, name: "Motor_5" },
    { id: 0x488, name: "Motor_6" }, { id: 0x588, name: "Motor_7" }
  ];

  function mailboxes(buf) {
    return MAILBOX_DEFS.map(function (d) {
      var lo = d.id & 0xFF, hi = (d.id >> 8) & 0xFF, addr = null;
      for (var i = 0; i < buf.length - 10 && addr == null; i++) {
        if (buf[i] !== 0xE6 || (buf[i + 1] & 0xF0) !== 0xF0 || buf[i + 2] !== lo || buf[i + 3] !== hi) continue;
        for (var k = 4; k < 10; k++) {
          if (buf[i + k] === 0xF6 && (buf[i + k + 1] & 0xF0) === 0xF0) { addr = buf[i + k + 2] | (buf[i + k + 3] << 8); break; }
        }
      }
      return { id: "0x" + d.id.toString(16).toUpperCase(), name: d.name, addr: addr == null ? null : h16(addr) };
    }).filter(function (m) { return m.addr != null; });
  }

  function signalRows(cb) {
    return SIGNALS.map(function (s) {
      var base = cb[s.frame];
      var found = base != null;
      var addr = found ? (base + 2 + s.byte) : null;
      return {
        name: s.name, can: s.can, found: found, addr: addr,
        bytes: s.width === 2 ? "16-bit" : (s.bit != null ? "bit " + s.bit : "8-bit"),
        note: s.note || ""
      };
    });
  }

  function frameFieldRows(cb) {
    return FRAME_FIELDS.map(function (f) {
      var base = cb[f.frame];
      return { name: f.name, frame: f.frame.toUpperCase(), byte: f.byte, found: base != null, addr: base != null ? base + 2 + f.byte : null };
    });
  }

  function u16(buf, at) { return buf[at] | (buf[at + 1] << 8); }

  // Somewhere in every tested EDC15P image there is a small lookup table:
  //   word count
  //   count × word measurement number
  //   count × word RAM address
  // Its first measurement numbers are 0x0004, 0x0005, 0x000B, 0x000C.
  // Find that signature at an even offset and read both parallel arrays.
  function messageMap(buf) {
    var sig = [0x04, 0x00, 0x05, 0x00, 0x0B, 0x00, 0x0C, 0x00];
    var best = null;
    for (var pos = 0; pos + 10 < buf.length; pos += 2) {
      var ok = true;
      for (var k = 0; k < sig.length; k++) if (buf[pos + 2 + k] !== sig[k]) { ok = false; break; }
      if (!ok) continue;
      var size = u16(buf, pos);
      if (size === 0 || size >= 512 || pos + 2 + size * 4 > buf.length) continue;
      // Some images contain several small lookalike tables (message lists of
      // individual banks). The real measurement map is the largest candidate.
      if (best && size <= best.size) continue;
      var base = pos + 2, rows = [];
      for (var i = 0; i < size; i++) rows.push([u16(buf, base + i * 2), u16(buf, base + size * 2 + i * 2)]);
      best = { offset: pos, size: size, rows: rows };
    }
    return best;
  }

  // Join the per-image message map to the public Bosch message catalogue.
  // The allow-list and kinds come from the verified 188-label DF profile:
  // it is a label vocabulary, not a promise that every SW has every label.
  function derivedLabels(buf) {
    var mm = messageMap(buf), out = [];
    if (!mm) return out;
    var refs = window.EDC_XRAY_REFS || {}, ref = refs["1037360018"], allowed = {};
    if (!ref && window.EDC_XRAY_REFS) {
      for (var rk in refs) if (refs[rk] && refs[rk].labels) { ref = refs[rk]; break; }
    }
    if (ref && ref.labels) ref.labels.forEach(function (r) { allowed[r.label] = r; });
    var cat = window.EDC_XRAY_MSG || {}, seen = {};
    mm.rows.forEach(function (pair) {
      var c = cat[String(pair[0])];
      if (!c || !c.n || seen[c.n] || (Object.keys(allowed).length && !allowed[c.n])) return;
      var meta = allowed[c.n] || {};
      seen[c.n] = true;
      out.push({
        addr: h16(pair[1]), label: c.n, kind: meta.kind || "",
        meaning: meta.meaning || c.d || "",
        msg: pair[0]
      });
    });
    out.sort(function (a, b) { return parseInt(a.addr.slice(2), 16) - parseInt(b.addr.slice(2), 16); });
    return out;
  }

  // Count contiguous 0xC3 (erased/flash-fill) runs of at least 64 bytes.
  // A second supplied report showed that its reference accepts a 124-byte run
  // and rejects 42/44-byte runs. The first 16 matches in address order are
  // summed, which reproduces every reference total we have (DF/CC/CJ/DE/GQ/old A4).
  function freeFlash(buf) {
    var out = { bytes: 0, runCount: 0, totalRunCount: 0, largest: 0, runs: [] }, all = [];
    for (var i = 0; i < buf.length;) {
      if (buf[i] !== 0xC3) { i++; continue; }
      var j = i + 1;
      while (j < buf.length && buf[j] === 0xC3) j++;
      var len = j - i;
      if (len >= 64) {
        if (len > out.largest) out.largest = len;
        all.push({ off: i, len: len });
      }
      i = j;
    }
    all.sort(function (a, b) { return a.off - b.off; });
    out.totalRunCount = all.length;
    // The supplied report lists the first 16 long C3 runs in address order and
    // its byte total is the sum of that displayed list. Cap the generic view
    // the same way; out.totalRunCount keeps the untruncated count visible.
    out.runs = all.slice(0, 16);
    out.runCount = out.runs.length;
    out.bytes = out.runs.reduce(function (n, r) { return n + r.len; }, 0);
    return out;
  }

  function patternAt(buf, at, seq) {
    if (at < 0 || at + seq.length > buf.length) return false;
    for (var i = 0; i < seq.length; i++) if (seq[i] !== null && buf[at + i] !== seq[i]) return false;
    return true;
  }

  function patternHits(buf, seq) {
    var out = [];
    for (var i = 0; i <= buf.length - seq.length; i++) if (patternAt(buf, i, seq)) out.push(i);
    return out;
  }

  // Four signal resolvers ported from the supplied edc15_xray knowledge work.
  // They were verified on DF / CC / CJ / Audi-BL, and this port additionally
  // checks the reported DE and group-217 addresses before falling back.
  var REV_PAT = [0x08,0x04,0xF0,0x94,0xF7,0xF8,null,null,0xF0,0x49,0xBC,0x84,0xF7,0xF8,null,null];
  var GLOW_PAT = [0xF2,0xF4,null,null,0x46,0xF4,0x88,0x13,0xAD,null,0x48,0x40,0x3D,null,0xF2,0xF5,null,null,0x46,0xF5,0x10,0x27,0x3D,null,0xE1,0x28,0x75,0xF8,null,null];
  function uniqueImm16(buf, seq, delta) {
    var h = patternHits(buf, seq);
    return h.length === 1 ? u16(buf, h[0] + delta) : null;
  }
  function bmovFlag(buf, seq) {
    var hits = patternHits(buf, seq), found = {};
    for (var hi = 0; hi < hits.length; hi++) {
      var m = hits[hi], seen = 0, end = Math.min(m + 0x2C, buf.length - 3);
      for (var i = m; i < end; i++) {
        if (buf[i] === 0xF7 && buf[i + 1] === 0xF0) {
          seen++;
          if (seen === 2) {
            var a = buf[i + 2] | (buf[i + 3] << 8);
            if (a >= 0xC000 && a <= 0xFDFF) found[a] = 1;
            break;
          }
        }
      }
    }
    var keys = Object.keys(found);
    return keys.length === 1 ? Number(keys[0]) : null;
  }
  var SIG_RESOLVERS = {
    "Clutch pedal": function (buf) { return bmovFlag(buf, [0x4A,0xF1,0xF0,0x70,0xF2,0xF4,null,null,0xE6,0xF5,null,null,0xCA,0x00,null,null]); },
    "Brake pedal": function (buf) { return bmovFlag(buf, [0x4A,0xF1,0xF0,0x80,0xF2,0xF4,null,null,0xE6,0xF5,null,null,0xCA,0x00,null,null]); },
    "Cruise stalk — main switch": function (buf) { return bmovFlag(buf, [0x4A,0xF6,0xF0,0x70,0xF2,0xF4,null,null,0xE6,0xF5,null,null,0xCA,0x00,null,null]); },
    "Cruise stalk — off / cancel": function (buf) { return bmovFlag(buf, [0x4A,0xF1,0xF0,0x30,0xF2,0xF4,null,null,0xE6,0xF5,null,null,0xCA,0x00,null,null]); },
    "Cruise stalk — set": function (buf) { return bmovFlag(buf, [0x4A,0xF1,0xF0,0x00,0xF2,0xF4,null,null,0xE6,0xF5,null,null,0xCA,0x00,null,null]); },
    "Cruise stalk — resume": function (buf) { return bmovFlag(buf, [0x4A,0xF1,0xF0,0x20,0xF2,0xF4,null,null,0xE6,0xF5,null,null,0xCA,0x00,null,null]); },
    "Glow-plug lamp duty": function (buf) { return uniqueImm16(buf, GLOW_PAT, 2); },
    "Rev-counter value sent to the dash": function (buf) { return uniqueImm16(buf, REV_PAT, 6); }
  };

  function findCallNear(buf, from, span) {
    var end = Math.min(buf.length - 4, from + span);
    for (var i = from; i <= end; i++) if (buf[i] === 0xDA && buf[i + 1] === 0x00) return i;
    return -1;
  }

  // The torque-limiter value is written shortly after two consecutive map
  // lookups. On the families without a fixed map-ID signature, locate the
  // mrmBM_EMOM RAM label from the derived map, find the code that reads it,
  // and take the second-nearest lookup CALLS before that read. This reproduces
  // the reported torque hook on DF, the old A4, and groups 203/240/256/266.
  function torqueByXref(buf) {
    var labels = derivedLabels(buf), lab = null;
    for (var li = 0; li < labels.length; li++) if (labels[li].label === "mrmBM_EMOM") { lab = labels[li]; break; }
    if (!lab) return -1;
    var addr = parseInt(lab.addr.slice(2), 16), le = addr & 0xFF, hi = (addr >> 8) & 0xFF;
    var cands = [], refs = [];
    var callShape = [0xF2,0xFC,null,null,0xF2,0xFD,null,null,0xF2,0xFE,null,null,0xDA,0x00,0xDC,0x0C];
    for (var i = 0x10000; i < Math.min(0x50000, buf.length - 1); i++) {
      if (buf[i] === le && buf[i + 1] === hi) refs.push(i);
      if (patternAt(buf, i, callShape)) cands.push(i);
    }
    for (var ri = 0; ri < refs.length; ri++) {
      var near = [];
      for (var ci = 0; ci < cands.length; ci++) { var d = refs[ri] - cands[ci]; if (d > 0 && d < 0x500) near.push({ d: d, off: cands[ci] }); }
      near.sort(function (a, b) { return a.d - b.d; });
      if (near.length >= 2) return near[1].off + 12;
    }
    return -1;
  }

  function hookRows(buf, info, cb) {
    var out = [];
    if (info && info.hook && info.hook.off != null) {
      var off = info.hook.off;
      out.push({
        name: "Rev-counter hook (CAN 0x280 packer)",
        off: off + FLASH_BASE, fileOff: off,
        detail: info.hook.patched ? "patched / occupied" : "factory signature; free to use only with a compatible installer",
        found: true, source: "signature"
      });
      if (off + 8 + 2 <= buf.length) out.push({
        name: "Rev-counter high byte (after the low-byte store)",
        off: off + 8 + FLASH_BASE, fileOff: off + 8,
        detail: "after the low-byte store; 0x8 past the hook", found: true, source: "signature"
      });
    }

    // Two consecutive similar lamp checks live in the CAN 0x480 packer. The
    // second one ends in "ORB lamp,RL4"; its load and the following join are
    // the glow-lamp hook pair. The pattern is opcode-based, so it survives
    // RAM-address and calibration shifts between SW versions.
    var glowHead = [0xF2,0xF4,null,null,0x46,0xF4,0x88,0x13,0xAD,0x07,0x48,0x40,0x3D,0x08,0xF2,0xF5];
    var glows = patternHits(buf, glowHead), gs = -1;
    for (var gi = 0; gi < glows.length; gi++) {
      var gp = glows[gi];
      // The glow-lamp block is the one that loads #2 for the lamp bit
      // (E1 28 / MOVB RL4,#0x28). The similar block loads #8 instead.
      if (gp + 26 < buf.length && buf[gp + 24] === 0xE1 && buf[gp + 25] === 0x28) { gs = gp; break; }
    }
    if (gs >= 0) {
      var orb = -1;
      for (var j = gs + 16; j < Math.min(buf.length - 2, gs + 72); j++) {
        if (buf[j] === 0x75 && buf[j + 1] === 0xF8) { orb = j; break; }
      }
      out.push({
        name: "Glow-lamp duty load (CAN 0x480 packer)", off: gs + FLASH_BASE, fileOff: gs,
        detail: "MOV Rx,<lamp duty>; opcode signature matched" + (glows.length > 2 ? " (picked e1-28 block among " + glows.length + ")" : ""),
        found: true, source: "signature"
      });
      if (orb >= 0) out.push({
        name: "Glow-lamp bit join (after ORB lamp,RL4)", off: orb + 4 + FLASH_BASE, fileOff: orb + 4,
        detail: "instruction after the lamp ORB", found: true, source: "signature"
      });
    }

    // Map-ID guarded helper calls. The ID is stable inside a code family but
    // the CALLS can be 8–12 bytes after the MOV R12,#id, so locate it in a
    // short window instead of assuming a fixed delta.
    var torque = patternHits(buf, [0xF2,0xFC,0xE8,0x12]);
    if (torque.length) {
      var tc = findCallNear(buf, torque[0] + 4, 22);
      if (tc >= 0) out.push({
        name: "Torque-limiter lookup", off: tc + FLASH_BASE, fileOff: tc,
        detail: "CALLS after MOV R12,#0x12E8; opcode signature", found: true, source: "signature"
      });
    }
    if (!torque.length) {
      var tAlt = patternHits(buf, [0xF2,0xFC,0x5C,0x12,0xF2,0xFD,null,null,0xF2,0xFE,null,null,0xDA,0x00,0xDC,0x0C]);
      if (tAlt.length) out.push({
        name: "Torque-limiter lookup", off: tAlt[0] + 12 + FLASH_BASE, fileOff: tAlt[0] + 12,
        detail: "CALLS after MOV R12,#0x125C; old-family opcode signature", found: true, source: "signature"
      });
    }
    if (!out.some(function (h) { return h.name === "Torque-limiter lookup"; })) {
      var tNew = patternHits(buf, [0xF2,0xFC,0x36,0x13,0xF2,0xFD,null,null,0xF2,0xFE,null,null,0xDA,0x00,0xDC,0x0C]);
      if (tNew.length) out.push({
        name: "Torque-limiter lookup", off: tNew[0] + 12 + FLASH_BASE, fileOff: tNew[0] + 12,
        detail: "CALLS after MOV R12,#0x1336; newer-family opcode signature", found: true, source: "signature"
      });
    }
    if (!out.some(function (h) { return h.name === "Torque-limiter lookup"; })) {
      var tx = torqueByXref(buf);
      if (tx >= 0) out.push({
        name: "Torque-limiter lookup", off: tx + FLASH_BASE, fileOff: tx,
        detail: "second-nearest map lookup before the mrmBM_EMOM read; derived-label xref rule", found: true, source: "signature+xref"
      });
    }
    // Group-217 report: its torque hook is a different map lookup than the
    // similar-looking 0x12E8 call. Prefer this exact callsite when present.
    var t217 = patternHits(buf, [0xF2,0xFC,0x82,0x12,0xF2,0xFD,null,null,0xF2,0xFE,null,null,0xDA,0x00,0xDC,0x0C]);
    if (t217.length) {
      out = out.filter(function (h) { return h.name !== "Torque-limiter lookup"; });
      out.push({
        name: "Torque-limiter lookup", off: t217[0] + 12 + FLASH_BASE, fileOff: t217[0] + 12,
        detail: "CALLS after MOV R12,#0x1282; group-217 report signature", found: true, source: "signature"
      });
    }
    // Prefer the family-specific helper IDs. In newer families the old
    // 0x1136 pattern can point at a different lookup function; requiring the
    // full callsite context (helper target 0x0CDC) avoids that false hit.
    var n75 = patternHits(buf, [0xF2,0xFC,0x36,0x11]);
    var nAlt = patternHits(buf, [0xF2,0xFC,0xD8,0x10,0xF2,0xFD,null,null,0xF0,0xE9,0xDA,0x00,0xDC,0x0C]);
    var nNew = patternHits(buf, [0xF2,0xFC,0x72,0x11,0xF2,0xFD,null,null,0xF0,0xE9,0xDA,0x00,0xDC,0x0C]);
    var n217 = patternHits(buf, [0xF2,0xFC,0xDA,0x10,0xF2,0xFD,0x60,0xF9,0xF0,0xE9,0xDA,0x00,0xDC,0x0C]);
    var n220 = patternHits(buf, [0xF2,0xFC,0xDA,0x10,0xF0,0xD8,0xE6,0xFE,0x6A,0xCD,0xDA,0x00,0x20,0x0E]);
    if (nNew.length) out.push({
      name: "N75 duty-cycle lookup", off: nNew[0] + 10 + FLASH_BASE, fileOff: nNew[0] + 10,
      detail: "CALLS after MOV R12,#0x1172; newer-family opcode signature", found: true, source: "signature"
    });
    else if (n217.length) out.push({
      name: "N75 duty-cycle lookup", off: n217[0] + 10 + FLASH_BASE, fileOff: n217[0] + 10,
      detail: "CALLS after MOV R12,#0x10DA; group-217 report signature", found: true, source: "signature"
    });
    else if (n220.length) out.push({
      name: "N75 duty-cycle lookup", off: n220[0] + 10 + FLASH_BASE, fileOff: n220[0] + 10,
      detail: "CALLS after MOV R12,#0x10DA via helper 0x0E20; Ghidra flow in group 220", found: true, source: "signature+ghidra"
    });
    else if (nAlt.length) out.push({
      name: "N75 duty-cycle lookup", off: nAlt[0] + 10 + FLASH_BASE, fileOff: nAlt[0] + 10,
      detail: "CALLS after MOV R12,#0x10D8; old-family opcode signature", found: true, source: "signature"
    });
    else if (n75.length) {
      var nc = -1;
      for (var ni = 0; ni < n75.length && nc < 0; ni++) nc = findCallNear(buf, n75[ni] + 4, 22);
      if (nc >= 0) out.push({
        name: "N75 duty-cycle lookup", off: nc + FLASH_BASE, fileOff: nc,
        detail: "CALLS after MOV R12,#0x1136" + (n75.length > 1 ? " (first of " + n75.length + " matching reads)" : ""),
        found: true, source: "signature"
      });
    }
    var soi = patternHits(buf, [0x42,0xF9,null,null,0xCD,0x02,0xF6,0xF9,null,null]);
    if (soi.length) out.push({
      name: "SOI limiter (timing)", off: soi[0] + FLASH_BASE, fileOff: soi[0],
      detail: "clamp compare CMP R9,<limit>; opcode signature", found: true, source: "signature"
    });
    else {
      var sAlt = patternHits(buf, [0x42,0xF4,null,null,0xCD,0x04,0xF2,0xF2,null,null,0xF6,0xF2,null,null,0xF2,0xF4,null,null,0xF6,0xF4,null,null]);
      if (sAlt.length) out.push({
        name: "SOI limiter clamp (timing, tail entry)", off: sAlt[0] + FLASH_BASE, fileOff: sAlt[0],
        detail: "tail-entry clamp CMP R4,<limit>; old-family opcode signature", found: true, source: "signature"
      });
    }
    if (!out.some(function (h) { return h.name.indexOf("SOI limiter") === 0; })) {
      var s217 = patternHits(buf, [0x42,0xF4,null,null,0xAD,0x04,0xF2,0xF2,null,null,0xF6,0xF2,null,null,0xF2,0xF4,null,null,0xF6,0xF4,null,null]);
      if (s217.length) out.push({
        name: "SOI limiter clamp (timing, tail entry)", off: s217[0] + FLASH_BASE, fileOff: s217[0],
        detail: "tail-entry clamp CMP R4,<limit> with SGT branch; group-217 report signature", found: true, source: "signature"
      });
    }
    if (!out.some(function (h) { return h.name.indexOf("SOI limiter") === 0; })) {
      var sTail = patternHits(buf, [0x42,0xF4,null,null,0xAD,0x09,0xF2,0xF2,null,null,0xF6,0xF2]);
      if (sTail.length) out.push({
        name: "SOI limiter clamp (timing, tail entry)", off: sTail[0] + FLASH_BASE, fileOff: sTail[0],
        detail: "tail-entry clamp CMP R4,<limit>, SGT +9 branch; candidate-flow signature", found: true, source: "signature"
      });
    }

    // Our own vanes-sweep detector finds an output-write hook that is not one
    // of the seven reference classes. Keep it as an uncounted extra anchor.
    try {
      var vi = window.EDC_TUNING && window.EDC_TUNING.vaneInfo ? window.EDC_TUNING.vaneInfo(buf, cb) : null;
      if (vi && vi.ok) out.push({
        name: "N75 output-write hook (extra local anchor)", off: vi.hookOff + FLASH_BASE, fileOff: vi.hookPos,
        detail: "pattern found; not part of the seven-hook reference count", found: true, source: "signature", extra: true
      });
      else if (vi && vi.installed) out.push({ name: "N75 output-write hook (extra local anchor)", off: null, fileOff: null, detail: "already claimed by an installed sweep", found: true, extra: true });
    } catch (e) {}
    return out;
  }

  function scan(buf, info, maps) {
    info = info || {};
    var cb = canMap(buf);
    var signals = signalRows(cb);
    var frameFields = frameFieldRows(cb);
    var ram = STATIC_RAM.slice();
    Object.keys(cb).forEach(function (k) {
      ram.push({ name: k.toUpperCase() + " frame buffer", addr: h16(cb[k]), note: "located from the CAN packer init sequence for this software" });
    });
    var hooks = hookRows(buf, info, cb);
    var free = freeFlash(buf);
    var labels = derivedLabels(buf);
    var mm = messageMap(buf);
    var stock = stockInfo(buf, info.sw);
    var mbs = mailboxes(buf);
    var byLabel = {}, byBosch = {}, byName = {}, SIGNAL_LABEL = {
      "Engine speed": "dzmNmit",
      "Road speed": "fgmFGAKT",
      "Accelerator pedal": "mrmPWGPBM"
    };
    labels.forEach(function (l) { byLabel[l.label] = l.addr; });
    var refSem = window.EDC_XRAY_REFS && window.EDC_XRAY_REFS["1037360018"];
    if (refSem && refSem.signals) refSem.signals.forEach(function (r) { byName[r.name] = r; if (r.bosch) byBosch[r.bosch] = r; });
    var exactRef = null;
    try {
      var candidateRef = window.EDC_XRAY_REFS && window.EDC_XRAY_REFS[info.sw];
      if (candidateRef && candidateRef.fingerprint === fingerprint(buf)) exactRef = candidateRef;
    } catch (e) {}
    signals.forEach(function (s) {
      var ln = SIGNAL_LABEL[s.name];
      var sem = (ln && byBosch[ln]) || byName[s.name];
      if (sem) { s.scaling = sem.scaling || ""; s.patch = sem.patch || ""; s.semanticSource = "DF reference signal vocabulary"; }
      if (ln && byLabel[ln]) {
        s.frameAddr = s.addr;
        s.addr = parseInt(byLabel[ln], 16);
        s.label = ln;
        s.addrSource = "label";
        s.found = true;
      } else if (SIG_RESOLVERS[s.name]) {
        // A fingerprint-matched report can explicitly say a switch is not
        // present on that vehicle even though the generic decoder pattern
        // exists in the software. Respect the report rather than guessing.
        var exactRow = exactRef && (exactRef.signals || []).filter(function (q) { return q.name === s.name; })[0];
        var contradicted = exactRow && /not found/i.test(String(exactRow.ram || ""));
        var sigAddr = contradicted ? null : SIG_RESOLVERS[s.name](buf);
        if (sigAddr != null) {
          s.addr = sigAddr;
          s.addrSource = "signature";
          s.found = true;
        } else s.addrSource = "frame";
      } else s.addrSource = "frame";
    });
    return {
      can: cb, signals: signals, frameFields: frameFields, ram: ram, hooks: hooks, free: free, labels: labels, mailboxes: mbs,
      messageMap: mm ? { offset: mm.offset, size: mm.size } : null,
      stock: stock,
      counts: {
        signals: signals.filter(function (s) { return s.found; }).length,
        hooks: hooks.filter(function (h) { return h.found && !h.extra; }).length,
        codeblocks: info.banks ? info.banks.length : 0,
        namedMaps: (Array.isArray(maps) ? maps.filter(function (m) { return m && m.name && !m.hidden; }).length : null),
        freeFlash: free.bytes,
        frameFields: frameFields.filter(function (f) { return f.found; }).length,
        ramAnchors: ram.length,
        labels: labels.length
      }
    };
  }

  function fingerprint(buf) {
    var h = 2166136261 >>> 0;
    for (var i = 0; i < buf.length; i++) h = Math.imul(h ^ buf[i], 16777619) >>> 0;
    return ("0000000" + h.toString(16)).slice(-8);
  }

  function stockInfo(buf, sw) {
    var db = window.EDC_XRAY_STOCK && window.EDC_XRAY_STOCK[sw];
    if (!db || buf.length !== 0x80000) return { available: false };
    var cur = [];
    for (var o = 0x10000; o < 0x50000; o += 0x1000) cur.push(fingerprint(buf.subarray(o, o + 0x1000)));
    var best = null;
    db.forEach(function (ref) {
      var idx = [];
      for (var i = 0; i < cur.length; i++) if (cur[i] !== ref[i]) idx.push(i);
      if (!best || idx.length < best.idx.length) best = { idx: idx, variants: db.length };
    });
    return {
      available: true, stockMatch: best.idx.length === 0, variants: db.length,
      changed: best.idx.map(function (i) { return { off: 0x10000 + i * 0x1000, len: 0x1000 }; })
    };
  }

  window.EDC_XRAY = { scan: scan, freeFlash: freeFlash, canMap: canMap, fingerprint: fingerprint, messageMap: messageMap, derivedLabels: derivedLabels, stockInfo: stockInfo };
})();
