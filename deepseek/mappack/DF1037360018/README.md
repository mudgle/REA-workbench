# 038906019DF / 1037360018 — multimap with encoded cruise SET

Codeblock IDs used here: **CB1 automatic, CB2 manual,
CB3 4x4**. See [`../../docs/CODEBLOCK_TYPES.md`](../../docs/CODEBLOCK_TYPES.md)
for the ID byte locations and why they must be preserved.

## Files

| File | Purpose |
|---|---|
| `038906019DF_1037360018_multimap_gauge.bin` | Main image: full multimap, gauge toggle on, map persisted to EEPROM byte `0x20`. |
| `038906019DF_1037360018_multimap_gauge_bench_nopersist.bin` | Bench image: same multimap/gauge, but no EEPROM write (map selection resets on key-off). |
| `build_info.json` | Build addresses, hashes and verification result. |
| `MAP_CHECK.md` | Detailed comparison of the three map banks and tune differences. |
| `STAGE_MAPS.md` | Stage 2 / Stage 3 / Smoky map assignment, boost peaks and EGR-off details. |
| `MANUAL_4X4_BUILD.md` | Clean rebuild for the manual 4x4 using codeblock 3 as the base for all three stages. |
| `SMOKE_LIMITER.md` | Earlier smoke limiter raise to 66 mg across all map selections. |
| `038906019DF_1037360018_multimap_stage2-stage3-smoky_egroff.bin` | Stage 2/3/Smoky maps, EGR off, gauge, EEPROM persistence. |
| `038906019DF_1037360018_multimap_stage2-stage3-smoky_egroff_bench_nopersist.bin` | Same stage maps, bench/no-EEPROM-persistence variant. |
| `038906019DF_1037360018_multimap_stage2-stage3-smoky_egroff_smokelim66.bin` | Earlier revision with Smoke limiter raised to 66 mg across all copies. |
| `038906019DF_1037360018_multimap_stage2-stage3-smoky_egroff_smokelim66_bench_nopersist.bin` | Bench/no-persistence variant of the smoke-limiter revision. |
| `038906019DF_1037360018_multimap_manual4x4_stage2-stage3-smoky_egroff.bin` | Manual-4x4 rebuild with all codeblock IDs left at 03 (superseded; duration maps listed only once). |
| `038906019DF_1037360018_multimap_manual4x4_stage2-stage3-smoky_egroff_bench_nopersist.bin` | Bench/no-persistence variant of the superseded manual-4x4 build. |
| `manual4x4_build_info.json` | Build details and hashes for the superseded manual-4x4 rebuild. |
| `038906019DF_1037360018_multimap_manual4x4_stage2-stage3-smoky_egroff_idfix.bin` | **Latest:** manual-4x4 build with original codeblock IDs restored; the map list shows duration maps for codeblocks 1, 2 and 3. |
| `038906019DF_1037360018_multimap_manual4x4_stage2-stage3-smoky_egroff_idfix_bench_nopersist.bin` | Bench/no-persistence variant of the idfix build. |
| `idfix_build_info.json` | Codeblock ID fix details and parser evidence. |

Source image: `C:/Users/redacted/Downloads/038906019DF_1037360018_tuned (2).bin`  
Source SHA-256: `e8b0a6d6afdcf9267abe86b0538f0255fe99f1aad644662305a1e0e4cb747458`

Output SHA-256:

- Main/gauge: `6339d3d8b8671c9814f50fe9c8e119143fe20185c9f3155192d50f407a2222dc`
- Bench/no-persist: `2a6ebaf9ab20b1599c8a5d00854efa537092afb8e8ea31361e18b631973687c8`

The base multimap/gauge images were installed on a **copy** of that file with no calibration or map cells changed. The later stage and manual-4x4 images modify the calibration banks; see their build notes.

## What was installed

- Full 676-byte multimap stub at **CPU `0x0C6100`** / **file `0x46100`**.
- Hook at **CPU `0x09461E`** / **file `0x1461E`** now calls the stub.
- The stub's VIN-gate compare block is neutralized (VIN lock removed).
- Checksums were resealed and verified. No bad blocks in the final file.

### Trigger addresses in this image

| Function | Address / condition |
|---|---|
| Clutch | `0xC36E` bit 0 |
| Cruise SET (map step) | `0xC377` equals **`0x06` or `0x08`** |
| Cruise CANCEL (gauge toggle) | `0xC379` bit 0 |
| Saved map byte | EEPROM byte `0x20` (main image only) |

The stock firmware itself treats `0xC377 == 0x06` and `0xC377 == 0x08` on the same
branch. The custom stub therefore **accepts both** rather than testing bit 0. The
tool's old `trigger bits` field cannot express that condition; the updated suite
uses a dedicated encoded-SET stub automatically for this software version.

The older tool entry listed `0xC370` as the clutch. In this image the clutch input
is `0xC36E` (the same input the original full stub uses); `0xC370` sits in the stock
GRA enable gate and `0xC379` is the CANCEL gate. The tool table was corrected to
`C36E` for clutch.

## Maps

All three codebank/calibration banks from the supplied tune were preserved:

| Map | DPP | File offset | Tacho flash (raw) |
|---|---|---|---|
| 1 | `0x34` | `0x50000` | 4000 (displays 1000 rpm) |
| 2 | `0x38` | `0x60000` | 8000 (displays 2000 rpm) |
| 3 | `0x3C` | `0x70000` | 12000 (displays 3000 rpm) |

`clutch + encoded SET` cycles maps. `clutch + CANCEL` cycles the gauge display
(rpm / intake-air temperature / boost) when the gauge toggle is enabled.

## Bench-test before road use

1. Work only on a bench/dyno ECU and keep the original file safe.
2. Flash the image and key on.
3. Press **clutch + SET** and watch the tacho map-number flash. Check that both
   SET codes are handled if you can log `0xC377`; the firmware's stock code accepts
   `0x06` and `0x08`.
4. Press **clutch + CANCEL** and check that the gauge cycles. If the gauge does
   not respond, the CANCEL address may need a recheck; the current image uses the
   existing `0xC379` mapping.
5. Confirm the selected map survives key-off on the main image. The bench image
   intentionally does not save the map.

## Verification performed

- `MM.analyze`: installed = true, encoded-SET = true, gauge = true.
- `MM.verifyAuto`: no bad checksum blocks.
- Comparator simulation: `0x06` and `0x08` arm the map trigger; `0x00`, `0x01`,
  `0x07`, `0x09`, `0x0E` and `0xFF` do not.
- All three map banks are byte-identical before and after installation.

## Tool support

The full EDC15 suite's Multimap tab now detects `setEncoded` entries and installs
the custom stub automatically:

- Leave the trigger-address field blank (or keep the SW default) to use
  clutch `0xC36E`, cancel `0xC379`, encoded SET `0xC377`.
- Select the gauge mode and press **Install multimap**. You do not enter
  `0x06` or `0x08` in a field; the installer writes the comparator.
- The warning is replaced by an **Encoded SET supported** note for this SW.

The same change is present in the release `index.html`, the standalone Multimap
Studio (`web/index.html` and `web/mm_core.js`), and the development suite
source/build.
