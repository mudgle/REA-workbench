/*
 * EDC15P Web — local File X-ray.
 * Everything here is derived from the opened image in the browser. Nothing is uploaded.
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

  // Count contiguous 0xC3 (erased/flash-fill) runs of at least 128 bytes.
  // The minimum and the address-independent scan match the supplied reference
  // on the CC/CJ family; it remains an estimate on other software until a
  // reference profile for that exact SW is available. The normal free-flash
  // finder still checks size, alignment and overlap before anything is written.
  function freeFlash(buf) {
    var out = { bytes: 0, runCount: 0, largest: 0, runs: [] };
    for (var i = 0; i < buf.length;) {
      if (buf[i] !== 0xC3) { i++; continue; }
      var j = i + 1;
      while (j < buf.length && buf[j] === 0xC3) j++;
      var len = j - i;
      if (len >= 128) {
        out.bytes += len; out.runCount++;
        if (len > out.largest) out.largest = len;
        out.runs.push({ off: i, len: len });
      }
      i = j;
    }
    out.runs.sort(function (a, b) { return b.len - a.len; });
    out.runs = out.runs.slice(0, 8);
    return out;
  }

  function hookRows(buf, info, cb) {
    var out = [];
    if (info && info.hook && info.hook.off != null) {
      var off = info.hook.off;
      out.push({
        name: "Rev-counter / CAN 0x280 hook",
        off: off + FLASH_BASE, fileOff: off,
        detail: info.hook.patched ? "patched / occupied" : "factory signature; free to use only with a compatible installer",
        found: true
      });
      if (off + 0xC + 2 <= buf.length) out.push({
        name: "Rev-counter high-byte store",
        off: off + 8 + FLASH_BASE, fileOff: off + 8,
        detail: "after the low-byte store; 0x8 past the hook", found: true
      });
    }
    try {
      var vi = window.EDC_TUNING && window.EDC_TUNING.vaneInfo ? window.EDC_TUNING.vaneInfo(buf, cb) : null;
      if (vi && vi.ok) out.push({
        name: "N75 duty output-write hook", off: vi.hookOff + FLASH_BASE, fileOff: vi.hookPos,
        detail: "N75 output-write pattern found", found: true
      });
      else if (vi && vi.installed) out.push({ name: "N75 duty output-write hook", off: null, fileOff: null, detail: "already claimed by an installed sweep", found: true });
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
    return {
      can: cb, signals: signals, frameFields: frameFields, ram: ram, hooks: hooks, free: free,
      counts: {
        signals: signals.filter(function (s) { return s.found; }).length,
        hooks: hooks.filter(function (h) { return h.found; }).length,
        codeblocks: info.banks ? info.banks.length : 0,
        namedMaps: (Array.isArray(maps) ? maps.filter(function (m) { return m && m.name && !m.hidden; }).length : null),
        freeFlash: free.bytes,
        frameFields: frameFields.filter(function (f) { return f.found; }).length,
        ramAnchors: ram.length
      }
    };
  }

  function fingerprint(buf) {
    var h = 2166136261 >>> 0;
    for (var i = 0; i < buf.length; i++) h = Math.imul(h ^ buf[i], 16777619) >>> 0;
    return ("0000000" + h.toString(16)).slice(-8);
  }

  window.EDC_XRAY = { scan: scan, freeFlash: freeFlash, canMap: canMap, fingerprint: fingerprint };
})();
