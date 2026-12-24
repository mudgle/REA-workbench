# Stage 2 / Stage 3 / Smoky + EGR off

> **Latest revision:** the clean manual-4x4 rebuild is in `MANUAL_4X4_BUILD.md`.
> Use the `..._manual4x4_..._idfix.bin` files; they retain all the 4x4 stage
> tuning while restoring the per-block codeblock IDs so the map browser lists the
> Injector duration maps for codeblocks 1, 2 and 3. The earlier
> `..._manual4x4...` files had the IDs overwritten to 03 and are superseded.
> This page documents the earlier mixed-codeblock build; the general
> selection/EGR notes still apply.

Built from the existing encoded-SET multimap image. Map data was edited only in
the three switchable 48 KB calibration banks; the multimap stub, gauge and
checksums were retained/re-sealed.

## Files

- `038906019DF_1037360018_multimap_stage2-stage3-smoky_egroff.bin`
  - EEPROM map persistence enabled.
- `038906019DF_1037360018_multimap_stage2-stage3-smoky_egroff_bench_nopersist.bin`
  - Same maps, EEPROM persistence disabled.
- `stage_build_info.json` — hashes and build details.

Final SHA-256:

- Main: `f8d47b56418bc3f4f85c7189ca5254a57487300bf57cb6192ca9141b6c67aaef`
- Bench/no-persist: `c3d5bfcf99d2a232a59a56ddbcb89eff866c0e1a7922ead2fb7faffe9018e6a6`

## Codeblock labels

The 64 KB codeblocks and our switchable 48 KB banks line up as:

| codeblock | ID meaning | File range | Our DPP bank |
|---|---|---|---|
| **CB1** | **automatic** (codeblock ID 1) | `0x6C000–0x7BFFF` | `0x3C` (last 48 KB = `0x70000–0x7BFFF`, boot) |
| **CB2** | **manual** (codeblock ID 2) | `0x4C000–0x5BFFF` | `0x34` (last 48 KB = `0x50000–0x5BFFF`) |
| **CB3** | **4x4** (codeblock ID 3) | `0x5C000–0x6BFFF` | `0x38` (last 48 KB = `0x60000–0x6BFFF`) |

Codeblock ID mapping: **1 = automatic, 2 = manual, 3 = 4x4**.
The file byte at the codeblock AddressID carries this ID; see
[`../../docs/CODEBLOCK_TYPES.md`](../../docs/CODEBLOCK_TYPES.md).

The current stage assignment is therefore:

- **CB1 (ID1, automatic map record)** = Stage 2 (boot bank)
- **CB2 (ID2, manual map record)** = Stage 3
- **CB3 (ID3, 4x4 map record)** = Smoky

## Map assignment and selection order

The ECU boots on bank `0x3C`, so I made that the mild Stage 2 bank to avoid
booting directly into the smoky map.

| Selection | Bank / codeblock CB | DPP | Tacho flash | Boost target peak | Boost-limit peak |
|---|---|---|---:|---:|---:|
| **Stage 2 (boot)** | CB1 (ID1) | `0x3C` / `0x70000` | 3000 rpm | **2300 mbar** | **2350 mbar** |
| **Stage 3** | CB2 (ID2) | `0x34` / `0x50000` | 1000 rpm | **2350 mbar** | **2350 mbar** |
| **Smoky** | CB3 (ID3) | `0x38` / `0x60000` | 2000 rpm | **2000 mbar** | **2050 mbar** |

From boot, pressing clutch + encoded SET cycles:

**Stage 2 (CB1) → Stage 3 (CB2) → Smoky (CB3) → Stage 2**

## Why these boost peaks

The tool's generic Stage 2 / Stage 3 targets are 2350 / 2450 mbar. This file is
an ATD 1.9 PD with a stock VNT15; the suite's VNT15 advisory envelope is
2350 mbar. I therefore set:

- Stage 2: **2300 mbar** (stock target, conservative for the 4x4 car)
- Stage 3: **2350 mbar** (at the VNT15 envelope; not the 2450 Stage 3 preset)
- Smoky: **2000 mbar** (the smoky preset's lower boost target)

If the car actually has an upgraded turbo, the Stage 3 peak can be raised; tell
me the turbo and I will adjust it.

The per-bank **boost-limit** maps were lowered as well: Stage 2 / Stage 3 to
2350 mbar and Smoky to 2050 mbar. This keeps the tool's generic boost-envelope
check from flagging the 2450 mbar limit that was previously in all three banks.
Stage 3 has no margin between its 2350 mbar target and 2350 mbar limit; if you
want a margin, lower the Stage 3 target to around 2325 mbar (or fit a larger
turbo and raise both).

## Stage preset changes

- Stage 2 on map 3: injector-duration maps raised ~2%; boost target lowered to
  2300 mbar.
- Stage 3 on map 1: injector-duration maps raised ~2%; boost target set to
  2350 mbar.
- Smoky on map 2: injector-duration maps raised ~5%; boost target set to
  2000 mbar.
- Existing idle/LLR/axis differences and the map 3 oil-soot/EGR-temperature
  layout difference from your original maps were preserved.

Peak injector duration after the edits is approximately 37.5° on Stage 2 and
38.6° on Stage 3 / Smoky for `Injector duration 00`; `Injector duration 05`
peaks at 15.7° / 16.2°.

## EGR off

All three `EGR 01` setpoint maps (one per codeblock, 208 cells each, 624 cells
total) are zeroed:

- `0x55624` (map 1 / bank `0x34`)
- `0x65624` (map 2 / bank `0x38`)
- `0x75624` (map 3 / bank `0x3C`)

The EGR temperature map was left intact; only the EGR setpoint is zeroed.

P0401/P0402 are **not** in this software's captured DTC table, so the suite's
safety check may still display a P0401 warning even though the EGR maps are
zeroed. A generic DTC scan can be used to disable P0401/P0402 if needed. I did
not change the DTC tables in these images.

## Important shared-map limitation

The three switchable banks contain the per-bank maps (boost target, injector
duration, etc.). The main **driver-wish, smoke-limiter and torque-limiter maps
at `0x4C000–0x4FFFF` are shared by all three maps** and cannot be different per
selection in this ECU layout.

I did **not** alter those shared maps. The current shared smoke limiter is
around 64.7 mg and driver wish around 66.0 mg, so the tool still reports smoke
limiter clipping and the Stage 3 fuel target (68 mg) is not fully realized. If
you want the shared limiters raised to support Stage 3, that change affects all
three selections; tell me and I will make that version.

## Verification

- Final images: installed multimap = true, encoded SET = true, gauge = true.
- Checksums re-sealed; verifier reports no bad blocks.
- EGR 01 maps: all cells zero in all three banks.
- Boost target peaks: 2300 / 2350 / 2000 mbar as above.
- Boost-limit maps: 2350 / 2350 / 2050 mbar; the suite now reports
  **“Boost target 2350 mbar within envelope”** instead of the previous 2450 warning.
- Map banks remain populated; maps are distinct where intended.
- The suite still reports two warnings:
  1. **Smoke limiter 64.7 < driver wish 66.0 mg** — these are the unchanged shared
     maps; raising them would affect all three stages.
  2. **EGR off vs DTC P0401** — P0401/P0402 are not in this SW's captured DTC
     table (the generic scan also did not find them), so the tool cannot mark
     P0401 disabled. The EGR maps themselves are zeroed in all three banks.

Bench-test map selection, boost target behavior, EGR codes and the CANCEL gauge
toggle before road use.
