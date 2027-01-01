#!/usr/bin/env python3
"""Generate human-readable CK map-pack documentation from maps_all.json."""
import json
import os
import re
from collections import Counter, defaultdict

ROOT = r"C:\REA\deepseek\mappack\CK360763"
META = json.load(open(os.path.join(ROOT, "maps", "maps_all.json"), encoding="utf-8"))
MAPS = META["maps"]

BANK_TITLES = {
    "cb2_manual": "Codeblock 2 — 'manual' (CK catalogue label; active boot bank)",
    "cb3_4x4": "Codeblock 3 — '4x4' (CK catalogue label; alternate bank)",
}
BANK_NOTES = {
    "cb2_manual": "Physical window 0x6C000–0x7BFFF, body 0x70000, DPP0=0x3C. The codeblock number 2 is firmware-verified by the byte at file 0x71B62. The 'manual' variant is CK catalogue metadata, not firmware-verified; the populated banks are near-identical. Also labelled codeblock 1 / cb1 by the suite mm_core and reference mappack.",
    "cb3_4x4": "Physical window 0x4C000–0x5BFFF, body 0x50000, DPP0=0x34. The codeblock number 3 is firmware-verified by the byte at file 0x51B62. The '4x4' variant has CK-definition support but no firmware coding byte was found; the populated banks are near-identical. Also labelled codeblock 2, manual by the suite mm_core and reference mappack.",
}


def md(s):
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def short_name(name):
    return re.sub(r"\s*\[codeblock\s*\d+[^\]]*\]\s*$", "", name).strip()


def fmt_num(v):
    if v is None:
        return ""
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        if v.is_integer():
            return str(int(v))
        return ("%.9g" % v)
    return str(v)


def scale_text(e):
    sc = e.get("scale") or {}
    fac, off, unit = sc.get("value_factor"), sc.get("value_offset"), sc.get("value_unit") or ""
    if fac is None:
        return "raw (no scale)"
    return f"{fmt_num(fac)}*x+{fmt_num(off or 0)} {unit}".strip()


def source_text(e):
    src = "CK" if e["source"] == "ck_refsuite_detected" else "EXT"
    return src + " / " + (e.get("scale_confidence") or "")


# ---------------------------------------------------------------------------
# README
# ---------------------------------------------------------------------------
counts = META["counts"]
bank_counts = Counter(e["bank_id"] for e in MAPS)
source_counts = Counter(e["source"] for e in MAPS)
titles = []
lines = []
lines.append("# CK 360763 — super map pack")
lines.append("")
lines.append("Machine-readable map catalogue and raw map data recovered from the 512 KiB CK flash image, with the CK-specific RefSuite map list merged with the ExternalMapEditor reference map pack.")
lines.append("")
lines.append("## Files")
lines.append("")
lines.append("| File | Contents |")
lines.append("|---|---|")
lines.append("| `maps_all.json` | Full active pack (CK-detected + extended), including raw 16-bit cells, raw axes, scale metadata, provenance and reference-alias data. |")
lines.append("| `maps_all.csv` | One-row-per-map summary: address, dimensions, axes, scale, confidence, source. |")
lines.append("| `maps_ghidra_xrefs.csv` | Direct Ghidra code references to map data/axes, with from/to addresses and containing function. |")
lines.append("| `maps_ck_verified.json` | The 138 CK/RefSuite detected maps only. |")
lines.append("| `maps_extended.json` | The 362 reference-extended CK maps (not in the CK RefSuite detection list). |")
lines.append("| `map_index.md` | Human-readable index grouped by bank and category. |")
lines.append("| `FIELDS.md` | Field guide for the JSON/CSV fields and the scale formula. |")
lines.append("| `maps_reference_erased_bank.json` / `.csv` | 252 reference maps for the erased CK codeblock 1 bank; not present in this image. |")
lines.append("| `maps_reference_global_unverified.json` / `.csv` | Two reference `[flashbank]` maps whose CK addresses do not validate as maps. |")
lines.append("| `maps_reference_rejected.csv` | Reference active-bank maps rejected as version/erasure conflicts. |")
lines.append("| `../tools/build_mappack.py` | Raw-data extraction and merge script. |")
lines.append("")
lines.append("## Counts")
lines.append("")
lines.append(f"- Target: `sources/ck360763.bin`, {META['target']['size']} bytes, SHA-256 `{META['target']['sha256']}`.")
lines.append(f"- Active map entries: **{len(MAPS)}** ({bank_counts.get('cb2_manual', 0)} in codeblock 2 ('manual' metadata), {bank_counts.get('cb3_4x4', 0)} in codeblock 3 ('4x4' metadata)).")
lines.append(f"- CK/RefSuite detected maps: **{counts['ck_refsuite_maps']}** (all structurally validated against the CK image).")
lines.append(f"- Reference-extended maps: **{counts['extended_reference_maps']}**.")
lines.append(f"- CK scale confidence: **{counts['ck_scale_high']} high**, **{counts['ck_scale_medium']} medium**, **{counts['ck_scale_low']} low**, **{counts['ck_scale_none']} none**.")
lines.append(f"- Reference active groups in the two CK banks: **{counts['reference_active_groups']}**; structurally valid: 488; rejected as version/erasure conflicts: **{counts['excluded_reference_active_entries']}**.")
lines.append(f"- Reference maps in the erased codeblock 1 bank: **{counts['reference_absent_bank_maps']}** (listed separately, not part of the active pack).")
lines.append(f"- Maps with direct Ghidra code references: **{counts.get('maps_with_direct_xrefs', 0)}**; total direct references: **{counts.get('direct_map_refs_total', 0)}**.")
lines.append(f"- Reference `[flashbank]` maps not valid at their CK addresses: **{counts['reference_global_unverified_maps']}**.")
lines.append("")
lines.append("The 138-map CK RefSuite list is a subset of the maps present in the image. The full active universe recovered by validating the reference ExternalMapEditor map layout against the CK image is 500 maps (250 per active bank). The reference pack itself has 758 maps: 252 reference codeblock 1, 252 reference codeblock 2, 252 reference codeblock 3 and 2 global `[flashbank]` maps.")
lines.append("")
lines.append("## Bank and codeblock layout")
lines.append("")
lines.append("| CK/RefSuite codeblock | CK catalogue label | Body file offset | Preceding 0x4000 tail | Window | DPP0 | Reference pack codeblock | Suite `mm_core` label | Status |")
lines.append("|---|---|---|---|---|---|---|---|---|")
lines.append("| 2 | manual | 0x70000 | 0x6C000 | 0x6C000–0x7BFFF | 0x3C | 1 | cb1 | **active boot bank** |")
lines.append("| 3 | 4x4 | 0x50000 | 0x4C000 | 0x4C000–0x5BFFF | 0x34 | 2 | cb2 | alternate bank |")
lines.append("| 1 | erased / unknown | 0x60000 | 0x5C000 | 0x5C000–0x6BFFF | 0x38 | 3 | cb3 | erased in this image |")
lines.append("")
lines.append("The codeblock numbers 2 and 3 are firmware-verified by the bytes at file `0x71B62` (value 2) and `0x51B62` (value 3). The `manual`/`4x4` variant labels come from CK catalogue/definition metadata, not from a firmware coding byte: `4x4` is supported by the CK 4x4 boost-map titles, while `manual` is catalogue metadata. The two populated banks are near-identical (the `0x4C000–0x4FFFF` and `0x6C000–0x6FFFF` halves are byte-identical; the `0x50000` and `0x70000` bodies differ in 14 bytes), and the MAP/MAF and Left Foot Brake switch values are identical in both. No drivetrain coding byte was located. The suite `mm_core.js` and the ExternalMapEditor reference map pack use a different codeblock numbering; their labels are shown above for cross-reference but should not be used as CK variant names.")
lines.append("")
lines.append("The file range 0x7C000–0x7FFFF lies outside the three 0x10000 bank windows and is not mapped as a map bank; it is a boot-block code/data region (see `../codings/bank_layout.md`). The 0x60000 bank (codeblock 1) is erased (all 0xC3).")
lines.append("")
lines.append("## Scale, orientation and raw data")
lines.append("")
lines.append("- **Addresses:** all per-map addresses in the JSON/CSV are file offsets; CPU = file + 0x80000. The Ghidra flash block is 0x80000–0xFFFFF.")
lines.append("- **CK defs orientation:** CK/RefSuite stores `x` as rows and `y` as columns; the `xa` axis address is the column axis and `ya` is the row axis. The pack uses `columns` and `rows`, and the map arrays are row-major with `columns` cells per row. For example, CK's `Inverse driver wish` (x=12, y=16) is columns=16, rows=12.")
lines.append("- **Cell encoding:** raw cells and raw axes are unsigned 16-bit little-endian words (`DataOrg=eLoHi`). `scale.signed` controls whether a cell is converted to signed 16-bit before scaling.")
lines.append("- **Scaling:** `scaled = (signed ? int16(raw) : raw) * value_factor + value_offset`. Axis factors/offsets are in `scale.x_factor`/`x_offset` and `y_factor`/`y_offset`.")
lines.append("- **Scale source:** CK/RefSuite does not carry reliable map-value factors/units for these CK defs. Factors, offsets and units were matched from the ExternalMapEditor reference map pack by address, dimensions and map name. The exact-match cross-check `EDC_REFSIG` in `suite/data.js` was also used.")
lines.append("- **Scale confidence:** `high` means address and dimensions (and usually name) match, or an exact `EDC_REFSIG` signature match. `low` means only a name match survives and the CK map dimensions/address differ from the reference version. The two medium entries are the `MAP/MAF switch` maps, whose raw switch semantics are stated in the name.")
lines.append("")
lines.append("### Low-confidence scale entries")
lines.append("")
lines.append("These CK maps matched a reference map by name, but the reference version has different dimensions/address; the role and unit are consistent, but verify the factor before tuning:")
lines.append("")
low_names = []
for e in META["ck_refsuite_maps"]:
    if e.get("scale_confidence") == "low":
        low_names.append(e["ck_name"])
for n in sorted(set(low_names)):
    lines.append(f"- {n}")
lines.append("")
lines.append("The two MAP/MAF switch maps have no reference equivalent; they are retained as raw 16-bit switch values (0 = MAF, 0x101/257 = MAP as stated in the CK name).")
lines.append("")
lines.append("## Map access and Ghidra cross-references")
lines.append("")
lines.append("Most map data is accessed through the mask-ROM map helper and pointer-slot IDs. After manually verifying base-register pointer chains, seven direct code references remain for three active-bank maps: the MAP/MAF switch (`task24_init`/`task24_main`), Left Foot Brake switch (`task47_main`), and SVBL Boost limiter (`task56_main`). The per-map `ghidra_direct_xrefs` arrays and `maps_ghidra_xrefs.csv` give the functions and instructions. Raw Ghidra register-indirect references in `references.csv` can be false positives when the base is in the DPP3/RAM window (`0xC000–0xFFFF`), so only these manually verified references are retained. Other direct references, especially alternate-bank ones, may be under-resolved. The full Ghidra function/instruction/reference exports are in `../ghidra/exports/`.")
lines.append("")
lines.append("## Reference pack relationship")
lines.append("")
lines.append("- The ExternalMapEditor reference pack (`originals/Mappack work_multimap.json`) has 758 maps and 3 populated codeblocks. Its codeblock 1 maps at 0x6C000–0x7BFFF correspond to CK codeblock 2/manual; its codeblock 2 maps at 0x4C000–0x5BFFF correspond to CK codeblock 3/4x4; its codeblock 3 maps at 0x5C000–0x6BFFF correspond to the erased CK codeblock 1.")
lines.append("- 500 reference groups exist in the two active CK banks; 488 validate structurally in CK (data and axes) and 12 are rejected as version/erasure conflicts.")
lines.append("- 126 valid reference groups are represented by CK/RefSuite detected maps; 362 valid groups are added as extended maps.")
lines.append("- 12 CK-specific maps have no valid reference group counterpart (for example the two MAP/MAF switch maps and maps whose reference dimensions differ); they are retained from CK and are flagged by their scale confidence/source.")
lines.append("- Aliases at the same address/dimensions are grouped; `aliases` in the extended JSON entries list additional reference names.")
lines.append("")
lines.append("## Caveats")
lines.append("")
lines.append("- The extended maps are structurally validated in CK (valid address/axes/data) but are not in the CK-specific RefSuite detection list; they are probable maps from the same EDC15P architecture. Treat their identities/factors as validated-by-layout, not factory-confirmed.")
lines.append("- Scale factors/units are from the reference mappack, not from CK-specific OLS symbols. Where CK dimensions/address differ, the factor is flagged low.")
lines.append("- The raw 16-bit words are included; no scaling has been applied to `data_raw`.")
lines.append("- Ghidra function names are taskNN_init/taskNN_main for the seeded task entries; many other functions remain `FUN_*`. See the Ghidra exports and the task/OS research notes.")
lines.append("")
lines.append("## See also")
lines.append("")
lines.append("- `map_index.md` — all active maps by bank/category.")
lines.append("- `../ghidra/exports/disassembly.txt`, `functions.csv`, `references.csv` — full Ghidra disassembly export.")
lines.append("- `../docs/` — cross-cutting reports including codings, security/login, diagnostics and tasks.")
with open(os.path.join(ROOT, "maps", "README.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

# ---------------------------------------------------------------------------
# Map index
# ---------------------------------------------------------------------------
idx = []
idx.append("# CK 360763 — map index")
idx.append("")
idx.append("All addresses are file offsets; CPU = file + 0x80000. The bank sections follow the CK-specific variant identity. `CK` = in the CK/RefSuite detected 138-map list; `EXT` = structurally validated reference-extended map.")
idx.append("")
idx.append("| Bank | Codeblock | Variant | Maps | Window | DPP0 |")
idx.append("|---|---|---|---|---|---|")
for bid in ("cb2_manual", "cb3_4x4"):
    b = next(x for x in META["bank_layout"] if x["bank_id"] == bid)
    idx.append(f"| {bid} | {b['codeblock']} | {b['variant']} | {bank_counts.get(bid, 0)} | 0x{b['window_file'][0]:X}–0x{b['window_file'][1]:X} | 0x{b['dpp0']:X} |")
idx.append("")
idx.append("## Scale notation")
idx.append("")
idx.append("`factor*raw+offset unit`; `raw` means no reliable scale was assigned and the raw word is the value.")
idx.append("")

for bid in ("cb2_manual", "cb3_4x4"):
    b = next(x for x in META["bank_layout"] if x["bank_id"] == bid)
    bank_maps = [e for e in MAPS if e["bank_id"] == bid]
    idx.append(f"## {BANK_TITLES[bid]}")
    idx.append("")
    idx.append(BANK_NOTES[bid])
    idx.append("")
    groups = defaultdict(list)
    for e in bank_maps:
        sc = e.get("scale") or {}
        cat = sc.get("folder") or e.get("ck_catalogue_category") or "Uncategorized"
        groups[cat].append(e)
    for cat in sorted(groups, key=lambda x: (x == "Uncategorized", x.lower())):
        items = sorted(groups[cat], key=lambda e: (e.get("address_file") or 0, 0 if e["source"] == "ck_refsuite_detected" else 1))
        idx.append(f"### {cat} ({len(items)})")
        idx.append("")
        idx.append("| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |")
        idx.append("|---|---|---|---|---|---|---|---|")
        for e in items:
            addr = e.get("address_file")
            refs = e.get("ghidra_direct_xref_count", 0)
            idx.append("| 0x%X | 0x%X | %s | %s | %d×%d | %s | %s | %s |" % (
                addr, addr + 0x80000, e["id"], md(short_name(e["display_name"])),
                e["columns"], e["rows"], md(scale_text(e)), refs, md(source_text(e))))
        idx.append("")

idx.append("## Reference-only material")
idx.append("")
idx.append(f"- `maps_reference_erased_bank.csv` — {counts['reference_absent_bank_maps']} reference maps for the erased CK codeblock 1 bank.")
idx.append(f"- `maps_reference_global_unverified.csv` — {counts['reference_global_unverified_maps']} reference `[flashbank]` maps not valid at their CK addresses.")
idx.append(f"- `maps_reference_rejected.csv` — {counts['excluded_reference_active_entries']} rejected reference active-bank entries.")
idx.append("")
with open(os.path.join(ROOT, "maps", "map_index.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(idx) + "\n")

print("wrote maps/README.md and maps/map_index.md")
print("bank counts", dict(bank_counts), "source counts", dict(source_counts))
