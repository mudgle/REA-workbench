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

  // Count contiguous 0xC3 (erased/flash-fill) runs inside the calibration/code
  // address window. This is a transparent local measure, not a flashability
  // promise: the normal free-flash finder still checks size, alignment and
  // overlap before anything is written.
  function freeFlash(buf) {
    var out = { bytes: 0, runCount: 0, largest: 0, runs: [] };
    for (var i = 0x10000; i < 0x7C000;) {
      if (buf[i] !== 0xC3) { i++; continue; }
      var j = i + 1;
      while (j < 0x7C000 && buf[j] === 0xC3) j++;
      var len = j - i;
      out.bytes += len; out.runCount++;
      if (len > out.largest) out.largest = len;
      if (len >= 32) out.runs.push({ off: i, len: len });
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
        off: off + 0xC + FLASH_BASE, fileOff: off + 0xC,
        detail: "after the low-byte store; 0xC past the hook", found: true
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
    var ram = STATIC_RAM.slice();
    Object.keys(cb).forEach(function (k) {
      ram.push({ name: k.toUpperCase() + " frame buffer", addr: h16(cb[k]), note: "located from the CAN packer init sequence for this software" });
    });
    var hooks = hookRows(buf, info, cb);
    var free = freeFlash(buf);
    return {
      can: cb, signals: signals, ram: ram, hooks: hooks, free: free,
      counts: {
        signals: signals.filter(function (s) { return s.found; }).length,
        hooks: hooks.filter(function (h) { return h.found; }).length,
        codeblocks: info.banks ? info.banks.length : 0,
        namedMaps: (Array.isArray(maps) ? maps.filter(function (m) { return m && m.name && !m.hidden; }).length : null),
        freeFlash: free.bytes,
        ramAnchors: ram.length
      }
    };
  }

  window.EDC_XRAY = { scan: scan, freeFlash: freeFlash, canMap: canMap };
})();
