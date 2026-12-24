# CK 360763 — codings and finding index

This directory collects the non-map findings recovered from the CK 360763 flash
image and the associated Ghidra/security research.

| File | Contents |
|---|---|
| `bank_layout.md` | Physical codeblocks, firmware codeblock IDs, boot selection, CK vs suite/reference names, task/diagnostic/timing-block locations, boot-block region, checksum/verify locations. |
| `variant_codings.md` | Codeblock label caveats, variant switch values, boot-bank scan, external EEPROM field layout and login notes. |
| `immobiliser.md` | Correction: the supposed flash immobiliser record is a timing block; actual immobiliser state/authentication is external EEPROM + task62/63 logic. |
| `diagnostics_sensors.md` | Diagnostic message table, KAN/ADC sensor-slot map, task roles, Bosch RAM scales, unresolved table consumer and absent rail actual. |
| `checksums.md` | CK-specific checksum results, flash checksum gate, EEPROM signature check, app/boot hashes. |
| `../eeprom/README.md` | Dedicated external EEPROM map: 512-byte field/byte map, copies/checks, boot/default-init paths, login/SKC status. |
| `../security/security_login.md` | Full security/login/immobiliser/EEPROM report. |
| `../security/eeprom_field_map.csv` | EEPROM field offsets, RAM copies, first code use. |
| `../security/immo_records.json` | Timing-block structure, reader references and prior-claim comparison. |
| `../research/tasks_os.md` | Task table, task roles, schedule groups and diagnostic-table access path. |
| `../research/codeblocks_codings.md` | Codeblock headers, checksums, variant and diagnostics research. |
| `../docs/CK360763_VERIFIED_EXTRACTION.md` | Prior detailed CK extraction report; several claims are corrected by the research reports. |
| `../docs/CK360763_DIAG_TABLE.csv` | Annotated diagnostic-table word dump. |
| `../docs/CHECKSUM_TABLES.md` | VAGSuite-derived checksum and external EEPROM field tables. |
| `../docs/OLS_370445_NOTES.md` | 370445 OLS reference notes used for map-scale context. |

## Important corrections

- The external 512-byte EEPROM, not the flash, holds the real VIN, key/coding,
  immobiliser state, code and mileage. The flash boots by reading it into RAM
  `0xC800–0xC9FF`.
- The bytes at `0x52FC4`/`0x72FC4` are fields in a timing/config block at
  `0x52FBC`/`0x72FBC`, not an immobiliser state flag. The suite's flash-side
  immobiliser heuristic is not valid for CK.
- The real immobiliser state is EEPROM byte `0x1B0`; the authentication check is
  a fixed 16-bit code check in task62/63, not KWP service 0x27.
- CPU `0x91550` is an EEPROM signature check, not the flash checksum gate. The
  flash checksum gate is CPU `0x914D0`.
- The CK codeblock numbers 2/3 are firmware-verified; the `manual`/`4x4` labels
  are catalogue metadata, and the two populated banks are near-identical.
- The diagnostic table at `0x72740`/`0x52740` has no verified consumer path in
  the flash or supplied mask ROM; 445 Ghidra references inside its range are DPP
  false positives.

The detailed reports under `../research/` and `../security/` are authoritative
for these corrections and include the evidence and unresolved items.
