# Smoke-limiter correction and raise

> **Note:** this page documents the earlier mixed-codeblock 66 mg revision.
> The clean manual-4x4 rebuild is in `MANUAL_4X4_BUILD.md`; it uses the Stage 3
> shared limiters (smoke and Driver wish 68 mg).

## Why the screenshot looked wrong

VAGSuite shows the two plain **Smoke limiter** maps as **16 × 16** maps:

- `Smoke limiter [codeblock 2, manual]` at `0x4D0B2`
- `Smoke limiter [codeblock 3, 4x4]` at `0x5D0B2`

The suite's map detector had read those same maps as **13 × 16**, so the previous
scale-to-66 pass touched only 208 of the 256 cells. The remaining 48 cells were
left at their old values, which is why the VAGSuite screenshot still showed cells
above the 66 mg plateau.

The earlier pass also touched a region at `0x6D0B2` that the suite had detected
as a third plain Smoke limiter. VAGSuite does not list that as a plain map; it
belongs to the codeblock-1 temperature-dependent region. That region has been
restored to the pre-edit data.

## Corrected files

Both VAGSuite plain Smoke limiter maps (`0x4D0B2` and `0x5D0B2`) are now scaled
across the full 16 × 16 grid to a **66.0 mg** ceiling:

| Map | Address | VAGSuite label | Result |
|---|---:|---|---|
| `0x4D0B2` | 315570 | Smoke limiter [codeblock 2, manual] | 16 × 16, max 66.0 mg |
| `0x5D0B2` | 381106 | Smoke limiter [codeblock 3, 4x4] | 16 × 16, max 66.0 mg |

Files (corrected, same names as the previous revision):

- `038906019DF_1037360018_multimap_stage2-stage3-smoky_egroff_smokelim66.bin`
  - SHA-256: `0fb68ce766f4187e3134affb164e20d45cd8a7cca7d8eefa285d33714ba3d123`
- `038906019DF_1037360018_multimap_stage2-stage3-smoky_egroff_smokelim66_bench_nopersist.bin`
  - SHA-256: `a250dab1a9f954c5a0cd1e286ae40055fc67c618ac839d28736ee7301993d7a2`

## About the red 464.73 cell

The red cell at the bottom-left of each map is a **signed negative** low-airflow /
low-rpm cell. It is a `-` value in the ECU map and is being displayed unsigned by
VAGSuite. It is not a 464.73 mg fuel request and was present in the base
calibration. The usable positive plateau is the 66 mg area.

## Still unchanged

- Multimap, encoded-SET trigger and gauge toggle remain in place.
- EGR 01 zeroed in all three codeblocks.
- Boost target peaks: 2300 / 2350 / 2000 mbar.
- Boost-limit peaks: 2350 / 2350 / 2050 mbar.
- Stage 3's 68 mg target is still above the shared 66 mg Driver-wish peak.
- P0401 is still not disabled because it is not in this SW's captured DTC table.
- The codeblock-1 temperature-specific smoke limiters were not changed.
