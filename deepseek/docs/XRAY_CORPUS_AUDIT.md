# X-ray label-extraction corpus audit

Scope: local `C:\REA\deepseek\dump` only. BMW material and non-EDC15
families were excluded before scanning.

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

## Still open

- Generic hook detection is still limited to the rev-counter pair and, on
  some SWs, the N75 pattern. The seven DF hook sites are exact only for DF.
- Free RAM is exact only for the DF reference profile.
- The generic free-flash heuristic (C3 runs of at least 128 bytes) matches
  DF/CC/CJ counts but is still high on DE (101,606 vs 94,004) and GQ
  (40,586 vs 30,674). Prefer the exact reference profile where available.
- Only representative originals were checked against the preview; the
  corpus-wide audit is local extraction coverage, not 601 paid reports.
