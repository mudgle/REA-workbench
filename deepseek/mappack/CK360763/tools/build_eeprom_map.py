#!/usr/bin/env python3
"""Build the CK 360763 external-EEPROM map from the security research data."""
import csv
import json
import os
from collections import defaultdict

ROOT = r"C:\REA\deepseek\mappack\CK360763"
EEPROM_DIR = os.path.join(ROOT, "eeprom")
os.makedirs(EEPROM_DIR, exist_ok=True)
SEC = os.path.join(ROOT, "security")
DESCRIPTORS = os.path.join(SEC, "eeprom_init_descriptors.csv")

# Field definitions: inclusive ranges, hex.  `priority` controls the primary
# label in the byte-level map when the 46-byte block overlaps specific fields.
F = []


def add(start, end, name, role, ram_copy="", copies="", validation="", code="", confidence="", phase="", notes="", priority=10):
    F.append({
        "start": start, "end": end, "size": end - start + 1, "name": name,
        "role": role, "ram_copy": ram_copy, "copies": copies, "validation": validation,
        "code_evidence": code, "confidence": confidence, "phase": phase,
        "notes": notes, "priority": priority,
    })


# Boot-side redundant values / immobiliser-code copies.
add(0x03D, 0x03D, "boot_retry_counter", "Running retry counter written by the boot EEPROM read routine",
    validation="written by FUN_092a26", code="0x92AF0-0x92AF4", confidence="verified",
    phase="boot", notes="Boot writes the running counter at 0x3D; a boot write target.")
add(0x03E, 0x03F, "immo_code_copy_1", "Immobiliser-code redundant copy 1 (majority-voted with 0x042/0x052)",
    validation="majority vote in FUN_0a5352", code="0xA5352", confidence="verified",
    phase="security", notes="Used if EEPROM 0x1AA code is zero.")
add(0x040, 0x041, "redundant_word_1", "Redundant 16-bit boot value 1 (set A; semantics unresolved)",
    validation="boot check byte at 0x04E", code="0x92B66-0x92BCA", confidence="verified structure; meaning unresolved",
    phase="boot", notes="Check formula: (lo+hi+check_offset)^0xDA == check byte.")
add(0x042, 0x043, "immo_code_copy_2", "Immobiliser-code redundant copy 2", validation="majority vote in FUN_0a5352",
    code="0xA5352", confidence="verified", phase="security", notes="")
add(0x044, 0x045, "redundant_word_4", "Redundant 16-bit boot value 4 (set B; semantics unresolved)",
    validation="boot check byte at 0x05D", code="0x92D4C-0x92D66", confidence="verified structure; meaning unresolved",
    phase="boot", notes="Set B word; check formula uses check_offset 0x5D.")
add(0x046, 0x047, "redundant_word_5", "Redundant 16-bit boot value 5 (set B; semantics unresolved)",
    validation="boot check byte at 0x05E", code="0x92D72-0x92D88", confidence="verified structure; meaning unresolved",
    phase="boot", notes="Set B word; check_offset 0x5E.")
add(0x048, 0x049, "redundant_word_6", "Redundant 16-bit boot value 6 (set B; semantics unresolved)",
    validation="boot check byte at 0x05F", code="0x92D98-0x92DAE", confidence="verified structure; meaning unresolved",
    phase="boot", notes="Set B word; check_offset 0x5F.")
add(0x04A, 0x04B, "redundant_word_7", "Redundant 16-bit boot value 7 (set B; semantics unresolved)",
    validation="boot check byte at 0x064", code="0x92DBA-0x92DD0", confidence="verified structure; meaning unresolved",
    phase="boot", notes="Set B word; check_offset 0x64.")
add(0x04C, 0x04D, "redundant_word_8", "Redundant 16-bit boot value 8 (set B; semantics unresolved)",
    validation="boot check byte at 0x065", code="0x92DDC-0x92DF2", confidence="verified structure; meaning unresolved",
    phase="boot", notes="Set B word; check_offset 0x65.")
add(0x04E, 0x04E, "redundant_word_1_check", "Check byte for redundant word 1",
    validation="boot check (set A)", code="0x92B66-0x92BCA", confidence="verified", phase="boot", notes="")
add(0x04F, 0x04F, "signature", "Boot-gate signature byte (must equal 0xD1)",
    validation="compared with 0xD1 at CPU 0x91550 and 0x93540", code="0x91550, 0x93540",
    confidence="verified", phase="boot", notes="Sample files with 0xFF here are not boot-valid.")
add(0x050, 0x051, "redundant_word_2", "Redundant 16-bit boot value 2 (set A; semantics unresolved)",
    validation="boot check byte at 0x05C", code="0x92B92-0x92BA4", confidence="verified structure; meaning unresolved",
    phase="boot", notes="Set A word; check_offset 0x5C.")
add(0x052, 0x053, "immo_code_copy_3", "Immobiliser-code redundant copy 3", validation="majority vote in FUN_0a5352",
    code="0xA5352", confidence="verified", phase="security", notes="")
add(0x05C, 0x05C, "redundant_word_2_check", "Check byte for redundant word 2 (set A)",
    validation="boot check", code="0x92B92-0x92BA4", confidence="verified", phase="boot", notes="")
add(0x05D, 0x05D, "redundant_word_4_check", "Check byte for set-B redundant word 4",
    validation="boot check", code="0x92D4C-0x92D66", confidence="verified", phase="boot", notes="")
add(0x05E, 0x05E, "redundant_word_5_check", "Check byte for set-B redundant word 5",
    validation="boot check", code="0x92D72-0x92D88", confidence="verified", phase="boot", notes="This is the word-0x046 check; the word-0x050 check is 0x05C.")
add(0x05F, 0x05F, "redundant_word_6_check", "Check byte for set-B redundant word 6",
    validation="boot check", code="0x92D98-0x92DAE", confidence="verified", phase="boot", notes="")
add(0x060, 0x061, "redundant_word_3", "Redundant 16-bit boot value 3 (set A; semantics unresolved)",
    validation="boot check byte at 0x067", code="0x92B66-0x92B74", confidence="verified structure; meaning unresolved",
    phase="boot", notes="Set A word; check_offset 0x67.")
add(0x062, 0x063, "redundant_word_9", "Redundant 16-bit boot value 9 (semantics unresolved)",
    validation="boot check byte at 0x066", code="0x92E20-0x92E32", confidence="verified structure; meaning unresolved",
    phase="boot", notes="Check_offset 0x66.")
add(0x064, 0x064, "redundant_word_7_check", "Check byte for set-B redundant word 7",
    validation="boot check", code="0x92DBA-0x92DD0", confidence="verified", phase="boot", notes="")
add(0x065, 0x065, "redundant_word_8_check", "Check byte for set-B redundant word 8",
    validation="boot check", code="0x92DDC-0x92DF2", confidence="verified", phase="boot", notes="")
add(0x066, 0x066, "redundant_word_9_check", "Check byte for redundant word 9",
    validation="boot check", code="0x92E20-0x92E32", confidence="verified", phase="boot", notes="")
add(0x067, 0x067, "redundant_word_3_check", "Check byte for redundant word 3 (set A)",
    validation="boot check", code="0x92B66-0x92B74", confidence="verified", phase="boot", notes="")
add(0x068, 0x068, "redundant_byte_068", "Redundant 8-bit boot value (semantics unresolved)",
    validation="boot check byte at 0x069", code="0x92E42-0x92E52", confidence="verified structure; meaning unresolved",
    phase="boot", notes="Check formula: (byte+check_offset)^0xDA == check byte; check_offset 0x69.")
add(0x069, 0x069, "redundant_byte_068_check", "Check byte for byte 0x068",
    validation="boot check", code="0x92E42-0x92E52", confidence="verified", phase="boot", notes="")
add(0x0C7, 0x0C7, "redundant_word_10_check", "Check byte for word 0x0C8",
    validation="boot check", code="0x92DFE-0x92E10", confidence="verified", phase="boot", notes="Check address precedes the word.")
add(0x0C8, 0x0C9, "redundant_word_10", "Redundant 16-bit boot value 10 (semantics unresolved)",
    validation="boot check byte at 0x0C7", code="0x92DFE-0x92E10", confidence="verified structure; meaning unresolved",
    phase="boot", notes="Check_offset 0xC7.")

# Two-byte field and copy (the coding word lives at the copy 0x160).
add(0x12E, 0x12F, "field_012E", "Validated 2-byte field (meaning unresolved)",
    ram_copy="0xC92E", copies="copy at 0x160", validation="XOR check constant 0x55; check at 0x130",
    code="0x932AC", confidence="structure verified; meaning unresolved", phase="identity",
    notes="Its copy at 0x160 is the coding word (offset 352).")
add(0x130, 0x130, "field_012E_check", "Check byte for field 0x12E",
    validation="XOR check constant 0x55", code="0x932AC", confidence="verified check routine; offset inferred",
    phase="identity", notes="Following byte of the validated field.")
add(0x131, 0x13E, "key_coding", "Key/coding 14-character string",
    ram_copy="0xC931", copies="copy at 0x163", validation="XOR check constant 0xBA; base check at 0x13F",
    code="0x932BE", confidence="verified", phase="identity",
    notes="This 14-character field is the immobiliser key/coding string.")
add(0x13F, 0x13F, "key_coding_check", "Check byte for key/coding 0x131",
    validation="XOR check constant 0xBA", code="0x932BE", confidence="verified",
    phase="identity", notes="")
add(0x140, 0x150, "vin", "VIN, 17 characters",
    ram_copy="0xC940", copies="copy at 0x172", validation="XOR check constant 0xAE; base check at 0x151",
    code="0x932D0", confidence="verified", phase="identity",
    notes="No real VIN is in the flash; the VIN is supplied by the EEPROM.")
add(0x151, 0x151, "vin_check", "Check byte for VIN 0x140",
    validation="XOR check constant 0xAE", code="0x932D0", confidence="verified", phase="identity", notes="")
add(0x152, 0x154, "field_0152", "Validated 3-byte field (meaning unresolved)",
    ram_copy="0xC952", copies="copy at 0x184", validation="XOR check constant 0xA5; check at 0x155",
    code="0x932E4", confidence="structure verified; meaning unresolved", phase="identity", notes="")
add(0x155, 0x155, "field_0152_check", "Check byte for field 0x152",
    validation="XOR check constant 0xA5", code="0x932E4", confidence="verified check routine; offset inferred",
    phase="identity", notes="")
add(0x160, 0x161, "coding_word_copy_012E", "Copy of field 0x12E; coding word (offset 352)",
    validation="copied field; check at 0x162", code="indirect copy validation", confidence="verified copy; direct stock read not found",
    phase="identity", notes="No direct 0xC960 reference in the firmware index; copy validation/indirect use only.")
add(0x162, 0x162, "coding_word_copy_012E_check", "Check byte for copy 0x160",
    validation="XOR check constant 0x55", code="copy validation", confidence="inferred", phase="identity", notes="")
add(0x163, 0x170, "key_coding_copy", "Copy of the 14-character key/coding field",
    validation="copy check at 0x171", code="FUN_093648 repair/validation", confidence="verified copy",
    phase="identity", notes="Repaired by FUN_0935e8 if invalid and base is valid.")
add(0x171, 0x171, "key_coding_copy_check", "Check byte for key/coding copy 0x163",
    validation="XOR check constant 0xBA", confidence="inferred", phase="identity", notes="")
add(0x172, 0x182, "vin_copy", "Copy of the VIN field",
    validation="copy check at 0x183", code="FUN_093648 repair/validation", confidence="verified copy",
    phase="identity", notes="Repaired by FUN_0935e8 if invalid and base is valid.")
add(0x183, 0x183, "vin_copy_check", "Check byte for VIN copy 0x172",
    validation="XOR check constant 0xAE", confidence="inferred", phase="identity", notes="")
add(0x184, 0x186, "field_0152_copy", "Copy of the 3-byte field 0x152",
    validation="copy check at 0x187", code="FUN_093648 repair/validation", confidence="verified copy",
    phase="identity", notes="")
add(0x187, 0x187, "field_0152_copy_check", "Check byte for 3-byte copy 0x184",
    validation="XOR check constant 0xA5", confidence="inferred", phase="identity", notes="")

# Data blocks and engine-facing fields.
add(0x19B, 0x19B, "block_selector", "Selector byte choosing the destination slot for the 46-byte block",
    validation="read as 0xC99B", code="0x93204", confidence="verified", phase="data", notes="")
add(0x19C, 0x1C9, "block_019C_46", "46-byte block copied to RAM (selector 0x19B)",
    validation="selector chooses destination", code="0x93204-0x9330A", confidence="verified block; semantics unresolved",
    phase="data", priority=2, notes="Overlaps specific fields 0x1AA-0x1C2/0x1C6; specific fields take priority in the byte map.")
add(0x1AA, 0x1AB, "immo_code", "16-bit immobiliser code (used by task63 authentication if nonzero)",
    ram_copy="0xCA0E -> 0xC13E", code="0x9330A, 0xA5428, 0xA5506", confidence="verified",
    phase="security", notes="If zero, the majority-voted 0x03E/0x042/0x052 triple is used.")
add(0x1AC, 0x1AD, "value_01AC", "16-bit value copied to engine RAM",
    ram_copy="0xCA10 -> 0xC1CC", code="0x93326", confidence="verified access; meaning unresolved", phase="data", notes="")
add(0x1AE, 0x1AF, "value_01AE", "16-bit value copied to engine RAM",
    ram_copy="0xCA12 -> 0xC1DE", code="0x93316", confidence="verified access; meaning unresolved", phase="data", notes="")
add(0x1B0, 0x1B0, "immobiliser_state", "Immobiliser state byte (0x60 off, 0x73/0x33 active, 0x53 invalid)",
    ram_copy="0xCA14 -> 0xC394 -> 0xC2FC", copies="copy at 0x1DE", code="0x93274, 0x93302",
    confidence="verified", phase="security", notes="Do not confuse with the timing block at flash 0x72FBC/0x52FBC.")
add(0x1B1, 0x1B1, "byte_01B1", "Byte copied to RAM 0xC39A",
    ram_copy="0xCA15 -> 0xC39A", code="0x93336", confidence="verified access; meaning unresolved", phase="data", notes="")
add(0x1BF, 0x1C2, "mileage", "Mileage field: 31-bit little-endian value in 0.01 km units; bit 7 of byte 0x1C2 is a flag",
    ram_copy="0xCA23..0xCA26 -> 0xC018..0xC01B", code="0x933C4", confidence="verified read; 4-byte field (bytes 447-450, top bit masked)",
    phase="data", notes="Encoding: km = (b[447] | b[448]<<8 | b[449]<<16 | (b[450]&0x7F)<<24)/100; the setter preserves b[450]&0x80. Field bytes 447-450.")
add(0x1C6, 0x1C6, "byte_01C6", "Nibble-swapped byte copied to RAM 0xC5B6/0xC52A",
    ram_copy="0xCA2A", code="0x9323E", confidence="verified access; meaning unresolved", phase="data", notes="")
add(0x1DE, 0x1DE, "immobiliser_state_copy", "Copy of the immobiliser state byte (not directly read by stock code)",
    code="not directly read; security report", confidence="verified presence; use indirect/unresolved",
    phase="security", notes="Offset 478.")
add(0x1F8, 0x1FE, "block_01F8_7", "7-byte block copied to RAM 0xCAB6",
    ram_copy="0xC9F8 -> 0xCAB6", code="0x93560", confidence="verified block; semantics unresolved", phase="data", notes="")
add(0x1FF, 0x1FF, "boot_zeroed_byte", "Boot writes zero here (and 0x1FF is the last EEPROM byte)",
    validation="boot write to EEPROM address 0x1FF", code="0x92AB2-0x92AB6", confidence="verified",
    phase="boot", notes="Also a default-init destination (block 0x1F8-0x1FF).")

# Sort fields.
F.sort(key=lambda x: (x["start"], x["end"], x["name"]))

# Read the default-init descriptor table and build destination coverage.
descriptors = []
with open(DESCRIPTORS, encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
        descriptors.append({
            "index": int(r["index"]), "dest": int(r["dest"], 16), "flags": r["flags"],
            "source_offset": r["source_offset"], "source_cpu": r["source_cpu"],
        })
desc_by_dest = defaultdict(list)
ram_targets = []
for d in descriptors:
    if d["dest"] <= 0x1FF:
        desc_by_dest[d["dest"]].append(d)
    else:
        ram_targets.append(d)

# Byte-level map.
DRAM = 0x80000  # unused placeholder for consistency
bytes_rows = []
seen_ranges = []
for off in range(0x200):
    flds = [x for x in F if x["start"] <= off <= x["end"]]
    flds.sort(key=lambda x: (-x["priority"], -(x["size"]), x["name"]))
    primary = flds[0] if flds else None
    others = [x["name"] for x in flds[1:]]
    dlist = desc_by_dest.get(off, [])
    if primary:
        status = "known-field"
        if dlist:
            status += "+default-init"
        primary_name = primary["name"]
    elif dlist:
        status = "default-init-only"
        primary_name = f"default-init (descriptor #{dlist[0]['index']}, flags {dlist[0]['flags']})"
    else:
        status = "unreferenced/unknown"
        primary_name = "unreferenced/unknown"
    bytes_rows.append({
        "offset_hex": f"0x{off:03X}", "offset_dec": off,
        "primary_field": primary_name,
        "other_fields": ";".join(others),
        "default_init": ";".join(f"#{d['index']}:{d['flags']}:{d['source_offset']}" for d in dlist),
        "status": status,
        "phase": primary["phase"] if primary else "",
    })

# Ranges for the field-level CSV.
field_rows = []
for x in F:
    field_rows.append({
        "start_hex": f"0x{x['start']:03X}", "end_hex": f"0x{x['end']:03X}",
        "start_dec": x["start"], "end_dec": x["end"], "size": x["size"],
        "field": x["name"], "role": x["role"], "ram_copy": x["ram_copy"],
        "copies": x["copies"], "validation": x["validation"],
        "code_evidence": x["code_evidence"], "confidence": x["confidence"],
        "phase": x["phase"], "notes": x["notes"],
    })

# Default-init coverage ranges (contiguous destination addresses <= 0x1FF).
ranges = []
dests = sorted(desc_by_dest)
if dests:
    s = p = dests[0]
    group = [s]
    for d in dests[1:]:
        if d == p + 1:
            group.append(d); p = d
        else:
            ranges.append((s, p, group)); s = p = d; group = [d]
    ranges.append((s, p, group))
init_ranges = []
for a, b, group in ranges:
    idxs = []
    flags = set()
    for d in group:
        for rec in desc_by_dest[d]:
            idxs.append(rec["index"]); flags.add(rec["flags"])
    init_ranges.append({
        "start_hex": f"0x{a:03X}", "end_hex": f"0x{b:03X}", "size": b - a + 1,
        "descriptor_indexes": ",".join(str(i) for i in idxs), "flags": ",".join(sorted(flags)),
    })

# Unreferenced ranges.
unref = [r["offset_dec"] for r in bytes_rows if r["status"] == "unreferenced/unknown"]
unknown_ranges = []
if unref:
    s = p = unref[0]
    for d in unref[1:]:
        if d == p + 1:
            p = d
        else:
            unknown_ranges.append((s, p)); s = p = d
    unknown_ranges.append((s, p))

meta = {
    "format": "CK360763-eeprom-map-v1",
    "target_image": "sources/ck360763.bin",
    "device": {
        "type": "external serial EEPROM",
        "size_bytes": 512,
        "in_flash": False,
        "ram_copy": "0xC800-0xC9FF",
        "boot_read": "CPU 0x91440 -> FUN_092a26; 0x200 bytes to RAM 0xC800 via FUN_0902f2",
        "boot_byte_write": "FUN_0902be (bit-banged P2.8/P2.9)",
        "boot_writes": ["EEPROM 0x1FF = 0x00", "EEPROM 0x03D = running retry counter"],
        "app_side_i2c": "separate driver at CPU 0x8B6xx, device addresses 0xA0/0xA1; physical device identity unresolved",
        "signature": "EEPROM 0x04F must equal 0xD1 for the boot signature gate",
    },
    "known_fixed": {
        "signature_byte": {"offset": "0x04F", "expected": "0xD1"},
        "key_coding_length": 14,
        "vin_length": 17,
        "check_constants": {"field_012E": "0x55", "key_coding": "0xBA", "vin": "0xAE", "field_0152": "0xA5"},
        "boot_word_check": {
            "formula": "((lo + hi + check_offset) & 0xFF) ^ 0xDA == check_byte",
            "pairs": {
                "0x040": "0x04E", "0x050": "0x05C", "0x060": "0x067",
                "0x044": "0x05D", "0x046": "0x05E", "0x048": "0x05F",
                "0x04A": "0x064", "0x04C": "0x065", "0x062": "0x066", "0x0C8": "0x0C7",
            },
            "byte_068": "((byte_0x068 + 0x69) & 0xFF) ^ 0xDA == byte_0x069",
        },
        "mileage": "31-bit little-endian value at 0x1BF-0x1C2, bit 7 of byte 0x1C2 preserved as flag; km = raw/100; setter preserves the flag bit",
        "state_values": {"off": "0x60", "on_or_accepted": "0x73 / 0x33", "invalid": "0x53"},
        "authentication": "expected = ~((code | 0xA542) ^ 0x4281), with 0x4281 at flash CPU 0xF33E8; task62/63",
    },
    "default_init": {
        "condition": "RAM word at 0xC832 == 0xD0D0",
        "descriptor_table_cpu": "0x90402",
        "source_table_cpu": "0xF1408",
        "descriptor_count": len(descriptors),
        "dest_le_0x1FF_ranges": init_ranges,
        "dest_gt_0x1FF": ram_targets,
        "notes": "Descriptor flags include 0x2000 (reuse previous/fill) and 0x8000 (read two source bytes/checksum); full runtime effect and 14 destinations above 0x1FF remain unresolved.",
        "ranges": [f"0x{a:03X}-0x{b:03X}" for a, b, _ in ranges],
    },
    "fields": F,
    "unreferenced_ranges": [f"0x{a:03X}-0x{b:03X}" for a, b in unknown_ranges],
    "login_skc": {
        "field_in_512_byte_layout": None,
        "status": "not in the documented EEPROM layout; no KWP 0x27 handler in flash; no Login key/SKC field",
    },
    "warnings": [
        "Values are not present in the 512 KiB flash; a real 512-byte EEPROM dump is required.",
        "Unrelated 512-byte sample dumps are not CK EEPROM images: their signature byte may be 0xFF and they may not be boot-valid; verify the signature and check bytes before use.",
        "Check-byte offsets for the 2-byte and 3-byte fields and for the copies are inferred from the shared XOR validation routine; key/VIN base check bytes are directly documented.",
        "The earlier map listed check 0x05E for the word at 0x050; the boot code uses 0x05C (0x05E belongs to word 0x046). This map uses the boot-code offsets.",
    ],
}

with open(os.path.join(EEPROM_DIR, "eeprom_fields.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)

with open(os.path.join(EEPROM_DIR, "eeprom_fields.csv"), "w", encoding="utf-8-sig", newline="") as f:
    fields = ["start_hex", "end_hex", "start_dec", "end_dec", "size", "field", "role", "ram_copy",
              "copies", "validation", "code_evidence", "confidence", "phase", "notes"]
    w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    w.writeheader()
    w.writerows(field_rows)

with open(os.path.join(EEPROM_DIR, "eeprom_bytes.csv"), "w", encoding="utf-8-sig", newline="") as f:
    fields = ["offset_hex", "offset_dec", "primary_field", "other_fields", "default_init", "status", "phase"]
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(bytes_rows)

with open(os.path.join(EEPROM_DIR, "eeprom_init_coverage.csv"), "w", encoding="utf-8-sig", newline="") as f:
    fields = ["start_hex", "end_hex", "size", "descriptor_indexes", "flags"]
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(init_ranges)

# Counts for the README.
known = sum(1 for r in bytes_rows if r["status"].startswith("known-field"))
default_only = sum(1 for r in bytes_rows if r["status"] == "default-init-only")
unknown = sum(1 for r in bytes_rows if r["status"] == "unreferenced/unknown")
summary = {
    "fields_count": len(F),
    "bytes_known_field": known,
    "bytes_default_init_only": default_only,
    "bytes_unreferenced": unknown,
    "descriptors": len(descriptors),
    "descriptor_dest_le_1ff": sum(1 for d in descriptors if d["dest"] <= 0x1FF),
    "descriptor_dest_gt_1ff": len(ram_targets),
    "unknown_ranges": [f"0x{a:03X}-0x{b:03X}" for a, b in unknown_ranges],
}
with open(os.path.join(EEPROM_DIR, "eeprom_summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=1)

print(json.dumps(summary, indent=2))
print("wrote EEPROM map to", EEPROM_DIR)
