# EDC15P Web

**EDC15P (VAG, Bosch) tuning suite that runs entirely in your browser.** No upload,
no server, no account: open `index.html`, drop a 512 KB flash image, edit.

![Suite](docs/img/suite_tools.png)

## Quick start

1. Open `index.html` (double-click or serve the folder).
2. Drop your `.bin`. The File tab shows part number, SW, checksum layout, multimap
   hook and whether this SW is bench-verified.
3. Work through the tabs, then **Download .bin**. Checksums are re-sealed in the
   file's own layout after every write.

Headless use (same engines):

```bat
node src\edc15p.js info    bin.bin
node src\edc15p.js stage1  in.bin out.bin --engine ATD --preset stage2
node src\edc15p.js immo    in.bin out.bin --off
node src\edc15p.js deepidle in.bin out.bin
node src\edc15p.js flutter  in.bin out.bin
node src\edc15p.js idlevnt  in.bin out.bin
```

## What it does

| tab | features |
|---|---|
| File | identification, checksum layout, multimap/immo/boot-verify state |
| Maps | 400-900 maps per image (named where the catalog knows the SW), editable cells and axes |
| Stage 1 | preset ladder (Stage 1/2/3, Measured, Max, Custom, Smoky), air/λ model, rpm-aware fuel target, turbo-fit check |
| Multimap | 2/3-map switch with gauge toggle, EEPROM persistence, VIN lock removal, codeblock clone |
| DTC | captured tables for three SWs + value-located scan (high/review/discovered) with disable |
| Tools | smoke limiters, EGR off, MAP sensor 3/4/6 bar, rev limiter (SVRL), deep idle, turbo choo, MAF/airmass scaling, codeblock sync, immobiliser, calculators |
| Compare | byte/map diff against a reference |
| Defs | .edcdef definition packs (Simos18, BMW EDC15M) - read-only by default, **no checksum sealing** |
| Checksums | per-block verify/reseal, boot checksum-verify delete/restore |

Non-EDC15P images are identified and can be edited via a matching definition pack;
checksums for those families are left to you.

## Verification status

| area | status |
|---|---|
| multimap install | bench-proven on 1037366500; structurally verified on 1037360018 / 1037354372 / 1037354461; **untested on other SWs** (install + reseal + verify works structurally on 39/40 part numbers surveyed) |
| checksums | derived and verified against real sealed images |
| immo off | byte-for-byte against a supplied known-good image |
| boot verify delete | byte-level, not bench-tested |
| Stage 1 / tools | calibration-level; no dyno or road validation |
| DTC generic scan | value-located; verify on a bench |

## Tests

`run_tests.ps1` runs the Python and Node suites. They need a private corpus in
`originals/` (see `tests/README.md`).

## Safety

Read **SAFETY.md** before flashing anything. Short version: off-road/competition
use, no warranty, bench-test first, emissions laws are your responsibility.

## License

MIT for this code; see `LICENSE` and `NOTICE` for derived data.
