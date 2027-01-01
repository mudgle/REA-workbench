# Changelog

## Unreleased

- Vane sweep (N75): installs a 174-byte C166 stub that hooks the N75 duty write and sweeps the vanes slowly at idle, with configurable min/max/step/calls-per-step and checksum re-seal.

- Pre-flash safety check panel (checksums, VIN, multimap, immo, EGR/DTC, IQ, boost,
  axes, unnamed edits) and the same table in the report.
- Log analyser: CSV import, boost/target/IQ chart, overboost and power estimate.
- Similarity naming for software without a definition.
- Snapshots, DTC category filters, scaling presets, batch verify, cells.csv in the
  project ZIP.

- Map tags with tagged quick tweaks (speed/start IQ/idle/torque).
- CSV import into a map; per-map "Use reference" in Compare.
- Batch processing of several images into one ZIP (stage preset / DTC off / reseal).
- Project ZIP export; session autosave with restore.
- Definition pack library; DTC select-all.
- EEPROM mileage edit and immo templates.

- EEPROM tab: immobiliser delete/enable buttons (0x60/0x73 at 432/478), optional
  key/coding blanking, VIN decoder, revert to the loaded dump.

- XDF: non-linear MATH formulas are evaluated per cell (editing uses a numeric inverse).
- Tune report: real downloadable PDF (text + table + JPEG map thumbnails).
- Map editor: the cells/axis toolbars are grouped so they no longer wrap mid-control.

- Map editor: copy/paste cells, compare against the original in a second table, blend
  the map back towards the original by percentage.
- XDF import: 8-bit tables and general linear equations (`(X-a)*b`, `X/b+c`); non-linear
  equations are rejected.
- Tune report: Print / PDF button.

- Map editor: scale/offset/smooth arithmetic and X/Y axis rescale with undo + reseal.
- Tweak preview: dry-run table (cells, value range) before applying.
- Project bundle: note + XDF definitions + SW/part + image hash as JSON, importable.
- Tune report now embeds heat thumbnails for up to 20 changed maps.

- Tune report (standalone HTML): changed maps, cells, deltas, changed regions outside
  maps, checksum status.
- Map search by scaled value; 2D and 3D map views next to the heat table.
- Quick tweaks: torque/smoke/driver wish scaling, speed limiter off, EGR off.
- XDF import (per software, stored in the browser) alongside XDF export.
- Per-software notes in the File tab.
- Tools: compressor/airflow calculator, injector/power estimate, offline part/SW lookup.
- index.html now loads edc15defs.js, lookup.js and extras.js as separate files.

- EDC15 map definitions: 233 software versions / 19,420 names extracted from Reference suite
  Suite by loading its assembly with .NET reflection and calling `EDC15PFileParser`
  directly. On load the app renames matching maps and adds the ones the structural
  locator missed (DE: 729 -> 789 maps, 284 -> 370 named). 98.7% of corpus files with a
  part+SW in the name are covered. Tools: `tools/vs_extract_symbols.ps1`,
  `tools/build_edc15_catalogue.py`; docs: `docs/MAP_DEFINITIONS.md`.

- EDC16/17 checksums solved and implemented: regions found from the in-image
  `FA DE CA FE CA FE AF FE` descriptors; value is a byte-swapped word sum with the
  `0x2FE01B00` constant. CLI `verify` handles 2 MB images and `edc16 <in> <out>`
  corrects them; output is byte-identical to LSuite's corrected file.
- DEV013 (EDC15 KESS module) reversed: confirms the tag-driven block scan and the
  0x8631/0xEFCD seeds with 0xDF9B/0xDAAD finalisers.

- CLI: `audit <dir>` checksum coverage report (ok / stale / checksum-off / incomplete)
  and `triggers <bin>` extracting the trigger addresses from an installed stub.
- V2 (E124) checksums extended with the 0x58B80 codeblock checksum; CC output
  confirmed by Reference suite.
- EEPROM tab: structured EDC15P fields (VIN, key, coding, immo) from the
  refsuite EDC15P_EEPROM class; mileage read-only.
- Multimap: guided probe helper (rpm -> address) with per-SW storage.
- bench/ folder with four flash-ready test images and BENCH.md.

- Checksums: V4.1 layout corrected to the 11-checksum table taken from Reference suite
  itself (8 block + 3 codeblock checksums at +0xB7A). Files resealed by the suite now
  satisfy refsuite's full count.

- Multimap + ghost cam in one stub (profile `duo`): clutch+SET map switching,
  EEPROM save, tacho, and idle bank alternation below 1500 rpm; UI button
  "Add ghost to multimap" and CLI `ghost --duo`.
- Maps: hex panel with address jump and map-range highlight, Export XDF,
  Export maps CSV, per-map Export CSV.
- File: VIN card (WMI, check digit, model year, plant).
- New EEPROM tab: raw byte editor for EEPROM dumps with download.
- Compare: copy changed maps from the reference into the open file.

- Ghost cam: 72-byte lope stub (idle alternates DPP 0x34/0x3C) plus a map-level
  "chop idle in cb 0x34" action; CLI `ghost`.

- Stage 1 tab renamed **Tuning**; the preset now applies to a chosen codeblock
  (`all` or one DPP bank), so each multimap slot can be tuned separately.
- Tools → Idle & VNT gains a codeblock selector when a multimap is installed.
- Maps tab: collapsible categories, ExternalMapEditor-style heat table with two-decimal
  values and a fixed/auto colour range.
- Multimap: generated brake + full-throttle stub with 5 s startup guard and
  EEPROM save, Studio trigger probe, per-SW trigger table.
- EDC16/EDC17 identification in the UI and `info`.
- Footer / provenance notes removed.

## 0.1.0

First public release.

- EDC15P multimap (2/3 maps, gauge toggle, EEPROM persistence, VIN lock removal,
  codeblock clone) - byte-identical to the reference implementation.
  Stalk-less **brake+accelerator** trigger profile, a trigger-bit override for the full
  stub and brake/throttle address override for the brake profile.
- Pre-flash checklist on the File tab; batch/plan CLI; EDC16/EDC17 identification.
- Checksums: Edc15pV41 / V2, layout recovery from the trailer tag, boot
  checksum-verify delete/restore.
- Maps: catalog + structural detection, editable cells and axes.
- Stage ladder: Stage 1 / 2 / 3, Measured (medians from 289 real tune pairs),
  Max, Custom, Smoky; rpm-aware fuel target, air/lambda model, turbo-fit check.
- DTC: captured tables for three SWs, value-located generic scan, disable.
- Tools: smoke limiters, EGR off, MAP sensor 3/4/6 bar, rev limiter (SVRL),
  deep idle, turbo choo,
  MAF/airmass scaling, codeblock sync, immobiliser off/restore, calculators.
- Compare and undo/redo.
- Defs tab for .edcdef definition packs (checksums external).
- CLI with the same engines (info/maps/stage1/dtc/immo/ckverify/airmass/sync/
  axisscale/deepidle/flutter/idlevnt/index/install).
- 86 suite + 31 CLI + 56 Python checks, browser test.
