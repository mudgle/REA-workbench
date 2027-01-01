#!/usr/bin/env python3
"""Build the CK 360763 super mappack from the CK source image, the CK RefSuite map
list, and the ExternalMapEditor-style reference map pack.

Addresses written to JSON/CSV are file offsets into the 512 KiB flash image.
Ghidra CPU address = file offset + 0x80000.
"""
import csv
import datetime
import hashlib
import json
import os
import re

ROOT = r"C:\REA\deepseek\mappack\CK360763"
IMAGE = os.path.join(ROOT, "sources", "ck360763.bin")
DEFS_JS = r"C:\REA\deepseek\suite\edc15defs.js"
DATA_JS = r"C:\REA\deepseek\suite\data.js"
CK_CATALOGUE = r"C:\REA\deepseek\catalogue\edc15p_maps.json"
REF_MAPPACK = r"C:\REA\deepseek\originals\Mappack work_multimap.json"
OUTDIR = os.path.join(ROOT, "maps")
os.makedirs(OUTDIR, exist_ok=True)

with open(IMAGE, "rb") as f:
    B = f.read()
IMAGE_SHA = hashlib.sha256(B).hexdigest()


def u16(o):
    return B[o] | (B[o + 1] << 8)


def s16(v):
    return v - 0x10000 if v >= 0x8000 else v


def parse_addr(s):
    if s is None:
        return None
    s = str(s).strip()
    if s.startswith("$"):
        s = s[1:]
    if s == "":
        return None
    try:
        return int(s, 16)
    except ValueError:
        return None


def fnum(s):
    if s is None:
        return None
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def bflag(s):
    return str(s).strip().lower() in ("1", "true", "yes")


def load_json_assignment(path, name):
    txt = open(path, encoding="utf-8", errors="ignore").read()
    key = "window." + name + "="
    i = txt.index(key) + len(key)
    # The assignments in these files are one JSON value each, followed by ';'.
    j = txt.index(";", i)
    return json.loads(txt[i:j])


CK_DEFS = load_json_assignment(DEFS_JS, "EDC15_DEFS")["1037360763"]["m"]
CK_CAT = json.load(open(CK_CATALOGUE, encoding="utf-8"))["1037360763"]
CK_CAT_MAPS = CK_CAT["maps"]
REFSIG = load_json_assignment(DATA_JS, "EDC_REFSIG")
REFS = json.load(open(REF_MAPPACK, encoding="latin-1"))["maps"]

# ---------------------------------------------------------------------------
# Address / bank layout
# ---------------------------------------------------------------------------
# CK/RefSuite codeblock numbering and physical layout, recovered from the map
# addresses, the switch-map names, and the task-table locations.
BANKS = {
    "cb2_manual": {
        "bank_id": "cb2_manual", "codeblock": 2, "variant": "manual",
        "active_boot": True, "tail_base_file": 0x6C000, "body_base_file": 0x70000,
        "window_start_file": 0x6C000, "window_end_file": 0x7BFFF,
        "dpp0": 0x3C, "suite_codeblock_name": "cb1",
        "reference_codeblock": 1, "reference_variant": "manual",
        "reference_window": (0x6C000, 0x7BFFF),
        "firmware_codeblock_id_file": 0x71B62, "firmware_codeblock_id": 2,
        "variant_label_source": "CK catalogue metadata; not firmware-verified",
        "variant_firmware_verified": False,
    },
    "cb3_4x4": {
        "bank_id": "cb3_4x4", "codeblock": 3, "variant": "4x4",
        "active_boot": False, "tail_base_file": 0x4C000, "body_base_file": 0x50000,
        "window_start_file": 0x4C000, "window_end_file": 0x5BFFF,
        "dpp0": 0x34, "suite_codeblock_name": "cb2",
        "reference_codeblock": 2, "reference_variant": "manual",
        "reference_window": (0x4C000, 0x5BFFF),
        "firmware_codeblock_id_file": 0x51B62, "firmware_codeblock_id": 3,
        "variant_label_source": "CK catalogue/definition metadata; 4x4 has CK-definition support, no firmware coding byte found",
        "variant_firmware_verified": False,
    },
    "cb1_erased": {
        "bank_id": "cb1_erased", "codeblock": 1, "variant": "unknown/erased",
        "active_boot": False, "tail_base_file": 0x5C000, "body_base_file": 0x60000,
        "window_start_file": 0x5C000, "window_end_file": 0x6BFFF,
        "dpp0": 0x38, "suite_codeblock_name": "cb3",
        "reference_codeblock": 3, "reference_variant": "4x4",
        "reference_window": (0x5C000, 0x6BFFF),
        "firmware_codeblock_id_file": 0x61B62, "firmware_codeblock_id": None,
        "variant_label_source": "erased/unreadable in this image",
        "variant_firmware_verified": False,
    },
}


def bank_from_file_addr(addr):
    for bid, b in BANKS.items():
        if b["window_start_file"] <= addr <= b["window_end_file"]:
            return bid
    return None


def bank_from_reference_codeblock(cb):
    for bid, b in BANKS.items():
        if b["reference_codeblock"] == cb:
            return bid
    return None


# ---------------------------------------------------------------------------
# Reference map metadata helpers
# ---------------------------------------------------------------------------
def parse_ref_codeblock(name):
    m = re.search(r"\[codeblock\s*(\d)", name)
    if m:
        return int(m.group(1)), m.group(0).strip("[] ")
    return None, None


def extract_symbol(name):
    # Prefer the last parenthesised identifier-like symbol.
    syms = re.findall(r"\(([A-Za-z][A-Za-z0-9_]*)\)", name)
    return syms[-1] if syms else None


def clean_ref_base(name):
    s = str(name)
    # Some ExternalMapEditor names have a malformed quotation prefix.  Pull out the section
    # that contains the actual map name when that pattern is present.
    if s.lower().startswith("codeblock") and '("' in s:
        s = s.split('("', 1)[1]
    s = re.sub(r"\s*\[codeblock[^\]]*\]?\s*$", "", s, flags=re.I)
    # A few entries have a trailing quote/truncated bracket after the label.
    s = re.sub(r'\s*\[codeblock\b.*$', "", s, flags=re.I)
    return s.strip().strip('"').strip()


def normalize_name(name):
    s = str(name).lower()
    s = re.sub(r"\s*\[codeblock[^\]]*\]?\s*$", "", s)
    s = re.sub(r"\s*codeblock\s*\d[^\]]*$", "", s)
    s = s.replace("°c", "c").replace("°", "")
    s = re.sub(r"[^a-z0-9]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def name_variants(name):
    n = normalize_name(name)
    out = {n}
    # Remove a parenthesised Bosch-style symbol (for example "(zmwBPKorKF)")
    # but never remove numeric or short uppercase qualifiers such as "(1)" or
    # "(SOI)", which distinguish map variants.
    out.add(normalize_name(re.sub(r"\([a-z][A-Za-z0-9_]*\)", " ", str(name))))
    # Remove variant words that CK's displayed names sometimes carry.
    for v in list(out):
        vv = re.sub(r"\b(4x4|manual|automatic|auto|codeblock \d)\b", " ", v)
        out.add(re.sub(r"\s+", " ", vv).strip())
    # Remove an address-code tail often present in older RefSuite names.
    for v in list(out):
        out.add(re.sub(r"\b[0-9a-f]{6,8}\b", " ", v).strip())
    return {x for x in out if x}


def name_score(ck_name, ref_name):
    a = name_variants(ck_name)
    b = name_variants(ref_name)
    if a & b:
        return 40
    for x in a:
        for y in b:
            if not x or not y:
                continue
            if len(x) >= 6 and len(y) >= 6 and (x.startswith(y + " ") or y.startswith(x + " ")):
                return 25
            # Token overlap is useful for names with added annotations.
            tx = set(x.split())
            ty = set(y.split())
            if tx and ty:
                inter = len(tx & ty)
                if inter >= 3 and inter / max(len(tx), len(ty)) >= 0.75:
                    return 20
    return 0


def ref_scale(m):
    """Extract map-value and axis scale metadata from one reference map."""
    ax = m.get("AxisX", {})
    ay = m.get("AxisY", {})
    return {
        "value_factor": fnum(m.get("Fieldvalues.Factor")),
        "value_offset": fnum(m.get("Fieldvalues.Offset")),
        "value_unit": m.get("Fieldvalues.Unit") or "",
        "signed": bflag(m.get("bSigned")),
        "reciprocal": bflag(m.get("bReciprocal")),
        "data_org": m.get("DataOrg"),
        "precision": m.get("Precision"),
        "folder": m.get("FolderName"),
        "ref_type": m.get("Type"),
        "comment": m.get("Comment") or "",
        "x_name": m.get("AxisX.Name") or "",
        "x_unit": m.get("AxisX.Unit") or "",
        "x_factor": fnum(m.get("AxisX.Factor")),
        "x_offset": fnum(m.get("AxisX.Offset")),
        "x_backwards": bflag(m.get("AxisX.bBackwards")),
        "x_signed": bflag(m.get("AxisX.bSigned")),
        "y_name": m.get("AxisY.Name") or "",
        "y_unit": m.get("AxisY.Unit") or "",
        "y_factor": fnum(m.get("AxisY.Factor")),
        "y_offset": fnum(m.get("AxisY.Offset")),
        "y_backwards": bflag(m.get("AxisY.bBackwards")),
        "y_signed": bflag(m.get("AxisY.bSigned")),
    }


def sig_scale(r):
    """Extract scale metadata from an EDC_REFSIG entry."""
    return {
        "value_factor": r.get("fac"),
        "value_offset": r.get("off"),
        "value_unit": r.get("u") or "",
        "signed": bool(r.get("sg")),
        "reciprocal": False,
        "data_org": "eLoHi",
        "precision": None,
        "folder": None,
        "ref_type": None,
        "comment": "",
        "x_name": "",
        "x_unit": r.get("xu") or "",
        "x_factor": r.get("xf"),
        "x_offset": r.get("xo"),
        "x_backwards": False,
        "x_signed": False,
        "y_name": "",
        "y_unit": r.get("yu") or "",
        "y_factor": r.get("yf"),
        "y_offset": r.get("yo"),
        "y_backwards": False,
        "y_signed": False,
    }


# ---------------------------------------------------------------------------
# Structural checks against the CK image
# ---------------------------------------------------------------------------
def axis_ok(addr, n, lo, hi, signed_flag=False):
    if n <= 1:
        return True, []
    if addr is None or addr == 0:
        return False, ["axis_missing"]
    if not (lo <= addr and addr + 2 * n - 1 <= hi):
        return False, ["axis_out_of_window"]
    vals = [u16(addr + 2 * i) for i in range(n)]
    up_u = all(vals[i] <= vals[i + 1] for i in range(n - 1))
    dn_u = all(vals[i] >= vals[i + 1] for i in range(n - 1))
    sv = [s16(v) for v in vals]
    up_s = all(sv[i] <= sv[i + 1] for i in range(n - 1))
    dn_s = all(sv[i] >= sv[i + 1] for i in range(n - 1))
    if not (up_u or dn_u or up_s or dn_s):
        return False, ["axis_not_monotonic"]
    if all(v in (0xC3C3, 0xFFFF) for v in vals):
        return False, ["axis_erased"]
    return True, []


def validate_map(addr, cols, rows, xa, ya, lo, hi, size_expected=None, signed_x=False, signed_y=False):
    """Validate a 16-bit map and its X/Y axes in a window.  Returns (reasons, raw)."""
    reasons = []
    size = cols * rows * 2
    if size_expected is not None and size != size_expected:
        reasons.append(f"size_field_mismatch:{size_expected}!={size}")
    if not (lo <= addr and addr + size - 1 <= hi):
        reasons.append("data_out_of_window")
    if not (0 <= addr and addr + size <= len(B)):
        reasons.append("data_out_of_image")
    raw = []
    if addr + size <= len(B):
        raw = [u16(addr + 2 * i) for i in range(cols * rows)]
        if cols * rows > 1 and (all(v == 0xC3C3 for v in raw) or all(v == 0xFFFF for v in raw)):
            reasons.append("data_erased_or_constant")
    for label, a, n, sg in (("x", xa, cols, signed_x), ("y", ya, rows, signed_y)):
        ok, rr = axis_ok(a, n, lo, hi, sg)
        if not ok:
            reasons.extend(label + "_" + x for x in rr)
    return reasons, raw


def read_axis(addr, n):
    if n <= 1 or addr is None or addr == 0:
        return []
    if addr + 2 * n > len(B):
        return []
    return [u16(addr + 2 * i) for i in range(n)]


def scaled_values(vals, factor, offset, signed):
    if factor is None:
        return None
    out = []
    for v in vals:
        n = s16(v) if signed else v
        out.append(n * factor + (offset or 0))
    return out


def minmax(vals):
    if not vals:
        return [None, None]
    return [min(vals), max(vals)]


# ---------------------------------------------------------------------------
# Reference-map indexing
# ---------------------------------------------------------------------------
ref_index = []
for i, m in enumerate(REFS):
    cb, label = parse_ref_codeblock(m.get("Name", ""))
    addr = parse_addr(m.get("Fieldvalues.StartAddr.Cpu"))
    cols = int(m.get("Columns") or 0)
    rows = int(m.get("Rows") or 0)
    xa = parse_addr(m.get("AxisX.DataAddr.Cpu"))
    ya = parse_addr(m.get("AxisY.DataAddr.Cpu"))
    ref_index.append({
        "i": i, "m": m, "raw_name": m.get("Name", ""),
        "base": clean_ref_base(m.get("Name", "")),
        "symbol": extract_symbol(m.get("Name", "")),
        "cb": cb, "label": label, "addr": addr, "cols": cols, "rows": rows,
        "xa": xa, "ya": ya,
        "bank": bank_from_reference_codeblock(cb) if cb else None,
    })

ref_by_cb = {}
ref_by_cb_addr = {}
for r in ref_index:
    if r["cb"] is not None:
        ref_by_cb.setdefault(r["cb"], []).append(r)
        ref_by_cb_addr.setdefault((r["cb"], r["addr"]), []).append(r)


def make_sig_key(xa, cols, ya, rows):
    if ya is None or ya == 0 or xa is None:
        return None
    a = ",".join(f"{u16(ya + 2 * i):x}" for i in range(rows)) + ","
    key = f"{rows}y:{a}"
    if xa == 0:
        key += "|0x"
    else:
        key += "|" + str(cols) + "x:" + ",".join(f"{u16(xa + 2 * i):x}" for i in range(cols)) + ","
    return key


# ---------------------------------------------------------------------------
# Build CK-specific map entries (the RefSuite/Reference suite detected 138 maps)
# ---------------------------------------------------------------------------
ck_maps = []
for idx, d in enumerate(CK_DEFS):
    name, addr, size, x, y, xa, ya, fac, ux, uy = d
    # RefSuite stores x as the row count and y as the column count for these
    # CK defs; the axis addresses are xa for columns and ya for rows.
    cols, rows = int(y), int(x)
    bank_id = bank_from_file_addr(addr)
    bank = BANKS[bank_id] if bank_id else None
    lo, hi = (bank["window_start_file"], bank["window_end_file"]) if bank else (0, len(B) - 1)
    reasons, raw = validate_map(addr, cols, rows, xa, ya, lo, hi, size_expected=size)
    # CK catalogue alignment (same file, 138 maps, same address order).
    cat = None
    if idx < len(CK_CAT_MAPS) and CK_CAT_MAPS[idx].get("a") == addr:
        cat = CK_CAT_MAPS[idx]
    else:
        for c in CK_CAT_MAPS:
            if c.get("a") == addr and c.get("n", "").strip().lower() == str(name).strip().lower():
                cat = c
                break

    # Candidate reference maps: same reference codeblock only.
    ref_cb = bank["reference_codeblock"] if bank else None
    cands = []
    sigkey = make_sig_key(xa, cols, ya, rows)
    sig = REFSIG.get(sigkey) if sigkey else None
    if ref_cb is not None:
        for r in ref_by_cb.get(ref_cb, []):
            score = 0
            flags = []
            addr_match = (r["addr"] == addr)
            dims_match = (r["cols"] == cols and r["rows"] == rows)
            ns = name_score(name, r["base"])
            if addr_match:
                score += 100
                flags.append("address_match")
            if dims_match:
                score += 50
                flags.append("dims_match")
            if ns:
                score += ns
                flags.append(f"name_score={ns}")
            # Never choose a reference map from dimensions alone.  Many 1x1
            # calibrations share a size but are completely different maps.
            if score >= 40 and (addr_match or ns > 0):
                cands.append((score, r, flags))
    cands.sort(key=lambda t: (-t[0], 0 if t[1]["i"] in [] else t[1]["i"]))

    chosen = cands[0] if cands else None
    scale = None
    scale_source = "unknown"
    scale_confidence = "none"
    chosen_meta = None
    chosen_record = None
    ref_validation = None
    if chosen:
        r = chosen[1]
        chosen_record = r["m"]
        flags = chosen[2]
        chosen_meta = {
            "reference_index": r["i"],
            "reference_name_raw": r["raw_name"],
            "reference_name": r["base"],
            "reference_symbol": r["symbol"],
            "reference_codeblock": r["cb"],
            "reference_codeblock_label": r["label"],
            "reference_address_file": r["addr"],
            "reference_columns": r["cols"],
            "reference_rows": r["rows"],
            "reference_match_flags": flags,
            "reference_score": chosen[0],
        }
        scale = ref_scale(r["m"])
        addr_match = "address_match" in flags
        dims_match = "dims_match" in flags
        name_match = any(f.startswith("name_score") for f in flags)
        if addr_match and dims_match and name_match:
            scale_source = "reference_mappack: address+dims+name"
            scale_confidence = "high"
        elif addr_match and dims_match:
            scale_source = "reference_mappack: address+dims"
            scale_confidence = "high"
        elif addr_match:
            scale_source = "reference_mappack: address (dimensions differ)"
            scale_confidence = "medium"
        elif name_match and dims_match:
            scale_source = "reference_mappack: name+dims (address differs)"
            scale_confidence = "medium"
        elif name_match:
            scale_source = "reference_mappack: name (dimensions differ)"
            scale_confidence = "low"
        else:
            scale_source = "reference_mappack: weak match"
            scale_confidence = "low"
        # Did the reference version itself validate structurally in CK?
        rlo, rhi = (BANKS[r["bank"]]["window_start_file"], BANKS[r["bank"]]["window_end_file"]) if r["bank"] else (lo, hi)
        rr, _ = validate_map(r["addr"], r["cols"], r["rows"], r["xa"], r["ya"], rlo, rhi)
        if rr:
            ref_validation = "failed_ck_structural_validation: " + ";".join(rr)
            if scale_confidence == "high":
                scale_confidence = "medium"
    elif sig:
        scale = sig_scale(sig)
        scale_source = "EDC_REFSIG exact signature"
        scale_confidence = "high"
        chosen_meta = {
            "reference_name": sig.get("n"),
            "reference_symbol": sig.get("sym"),
            "reference_match_flags": ["edc_refsig_signature"],
            "reference_score": 100,
        }
    # The two CK variant switch maps have no reference entry.  Their name
    # itself states the raw switch encoding, so use raw 16-bit values.
    is_switch = ("MAP/MAF switch" in name) or ("Left Foot Brake Switch" in name)
    if is_switch and chosen is None:
        scale = {
            "value_factor": 1.0, "value_offset": 0.0, "value_unit": "switch (raw)",
            "signed": False, "reciprocal": False, "data_org": "eLoHi",
            "precision": None, "folder": None, "ref_type": None,
            "comment": "CK switch map; name states the switch semantics",
            "x_name": "", "x_unit": "", "x_factor": None, "x_offset": None,
            "x_backwards": False, "x_signed": False,
            "y_name": "", "y_unit": "", "y_factor": None, "y_offset": None,
            "y_backwards": False, "y_signed": False,
        }
        scale_source = "raw switch (name encodes values)"
        scale_confidence = "medium"

    x_raw = read_axis(xa, cols)
    y_raw = read_axis(ya, rows)
    data_scaled = scaled_values(raw, scale["value_factor"], scale["value_offset"], scale["signed"]) if scale else None
    x_scaled = scaled_values(x_raw, scale["x_factor"], scale["x_offset"], scale["x_signed"]) if scale and x_raw else None
    y_scaled = scaled_values(y_raw, scale["y_factor"], scale["y_offset"], scale["y_signed"]) if scale and y_raw else None

    variant = bank["variant"] if bank else "unknown"
    display_base = chosen_meta["reference_name"] if chosen_meta and chosen_meta.get("reference_name") else name
    if "MAP/MAF switch" in name:
        display_name = name + f" [codeblock {bank['codeblock']}, {variant}]"
    else:
        display_name = display_base.strip()
        if f"[codeblock" not in display_name:
            display_name += f" [codeblock {bank['codeblock']}, {variant}]"
    entry = {
        "id": f"CK-{len(ck_maps) + 1:04d}",
        "source": "ck_refsuite_detected",
        "ck_def_index": idx,
        "ck_name": name,
        "ck_name_base": name,
        "display_name": display_name,
        "symbol": chosen_meta.get("reference_symbol") if chosen_meta else None,
        "ck_address_file": addr,
        "ck_address_cpu": addr + 0x80000 if addr is not None else None,
        "ck_size_bytes": size,
        "columns": cols,
        "rows": rows,
        "xaxis_file": xa,
        "xaxis_cpu": xa + 0x80000 if xa else None,
        "yaxis_file": ya,
        "yaxis_cpu": ya + 0x80000 if ya else None,
        "ck_factor_field": fac,
        "ck_units_x": ux,
        "ck_units_y": uy,
        "ck_catalogue_cb": cat.get("cb") if cat else None,
        "ck_catalogue_category": cat.get("c") if cat else None,
        "bank_id": bank_id,
        "codeblock": bank["codeblock"] if bank else None,
        "variant": variant,
        "variant_label_source": bank["variant_label_source"] if bank else None,
        "variant_firmware_verified": False,
        "body_base_file": bank["body_base_file"] if bank else None,
        "tail_base_file": bank["tail_base_file"] if bank else None,
        "dpp0": bank["dpp0"] if bank else None,
        "window_start_file": lo,
        "window_end_file": hi,
        "reference_codeblock": ref_cb,
        "reference_match": chosen_meta,
        "reference_validation": ref_validation,
        "reference_record": chosen_record,
        "scale_source": scale_source,
        "scale_confidence": scale_confidence,
        "scale": scale,
        "data_raw": raw,
        "x_raw": x_raw,
        "y_raw": y_raw,
        "data_raw_min": None,
        "data_raw_max": None,
        "x_raw_min": None,
        "x_raw_max": None,
        "y_raw_min": None,
        "y_raw_max": None,
        "data_scaled_min": None,
        "data_scaled_max": None,
        "x_scaled_min": None,
        "x_scaled_max": None,
        "y_scaled_min": None,
        "y_scaled_max": None,
        "validation_reasons": reasons,
        "verified_in_ck_image": not reasons,
    }
    entry["data_raw_min"], entry["data_raw_max"] = minmax(raw)
    entry["x_raw_min"], entry["x_raw_max"] = minmax(x_raw)
    entry["y_raw_min"], entry["y_raw_max"] = minmax(y_raw)
    if data_scaled is not None:
        entry["data_scaled_min"], entry["data_scaled_max"] = minmax(data_scaled)
    if x_scaled is not None:
        entry["x_scaled_min"], entry["x_scaled_max"] = minmax(x_scaled)
    if y_scaled is not None:
        entry["y_scaled_min"], entry["y_scaled_max"] = minmax(y_scaled)
    ck_maps.append(entry)

# ---------------------------------------------------------------------------
# Build the extended reference map set that validates in CK and is not
# already represented by a CK-specific map.
# ---------------------------------------------------------------------------
def ref_group_key(r):
    return (r["cb"], r["addr"], r["cols"], r["rows"])


ref_groups = {}
for r in ref_index:
    if r["cb"] in (1, 2):
        ref_groups.setdefault(ref_group_key(r), []).append(r)

# CK interval lookup per bank.
ck_intervals = {}
ck_names = {}
for e in ck_maps:
    if e["ck_address_file"] is None or e["bank_id"] is None:
        continue
    n = e["columns"] * e["rows"] * 2
    ck_intervals.setdefault(e["bank_id"], []).append((e["ck_address_file"], e["ck_address_file"] + n - 1, e["display_name"], e["id"]))
    ck_names.setdefault(e["bank_id"], []).append(e)

extended = []
excluded_active = []
covered_group_count = 0
for key, group in ref_groups.items():
    cb, addr, cols, rows = key
    bank_id = bank_from_reference_codeblock(cb)
    bank = BANKS[bank_id]
    lo, hi = bank["window_start_file"], bank["window_end_file"]
    # Validate the group's image data and axes.  If the group leader fails,
    # try each alias individually.
    valid_members = []
    member_reasons = None
    for r in group:
        reasons, raw = validate_map(r["addr"], r["cols"], r["rows"], r["xa"], r["ya"], lo, hi)
        if not reasons:
            valid_members.append((r, reasons, raw))
        else:
            member_reasons = reasons
    if not valid_members:
        for r in group:
            excluded_active.append({
                "reference_name_raw": r["raw_name"], "reference_name": r["base"],
                "address_file": r["addr"], "columns": r["cols"], "rows": r["rows"],
                "bank_id": bank_id, "reasons": member_reasons or ["invalid"],
                "status": "excluded: " + ";".join(member_reasons or ["invalid"]),
            })
        continue
    # Determine coverage by CK-specific maps (address, name, or overlap).
    covered = False
    cover_reasons = []
    for e in ck_maps:
        if e["bank_id"] != bank_id:
            continue
        en = e["ck_name"].lower()
        # name coverage
        for r, _, _ in valid_members:
            if name_score(e["ck_name"], r["base"]) >= 40:
                covered = True
                cover_reasons.append("name")
                break
        if covered:
            break
        # address/dims coverage
        if e["ck_address_file"] == addr and e["columns"] == cols and e["rows"] == rows:
            covered = True
            cover_reasons.append("address+dims")
            break
        # overlap with a CK-specific map: a different version of the same
        # location; do not add a duplicate/overlapping reference map.
        if e["ck_address_file"] is not None:
            en_end = e["ck_address_file"] + e["columns"] * e["rows"] * 2 - 1
            if not (addr + cols * rows * 2 - 1 < e["ck_address_file"] or addr > en_end):
                covered = True
                cover_reasons.append("overlaps CK map")
                break
    if covered:
        covered_group_count += 1
        continue
    # Include one map for the group, with aliases.
    primary = valid_members[0][0]
    data = valid_members[0][2]
    scale = ref_scale(primary["m"])
    display_base = primary["base"].strip()
    if not display_base:
        display_base = primary["raw_name"].strip()
    display_name = display_base + f" [codeblock {bank['codeblock']}, {bank['variant']}]"
    entry = {
        "id": None,  # filled later
        "source": "reference_extended",
        "ck_def_index": None,
        "ck_name": None,
        "ck_name_base": None,
        "display_name": display_name,
        "symbol": primary["symbol"],
        "ck_address_file": None,
        "ck_address_cpu": None,
        "address_file": addr,
        "address_cpu": addr + 0x80000,
        "size_bytes": cols * rows * 2,
        "columns": cols,
        "rows": rows,
        "xaxis_file": primary["xa"],
        "xaxis_cpu": primary["xa"] + 0x80000 if primary["xa"] else None,
        "yaxis_file": primary["ya"],
        "yaxis_cpu": primary["ya"] + 0x80000 if primary["ya"] else None,
        "ck_factor_field": None,
        "ck_units_x": None,
        "ck_units_y": None,
        "ck_catalogue_cb": None,
        "ck_catalogue_category": None,
        "bank_id": bank_id,
        "codeblock": bank["codeblock"],
        "variant": bank["variant"],
        "variant_label_source": bank["variant_label_source"],
        "variant_firmware_verified": False,
        "body_base_file": bank["body_base_file"],
        "tail_base_file": bank["tail_base_file"],
        "dpp0": bank["dpp0"],
        "window_start_file": lo,
        "window_end_file": hi,
        "reference_codeblock": cb,
        "reference_codeblock_label": primary["label"],
        "reference_match": {
            "reference_index": primary["i"],
            "reference_name_raw": primary["raw_name"],
            "reference_name": primary["base"],
            "reference_symbol": primary["symbol"],
            "reference_codeblock": cb,
            "reference_address_file": addr,
            "reference_columns": cols,
            "reference_rows": rows,
            "reference_match_flags": ["extended_reference_map_validated"],
        },
        "reference_validation": None,
        "reference_record": primary["m"],
        "scale_source": "reference_mappack (extended; structurally validated in CK)",
        "scale_confidence": "medium",
        "scale": scale,
        "aliases": [
            {
                "reference_name_raw": r["raw_name"], "reference_name": r["base"],
                "reference_symbol": r["symbol"], "reference_index": r["i"],
                "address_file": r["addr"], "columns": r["cols"], "rows": r["rows"],
            } for r, _, _ in valid_members[1:]
        ],
        "data_raw": data,
        "x_raw": read_axis(primary["xa"], cols),
        "y_raw": read_axis(primary["ya"], rows),
        "data_raw_min": None,
        "data_raw_max": None,
        "x_raw_min": None,
        "x_raw_max": None,
        "y_raw_min": None,
        "y_raw_max": None,
        "data_scaled_min": None,
        "data_scaled_max": None,
        "x_scaled_min": None,
        "x_scaled_max": None,
        "y_scaled_min": None,
        "y_scaled_max": None,
        "validation_reasons": [],
        "verified_in_ck_image": True,
    }
    entry["data_raw_min"], entry["data_raw_max"] = minmax(data)
    entry["x_raw_min"], entry["x_raw_max"] = minmax(entry["x_raw"])
    entry["y_raw_min"], entry["y_raw_max"] = minmax(entry["y_raw"])
    ds = scaled_values(data, scale["value_factor"], scale["value_offset"], scale["signed"])
    if ds is not None:
        entry["data_scaled_min"], entry["data_scaled_max"] = minmax(ds)
    xs = scaled_values(entry["x_raw"], scale["x_factor"], scale["x_offset"], scale["x_signed"])
    ys = scaled_values(entry["y_raw"], scale["y_factor"], scale["y_offset"], scale["y_signed"])
    if xs is not None:
        entry["x_scaled_min"], entry["x_scaled_max"] = minmax(xs)
    if ys is not None:
        entry["y_scaled_min"], entry["y_scaled_max"] = minmax(ys)
    extended.append(entry)

# Assign IDs to extended maps after CK maps.
next_id = len(ck_maps) + 1
for e in extended:
    e["id"] = f"EXT-{next_id:04d}"
    next_id += 1

# ---------------------------------------------------------------------------
# Reference-only (erased) bank and unverified global maps
# ---------------------------------------------------------------------------
absent_bank = []
for r in ref_index:
    if r["cb"] == 3:
        absent_bank.append({
            "reference_name_raw": r["raw_name"], "reference_name": r["base"],
            "reference_symbol": r["symbol"], "reference_codeblock": 3,
            "address_file": r["addr"], "columns": r["cols"], "rows": r["rows"],
            "xaxis_file": r["xa"], "yaxis_file": r["ya"],
            "scale": ref_scale(r["m"]),
            "status": "reference-only: CK bank 0x5C000-0x6BFFF (codeblock 1) is erased",
        })

global_unverified = []
for r in ref_index:
    if r["cb"] is None:
        global_unverified.append({
            "reference_name_raw": r["raw_name"], "reference_name": r["base"],
            "reference_symbol": r["symbol"], "address_file": r["addr"],
            "columns": r["cols"], "rows": r["rows"],
            "xaxis_file": r["xa"], "yaxis_file": r["ya"],
            "scale": ref_scale(r["m"]),
            "status": "reference-only: labelled flashbank map; CK axes/data at this address are not a valid map (looks like common-code data)",
        })

# Remove excluded active entries that belong to groups actually covered by CK
# maps (their reference version is a version mismatch, but not an extra map).
excluded_active_final = [e for e in excluded_active]

# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------
all_maps = ck_maps + extended
for e in all_maps:
    # For CK maps keep ck_address_file fields; add convenience address_file.
    if "address_file" not in e:
        e["address_file"] = e.get("ck_address_file")
        e["address_cpu"] = e.get("ck_address_cpu")
    if "size_bytes" not in e:
        e["size_bytes"] = e.get("ck_size_bytes")

# Sort for navigation: active boot bank first, then address, then CK-detected
# entries before extended entries at the same address.
BANK_ORDER = {"cb2_manual": 0, "cb3_4x4": 1}
all_maps.sort(key=lambda e: (
    BANK_ORDER.get(e.get("bank_id"), 9),
    e.get("address_file") if e.get("address_file") is not None else 1 << 60,
    0 if e.get("source") == "ck_refsuite_detected" else 1,
))
ck_maps_sorted = sorted(ck_maps, key=lambda e: (
    BANK_ORDER.get(e.get("bank_id"), 9), e.get("address_file") or 0,
))
extended_sorted = sorted(extended, key=lambda e: (
    BANK_ORDER.get(e.get("bank_id"), 9), e.get("address_file") or 0,
))

# Basic consistency checks.
def intervals_overlap(entries, bank_id):
    iv = sorted([(e["address_file"], e["address_file"] + e["columns"] * e["rows"] * 2 - 1, e["display_name"]) for e in entries if e["bank_id"] == bank_id])
    out = []
    for i in range(1, len(iv)):
        if iv[i][0] <= iv[i - 1][1]:
            out.append((iv[i - 1], iv[i]))
    return out

overlaps = {}
for bid in ("cb2_manual", "cb3_4x4"):
    overlaps[bid] = intervals_overlap(all_maps, bid)

meta = {
    "format": "CK360763-super-mappack-v1",
    "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "target": {
        "file": "sources/ck360763.bin", "size": len(B), "sha256": IMAGE_SHA,
        "cpu_mapping": "CPU address = file offset + 0x80000 (Ghidra flash block 0x80000-0xFFFFF)",
        "ghidra_project": "C:/REA/deepseek/ghidra_ck_full/CK_FULL.gpr",
        "ghidra_program": "ck360763.bin",
    },
    "sources": [
        {"name": "CK RefSuite map list", "path": "C:/REA/deepseek/suite/edc15defs.js", "key": "1037360763", "role": "CK-specific map addresses/dimensions/axes and codeblock factor"},
        {"name": "CK RefSuite catalogue", "path": "C:/REA/deepseek/catalogue/edc15p_maps.json", "key": "1037360763", "role": "CK-specific map category and codeblock/variant labels"},
        {"name": "ExternalMapEditor reference mappack", "path": "C:/REA/deepseek/originals/Mappack work_multimap.json", "role": "map names, Bosch symbols, scale factors/offsets, units and full map universe"},
        {"name": "EDC_REFSIG", "path": "C:/REA/deepseek/suite/data.js", "role": "exact axis-signature cross-check for 18 CK maps"},
    ],
    "bank_layout": [
        {
            "bank_id": b["bank_id"], "codeblock": b["codeblock"], "variant": b["variant"],
            "active_boot": b["active_boot"], "tail_base_file": b["tail_base_file"],
            "body_base_file": b["body_base_file"], "window_file": [b["window_start_file"], b["window_end_file"]],
            "dpp0": b["dpp0"], "suite_codeblock_name": b["suite_codeblock_name"],
            "reference_codeblock": b["reference_codeblock"],
            "firmware_codeblock_id_file": b["firmware_codeblock_id_file"],
            "firmware_codeblock_id": b["firmware_codeblock_id"],
            "variant_label_source": b["variant_label_source"],
            "variant_firmware_verified": b["variant_firmware_verified"],
        } for b in BANKS.values()
    ],
    "firmware_codeblock_ids": [
        {"file_offset": 0x51B62, "cpu_address": 0xD1B62, "value": 3, "bank": "cb3_4x4"},
        {"file_offset": 0x71B62, "cpu_address": 0xF1B62, "value": 2, "bank": "cb2_manual"},
        {"file_offset": 0x61B62, "cpu_address": 0xE1B62, "value": None, "bank": "cb1_erased", "note": "erased (0xC3)"},
    ],
    "bank_equivalence": (
        "CK codeblocks 2 and 3 are near-identical: the map/parameter halves at 0x4C000-0x4FFFF and "
        "0x6C000-0x6FFFF are byte-identical, and the 0x50000 and 0x70000 bodies differ in 14 bytes "
        "(codeblock IDs, a few code/data bytes and the stored checksums). The map content does not "
        "encode a manual/4x4 drivetrain difference and no drivetrain coding byte was found in the flash."
    ),
    "field_notes": {
        "addresses": "All numeric addresses in the per-map entries are file offsets unless suffixed _cpu; CPU = file + 0x80000.",
        "ck_orientations": "CK/RefSuite defs store x=rows and y=columns; the x axis address (xa) is the column axis and ya is the row axis. The map data arrays here are row-major with 'columns' and 'rows'.",
        "map_values": "data_raw contains unsigned 16-bit little-endian words. 'scale.signed' tells whether a cell is signed 16-bit before applying value_factor/value_offset.",
        "scale_confidence": "high/medium/low reflects how the scale metadata was matched to the CK-specific map; it is independent of whether the CK map data/axes are structurally valid.",
        "switch_maps": "CK has two MAP/MAF switch maps that are not in the ExternalMapEditor reference pack; their scale_source records that only the raw switch value is known.",
        "erased_bank": "CK codeblock 1 (0x5C000-0x6BFFF, body 0x60000) is erased; the reference pack's 252 maps for that bank are listed separately as reference-only.",
        "variant_labels": (
            "The codeblock numbers 2 and 3 are firmware-verified by the bytes at file 0x71B62 (value 2) "
            "and 0x51B62 (value 3). The manual/4x4 variant names are CK catalogue/definition metadata, "
            "not firmware-verified: 4x4 has support in the CK 4x4 boost-map titles, while 'manual' is "
            "only catalogue metadata. The two populated banks have near-identical map data and identical "
            "MAP/MAF and Left Foot Brake switch values; no drivetrain coding byte was located."
        ),
    },
    "counts": {
        "ck_refsuite_maps": len(ck_maps),
        "ck_validated": sum(1 for e in ck_maps if e["verified_in_ck_image"]),
        "reference_active_groups": len(ref_groups),
        "reference_active_groups_covered_by_ck": covered_group_count,
        "extended_reference_maps": len(extended),
        "reference_absent_bank_maps": len(absent_bank),
        "reference_global_unverified_maps": len(global_unverified),
        "excluded_reference_active_entries": len(excluded_active_final),
        "ck_scale_high": sum(1 for e in ck_maps if e["scale_confidence"] == "high"),
        "ck_scale_medium": sum(1 for e in ck_maps if e["scale_confidence"] == "medium"),
        "ck_scale_low": sum(1 for e in ck_maps if e["scale_confidence"] == "low"),
        "ck_scale_none": sum(1 for e in ck_maps if e["scale_confidence"] == "none"),
    },
    "overlaps_within_active_bank": overlaps,
    "maps": all_maps,
    "ck_refsuite_maps": ck_maps_sorted,
    "extended_reference_maps": extended_sorted,
    "excluded_reference_active_maps": excluded_active_final,
    "reference_erased_bank_maps": absent_bank,
    "reference_global_unverified_maps": global_unverified,
}

out_json = os.path.join(OUTDIR, "maps_all.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)

with open(os.path.join(OUTDIR, "maps_ck_verified.json"), "w", encoding="utf-8") as f:
    json.dump({"format": meta["format"], "count": len(ck_maps_sorted), "maps": ck_maps_sorted}, f, ensure_ascii=False, indent=1)
with open(os.path.join(OUTDIR, "maps_extended.json"), "w", encoding="utf-8") as f:
    json.dump({"format": meta["format"], "count": len(extended_sorted), "maps": extended_sorted}, f, ensure_ascii=False, indent=1)
with open(os.path.join(OUTDIR, "maps_reference_erased_bank.json"), "w", encoding="utf-8") as f:
    json.dump({"format": meta["format"], "count": len(absent_bank), "maps": absent_bank}, f, ensure_ascii=False, indent=1)
with open(os.path.join(OUTDIR, "maps_reference_global_unverified.json"), "w", encoding="utf-8") as f:
    json.dump({"format": meta["format"], "count": len(global_unverified), "maps": global_unverified}, f, ensure_ascii=False, indent=1)

# Summary CSV.
summary_fields = [
    "id", "source", "display_name", "ck_name", "symbol", "bank_id", "codeblock", "variant",
    "address_file", "address_cpu", "columns", "rows", "size_bytes", "xaxis_file", "xaxis_cpu",
    "yaxis_file", "yaxis_cpu", "value_factor", "value_offset", "value_unit", "signed",
    "data_scaled_min", "data_scaled_max", "data_raw_min", "data_raw_max", "x_unit", "y_unit", "scale_source", "scale_confidence",
    "reference_codeblock", "reference_name", "reference_address_file", "reference_columns",
    "reference_rows", "reference_validation", "verified_in_ck_image", "ck_def_index", "ck_factor_field",
    "ck_catalogue_cb", "ck_catalogue_category", "ck_units_x", "ck_units_y", "folder", "validation_reasons",
]
with open(os.path.join(OUTDIR, "maps_all.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=summary_fields, extrasaction="ignore")
    w.writeheader()
    for e in all_maps:
        sc = e.get("scale") or {}
        refm = e.get("reference_match") or {}
        row = {
            "id": e["id"], "source": e["source"], "display_name": e["display_name"],
            "ck_name": e.get("ck_name") or "", "symbol": e.get("symbol") or "",
            "bank_id": e["bank_id"], "codeblock": e["codeblock"], "variant": e["variant"],
            "address_file": e.get("address_file"), "address_cpu": e.get("address_cpu"),
            "columns": e["columns"], "rows": e["rows"], "size_bytes": e.get("size_bytes"),
            "xaxis_file": e.get("xaxis_file"), "xaxis_cpu": e.get("xaxis_cpu"),
            "yaxis_file": e.get("yaxis_file"), "yaxis_cpu": e.get("yaxis_cpu"),
            "value_factor": sc.get("value_factor"), "value_offset": sc.get("value_offset"),
            "value_unit": sc.get("value_unit"), "signed": sc.get("signed"),
            "data_scaled_min": e.get("data_scaled_min"), "data_scaled_max": e.get("data_scaled_max"),
            "data_raw_min": e.get("data_raw_min"), "data_raw_max": e.get("data_raw_max"),
            "x_unit": sc.get("x_unit"), "y_unit": sc.get("y_unit"),
            "scale_source": e.get("scale_source"), "scale_confidence": e.get("scale_confidence"),
            "reference_codeblock": e.get("reference_codeblock"),
            "reference_name": refm.get("reference_name") or "",
            "reference_address_file": refm.get("reference_address_file"),
            "reference_columns": refm.get("reference_columns"), "reference_rows": refm.get("reference_rows"),
            "reference_validation": e.get("reference_validation") or "",
            "verified_in_ck_image": e.get("verified_in_ck_image"),
            "ck_def_index": e.get("ck_def_index"), "ck_factor_field": e.get("ck_factor_field"),
            "ck_catalogue_cb": e.get("ck_catalogue_cb"),
            "ck_catalogue_category": e.get("ck_catalogue_category"),
            "ck_units_x": e.get("ck_units_x"), "ck_units_y": e.get("ck_units_y"),
            "folder": e.get("scale", {}).get("folder") if e.get("scale") else None,
            "validation_reasons": ";".join(e.get("validation_reasons") or []),
        }
        w.writerow(row)

# Auxiliary CSVs for the reference-only / rejected material.
with open(os.path.join(OUTDIR, "maps_reference_rejected.csv"), "w", encoding="utf-8-sig", newline="") as f:
    fields = ["reference_name_raw", "reference_name", "address_file", "columns", "rows", "bank_id", "reasons", "status"]
    w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    w.writeheader()
    for e in excluded_active_final:
        row = dict(e)
        row["reasons"] = ";".join(e.get("reasons") or [])
        w.writerow(row)

with open(os.path.join(OUTDIR, "maps_reference_erased_bank.csv"), "w", encoding="utf-8-sig", newline="") as f:
    fields = ["reference_name_raw", "reference_name", "reference_symbol", "reference_codeblock",
              "address_file", "columns", "rows", "xaxis_file", "yaxis_file", "status"]
    w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    w.writeheader()
    for e in absent_bank:
        w.writerow(e)

with open(os.path.join(OUTDIR, "maps_reference_global_unverified.csv"), "w", encoding="utf-8-sig", newline="") as f:
    fields = ["reference_name_raw", "reference_name", "reference_symbol", "address_file",
              "columns", "rows", "xaxis_file", "yaxis_file", "status"]
    w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    w.writeheader()
    for e in global_unverified:
        w.writerow(e)

print(json.dumps(meta["counts"], indent=2))
print("overlaps", {k: len(v) for k, v in overlaps.items()})
print("wrote", out_json, os.path.getsize(out_json), "bytes")
