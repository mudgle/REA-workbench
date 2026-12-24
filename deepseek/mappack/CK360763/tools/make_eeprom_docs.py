#!/usr/bin/env python3
"""Generate the human-readable CK EEPROM map README from the generated data."""
import csv
import json
import os

ROOT = r"C:\REA\deepseek\mappack\CK360763"
E = os.path.join(ROOT, "eeprom")
fields = list(csv.DictReader(open(os.path.join(E, "eeprom_fields.csv"), encoding="utf-8-sig")))
meta = json.load(open(os.path.join(E, "eeprom_fields.json"), encoding="utf-8"))
summary = json.load(open(os.path.join(E, "eeprom_summary.json"), encoding="utf-8"))


def md(s):
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def note_fix(s):
    return s.replace("0x03E/0x042/0x052", "0x03E/0x042/0x052").replace("0x042)", "0x042)")


def field_table(phase):
    rows = [r for r in fields if r["phase"] == phase]
    rows.sort(key=lambda r: (int(r["start_dec"]), int(r["end_dec"]), r["field"]))
    out = []
    out.append("| Offset (hex / dec) | Size | Field | Meaning / validation | RAM / copies | Code / confidence |")
    out.append("|---|---:|---|---|---|---|")
    for r in rows:
        start = int(r["start_dec"])
        end = int(r["end_dec"])
        off = r["start_hex"] if start == end else f"{r['start_hex']}–{r['end_hex']}"
        off += f" / {start}" + ("" if start == end else f"–{end}")
        role = r["role"]
        if r["validation"]:
            role += ". " + r["validation"]
        ram = r["ram_copy"]
        if r["copies"]:
            ram = (ram + "; " if ram else "") + r["copies"]
        code = r["code_evidence"]
        conf = r["confidence"]
        if code and conf:
            code = code + " — " + conf
        elif conf:
            code = conf
        out.append("| %s | %s | %s | %s | %s | %s |" % (
            md(off), r["size"], md(r["field"]), md(role), md(ram), md(code)))
    return "\n".join(out)


lines = []
lines.append("# CK 360763 — external EEPROM map")
lines.append("")
lines.append("This directory maps the **external 512-byte serial EEPROM** that the CK 360763 flash expects and reads at boot. The EEPROM is a separate device; its user data is **not** stored in the 512 KiB flash image. The map is derived from the firmware's EEPROM access/validation logic and code analysis; actual byte values require a dump of the external EEPROM.")
lines.append("")
lines.append("## Editor")
lines.append("")
lines.append("`eeprom_editor.html` is a standalone browser editor for the EEPROM dump. Open it directly in a browser; no server or network connection is used, and the file stays local.")
lines.append("")
lines.append("- Load a 512-byte `.bin` dump and see the VIN, key/coding, coding word, immobiliser state/code, mileage, boot check fields, data blocks and the complete 512-byte hex dump.")
lines.append("- Edit VIN (17 chars), key/coding (14 chars), the coding word, the 3-byte field, immobiliser state/code and mileage. Identity edits update the duplicate and recalculate the check bytes when auto-recalc is on.")
lines.append("- **Delete immobiliser**: writes `0x60` to the state byte and its copy; an option also blanks key/coding to `0xFF`.")
lines.append("- **Check bytes**: the editor recalculates the XOR-checked identity fields and the boot word/byte checks; it also has a separate button to set the signature `0x4F` to `0xD1`.")
lines.append("- **Save** downloads a modified 512-byte `.bin`. Use the raw-byte editor for any other field. Always keep a backup and verify the modified dump on the bench.")
lines.append("")
lines.append("The editor does not connect to the ECU; it only reads/writes a local dump file.")
lines.append("")
lines.append("## Device and access")
lines.append("")
lines.append("- **Size / RAM copy:** 512 bytes (`0x000–0x1FF`), copied to RAM `0xC800–0xC9FF` (RAM address = `0xC800 + EEPROM offset`).")
lines.append("- **Boot read:** CPU `0x91440` (boot) calls `FUN_092a26` (file `0x12A26`), which reads `0x200` bytes into RAM `0xC800` via `FUN_0902f2`. The read is retried if RAM `0xC9FF` is not `0xFF`. `FUN_0902be` is the byte-write routine; it is a bit-banged serial interface on P2.8/P2.9.")
lines.append("- **Boot writes:** at `0x92AB6` the boot writes `0x00` to EEPROM address `0x1FF`; at `0x92AF4` it writes a running retry counter to EEPROM address `0x03D`.")
lines.append("- **Boot signature check:** `FUN_092a26` returns `RL4 = [0xC84F]` (EEPROM byte `0x04F`). CPU `0x91550` compares it with `0xD1`; `task00_init` repeats that check at `0x93540`.")
lines.append("- **App-side EEPROM access:** a separate I2C driver at CPU `0x8B6xx` (`0x8B620`, `0x8B7C2`, `0x8B80C`, `0x8B856`, `0x8B8DC`) uses I2C device addresses `0xA0`/`0xA1`. The diagnostic service dispatcher `FUN_08a874` can reach this path. Whether the boot and app paths address the same physical chip is unresolved.")
lines.append("- **Physical part:** not encoded in the flash; the serial protocol/pins and part number still need bench/hardware identification. Do not assume a specific EEPROM part from the map alone.")
lines.append("")
lines.append("## Validation and repair")
lines.append("")
lines.append("- The firmware validates four redundant field groups with a shared XOR check (`FUN_0900A6`): all data bytes plus the following check byte are XORed and the constant is subtracted; the field is valid when the result is zero.")
lines.append("- Check constants: field `0x12E` = `0x55`; key/coding (`0x131`) = `0xBA`; VIN (`0x140`) = `0xAE`; field `0x152` = `0xA5`.")
lines.append("- `task00_init` (CPU `0x92E8E`) runs the checks for the base field and the `+0x32` copy. `FUN_093648` can repair an invalid copy through `FUN_0935e8` → `FUN_0902be` when the other copy is valid.")
lines.append("- The three 16-bit immobiliser-code copies (`0x03E`, `0x042`, `0x052`) are majority-voted by `FUN_0a5352`; the code at `0x1AA` is used if nonzero.")
lines.append("- The boot routine also validates redundant 16-bit words with check bytes: `0x040`→`0x04E`, `0x050`→`0x05C`, `0x060`→`0x067`, `0x044`→`0x05D`, `0x046`→`0x05E`, `0x048`→`0x05F`, `0x04A`→`0x064`, `0x04C`→`0x065`, `0x062`→`0x066`, and `0x0C8`→`0x0C7`; word checks use `((lo + hi + check_offset) & 0xFF) ^ 0xDA`. The byte at `0x068` is checked at `0x069` with `((byte + 0x69) & 0xFF) ^ 0xDA`.")
lines.append("- An earlier map listed check byte `0x05E` for the word at `0x050`; the boot code actually uses `0x05C` for that word, and `0x05E` belongs to the word at `0x046`. The corrected set is in `eeprom_fields.csv`.")
lines.append("- The immobiliser state byte at `0x1B0` is copied to RAM `0xCA14→0xC394→0xC2FC`. Observed code values are `0x60` (off), `0x73` (on/accepted), `0x33`, `0x53` (invalid). The key/VIN copies are validated when the state is `0x73`/`0x33`.")
lines.append("- Mileage is a 31-bit little-endian value at `0x1BF–0x1C2`; bit 7 of byte `0x1C2` is a preserved flag. `km = raw / 100`, and editing preserves the flag bit.")
lines.append("")
lines.append("## Complete field map")
lines.append("")
lines.append("The machine-readable form is `eeprom_fields.csv` / `eeprom_fields.json`. Check-byte positions for the 2-byte and 3-byte fields and for copies are inferred from the shared XOR validation routine (the key/VIN base check-byte offsets are directly documented).")
lines.append("")
lines.append("### Boot, signature and redundant fields")
lines.append("")
lines.append(field_table("boot"))
lines.append("")
lines.append("### Identity: key/coding, VIN and copies")
lines.append("")
lines.append(field_table("identity"))
lines.append("")
lines.append("### Immobiliser code and state")
lines.append("")
lines.append(field_table("security"))
lines.append("")
lines.append("### Data blocks and engine-facing fields")
lines.append("")
lines.append(field_table("data"))
lines.append("")
lines.append("## Byte-level coverage")
lines.append("")
lines.append("`eeprom_bytes.csv` contains one row for every EEPROM offset `0x000–0x1FF` with the primary field, overlapping roles, default-init descriptor and status. Summary:")
lines.append("")
lines.append(f"- Known-field bytes: **{summary['bytes_known_field']}** (including bytes that are also default-init destinations).")
lines.append(f"- Default-init-only bytes: **{summary['bytes_default_init_only']}** (initialized by the 243-entry default table, semantics unresolved).")
lines.append(f"- Unreferenced/unknown bytes: **{summary['bytes_unreferenced']}**.")
lines.append(f"- Unreferenced ranges: {', '.join(summary['unknown_ranges'])}.")
lines.append("")
lines.append("The default-init destination ranges (from `eeprom_init_coverage.csv`) are:")
lines.append("")
lines.append("| Range | Size | Descriptor indexes | Flags |")
lines.append("|---|---:|---|---|")
for r in meta["default_init"]["dest_le_0x1FF_ranges"]:
    lines.append("| %s–%s | %s | %s | %s |" % (
        r["start_hex"], r["end_hex"], r["size"], md(r["descriptor_indexes"]), md(r["flags"])))
lines.append("")
lines.append("## Default-initialisation path")
lines.append("")
lines.append("At CPU `0x92EF6` the boot checks the RAM word at `0xC832`. If it equals `0xD0D0`, it enters a 243-entry descriptor loop at `0x92F18–0x92FB4`: descriptor table CPU `0x90402` (file `0x10402`), source table CPU `0xF1408` (file `0x71408`). Each entry produces one EEPROM byte and writes it via `FUN_0902be`. Flag bit 13 (`0x2000`) reuses the previous byte/fill; flag bit 15 (`0x8000`) reads two source bytes and computes a checksum byte. The exact runtime behavior of the full table was not observed.")
lines.append("")
lines.append("The descriptor destinations cover 229 bytes at or below `0x1FF`; 14 destinations are above 0x1FF (`0xC83E–0xC83F`, `0xC842–0xC843`, `0xC84F`, `0xC852–0xC853`, `0xC86A–0xC86E`, `0xC9AA`, `0xC9D8`). Those look like RAM copies or otherwise unresolved targets and are listed in `eeprom_fields.json` under `default_init.dest_gt_0x1FF`.")
lines.append("")
lines.append("## Login / SKC")
lines.append("")
lines.append("The documented 512-byte EEPROM layout has **no Login key / 4-digit SKC field**. The firmware has no KWP service 0x27 handler, seed/key routine or 4-digit login constant (the app service table at CPU `0x8A814` has a zero entry for 0x27). Recovering any 4-digit login/SKC would require an external dump plus a separately verified derivation.")
lines.append("")
lines.append("The flash does contain a fixed 16-bit immobiliser-code check in task62/63: `~((code | 0xA542) ^ 0x4281)` with the EEPROM code at `0x1AA` or the redundant `0x03E/0x042/0x052` triple, and the word `0x4281` at CPU `0xF33E8`. On match the state is set to `0x73` (or `0xF3` if the variant bit is set). This is not KWP 0x27 and is not a user login code.")
lines.append("")
lines.append("## Sample-file warning")
lines.append("")
lines.append("Do not use an unrelated 512-byte sample dump as a CK EEPROM image: its signature byte at `0x04F` may be `0xFF` (the boot-required value is `0xD1`) and its check bytes may be unpopulated. Verify the signature and checks before use.")
lines.append("")
lines.append("## Files")
lines.append("")
lines.append("| File | Contents |")
lines.append("|---|---|")
lines.append("| `eeprom_editor.html` | Standalone browser-based 512-byte EEPROM editor (field display, edits, checksum repair, immobiliser off/on, save). |")
lines.append("| `eeprom_fields.json` | Full machine-readable map metadata, fields, validation and default-init data. |")
lines.append(f"| `eeprom_fields.csv` | One row per field ({summary['fields_count']} fields). |")
lines.append("| `eeprom_summary.json` | Coverage counts and unreferenced ranges. |")
lines.append("| `eeprom_bytes.csv` | Every EEPROM offset `0x000–0x1FF` with its primary/overlapping field, default-init status and unknown flag. |")
lines.append("| `eeprom_init_descriptors.csv` | 243 default-init descriptors (dest, flags, source offset/CPU). |")
lines.append("| `eeprom_init_coverage.csv` | Contiguous default-init destination ranges (≤0x1FF) with descriptor indexes/flags. |")
lines.append("| `eeprom_call_graph.csv` | Direct call graph for the EEPROM read/write/repair path. |")

lines.append("| `../security/security_login.md` | Full analysis, code evidence and unresolved items. |")
lines.append("| `../tools/build_eeprom_map.py` | Reproduction script for the field/byte maps. |")
lines.append("")
lines.append("## What is still unknown")
lines.append("")
lines.append("- Actual EEPROM contents, and the physical EEPROM part / whether the boot and app drivers use the same chip.")
lines.append("- Semantics of the 2-byte field `0x12E` and its copy at `0x160` (the coding word), the 3-byte field `0x152`, the redundant words `0x040`, `0x044`, `0x046`, `0x048`, `0x04A`, `0x04C`, `0x050`, `0x060`, `0x062`, `0x0C8`, the byte at `0x068`, the 46-byte block `0x19C–0x1C9`, the 7-byte block `0x1F8–0x1FE`, and the fields `0x1AC`, `0x1AE`, `0x1B1`, `0x1C6`.")
lines.append("- The 14 default-init descriptors whose destinations exceed the 512-byte range.")
lines.append("- The exact Login key / 4-digit SKC derivation.")
lines.append("")
lines.append("The maps record these as unresolved/absent rather than inventing meanings.")
with open(os.path.join(E, "README.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("wrote", os.path.join(E, "README.md"), len("\n".join(lines)), "chars")
