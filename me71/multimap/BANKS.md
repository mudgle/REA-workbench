# Bank assignment — the three tunes

Machine-readable copy: [`banks.json`](banks.json). The builder reads that file; this page is the human summary.

**Car starts in bank 1 (original).** Cruise main switch steps 1 → 2 → 3 → 1.

| bank | label | file | MD5 | pages | delta | changes vs stock |
|---|---|---|---|---|---|---|
| **1** | **Original (stock)** — *base, car starts here* | `me71/definition/4B0907551G-350241-original.bin` | `2a4202b8` | `0x204–0x207` | `0x00` | — |
| **2** | **Stage1 (D8BF)** | `me71/gen/4B0907551G-350241-stage1.bin` | `0c64340f` | `0x222–0x225` | `+0x1E` | 358 B / 68 runs — boost-side (LDRXN, LDRXNZK, KFLDRL, limiters) |
| **3** | **Stage1 read from car** | `C:/Users/redacted/Downloads/1796672848_me7.1-autosta_luettu_Stage1.bin` | `d4fbc104` | `0x226–0x229` | `+0x22` | 2387 B / 312 runs — same kind of work, ~6.6× the extent |

All three are the **same software**: ID block `42/1/ME7.1/5/6010.01//X22k6/Dstb1g/270599/`,
HW `0261206380`, SW `1037350241`, part `4B0907551G`. All three pass `ME7Check`.

## Where the changes sit

Every tune difference is inside the calibration bank — which is exactly why bank switching works:

| file | bytes changed | inside `0x810000–0x81FFFF` | outside |
|---|---|---|---|
| bank 2 (D8BF) | 358 | **340 B in 63 runs** | 5 runs: 12 B at `0x873C78/7E/84`, 6 B at `0x8FFFE0` (main pair) |
| bank 3 (car read) | 2387 | **2369 B in 307 runs** | same 5 runs |

The `0x873C78` record is content-derived (all three images carry a different value there), i.e. it is a
checksum artefact, not tune data. It therefore **cannot** be a per-bank value — it is recomputed once for the
final 3-bank image by `me7sum`. Whether the ECU re-checks it at runtime, and whether that check reads through
the shifted page pointers, is risk #1 in [`PLAN.md`](PLAN.md) §6 and the first thing WP1 must trace.

## Flash map

```
0x800000 - 0x80FFFF   boot / OS / ROM
0x810000 - 0x81FFFF   BANK 1  original            pages 0x204-0x207   (delta 0)
0x820000 - 0x887FFF   application code + data
0x888000 - 0x897FFF   BANK 2  stage1 D8BF         pages 0x222-0x225   (delta +0x1E)
0x898000 - 0x8A7FFF   BANK 3  stage1 car read     pages 0x226-0x229   (delta +0x22)
0x8A8000 - 0x8A9FFF   stub, delta table, state
0x8AA000 - 0x8FFFDF   free
0x8FFFE0              main checksum pair
```

## Rules the builder enforces

1. Bank 1's **calibration data** is never rewritten — it is the ECU's own calibration. The one exception is
   unavoidable: 68 of the 74 checksum fields live *inside* the calibration block (`0x81E39A`, `0x81FBD2`,
   `0x81E3AA`, `0x81B710`, the MP#1 pairs …), and they must be re-stamped whenever any patched byte changes a
   covered block. So bank 1 changes only in those mapped checksum fields, never in map data.
2. A candidate bank is refused unless: size `0x100000`, ID block contains `X22k6` and `Dstb1g`,
   `ME7Check` passes standalone, and `0x810000–0x81FFFF` decodes as sane calibration.
3. Only `file[0x10000:0x20000]` of each tune is copied into its bank slot; nothing else from the tune file is
   used (its code, pre-block and checksum words are discarded).
4. Selecting a bank rewrites **579 calibration page constants** in place (`HOOKS.md`); no code is inserted in
   a baked build.
5. Every emitted image is sealed by `scripts/mm_seal.py` with the master's 74-record map and must pass
   `ME7Check`. `me7sum` cannot seal these images — see [`SEALING.md`](SEALING.md).
6. Byte-diff against the master may show only: banks, redirected page constants, mapped checksum fields.
