#!/usr/bin/env python3
"""Attach Ghidra direct code references to map data/axes in maps_all.json."""
import bisect
import csv
import json
import os

ROOT = r"C:\REA\deepseek\mappack\CK360763"
MAPS_PATH = os.path.join(ROOT, "maps", "maps_all.json")
REFS = os.path.join(ROOT, "ghidra", "exports", "references.csv")
FUNCS = os.path.join(ROOT, "ghidra", "exports", "functions.csv")
OUT_XREFS = os.path.join(ROOT, "maps", "maps_ghidra_xrefs.csv")

meta = json.load(open(MAPS_PATH, encoding="utf-8"))
maps = meta["maps"]

# Function intervals for attributing a reference to a containing function.
funcs = []
with open(FUNCS, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        try:
            a = int(r["body_min"], 16)
            b = int(r["body_max"], 16)
        except (KeyError, ValueError):
            continue
        funcs.append((a, b, r["entry"], r["name"]))
funcs.sort()
func_starts = [x[0] for x in funcs]


def function_at(addr):
    i = bisect.bisect_right(func_starts, addr) - 1
    best = None
    # Search backwards for the innermost containing function.
    while i >= 0:
        a, b, entry, name = funcs[i]
        if a <= addr <= b:
            if best is None or a >= best[0]:
                best = (a, b, entry, name)
        i -= 1
    return best


# Build CPU-space intervals for every map's data and axes.
intervals = []
for e in maps:
    base = 0x80000
    data_start = e["address_file"] + base
    data_end = data_start + e["columns"] * e["rows"] * 2 - 1
    intervals.append((data_start, data_end, e["id"], "data"))
    if e.get("xaxis_file"):
        # x_raw has an entry for every X axis word when the axis is present.
        if e.get("x_raw"):
            a = e["xaxis_file"] + base
            b = a + 2 * len(e["x_raw"]) - 1
            intervals.append((a, b, e["id"], "xaxis"))
    if e.get("yaxis_file"):
        if e.get("y_raw"):
            a = e["yaxis_file"] + base
            b = a + 2 * len(e["y_raw"]) - 1
            intervals.append((a, b, e["id"], "yaxis"))
intervals.sort()
starts = [x[0] for x in intervals]

# Ghidra's raw register-indirect references can use DPP0 for bases that are
# actually in the DPP3/RAM window (0xC000-0xFFFF), producing false references to
# 0xFxxxx flash addresses.  The allowlist below contains only the map-data
# references verified against the base-register pointer chains in the task
# code (see research/tasks_os.md).  All other raw references.csv hits are
# discarded rather than presented as valid map xrefs.
VALID_MAP_XREFS = {
    (0x09588C, 0x0F1B4B), (0x0958D0, 0x0F1B4A),
    (0x095B26, 0x0F1B4B), (0x095B6E, 0x0F1B4A),
    (0x09E108, 0x0F1D74),
    (0x083FC8, 0x0F1B96), (0x083FD2, 0x0F1B96),
}

hits = []
with open(REFS, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        try:
            to = int(r["to"], 16)
            fr_addr = int(r["from"], 16)
        except (KeyError, ValueError):
            continue
        if (fr_addr, to) not in VALID_MAP_XREFS:
            continue
        i = bisect.bisect_right(starts, to) - 1
        while i >= 0:
            a, b, mid, kind = intervals[i]
            if a <= to <= b:
                fr = function_at(fr_addr)
                hits.append({
                    "map_id": mid,
                    "kind": kind,
                    "from": r["from"],
                    "to": r["to"],
                    "reference_type": r.get("type", ""),
                    "instruction": r.get("instruction", ""),
                    "from_function_entry": fr[2] if fr else None,
                    "from_function": fr[3] if fr else None,
                })
            i -= 1

by_id = {}
for h in hits:
    by_id.setdefault(h["map_id"], []).append(h)
for e in maps:
    xl = sorted(by_id.get(e["id"], []), key=lambda h: (int(h["from"], 16), int(h["to"], 16), h["kind"]))
    e["ghidra_direct_xrefs"] = xl
    e["ghidra_direct_xref_count"] = len(xl)

empty = [e for e in maps if e["ghidra_direct_xref_count"] == 0]
meta["counts"]["maps_with_direct_xrefs"] = len(maps) - len(empty)
meta["counts"]["direct_map_refs_total"] = len(hits)
meta["field_notes"]["direct_xrefs"] = (
    "ghidra_direct_xrefs/ghidra_direct_xref_count are a manually verified subset of "
    "ghidra/exports/references.csv. Raw Ghidra register-indirect references can mis-resolve DPP3/RAM bases "
    "as DPP0=0x3C and produce false 0xFxxxx flash targets, so only references whose base-register pointer "
    "chain was verified are retained: MAP/MAF switch via task24_init/task24_main, Left Foot Brake switch "
    "via task47_main, and SVBL Boost limiter via task56_main. Other map data is accessed through the "
    "mask-ROM map helper; the active-bank DPP context is the one resolved here."
)

with open(MAPS_PATH, "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)

# Regenerate the split JSONs from the enriched entries.
for fn, src in (("maps_ck_verified.json", "ck_vagsuite_detected"), ("maps_extended.json", "reference_extended")):
    sub = [e for e in maps if e["source"] == src]
    with open(os.path.join(ROOT, "maps", fn), "w", encoding="utf-8") as f:
        json.dump({"format": meta["format"], "count": len(sub), "maps": sub}, f, ensure_ascii=False, indent=1)

# Flat xref table.
with open(OUT_XREFS, "w", encoding="utf-8-sig", newline="") as f:
    fields = ["map_id", "map_name", "kind", "from", "to", "reference_type", "instruction",
              "from_function_entry", "from_function"]
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for e in maps:
        for h in e["ghidra_direct_xrefs"]:
            row = dict(h)
            row["map_name"] = e["display_name"]
            w.writerow(row)

print("direct map refs", len(hits), "maps", len(maps) - len(empty))
print("by map:")
for e in maps:
    if e["ghidra_direct_xref_count"]:
        print(e["id"], e["display_name"], e["ghidra_direct_xref_count"],
              [(h["kind"], h["from"], h["to"], h["from_function"]) for h in e["ghidra_direct_xrefs"][:5]])
