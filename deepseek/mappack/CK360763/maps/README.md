# CK 360763 — super map pack

Machine-readable map catalogue and raw map data recovered from the 512 KiB CK flash image, with the CK-specific RefSuite map list merged with the ExternalMapEditor reference map pack.

## Files

| File | Contents |
|---|---|
| `maps_all.json` | Full active pack (CK-detected + extended), including raw 16-bit cells, raw axes, scale metadata, provenance and reference-alias data. |
| `maps_all.csv` | One-row-per-map summary: address, dimensions, axes, scale, confidence, source. |
| `maps_ghidra_xrefs.csv` | Direct Ghidra code references to map data/axes, with from/to addresses and containing function. |
| `maps_ck_verified.json` | The 138 CK/RefSuite detected maps only. |
| `maps_extended.json` | The 362 reference-extended CK maps (not in the CK RefSuite detection list). |
| `map_index.md` | Human-readable index grouped by bank and category. |
| `FIELDS.md` | Field guide for the JSON/CSV fields and the scale formula. |
| `maps_reference_erased_bank.json` / `.csv` | 252 reference maps for the erased CK codeblock 1 bank; not present in this image. |
| `maps_reference_global_unverified.json` / `.csv` | Two reference `[flashbank]` maps whose CK addresses do not validate as maps. |
| `maps_reference_rejected.csv` | Reference active-bank maps rejected as version/erasure conflicts. |
| `../tools/build_mappack.py` | Raw-data extraction and merge script. |

## Counts

- Target: `sources/ck360763.bin`, 524288 bytes, SHA-256 `dd9ecb871db324d4248240cacc3401ec3edea172b7a0caf4ea9467b02cf72d24`.
- Active map entries: **500** (250 in codeblock 2 ('manual' metadata), 250 in codeblock 3 ('4x4' metadata)).
- CK/RefSuite detected maps: **138** (all structurally validated against the CK image).
- Reference-extended maps: **362**.
- CK scale confidence: **120 high**, **2 medium**, **16 low**, **0 none**.
- Reference active groups in the two CK banks: **500**; structurally valid: 488; rejected as version/erasure conflicts: **12**.
- Reference maps in the erased codeblock 1 bank: **252** (listed separately, not part of the active pack).
- Maps with direct Ghidra code references: **3**; total direct references: **7**.
- Reference `[flashbank]` maps not valid at their CK addresses: **2**.

The 138-map CK RefSuite list is a subset of the maps present in the image. The full active universe recovered by validating the reference ExternalMapEditor map layout against the CK image is 500 maps (250 per active bank). The reference pack itself has 758 maps: 252 reference codeblock 1, 252 reference codeblock 2, 252 reference codeblock 3 and 2 global `[flashbank]` maps.

## Bank and codeblock layout

| CK/RefSuite codeblock | CK catalogue label | Body file offset | Preceding 0x4000 tail | Window | DPP0 | Reference pack codeblock | Suite `mm_core` label | Status |
|---|---|---|---|---|---|---|---|---|
| 2 | manual | 0x70000 | 0x6C000 | 0x6C000–0x7BFFF | 0x3C | 1 | cb1 | **active boot bank** |
| 3 | 4x4 | 0x50000 | 0x4C000 | 0x4C000–0x5BFFF | 0x34 | 2 | cb2 | alternate bank |
| 1 | erased / unknown | 0x60000 | 0x5C000 | 0x5C000–0x6BFFF | 0x38 | 3 | cb3 | erased in this image |

The codeblock numbers 2 and 3 are firmware-verified by the bytes at file `0x71B62` (value 2) and `0x51B62` (value 3). The `manual`/`4x4` variant labels come from CK catalogue/definition metadata, not from a firmware coding byte: `4x4` is supported by the CK 4x4 boost-map titles, while `manual` is catalogue metadata. The two populated banks are near-identical (the `0x4C000–0x4FFFF` and `0x6C000–0x6FFFF` halves are byte-identical; the `0x50000` and `0x70000` bodies differ in 14 bytes), and the MAP/MAF and Left Foot Brake switch values are identical in both. No drivetrain coding byte was located. The suite `mm_core.js` and the ExternalMapEditor reference map pack use a different codeblock numbering; their labels are shown above for cross-reference but should not be used as CK variant names.

The file range 0x7C000–0x7FFFF lies outside the three 0x10000 bank windows and is not mapped as a map bank; it is a boot-block code/data region (see `../codings/bank_layout.md`). The 0x60000 bank (codeblock 1) is erased (all 0xC3).

## Scale, orientation and raw data

- **Addresses:** all per-map addresses in the JSON/CSV are file offsets; CPU = file + 0x80000. The Ghidra flash block is 0x80000–0xFFFFF.
- **CK defs orientation:** CK/RefSuite stores `x` as rows and `y` as columns; the `xa` axis address is the column axis and `ya` is the row axis. The pack uses `columns` and `rows`, and the map arrays are row-major with `columns` cells per row. For example, CK's `Inverse driver wish` (x=12, y=16) is columns=16, rows=12.
- **Cell encoding:** raw cells and raw axes are unsigned 16-bit little-endian words (`DataOrg=eLoHi`). `scale.signed` controls whether a cell is converted to signed 16-bit before scaling.
- **Scaling:** `scaled = (signed ? int16(raw) : raw) * value_factor + value_offset`. Axis factors/offsets are in `scale.x_factor`/`x_offset` and `y_factor`/`y_offset`.
- **Scale source:** CK/RefSuite does not carry reliable map-value factors/units for these CK defs. Factors, offsets and units were matched from the ExternalMapEditor reference map pack by address, dimensions and map name. The exact-match cross-check `EDC_REFSIG` in `suite/data.js` was also used.
- **Scale confidence:** `high` means address and dimensions (and usually name) match, or an exact `EDC_REFSIG` signature match. `low` means only a name match survives and the CK map dimensions/address differ from the reference version. The two medium entries are the `MAP/MAF switch` maps, whose raw switch semantics are stated in the name.

### Low-confidence scale entries

These CK maps matched a reference map by name, but the reference version has different dimensions/address; the role and unit are consistent, but verify the factor before tuning:

- Driver wish
- Injector duration 01
- Injector duration 02
- Injector duration 03
- Injector duration 04
- Start IQ (1)
- Start IQ (2)
- Torque limiter

The two MAP/MAF switch maps have no reference equivalent; they are retained as raw 16-bit switch values (0 = MAF, 0x101/257 = MAP as stated in the CK name).

## Map access and Ghidra cross-references

Most map data is accessed through the mask-ROM map helper and pointer-slot IDs. After manually verifying base-register pointer chains, seven direct code references remain for three active-bank maps: the MAP/MAF switch (`task24_init`/`task24_main`), Left Foot Brake switch (`task47_main`), and SVBL Boost limiter (`task56_main`). The per-map `ghidra_direct_xrefs` arrays and `maps_ghidra_xrefs.csv` give the functions and instructions. Raw Ghidra register-indirect references in `references.csv` can be false positives when the base is in the DPP3/RAM window (`0xC000–0xFFFF`), so only these manually verified references are retained. Other direct references, especially alternate-bank ones, may be under-resolved. The full Ghidra function/instruction/reference exports are in `../ghidra/exports/`.

## Reference pack relationship

- The ExternalMapEditor reference pack (`originals/Mappack work_multimap.json`) has 758 maps and 3 populated codeblocks. Its codeblock 1 maps at 0x6C000–0x7BFFF correspond to CK codeblock 2/manual; its codeblock 2 maps at 0x4C000–0x5BFFF correspond to CK codeblock 3/4x4; its codeblock 3 maps at 0x5C000–0x6BFFF correspond to the erased CK codeblock 1.
- 500 reference groups exist in the two active CK banks; 488 validate structurally in CK (data and axes) and 12 are rejected as version/erasure conflicts.
- 126 valid reference groups are represented by CK/RefSuite detected maps; 362 valid groups are added as extended maps.
- 12 CK-specific maps have no valid reference group counterpart (for example the two MAP/MAF switch maps and maps whose reference dimensions differ); they are retained from CK and are flagged by their scale confidence/source.
- Aliases at the same address/dimensions are grouped; `aliases` in the extended JSON entries list additional reference names.

## Caveats

- The extended maps are structurally validated in CK (valid address/axes/data) but are not in the CK-specific RefSuite detection list; they are probable maps from the same EDC15P architecture. Treat their identities/factors as validated-by-layout, not factory-confirmed.
- Scale factors/units are from the reference mappack, not from CK-specific OLS symbols. Where CK dimensions/address differ, the factor is flagged low.
- The raw 16-bit words are included; no scaling has been applied to `data_raw`.
- Ghidra function names are taskNN_init/taskNN_main for the seeded task entries; many other functions remain `FUN_*`. See the Ghidra exports and the task/OS research notes.

## See also

- `map_index.md` — all active maps by bank/category.
- `../ghidra/exports/disassembly.txt`, `functions.csv`, `references.csv` — full Ghidra disassembly export.
- `../docs/` — cross-cutting reports including codings, security/login, diagnostics and tasks.
