# EDC15P Web — self-hosted tuning suite

Open **`index.html`** with its companion JS files in the same folder (or
serve the folder from any static host). The image never leaves the browser.

Built from static analysis of the bundled map catalog, engine data, and reference map definitions.

## Tabs

| tab | what it does |
|---|---|
| **File** | drag & drop a 512 KB EDC15P image; identifies part / software / engine (vehicle catalog) and the multimap hook |
| **Maps** | 500–900 maps located per image from their axis blocks; named from the bundled map catalog (exact matches) or catalogue alignment; 2D table editor with real axes, units and scaling; **axis values are editable and can be linearised**; edits re-seal the checksums |
| **Tuning** | conservative base map from the bundled engine preset: opens driver wish / torque limiter / smoke limiter / IQ-by-MAP limiters towards the fuel target, clamps at the injector cap, raises the boost limit to the turbo ceiling, adds 5 % N75 and injector duration. Review table before applying; re-seals checksums. Also includes a **Preset tunes** checklist: deep idle, remove/enable turbo "choo", hot-start fix, injector-duration scaling and multi-bank smoke limiter, with a preview before Apply |
| **Codings** | settings picker with **Injectors** (nozzle-flow duration correction + fuel-range axis), **MAP sensor** (3/4/6 bar linearisation), **Turbo** (set boost target/limiters to a turbo envelope), **Diagnosis limits** (VCDS fuel/air/torque display ceilings), **Quick tune** (idle, turbo sound, hot start), **Launch limiter**, **Smoke limiters**, **Rolling ALS (experimental)** and **No-lift shift (experimental)** |
| **Multimap** | install the 3-map seat switch with or without the rpm/IAT/boost gauge toggle (both persist to EEPROM byte 0x20), remove a VIN lock, copy/clone codeblocks with an explicit source DPP. Trigger pickers now list the RAM inputs found by the X-ray tab (clutch/brake/cruise switch flags discovered by label, signature or exact reference, plus the Bosch dimKLI A/C switch input flag where the message map exposes it — 550/601 images); brake+accelerator mode preloads the detected brake and accelerator addresses. Manual address override remains available. |
| **DTC** | byte-exact disable/restore for the captured software versions, plus a **generic value-located scan** that works on any EDC15P file (403 codes found on the DF image, confidence-tagged); searchable VAG reference list; every code patched in every codeblock copy and re-sealed |
| **Tools** | Ghost cam (chop / lope idle),  multi smoke limiters, EGR setpoint → 0, MAP sensor range (3/4/6 bar), immobiliser off / restore, **rev limiter (SVRL)**, **MAF/airmass scaling**, **codeblock sync**, **Idle & VNT** (deep idle 100 % in the idle corner **plus** turbo choo 0 % on the zero-load column, together or separately), and a torque / power / air / MAF calculator |
| **X-ray** | local file X-ray: for four exact-report SWs (1037360018, 1037352254, 1037363698, 1037352930) the exact reference inventory (signals, 7 hook sites, named RAM labels, codeblocks, tools, free flash and free RAM); every mapped SW also gets a derived Bosch RAM-label inventory read from its own message map (581 of 601 EDC15 dump files), with Engine speed, Road speed and Accelerator pedal resolved to their actual RAM variables (`dzmNmit`, `fgmFGAKT`, `mrmPWGPBM`). Eight supplied signature resolvers additionally locate Clutch pedal, Brake pedal, Glow-plug lamp duty, Rev-counter value sent to the dash (576 / 558 / 576 / 558 of the 601 binary files) and the four Cruise-stalk flags (all four on 557 files, three on 23, none on 21; 580/601 get at least one); those rows are marked `signature`. Other signal rows show the per-SW CAN frame-buffer slot. Also includes 22 named CAN frame fields, hook anchors and available Tools-on-this-file status. Live row filter and downloadable text report. Nothing leaves the browser. Audit: `../docs/XRAY_CORPUS_AUDIT.md` |
| **Compare** | load a second image, see the byte-diff count and the per-map changed cells / max delta |
| **Checksums** | per-block stored vs computed values, re-seal on demand, and **delete/restore the boot checksum verify** (0x2D ↔ 0x0D at the `cmpb RL4,#0xD1` site); layout is recovered from the checksum trailer tag even when the stored sums are broken (the trailer-derived method) |
| **Defs** | open a `.edcdef` definition pack (the definition pack format: Simos18 SC8F90 family, 17 definitions / ~119k objects; BMW EDC15M packs, 2 definitions with TSV objects) and edit its maps by address/scaling. **Checksums are not implemented for these families** — the badge stays `checksums: external` and you seal with the family's own tool |

## X-ray reference profiles

X-ray reference profiles are keyed by exact software number and the fingerprint of the original image. A profile is never applied to another SW, and a modified copy of the same SW falls back to the generic scanner because its free space, tool states and code hooks may have changed.

Bundled profiles: `1037360018` (188 labels, 7 hook sites, 16 free-flash runs, 16 free-RAM holes), older A4 `1037352254` (135 labels, 7 hook sites, 11 free-flash runs, 16 free-RAM holes), DE `1037363698` (188 labels, 7 hook sites, 16 free-flash runs, 16 free-RAM holes), and group-217 A4 `1037352930` (177 labels, 7 hooks). Each is also gated by the original file fingerprint.

## GPLv3 data and licence

The X-ray labels use the Bosch measurement-number catalogue from the public
VAGEDC15Logger project (GPLv3) and a JavaScript port of the message-map reader
from the VAGEDC15LoggerPatcher project (GPLv3). The unmodified catalogue and
licence text are in `third_party/vagedc15logger/`; attribution and source
commits are in `third_party/README.md`, and the suite contains the GPLv3 text
as `LICENSE`.

The suite's GPLv3 material means that redistribution of a modified combined
suite must comply with GPLv3: make the complete corresponding source available
under GPLv3, keep the licences and notices, and add no further restrictions.
Private use is unaffected. This is a short practical summary, not legal advice.

## Data bundled

* `refsig` — 180 axis-signature map definitions (exact cross-file naming)
* `vag_catalog` — 306 map catalog entries
* `dtc_patches` — byte-exact DTC disable records for 1037354372 / 1037354461 / 1037360018
* `dtc_db` — 678 VAG fault-code descriptions
* `vehicles` — 122 part-number → make/model/engine rows
* `engines` — 71 engine rows (displacement, bore/stroke, turbo, stock hp/Nm …)
* `xray_refs` — supplied exact X-ray inventories for 1037360018, 1037352254, 1037363698 and 1037352930: RAM labels, 7 hook sites, signal addresses/scales, codeblocks, tool states and free-space holes
* `xray_msgcat` — GPLv3 Bosch message-number catalogue and its generated browser lookup

Bundled with the tool from the map catalog and reference data.

## Stage 1 rules

Targets come from the bundled per-engine table
(`stock IQ`, `fuel target`, `fuel cap`, `boost target`, `boost ceiling`). The
transform is deliberately conservative and always shown before it is written:

* **fuel limiters** (`Driver wish`, `Torque limiter`, `Smoke limiter`,
  `IQ by MAP limiter`, `ARD drivers wish limiter line`) — scaled towards the fuel
  target, capped at 1.45× and clamped at the injector cap; maps already above the
  target are left untouched;
* **boost limit** (`Boost limit map`, `Limit of overboost protection`) — raised to
  the turbo ceiling (max 1.20×); the boost target map is raised only if it sits
  below the target;
* **N75 duty** +5 %, **injector duration** +5 % (both can be unchecked);
* checksums re-sealed as one step.

It is **not** the full transform chain (no torque/air model, no SOI
re-phase, no lambda window), so treat it as a starting base map and verify with
logs or a dyno.

## Preset tunes (Tuning tab)

The Tuning tab includes a **Preset tunes** card below the Stage 1 plan. Tick any of the presets,
press **Preview selected** to see the maps and cells that would change, then
**Apply selected**. Apply is one undo step, and the checksums are re-sealed.

| preset | edit |
|---|---|
| Deep idle | N75 100 % in the idle corner (rpm ≤ 1000, IQ ≤ 15 mg) |
| Remove turbo "choo" (no VNT flutter) | N75 zero-load column → 100 % duty, 1150–3507 rpm |
| Enable turbo "choo" (VNT flutter) | N75 zero-load column → 0 % duty, 1150–3507 rpm |
| Hot start fix | fill zeroed `Start IQ` maps with 5 mg by default (adjustable 0.1–20) |
| Injector duration | scale all `Injector duration` maps by +5 % by default (adjustable -50…+50 %) |
| Smoke limiter | copy the Smoke limiter into the other parallel codeblocks where a place exists |

These are calibration-preset wrappers around existing map functions. The N75
controls are mutually exclusive; a file with no matching maps simply reports
nothing to change. No hardware or live link is used.

## Codings (settings picker)

The **Codings** tab is the left-hand settings menu, with one page per setting:

* **Injectors** — nozzle-flow presets (Stock, +25, +50, +80, +100, +120, +160 %)
  scale the Injector duration maps by stock-flow ÷ new-flow. **Fuel delivery**
  rescales the requested-IQ axis of those maps (for example 250 % turns a
  55 mg axis into 137.5 mg); preview shows the new range, and the counter
  resets after Apply. **Light load fuel** trims only duration-map rows with an
  IQ breakpoint ≤ 15 mg. **Set the VCDS fuel reading to … mg** sets the same
  IQ display ceiling as the Diagnosis page (display only, not engine fuelling).
* **MAP sensor** — 3, 4 or 6 bar selection rewrites the MAP linearisation high point.
* **Turbo** — choose VNT15/VNT17/VNT20/VNT22/GT1749/GT1752/GTB1756/K03/K04 to
  scale the Boost target map, Boost limit maps and overboost protection so their
  peaks match that turbo's envelope. Preview first: it may raise or lower values,
  and it blocks when the MAP linearisation ends below the chosen envelope.
* **Diagnosis limits** — display ceilings for VCDS fuel, air mass and torque
  using the exact-SW mappack Factor/Offset scales (not guessed raw counts).
  MAP display limit is left untouched until its signed scaling is confirmed.
* **Quick tune** — the small presets: Deep idle, Enable/Remove turbo "choo",
  and Hot start fix.
* **Launch limiter** — launch rpm/speed/hold using the factory launch map;
  also exposes the legacy launch-control patch when its pattern is present.
* **Smoke limiters** — one per bank: copy the Smoke limiter into parallel codeblocks.
* **Rolling ALS (experimental)** — vendored from a public community builder,
  with a local GQ `1037366929` pplus profile row. It builds a new multimap +
  timed rolling ALS for a factory-hook image. It is simulator-tested only and
  not bench-tested. Use it on a copy of the original, not on top of our
  multimap install. The vendored source has **no licence file**, so treat this
  page as an experimental local helper.
* **No-lift shift (experimental)** — an EDC15P Web extension of that builder:
  while the clutch is held, pedal is over the threshold, and speed/RPM are in
  the set windows, it captures the RPM and uses the builder's IQ governor to
  hold it. It was only simulated in the reference C166 simulator (not bench
  tested), is race-only, and is not a port of any vendor implementation. It
  replaces its own multimap, so apply it to a factory-hook original.

The sidebar shows the current summary for each setting. Previews do not modify
the live buffer; Apply is undoable and re-seals checksums. Files without exact-SW
diagnostic maps, launch maps or smoke maps say so instead of guessing.

## Search and recent work

The header **Search** button (or **Ctrl+K** / **Cmd+K**) opens a command palette.
It filters every named map as well as tabs and actions: switch to Codings pages,
undo/redo, reset, download, open a file, or restore the last autosave. The latest
working session is stored in `localStorage`; named snapshots are already in the
File tab and remain per-software.

The File page also checks each loaded image: wrong/partial sizes, blank images,
incomplete checksum layouts and missing software/part identities are reported as
**File-read check** warnings before editing. A partial EDC15P read is not opened
as an editable 512 KB image.

Every mutating action (multimap, codeblocks, DTC, Stage 1, map edits, tools, reset) is
pushed onto an undo stack — **Undo / Redo** in the header (Ctrl+Z / Ctrl+Y), 25 steps.

## Other families

A non-512 KB image is still identified (family from the part number / text markers)
and can be edited through a matching `.edcdef` in the **Defs** tab. Everything
EDC15P-specific (multimap, Stage 1, DTC, tools, checksum sealing) stays disabled
for those files and the app says so: checksums are yours to handle.

## Build / test

```bat
python suite\build.py          :: inline sources -> index.html
python tools\build_release.py  :: build + Node/browser tests + site/full release archives
python tests\run_ui_tests.py   :: all *_ui_test.html suites (needs local firmware fixtures)
node tests\suite_test.js       :: map detection, DTC patch, map edit, multimap parity
```

Headless UI test (needs a local server because it fetches sample images):

```bat
python -m http.server 8781 --bind 127.0.0.1 --directory deepseek
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8781/suite/_ui_test.html
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8781/suite/_qt_ui_test.html
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8781/suite/_codings_ui_test.html
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8781/suite/_misc_ui_test.html
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8781/suite/_rolling_ui_test.html
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8781/suite/_nls_ui_test.html
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8781/suite/_xray_ui_test.html
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8781/suite/_xray_old_ui_test.html
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8781/suite/_xray_de_ui_test.html
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8781/suite/_xray_217_ui_test.html
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8781/suite/_xray_generic_ui_test.html
```

## Experimental race-code limits

Rolling ALS and no-lift shift are code patches, not map edits. Both pages are
**experimental and not bench-tested**. Rolling ALS uses the vendored builder's
WOT-gated implementation, not switch-gated rolling-antilag parity. No-lift
shift is our extension of that builder (clutch + pedal + speed/RPM window ->
captured RPM held via IQ cut), not a vendor port. See
`docs/EDC15P_NLS_ANTILAG_REFERENCE.md` for the reference survey and tests.

K-line live data, the ECU emulator/dyno and the online licence/AI layer also
remain out of scope: they need hardware access, a server, or an internal ROM.

## Multimap input safety

X-ray trigger dropdowns offer only detected switch flags; numeric measurements are not offered as bit triggers. Accelerator is offered only for the brake+accelerator threshold input. Manual override addresses remain editable, but installing with an address that is not an X-ray-resolved switch flag requires explicit confirmation. Polarity and gauge-mode caveats (including the `dimKLI` A/C input) are documented in `../docs/XRAY_MULTIMAP_INPUTS.md`.

### Evidence grades in the X-ray

The X-ray now labels every result instead of presenting all detections as equal: `reference verified` is a fingerprint-matched supplied report, `corpus verified` is reserved for independent preview/count agreement, `signature derived` is a deterministic pattern/xref result, `derived label` is a per-image Bosch message-map join, `structural estimate` is a candidate/heuristic and `unavailable` means not computed (including generic free RAM). Badges appear on signal rows, frame fields, hooks, derived labels, layout inference and free-space cards; tooltip/legend text is in the X-ray tab and export.

### Modified-file validation and change audit

The File tab shows a per-file validation card: exact-reference match, SW-level evidence, known hook count, checksum confidence and custom-code marker status. Checksums for explicit E094/E441 layouts are checked against the V4.1 block table rather than the DEV013 heuristic. Compare now classifies every byte range as checksum field, map span, known custom-code hook/stub, or outside identified maps, shows old -> new cell samples and can export a hash-bound change audit. A deliberately structured CANBOOST V3 4BAR signature is reported as custom ECU code with its CAN effect. See `../docs/MODIFIED_FILE_AUDIT.md`.
