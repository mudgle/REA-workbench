# Manual 4x4 rebuild — Stage 2 / Stage 3 / Smoky

> **Latest file fix:** the full 64 KB clone had overwritten the per-block
> **codeblock ID bytes**. The `..._idfix...` files restore the original IDs
> (`block 2 = 02`, `block 3 = 03`, `block 1 = 01`) while keeping all map data
> on the 4x4 stage tunes. The map browser now finds the Injector duration maps under
> all three codeblocks instead of only codeblock 3. Use the idfix files.

Rebuilt from the original source file, not by patching the earlier 3-stage image.

- Source: `038906019DF_1037360018_tuned (2).bin`
- Source SHA-256: `e8b0a6d6afdcf9267abe86b0538f0255fe99f1aad644662305a1e0e4cb747458`
- Base calibration: **CB3 (ID 3, 4x4)**, file `0x5C000–0x6BFFF` (64 KB)
- The complete 64 KB base was cloned into all three 64 KB codeblock ranges before the stage edits.

## Codeblocks and stage banks

The 64 KB blocks are addressed at:

| codeblock | codeblock ID | File range |
|---|---|---|
| **CB1** | **1 = automatic** | `0x6C000–0x7BFFF` |
| **CB2** | **2 = manual** | `0x4C000–0x5BFFF` |
| **CB3** | **3 = 4x4** | `0x5C000–0x6BFFF` |

After the 4x4 rebuild the browser's Gearbox Type column reads Manual for all
three blocks (all three map sets are copied from the manual-4x4 source); the map
list keeps the codeblock 1/2/3 IDs and the map labels (`[codeblock 1]`,
`[codeblock 2, manual]`, `[codeblock 3, 4x4]`).

All three 64 KB ranges now contain the **manual 4x4 calibration**. The codeblock
ID is separate from the browser gearbox field: after cloning, the browser reports
**Manual** for all three blocks, while the ID bytes below still identify the map
records.

The full 64 KB clone also copied the codeblock ID byte at block-relative offset
`0x5B62` (file `0x51B62`, `0x61B62`, `0x71B62`). The codeblock ID mapping is
**CB1 = automatic, CB2 = manual, CB3 = 4x4**; see
[`../../docs/CODEBLOCK_TYPES.md`](../../docs/CODEBLOCK_TYPES.md). With all IDs at
`03`, every block identified as codeblock 3 and the map browser listed Injector duration
maps for only codeblock 3. The idfix files restore the original IDs:

- Block at `0x4C000`: ID `02` (CB2 manual)
- Block at `0x5C000`: ID `03` (CB3 4x4)
- Block at `0x6C000`: ID `01` (CB1 automatic)

The map data remains 4x4-derived in all banks.

The multimap selection remains:

| Selection | Bank | Last 48 KB / DPP | Boost target | Boost limit |
|---|---:|---:|---:|---:|
| **Stage 2 (boot)** | `3C` | `0x70000–0x7BFFF` | 2300 mbar | 2350 mbar |
| **Stage 3** | `34` | `0x50000–0x5BFFF` | 2350 mbar | 2350 mbar |
| **Smoky** | `38` | `0x60000–0x6BFFF` | 2000 mbar | 2050 mbar |

From boot the selector cycles **Stage 2 → Stage 3 → Smoky**. The boot bank is
Stage 2.

## Shared fuel limiters

The maps in the first 16 KB of each codeblock (for example Driver wish, Torque
limiter, Smoke limiter and IQ by MAP limiter) are not switched by the 48 KB
multimap. Because the three stages have to share them, I used the **Stage 3**
limiter values so Stage 3 can reach its 68 mg target:

- Driver wish: **68.0 mg** (67.96 mg after 0.01 mg rounding)
- Smoke limiter: **68.0 mg**
- Torque limiter: **63.2 mg**
- IQ by MAP limiter: **68.0 mg**

This is higher than the earlier 66 mg smoke-limiter setting. That earlier value
was tied to the previous 66 mg Driver-wish peak. Stage 3's target is 68 mg, so
the shared limiters are now at the Stage 3 values. **This affects all three
stages.**

Stage 2 and Stage 3 both receive the tool's 2% injector-duration increase, so
they now differ mainly in boost target (2300 vs 2350 mbar). Smoky gets the 5%
injector-duration increase and the 2000 mbar target.

## Smoke limiter map dimensions and the red first cell

The manual 4x4 Smoke limiter is a **16 × 16** map. The suite's map detector only
knows it as 13 × 16, so the build scales the full 256 cells manually to 68 mg.

The red first cell is a signed-negative low-airflow/rpm value:

- Base value: `0xC16A` = −160.22 mg signed
- Scale to 68 mg: factor = 68 / 55.47 = 1.2259
- New value: **−196.41 mg signed**
- Two's-complement raw: `0xB347` = 45,895 → codeblock's unsigned display: **458.95**

It is not a 458.95 mg fuel request. All three Smoke limiter copies now show the
same 4x4 map values.

## Other changes

- EGR 01 maps zeroed in all three banks: 624 cells total.
- Boost-target and boost-limit maps set per stage as shown above.
- Multimap, encoded-SET trigger, gauge toggle and VIN-gate removal retained.
- Checksums re-sealed; verifier reports 10 blocks, no bad blocks.
- **Bench-test before road use.**

## Files

**Latest idfix files (use these):**

- `038906019DF_1037360018_multimap_manual4x4_stage2-stage3-smoky_egroff_idfix.bin`
  - Main image, EEPROM persistence enabled.
  - SHA-256: `a8d634b989b3753ba42a595622fb6f49c09d59eb5a2a4679df3bea1087d3335e`
- `038906019DF_1037360018_multimap_manual4x4_stage2-stage3-smoky_egroff_idfix_bench_nopersist.bin`
  - Bench image without EEPROM persistence.
  - SHA-256: `4a1c983f0faa6462e158881f443b00e35ad7a937b00b066b36960fd348e3e49e`
- `idfix_build_info.json` — build and parser evidence.

**Earlier, superseded by idfix (duration maps listed only under codeblock 3):**

- `038906019DF_1037360018_multimap_manual4x4_stage2-stage3-smoky_egroff.bin`
  - SHA-256: `55890951c6537aefde56790433425395179be00f86d1506b5bcba5da2954530e`
- `038906019DF_1037360018_multimap_manual4x4_stage2-stage3-smoky_egroff_bench_nopersist.bin`
  - SHA-256: `c8af96a6ec798458a7993090ce0b7b642da324dea879e700ed731357a7cd27ca`
- `manual4x4_build_info.json` — detailed build report.

## Map-view labeling

The original full-block clone left all three codeblock IDs at `03`, so the
browser treated all banks as codeblock 3 and showed the Injector duration maps
only once. After restoring the ID bytes, the map browser's own parser finds:

- codeblock 1: 6 Injector duration maps
- codeblock 2: 6 Injector duration maps
- codeblock 3: 6 Injector duration maps

The map list now has codeblock 1, 2 and 3 entries while the codeblock browser
still reports all three blocks as Manual (manual gearbox). The map/drivetrain
type is a separate label from the gearbox type.

## Suite pre-flash check

The suite reports:

- Checksums: OK (10 blocks)
- Multimap: installed
- Driver wish: peak 68.0 mg (cap 68)
- Boost: target 2350 mbar within envelope
- EGR off vs DTC: **warning** — EGR maps are zeroed but P0401 is not disabled
  in this SW's captured DTC table
- No smoke-limiter clipping warning; the shared smoke and Driver-wish peaks now
  match

P0401/P0402 are still not in the captured DTC table. EGR maps are zero, but the
DTC tables were not modified. The codeblock browser now reports all three
codeblocks as Manual after the full codeblock-3 clone.
