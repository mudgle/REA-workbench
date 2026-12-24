# Changelog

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
