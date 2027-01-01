# Map-pack JSON field guide

`maps_all.json` contains a `maps` array of 500 active map entries. All
addresses are **file offsets** unless the field name ends in `_cpu`; CPU =
file offset + `0x80000`.

## Common entry fields

| Field | Meaning |
|---|---|
| `id` | Stable map-pack ID (`CK-####` for CK/RefSuite-detected maps, `EXT-####` for reference-extended maps). |
| `source` | `ck_refsuite_detected` (in the CK/RefSuite 138-map list) or `reference_extended` (structurally validated ExternalMapEditor reference map, not in the CK detected list). |
| `ck_name` | Exact CK/RefSuite map name (for CK-detected entries). |
| `display_name` | Human-readable name with CK codeblock/variant suffix. |
| `symbol` | Bosch-style symbol extracted from the reference name, when present. |
| `address_file` / `address_cpu` | Map data start (file offset / CPU address). |
| `columns` / `rows` | Map dimensions. The CK defs store `x=rows`, `y=columns`; the pack exposes the conventional columns/rows. |
| `size_bytes` | `columns * rows * 2`. |
| `xaxis_file` / `xaxis_cpu` | X-axis start (0 if absent). |
| `yaxis_file` / `yaxis_cpu` | Y-axis start (0 if absent). |
| `bank_id` | `cb2_manual`, `cb3_4x4` (or `cb1_erased` in reference-only material). |
| `codeblock` | CK/RefSuite codeblock number (2 = 0x70000 window, 3 = 0x50000 window; firmware-verified by the ID bytes at file 0x71B62/0x51B62). |
| `variant` | CK catalogue label (`manual` / `4x4`). This is metadata, not a firmware coding field. |
| `variant_label_source` / `variant_firmware_verified` | Provenance/flag for the label; the codeblock number is separately firmware-verified. |
| `body_base_file` / `tail_base_file` / `dpp0` / `window_start_file` / `window_end_file` | Physical bank layout. |
| `reference_codeblock` | Reference-pack codeblock number (1 for CK codeblock 2, 2 for CK codeblock 3). Do not confuse with the CK codeblock number. |
| `scale_source` / `scale_confidence` | Provenance and confidence of the value/axis scale metadata. |
| `scale` | Map-value and axis scale object (see below). |
| `data_raw` | Row-major array of unsigned 16-bit little-endian map cells. |
| `x_raw` / `y_raw` | Raw 16-bit axis words (empty if no axis / 1-value axis). |
| `data_raw_min` / `data_raw_max` | Raw cell range (unsigned 16-bit). |
| `data_scaled_min` / `data_scaled_max` | Scaled cell range using `scale`; null if no scale. |
| `x_raw_min` / `x_raw_max`, `y_raw_min` / `y_raw_max` | Raw axis ranges. |
| `x_scaled_min` / `x_scaled_max`, `y_scaled_min` / `y_scaled_max` | Scaled axis ranges. |
| `verified_in_ck_image` | True for active entries whose data/axes were validated against the CK image. |
| `validation_reasons` | Empty for active maps; reference-only/rejected material records reasons. |
| `reference_match` | Matching details for the CK-detected map (reference index/name/address/dimensions/flags). |
| `reference_validation` | For CK-detected maps, records if the corresponding reference version failed CK validation. |
| `reference_record` | Full original ExternalMapEditor reference-map record (all `Fieldvalues.*`, axis fields, etc.) when a reference map was matched; null otherwise. |
| `ghidra_direct_xrefs` | Manually verified direct Ghidra code references to this map's data/axes (empty for most maps). |
| `ghidra_direct_xref_count` | Number of verified direct references. |

## Scale object

```json
"scale": {
  "value_factor": 0.01,
  "value_offset": 0,
  "value_unit": "Maximum IQ (mg)",
  "signed": true,
  "reciprocal": false,
  "x_name": "...", "x_unit": "...", "x_factor": 1.0, "x_offset": 0,
  "x_backwards": false, "x_signed": false,
  "y_name": "...", "y_unit": "...", "y_factor": 0.1, "y_offset": -273.1,
  "y_backwards": false, "y_signed": true,
  "folder": "Fuel quantity",
  "precision": "...",
  "data_org": "eLoHi"
}
```

Scaling:

```
cell_scaled = (signed ? int16(cell_raw) : cell_raw) * value_factor + value_offset
axis_scaled = (axis_signed ? int16(axis_raw) : axis_raw) * axis_factor + axis_offset
```

The raw arrays are intentionally unscaled. Negative factors are legitimate (for
example the N75 duty map uses `-0.01*raw + 100`, and the SOI maps use
`-0.023437*raw + 78`).

## Top-level metadata

`maps_all.json` also contains:

- `bank_layout` with firmware ID file/value per codeblock, DPP0, window and the
  variant-label provenance/flag.
- `firmware_codeblock_ids`: the ID bytes at `0x51B62` (3), `0x71B62` (2) and the
  erased `0x61B62`.
- `bank_equivalence`: the two populated banks are near-identical (`0x4C000−0x4FFFF`
  equals `0x6C000−0x6FFFF`; bodies differ in 14 bytes); no drivetrain coding byte
  was found.
- `field_notes.variant_labels` and `field_notes.direct_xrefs` with the caveats.

The map pack's `manual`/`4x4` names are CK catalogue labels. They should not be
read as a firmware-verified drivetrain coding.

## Other files

- `maps_all.csv` — summary of the same 500 active entries.
- `map_index.md` — human-readable index grouped by bank and reference folder.
- `maps_ck_verified.json` — only the 138 CK-detected entries.
- `maps_extended.json` — only the 362 reference-extended entries.
- `maps_reference_erased_bank.json` / `.csv` — 252 reference maps for the
  erased codeblock 1 bank; raw data is not present.
- `maps_reference_rejected.csv` — reference active entries rejected as
  version/erasure conflicts.
- `maps_reference_global_unverified.csv` — two reference `[flashbank]` maps not
  valid at their CK addresses.
- `maps_ghidra_xrefs.csv` — the seven manually verified direct map references.
