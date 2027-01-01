# REA Workbench

Public source snapshot for a set of VW/Audi ECU and instrument-cluster
reverse-engineering projects.

This is a **curated code-and-research repository**. Firmware images, EEPROM
dumps, tuned files, vendor binaries and large build/tool caches are intentionally
not included; see [Scope and exclusions](#scope-and-exclusions).

## Projects

| Path | What it is |
|---|---|
| `deepseek/suite/index.html` | **EDC15P Web** — self-hosted EDC15P tuning and analysis web app. Open the HTML directly; data stays in the browser. |
| `deepseek/mappack/CK360763/eeprom/eeprom_editor.html` | Standalone browser **EEPROM editor** for CK 360763 EDC15 and Bosch ME7.5 95040 dumps. Also saved as `eeprom.html` in the same folder. |
| `deepseek/docs/` | Reverse-engineering notes for the EDC15P work, map/field notes, checksum and multimap research. |
| `deepseek/mappack/` | CK 360763 and DF 1037360018 map/field research, scripts, assembly listings and EEPROM field maps. |
| `deepseek/tools/` | Custom Ghidra helper scripts and related analysis helpers. |
| `deepseek/release/` | Two clean release archives (`edc-suite-latest-full.zip`, `edc-suite-latest-site.zip`). |
| `tools/openport-can-sniffer/` | Read-only OpenPort 2.0 / J2534 raw-CAN switch finder. Press a button or pedal and compare stable baseline bits to see candidate CAN ID / byte / bit changes. |
| `me71/` | Bosch ME7.1 multimap and 95040 EEPROM research notes, spreadsheets and helper scripts. Start with `me71/START-HERE.md`. |
| `ClusterRE/` | VW/Audi instrument-cluster EEPROM analysis, patch tooling and reports. This overlaps the public `mudgle/VWClusterTool` repository. |
| `edcweb/`, `edc-suite-0.1.0/` | Earlier EDC15P Web prototypes kept for history. |
| `analysis/root/` | Top-level EDC16C31 hard-cut scripts/reports and small analysis helpers. |

## Scope and exclusions

This repository is a filtered snapshot of a larger private bench workspace.
Deliberately omitted:

- firmware and EEPROM dumps, tuned images, bench images, raw memory captures and
  ECU-specific derivative files (`*.bin`, `*.Original`, `*.Stage*`, `*.hex`, etc.);
- third-party executables, installers, DLLs, datasheets, extracted vendor
  packages and Ghidra project databases;
- build outputs, virtual environments, node_modules, caches and files over
  100 MB;
- screenshots and video media in this initial public drop.

The notes were also privacy-filtered: vehicle VINs are masked (first three
characters preserved, remaining characters replaced with `X`) except for the
obvious synthetic test VIN in the suite tests, and local Windows user paths were
redacted.

Some historical research notes mention third-party software used for comparison
or parity reference. Their proprietary code and binaries are not included.
The EDC15P Web suite does include the separately licensed GPLv3 Bosch message
catalogue and a GPLv3-derived message-map reader used by its X-ray tab; see
`deepseek/suite/third_party/README.md` and `deepseek/suite/LICENSE`.

## Important cautions

These tools edit ECU and cluster memory images. Always preserve the original
dump, validate checksums after every edit, and bench-test before fitting an
image to a vehicle. No warranty is provided; a mistake can make an ECU or cluster
inoperable. Nothing here is affiliated with or endorsed by Volkswagen Group,
Audi, Bosch or any other manufacturer or supplier.

There is no root licence asserted for the whole repository. Individual
components may carry their own licence or notice files. The `deepseek/suite`
component includes GPLv3 material, so redistribution of a modified combined
suite must comply with GPLv3; see its licence and third-party notice.
