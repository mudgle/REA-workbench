# CK 360763 — research artifacts

## Final reports

| File | Contents |
|---|---|
| `security_login.md` | Security/login/immobiliser/EEPROM deep dive (also copied to `../security/security_login.md`). |
| `tasks_os.md` | 83-task table, task roles, F81A schedule, OS structure and diagnostic-table access path. |
| `codeblocks_codings.md` | Codeblock headers, firmware IDs, boot selection, naming/variant conflicts, checksums. |
| `../eeprom/README.md` | Dedicated external-EEPROM map: fields, all 512 offsets, copies/checks, default-init coverage and access paths. |

The lead's integration caveats are at the top of `tasks_os.md` and
`codeblocks_codings.md`: codeblock numbers 2/3 are firmware-verified while
`manual`/`4x4` labels are metadata, the two populated banks are near-identical,
and CPU 0x91550 is an EEPROM signature check (confirmed in `security_login.md`).

## Data aids

- `tasks_table.csv` — all 83 task records for both banks, seed names and
  role/evidence columns.
- `tasks_schedule_70288.csv` — verified schedule period/task-offset/flags triples.
- `codeblock_diffs.csv` — all 14 differing bytes between the `0x50000` and
  `0x70000` bodies.
- `checksum_boundaries.csv` — stored vs computed checksums for the 11 ends.
- Security aids are copied to `../security/`: `eeprom_field_map.csv`,
  `eeprom_call_graph.csv`, `eeprom_init_descriptors.csv`, `immo_records.json`,
  `immo_record_readers.csv`, `checksum_layout.csv`.

## Intermediate material

The directory also contains:

- `asm/` — targeted Ghidra disassembly slices.
- `decomp_*.c` — Ghidra decompiler output for selected security/task functions.
- Extraction scripts (`q_*.py`, `scan_*.py`, `parse_tasks.py`, etc.).
- `ghidra_work/` — a private copy of the Ghidra project used for read-only
  decompilation. The final project is in `../ghidra/project/`.

The reports are the authoritative interpretation; the scripts and intermediate
files preserve the evidence trail.
