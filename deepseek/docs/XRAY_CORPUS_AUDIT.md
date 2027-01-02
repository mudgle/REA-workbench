# X-ray label-extraction corpus audit

Scope: local `C:\REA\deepseek\dump` only. BMW material and non-EDC15
families were excluded before scanning.

Reproduce with `node tools/xray_corpus_audit.js dump docs/XRAY_CORPUS_AUDIT.json`
(from `deepseek/`); the raw aggregate is in `docs/XRAY_CORPUS_AUDIT.json`.

## Selection

| Item | Count |
|---|---:|
| Files in dump root | 776 |
| Excluded root files: EDC16 (`03G…`) | 165 |
| Excluded root files: EDC17 (`03L/04L/06L…`) | 4 |
| Excluded root files: other non-EDC15 (`4E0…`, `373…`) | 6 |
| **EDC15 files selected** | **601** |
| Separate `dump\bmw` directory | 542 files, excluded |

The selected 601 include 594 images whose filename carries a `0389060…`
part number plus 7 other EDC15 images: six with older part numbers
`0459060…`, `0289060…` or `0749060…`, and the image named `SVRL test.bin`
(which identifies as `038906019DE`). The 4E0/373 files have no EDC15
checksum layout and were excluded.

Of the 601 selected files: 236 are `.Original`, 365 are derivatives/stages,
and there are 541 unique SHA-256 hashes (60 duplicate-content names).

## Message-map extraction

The reader now chooses the **largest** candidate table matching the
`04 00 05 00 0B 00 0C` signature. Some images contain several small lookalike
tables in individual banks; choosing the first one previously produced
incomplete results.

| Result | Files |
|---|---:|
| Message map found | **581 / 601 (96.7%)** |
| Message map not found | 20 |

All 20 missing files were checked by family. Nineteen are the older
`038906016T/AH/AJ/AL` T5/Transporter group, and one is a modified
`038906012B` file (`C13F.Stage1`). A reference-preview check of a T5 original
and that modified file both returned `eligible: false`.

Derived label-count distribution on the 581 images with a map:

| Derived labels | Files |
|---:|---:|
| 31 | 2 |
| 96 | 2 |
| 118 | 3 |
| 135 | 30 |
| 137 | 82 |
| 146 | 2 |
| 147 | 53 |
| 152 | 16 |
| 177 | 43 |
| 188 | 348 |

This is not one fixed 188-label list for every SW. The vocabulary is
shared, but the ROM mapping decides which labels exist on each version.
Older/unsupported variants may expose only a subset.

## Reference-preview checks

One original per distinct map size was checked against the public X-ray
preview (18 file checks). Of these, 13 were eligible; **12 matched the
derived label count exactly**, including the earlier DF/CC/CJ/DE/GQ checks.

| Map rows | Local labels | Preview labels | Result |
|---:|---:|---:|---|
| 201 | 135 | 135 | exact |
| 203 | 137 | 137 | exact |
| 207 | 147 | 147 | exact |
| 208 | 147 | 147 | exact |
| 217 | 177 | 177 | exact |
| 220 | 188 | 188 | exact |
| 221 | 188 | 188 | exact |
| 231 | 188 | 188 | exact |
| 235 | 188 | 188 | exact |
| 240 | 147 | 147 | exact |
| 256 | 188 | 188 | exact |
| 266 | 188 | 188 | exact |
| 235 (HH 363171) | 31 | 32 | one short |

The HH 363171 image is the only eligible sampled family not matching exactly.
Its ROM maps 35 catalogue names; the DF-derived vocabulary keeps 31 of them
and the preview reports 32. One of the four extra names (`mrmT_SOLEE`,
`mrmADR_Neo`, `mrmADR_Nfe`, `mrmCAN_KLI`) is probably included by the
reference filter, but the preview does not expose label names. This remains
a known one-label uncertainty rather than a claim of exactness.

The other preview checks (map size 143, 181, 197, or no map) returned
`eligible: false`; they are older EDC15 variants without a reference report.

## Signal-address enrichment

After joining derived labels to the signal table, the generic scanner resolves
real RAM addresses for:

| Bosch label | Signal | Coverage among 581 mapped images |
|---|---|---|---:|
| `dzmNmit` | Engine speed | 581 |
| `fgmFGAKT` | Road speed | 581 |
| `mrmPWGPBM` | Accelerator pedal | 579 |

The remaining signal rows continue to show their per-SW CAN frame-buffer slot.
Where a matched Bosch label has a scaling/read note in the DF reference
vocabulary, that note is carried into the generic signal row and marked as
reference-derived rather than bench-verified on the other SW.

## Generic hook signatures

Opcode signatures now detect five additional hook classes without a paid
report: glow-lamp duty load + bit join, torque-limiter lookup, N75 duty-cycle
lookup, and SOI limiter. They are combined with the rev-counter pair found by
the existing hook signature.

Counts over all 601 EDC15 files:

| Detected hook sites | Files |
|---:|---:|
| 7 | 554 |
| 6 | 4 |
| 3 | 4 |
| 2 | 17 |
| 0 | 22 |

The generic scans now find all 7 reference hook classes on DF, the older A4
`1037352254` report original, and the DE `1037363698` report original.
The older-family report added alternative map-ID signatures for torque
(0x125C), N75 (0x10D8), the tail-entry SOI clamp, and the glow-lamp block
selector (E1 28). The DE report added torque ID 0x1336 and N75 ID 0x1172 and
showed that the generic 0x1136 short scan could point at a different lookup in
newer families; family-specific full callsite patterns now take precedence.
For the remaining torque gaps, the detector follows the derived `mrmBM_EMOM`
RAM label: it finds the code that reads that variable and takes the
second-nearest map-lookup CALLS before the read. This reproduces the known DF
and old-A4 hook offsets and fills groups 203, 240, 256 and 266.
An extra N75 output-write anchor used by our own Vane sweep tool is shown
separately and is not counted among the seven reference hook classes.

## Free flash

The generic free-flash view uses the first 16 C3 runs of at least 64 bytes in
address order. The second report proved that a 124-byte run is accepted while
42/44-byte runs are not. With the 64-byte floor this reproduces all six
reference totals we hold exactly: DF 59,018; CC/CJ 180,676; DE 94,004;
GQ 30,674; old A4 209,282.

## Exact reference profiles

Three supplied reports are bundled, each fingerprint-gated to its original:
DF `1037360018` (188 labels, 7 hook sites), old A4 `1037352254` (135 labels,
7 hooks, 11 signals, 16 free-RAM holes = 307 bytes, 11 free-flash runs),
DE `1037363698` (188 labels, 7 hooks, 11 signals, 16 free-RAM holes = 225
bytes, 16 free-flash runs = 94,004 bytes), and group-217 A4 `1037352930`
(177 labels, 7 hooks, 16 free-RAM holes = 369 bytes, 180,676 free-flash bytes).
Other files fall back to the generic scanner.

## Still open

- Generic free RAM is not available; only the four exact reference profiles have it.
- Hook signatures are now at 7 classes for 554/601 files. The remaining four six-hook files are the group-207 Seat Toledo `038906012AN` family, for which the preview reports six hooks (no N75 site). The 43 lower-count files are older/ineligible or map-missing images.
- Group-217 report added torque ID 0x1282, N75 ID 0x10DA and the SGT-branch SOI clamp; it also corrected an earlier false torque hit from the generic 0x12E8 pattern on that family.
- Group-220 N75 uses ID 0x10DA through helper 0x0E20 (file offset 0x28DF4), confirmed by Ghidra control-flow disassembly of the two conditional lookup branches.
- Groups 207/208/240 SOI use the R4 tail-entry clamp with SGT +9 branch (`42 F4 .. .. AD 09 F2 F2 .. .. F6 F2`), at 0x1CDD0 / 0x144FE / 0x18536.
- Free-flash matches all six available reference totals, but corpus-wide exactness
  on SW families without a report is not yet proven.
- Only representative originals were checked against the preview; the
  corpus-wide audit is local extraction coverage, not 601 paid reports.

## Stock fingerprints

`suite/xray_stock.js` stores FNV-1a/32 hashes for sixty-four 4 KiB code windows
(file range `0x10000-0x4FFFF`) from the usable dump `.Original` images:
170 SW numbers, 176 distinct baseline variants, from 224 parsed originals.
The generic File checks section compares the loaded image with the nearest
baseline for its SW and lists changed code windows. Exact `.Original` files
match; modified/tuned copies report changed windows. This is a change detector,
not proof that every change is foreign code.

## Signal RAM resolution

Besides the three Bosch-labelled signals (engine speed 581/601, road speed 581/601, accelerator pedal 579/601), the browser X-ray includes eight signature resolvers ported from the supplied edc15_xray work: Clutch pedal 576/601, Brake pedal 558/601, Glow-plug lamp duty 576/601, Rev-counter value sent to the dash 558/601, and four Cruise-stalk flags. All four cruise flags resolve on 557/601 files, three on 23 and none on 21 (580/601 get at least one); the 21 include the supplied old-A4 report whose exact signal rows say not found, which is respected rather than overridden. The resolvers reproduce every matching signal in all four exact reports and the CC/CJ known values. All are marked addrSource=signature; unresolved rows stay on the CAN frame buffer and are not claimed as RAM.

## Non-CAN / older families

The 43 files with fewer than six hook anchors all have zero detected CAN mailboxes and zero CAN frame buffers (`canMap` empty). They are older non-CAN EDC15 variants outside the scope of the VAG CAN packer used by the reference reports; the report provider rejects them with "No VAG CAN packer found — this does not look like a VAG EDC15 with CAN." The X-ray now shows that reason explicitly and labels any remaining local pattern matches as partial rather than claiming full hook coverage. These are not missing signatures on otherwise supported CAN ECUs.
