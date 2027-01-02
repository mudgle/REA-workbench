# EDC15P universal multimap — VIN-free, portable, with codeblock clone

Everything here was reverse-engineered from the supplied working multimap image
(`038906019KC / 1037366500`) and validated on the supplied software versions
(`019DF`, `019CC`, `019CJ`). The originals are untouched; copies are in
`originals/`.

## What it does

* Installs a **3-map seat switch** into an EDC15P (C167) 512 KB flash image:
  **clutch + cruise SET** steps map 1 → 2 → 3, the tacho briefly shows which map
  (4000 / 8000 / 12000 rpm), **clutch + cruise CANCEL** cycles the gauge between
  **rpm / intake-air temperature / boost**.
* Saves the active map through the ECU's own EEPROM write routine, so it
  **survives key-off** (EEPROM byte 0x20 — the reserved free byte on all EDC15
  ECUs, same place everywhere), and restores it on key-on.
* **Strips the VIN lock**: the donor stub only works on VIN `WVWZZZ3BZ4E307439`
  (17 XOR-0xDA constants at stub 0x05C). The tool removes the gate and zeroes the
  dead comparison block.
* **Portable across software versions**: the stub is relocated by AOB signature
  and the EEPROM routine is re-targeted per file, so the same patch works on
  different SW builds without a hard-coded address table.
* **Clones a codeblock** (the 48 KB calibration bank selected by DPP0/1/2 =
  0x34/0x38/0x3C) over the other slots, with an explicit **source** selection:
  fill empty slots up to 2 or 3 codeblocks, or unify all three on the car's own
  (stock) codeblock so an automatic/4x4 dataset can never be selected by mistake.
  The target codeblock's RefSuite ID byte is preserved when overwriting a
  populated slot. RefSuite IDs are **1 = automatic, 2 = manual, 3 = 4x4**; see
  [`docs/CODEBLOCK_TYPES.md`](docs/CODEBLOCK_TYPES.md).
* Re-seals the EDC15P checksums in each file's own layout — recovered from the
  checksum trailer tag when the stored sums are broken (the KESS `DEV013.dll`
  module does it the same way; see the RE report).
* Ships as a **self-contained web app** ([`web/index.html`](web/index.html)) that does
  all of the above on a dropped file, plus a CLI for scripting.

## Suite — self-hosted web version of the tuning workflow

[`suite/index.html`](suite/index.html) is a self-contained (0.5 MB) static app with
nine tabs: **File**, **Maps**, **Tuning**, **Multimap**, **DTC**, **Tools**,
**Compare**, **Defs**, **Checksums**, with undo/redo across every edit. It was built
from a static reverse engineering of **Reference suite 0.3.57** (see
[`re/REFSUITE_0.3.57.md`](re/REFSUITE_0.3.57.md)) and bundles the data extracted
from it: the map catalog, 678 VAG fault codes, 71 engine rows, 122 vehicle rows
and byte-exact DTC disable records for the captured software versions.

* **Maps** — 871 maps located in a DF image (577–579 in CC/CJ), named from the
  EDC+ catalog, edited in a 2D table with real axes/units/scaling; edits re-seal
  the checksums.
* **Tuning** — conservative base map from the extracted engine presets (fuel
  target/cap, boost target/ceiling): opens the fuel limiters, raises the boost
  limit, adds 5 % N75/duration, with a full review table before applying.
* **DTC** — byte-exact disable/restore where captured, plus a generic value-located
  scan that works on any EDC15P file (confidence-tagged), re-sealed.
* **Tools** — duplicate the smoke limiter into the matching banks, zero the EGR
  setpoint with a fault-code warning, rewrite the MAP-sensor linearisation for a
  3/4/6 bar sensor, switch the immobiliser off/on (verified byte-for-byte against
  the supplied immo-off image), scale the MAF/airmass maps, sync all maps from one
  codeblock into the matching banks, the **rev limiter (SVRL)**, and one **Idle & VNT** action that combines
  **deep idle** (N75 100 % in the idle corner) with **turbo choo** (N75 0 % on the
  zero-load column below idle) — each also available alone — plus a torque/air/MAF
  calculator.
* **Compare** — load a reference image, see byte diffs and per-map deltas.
* **Defs** — open a `.edcdef` definition pack (Simos18, BMW EDC15M) and edit its
  maps by address; checksums for those families are left to you (`checksums: external`).
* **Checksums** — re-seal, or delete/restore the boot checksum verify for bench
  flashing (the 0x2D ↔ 0x0D branch in the boot code).
* **Multimap / Checksums** — the same validated engine as the tool below.

![Stage 1](docs/suite_stage1.png)
![Maps](docs/suite_maps.png)
![DTC](docs/suite_dtc.png)
![Tools](docs/suite_tools.png)

![X-ray tab](docs/xray_tab.png)
![Multimap trigger inputs from the X-ray](docs/suite_mm_inputs.png)

See [docs/XRAY_MULTIMAP_INPUTS.md](docs/XRAY_MULTIMAP_INPUTS.md) for which inputs are selectable in each multimap role, the evidence behind them, and the polarity/gauge caveats.

The X-ray view now labels evidence as reference verified, corpus verified, signature derived, derived label, structural estimate or unavailable. See [docs/XRAY_PREVIEW_VALIDATION.md](docs/XRAY_PREVIEW_VALIDATION.md) for the 601-file / 541-unique-image validation against the public preview counts and its limitations.

What is *not* ported (and why) is listed in the RE report: antilag / launch /
rev limit / immo, K-line live data, the ECU emulator and the
online licence/AI layer.

## Web app

Open [`web/index.html`](web/index.html) by double-clicking it — one file, no server,
no upload. Drop a `.bin`, inspect what was detected, then:

* install the multimap **with** the gauge toggle (clutch+CANCEL cycles rpm / IAT /
  boost) or **without** it (tacho always rpm) — both save to EEPROM byte 0x20;
* copy a codeblock (DPP 0x34 / 0x38 / 0x3C) over the others, choosing the **source**
  explicitly, with a responsibility warning about checking the car's coding first;
* remove the VIN lock from an already installed, VIN-locked stub;
* download the re-sealed image, or reset to the original at any point.

![Multimap Studio](docs/ui.png)

The browser engine is byte-for-byte identical to the Python tool: `node
tests/web_test.js` and the two headless pages in `web/` compare their output
against the Python-generated images (see `docs/asm/web_test_output.txt`).

## Quick start

```bat
python src\edc15p_multimap.py info    originals\test_019DF_1037360018.bin
python src\edc15p_multimap.py install originals\test_019DF_1037360018.bin out\DF.bin
python src\edc15p_multimap.py verify  out\DF.bin
```

With codeblock work:

```bat
:: unify all three codeblocks on the car's own calibration (manual car etc.)
python src\edc15p_multimap.py install in.bin out.bin --clone stock --overwrite

:: grow a single-codeblock image to three (only fills erased slots)
python src\edc15p_multimap.py install in.bin out.bin --clone stock --ensure 3

:: clone only, no multimap
python src\edc15p_multimap.py clone in.bin out.bin --from 0x3C --to all --overwrite

:: without the rpm/IAT/boost gauge toggle (tacho stays rpm, still saves to EEPROM)
python src\edc15p_multimap.py install in.bin out.bin --no-gauge

:: RAM-only (no EEPROM write, map reverts at key-off)
python src\edc15p_multimap.py install in.bin out.bin --no-persist

:: remove the VIN lock from an already-patched stub
python src\edc15p_multimap.py strip-vin in.bin out.bin

:: immobiliser off / restore (one switch byte per calibration bank)
python src\edc15p_multimap.py immo in.bin out.bin --off
python src\edc15p_multimap.py immo in.bin out.bin --on

:: boot checksum-verify delete / restore
python src\edc15p_multimap.py ckverify in.bin out.bin --delete
python src\edc15p_multimap.py ckverify in.bin --state
```

`info` prints the SW id, hook site, EE_WRITE address, codeblock occupancy, free
flash and checksum state before anything is written.

### Node CLI (maps, Stage 1, DTC, tools)

The same engines are exposed headlessly:

```bat
node src\edc15p.js info    bin.bin
node src\edc15p.js maps    bin.bin --named --filter boost
node src\edc15p.js stage1  in.bin out.bin --engine ATD [--preset plus]
node src\edc15p.js dtc     bin.bin --filter P01
node src\edc15p.js dtc-disable in.bin out.bin --code P0101,P0116
node src\edc15p.js immo    in.bin out.bin --off
node src\edc15p.js ckverify in.bin out.bin --delete
node src\edc15p.js verify  bin.bin
node src\edc15p.js install in.bin out.bin --no-gauge
node src\edc15p.js airmass in.bin out.bin --percent 10
node src\edc15p.js sync    in.bin out.bin --from 0x30
node src\edc15p.js axisscale in.bin out.bin --map 0x51FAA --percent 5
node src\edc15p.js deepidle  in.bin out.bin --rpm 1000 --iq 15
node src\edc15p.js flutter   in.bin out.bin --rpm-min 1150 --rpm-max 3507
node src\edc15p.js idlevnt   in.bin out.bin      (deep idle + turbo choo together)
```

## Results on the supplied files

| file | result | output |
|---|---|---|
| `fixed multimap … .BIN` (KC donor) | VIN gate at 0x1A054 + dead compare block 0x1A05C–0x1A155 removed, nothing else | `out/KC_multimap_vinfree.bin` |
| `test_019DF_1037360018.bin` | installed (gauge on), 8/8 checksums OK | `out/DF_3map.bin` |
| `test_019DF_1037360018.bin` | installed (gauge off), 8/8 checksums OK | `out/DF_3map_nogauge.bin` |
| `test_019CC_1037354372.bin` | installed, 4/4 checksums OK | `out/CC_3map.bin` |
| `test_019CJ_1037354461.bin` | installed, stale block repaired, 4/4 OK | `out/CJ_3map.bin` |
| `test_019DF_1037360018.bin` | all 3 codeblocks unified on stock | `out/DF_3map_unified.bin` |
| synthetic 1-codeblock DF | grown to 3 equal codeblocks | `out/DF_one_to_three.bin` |

Run the full regression (checksums, install on every SW, diff audit, clone tests):

```bat
python tests\selftest.py
```

Last run: **all checks passed** (`docs/asm/selftest_output.txt`).

## Layout

```
web/index.html             multimap/checksum browser app (open this)
suite/index.html           full suite: maps, multimap, DTC, checksums (open this)
suite/app.html,suite/*.js,suite/build.py   suite sources + data + inliner
re/                        Reference suite 0.3.57 RE report and extracted assets
web/app.html, web/mm_core.js, web/build.py   web sources + inliner
src/edc15p_multimap.py     installer / cloner / verifier CLI
src/edc15p_checksum.py     Edc15pV41 + V2 checksum engine
tests/selftest.py          CLI end-to-end regression
tests/web_test.js          browser engine vs Python, byte-for-byte
tests/suite_test.js        map detection, DTC patch, map edit, multimap parity
docs/REVERSE_ENGINEERING.md  memory map, hook, stub disassembly, VIN lock, codeblocks
docs/STUB.md                 byte-level stub spec and patch points
docs/COMPATIBILITY.md        per-SW matrix, what is verified, what needs a bench
docs/asm/                    Ghidra C166 listings and test output used as evidence
docs/ui.png                  screenshot of the multimap web app
docs/suite_maps.png          screenshot of the suite map editor
docs/suite_dtc.png           screenshot of the suite DTC tab
docs/suite_stage1.png        screenshot of the suite Tuning tab
docs/suite_tools.png         screenshot of the suite Tools tab
docs/xray_tab.png            screenshot of the current X-ray tab
docs/suite_mm_inputs.png    screenshot of the multimap X-ray trigger-input picker
out/                         generated images
originals/                   copies of every input file (sources left untouched)
```

## Safety

Flash a copy, never your only dump. The tool re-seals checksums, but flash edits
cannot be validated from a computer: **bench-test** map switching, the gauge
toggle and key-off persistence before road use. The switch inputs and the map selection behavior of the copied banks are things
a flash image cannot prove; the codeblock ID byte does carry the map variant
(1 automatic, 2 manual, 3 4x4) and must be preserved on a copy — see `docs/COMPATIBILITY.md`. The EEPROM slot is known: byte 0x20
is the reserved free byte on all EDC15 ECUs, same place on every version.
