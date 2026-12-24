# CK 360763 — source documents

| File | Contents |
|---|---|
| `CK360763_VERIFIED_EXTRACTION.md` | Prior detailed CK 360763 extraction report: boot/CRC paths, ADC/KAN mapping, Bosch RAM scales, diagnostic table, per-bank map addresses, F81A task/runtime blocker, Capture A results and evidence inventory. |
| `CK360763_DIAG_TABLE.csv` | Annotated word dump of the CK diagnostic table at file `0x72740–0x730CA`. |
| `CHECKSUM_TABLES.md` | VAGSuite-derived EDC15P checksum tables and external EEPROM structure. |
| `OLS_370445_NOTES.md` | Notes from the 370445 OLS reference used for map-scale context. |

These files were copied from `C:\REA\deepseek\docs\` so the mappack is
self-contained. The new map, codeblock, coding, security and task documentation
is in the sibling `maps/`, `codings/`, `research/`, `security/` and `ghidra/`
directories.

`CK360763_VERIFIED_EXTRACTION.md` is preserved as the prior report and is still
the source for much of the detailed boot, ADC/KAN, diagnostic-table, RAM-scale
and runtime evidence. Several of its statements are superseded by the newer
research:

- F81A entries **are** present later in the task schedule (`0x70408–0x70449`).
- The bytes at `0x52FC4`/`0x72FC4` are not an immobiliser record; the real
  immobiliser state is external EEPROM byte 0x1B0.
- CPU `0x91550` is an EEPROM signature check (`0x4F == 0xD1`), not the flash
  checksum gate at `0x914D0`.
- CK codeblock numbers 2/3 are firmware-verified, but `manual`/`4x4` labels are
  catalogue metadata; the two populated banks are near-identical.
- Raw Ghidra map/DPP references contain false positives; only three maps have
  verified direct references.
- The image contains meaningful ECU-ID/version strings and placeholder VIN
  templates, but no real VIN or login/SKC.

See `../research/tasks_os.md`, `../research/codeblocks_codings.md`,
`../security/security_login.md` and `../README.md` for the corrected positions
and evidence. The prior report remains useful as historical context.

A dedicated external-EEPROM map is in `../eeprom/README.md`: it includes the
complete field table, all 512 byte offsets, copies/check bytes, validation and
repair paths, and default-init coverage. A standalone browser editor is in
`../eeprom/eeprom_editor.html`; it edits a 512-byte dump and recalculates the
known check bytes. The actual EEPROM data is still external and must be dumped
separately.
