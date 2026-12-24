# EDC15P Web Tuner

A self-hosted, **VIN-free, 100% client-side** tuning tool for Bosch EDC15P (Infineon
C167) TDI-PD ECU flash dumps (512 KB `.bin`, load base `0x80000`). Nothing is uploaded
anywhere — the file you open never leaves your browser.

Reverse-engineered from VAG EDC+ Suite (which you own). No mappack or VIN needed.

---

## Run it

**Just open `index.html` in any modern browser** (double-click it, or File ▸ Open).
It is a single self-contained file — all code and data are inlined, no server, no
internet, no dependencies. Load, edit, re-seal/checksum, and **Save .bin** all work
locally.

## Host it yourself (optional)

`index.html` is the default document, so just point any static web server at this folder:

```
python -m http.server 8000      # then open http://localhost:8000/
```

Served over `http(s)://` or opened as a local file, the browser allows the download of
the edited `.bin` and the pop-up prompts. (It does **not** work as a claude.ai artifact —
that sandbox blocks raw-`.bin` downloads and pop-ups. Run it locally / self-host instead.)

---

## What it does

- **Identify** — software number, part number, Bosch number, make/model/engine (VIN-free).
- **Maps** — auto-detect calibration maps by structure (reverse-engineered locator), or
  import a WinOLS JSON mappack; edit cells with live units.
- **Multimap** — install a VIN-free 3-tune seat switch (clutch+SET steps maps; tacho
  briefly shows which map). Three routine options:
  - **Standard** — 152 B stub, any base, saves active map to RAM (reverts at key-off).
  - **Simple clean** — 152 B 366xxx-native (VIN-free), no EEPROM.
  - **Persistent** — 676 B (366xxx), remembers the map across key-off (EEPROM slot 0x20),
    with an optional clutch+cruise-CANCEL gauge toggle (tacho RPM / BOOST / IAT).
  - **Codeblock / gearbox variant** — tick *copy one codeblock to all 3 maps* + pick
    manual / automatic / 4x4, or use **Copy now**. Clones the chosen variant's whole
    dataset bank (DPP 34/38/3C → 0x50000 / 0x60000 / 0x70000) over the other two so all
    three maps are the same variant — required so an automatic / 4x4 car can't land on a
    mismatched map and fault. Variant↔bank is **inferred** (0x34 manual · 0x38 4x4 ·
    0x3C automatic) — confirm per car.
- **Checksum** — Edc15pV41 / V2 nested block checksums. Re-seal (recompute) using the
  layout read from the file's own valid checksums; if the file arrives with a stale /
  broken block it adopts the canonical layout of the family its surviving valid blocks
  identify and repairs it. Or Delete checksum (patch the ECU's boot-verify branch) for
  bench / boot-mode writing. A **FLASH-READY / NOT FLASH-READY** badge + a Save warning
  tell you, without changing anything, whether the file will boot.
- **DTC** — disable fault codes (byte-exact captures where available, generic value-located
  otherwise), incl. an EGR-off preset.

---

## Mandatory before flashing (read this)

1. Work on a **copy** of your original dump, never the only copy.
2. After any edit, **re-seal checksums** (Checksum tab) *or* **Delete checksum** — flashing
   with wrong checksums and the boot-verify still active will **brick** the ECU.
3. Set each codeblock's power level in Maps if you want different power per slot.
4. **BENCH-TEST** first: confirm it boots, SET steps maps, CANCEL toggles the gauge, and the
   map persists across a key cycle (persistent routine). Flash edits cannot be validated
   from this tool.
5. manual / auto / 4x4 labels and the IAT display address are **inferences** — confirm per
   car / base. On a non-1037366xxx base, routines/hooks are re-located by signature.

---

## Files

**To run / host:** `index.html` only (self-contained build).

**Source (edit then rebuild):**

| file | role |
|------|------|
| `edc15p-tuner.src.html` | the app (dev source; loads the `.js` below). Edit this, not `index.html` |
| `checksum.js` | Edc15pV41/V2 checksum engine (reseal/verify, canonical-layout fallback, bank map) |
| `locator.js` `refsig.js` `catalog.js` | structural map auto-detect |
| `defs.js` `vehicles.js` | baked map definitions + bosch→vehicle table |
| `dtc_patches.js` `dtc_generic.js` `dtc_master.js` | DTC disable (captured / generic / master table) |
| `*.json` | data sources the `.js` were baked from (not needed at runtime) |
| `build.js` | inlines every `.js` from the source into the single-file `index.html` |
| `_*.js` `dtc_harness.js` `_cksum_probe.py` | dev/test helpers |

## Rebuild after editing source

```
node build.js
```

Reads `edc15p-tuner.src.html`, inlines the referenced `.js`, writes `index.html`.
