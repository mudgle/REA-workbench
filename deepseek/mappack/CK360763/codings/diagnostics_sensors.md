# CK 360763 — diagnostics, KAN/ADC and Bosch RAM codings

This is a compact index of the verified diagnostic/sensor findings. The detailed
evidence is in `../docs/CK360763_VERIFIED_EXTRACTION.md`, with the annotated
diagnostic table in `../docs/CK360763_DIAG_TABLE.csv`.

## Diagnostic message table

- Active-bank table: file `0x72740` (CPU `0xF2740`).
- Codeblock 3 backup table: file `0x52740` (CPU `0xD2740`).
- CK message IDs include:
  `0x2300, 0x2301, 0x2310, 0x2311, 0x2313, 0x2331, 0x2350, 0x2351, 0x2353`.
- CK measurement numbers include:
  `0x0F00, 0x0F02, 0x0F03, 0x0F04, 0x0F05, 0x0F08, 0x0F09, 0x0F10, 0x0F11,
  0x0F1F, 0x0F30, 0x0F32, 0x0F36, 0x0F40, 0x0F42, 0x0F65, 0x0F68, 0x0F70,
  0x0F71, 0x0F74, 0x0F80, 0x0F83, 0x0F86, 0x0F8B, 0x0F94, 0x0FB7`.
- `0x0F36` is not in the Bosch PG6 functional description; the exact semantic
  decoding of the `0x23xx` message IDs and the group labels is unresolved.
- The table dump in `CK360763_DIAG_TABLE.csv` records the offset, word and kind
  for file `0x72740–0x730CA`; it annotates `0x23xx` and `0x0Fxx` entries.

The flash has no verified direct, pointer-slot or mask-ROM reference to the
table start. Ghidra's `references.csv` contains 445 references inside the table
range, but they are register-indirect DPP false positives (RAM bases resolved as
`0xFxxxx` flash addresses); none survives a base-register check. The table's
consumer is therefore unresolved. See `../research/tasks_os.md` section 3.

## Task roles relevant to diagnostics

- USART/KWP serial driver: task59 (`S0CON`, `S0BG`, `S0TBUF`, `S0RBUF`).
- CAN: tasks 69 (register layer), 70, 71; tasks 38 and 62 call the CAN helper.
- ADC: task6 (init at `0xAFD42` includes the fast-fill code at `0xAFD46`).
- Engine F81A: tasks 5, 7, 18, 30, 31 (LDR), 32, 33, 34, 35, 58, 64; task64 also
  accesses `S0TBUF`/`S0RBUF`.
- Direct map-switch reads: task24 (MAP/MAF), task47 (Left Foot Brake), task56
  (SVBL Boost limiter).

No flash task is proven to read the diagnostic table, and no DTC data table was
found in the flash; fault storage is expected in the external EEPROM. Many task
roles remain unclassified. See `../research/tasks_os.md`.

## KAN sensor blocks and fast ADC slots

| Signal | CK block descriptor (active/backup) | KAN channel / ADC slot |
|---|---|---|
| PWG | `0x7363A` / `0x5363A` = `0x0030` | `0xE044` |
| LDF | `0x7360A` / `0x5360A` = `0x0020` | `0xE024` |
| WTF | `0x7369C` / `0x5369C` = `0x0002` | group-0 block `0xE004` (KAN channel 2) |
| KTF | `0x7365E` / `0x5365E` = `0x0003` | group-0 block `0xE004` (KAN channel 3) |
| LTF | `0x7366A` / `0x5366A` = `0x0004` | group-0 block `0xE004` (KAN channel 4) |
| ADF | `0x73652` / `0x53652` = `0x0015` | atmospheric-pressure block |
| LMM | `0x73622` / `0x53622` = `0x00F0` | MAF block |
| STF | `0x73676` / `0x53676` | other KAN group |
| REF | `0x73682` / `0x53682` | other KAN group |
| BAT | `0x7368E` / `0x5368E` | other KAN group |

Fast ADC slots are `0xE004`, `0xE024`, `0xE044`, `0xE064`, `0xE084`, `0xE0A4`
(0x20-byte blocks). Fast fill code is at file `0xAFD46`; the scan loop is at
`0xB218C`; the descriptor resolver is at `0xB1FA4`.

The exact per-temperature byte offsets inside the shared `0xE004` group block
were not resolved; the grouping and KAN channel assignments above are verified.

## Bosch RAM variable scales

| Symbol | CK RAM address | Scale / meaning | Verified CK code references |
|---|---|---|---|
| `mrmM_EAKT` | `0xC01E` | `0.01 mg/Hub/bit` | read `0x80CD2`, write `0x81EC0` |
| `mrmPWG_roh` | `0xC11A` | `0.01 %/bit` | write `0xA458E`, read `0x944B4` |
| `ldmP_Llin` | `0xC16C` | `1 hPa/bit` | refs `0x80D24`, `0x81B4A`, `0x96B5A`, `0xA2BB8`, `0xB18A6`; writes `0xB38A0`, `0xB4A64` |
| `anmWTF` / `anmKTF` / `anmLTF` | `0xC002` / `0xC006` / `0xC004` | `0.05 °C/bit`, offset `-273.14` | Bosch definitions / CK refs |
| `anmADF` | `0xC00A` | atmospheric pressure, `1 hPa/bit` | Bosch definitions |
| `anmLMM` | `0xC00C` | MAF, about `0.005 %/bit` | Bosch definitions |
| `fnmFBsoll` | `0xC166` | `0.0234375 °KW/bit` | refs `0x807B0`, `0xB2C50`, `0xB3116`, `0xB3272`, `0xB345C` |
| `fnoGW` | `0xDDC0` | auxiliary SOI variable | Bosch definitions |
| `fnoSOLL1..4` | `0xDDD0`, `0xDDD2`, `0xDDDA`, `0xDDE2` | auxiliary SOI setpoints | Bosch definitions |
| `fnoSWBGR` | `0xDDCE` | auxiliary SOI limit | Bosch definitions |
| `xcmFSTFBHE` | `0xC184` | auxiliary variable | Bosch definitions |

Other named CK RAM variables in the detailed report include `mrmM_EWUNF`
(`0xC136`), `mrmM_EPWG` (`0xC142`), `ldmP_Lsoll` (`0xC1AC`) and `anmLDF`
(`0xC008`).

## Rail pressure actual — absent from the CK evidence

No CK symbol, flash measurement, KAN channel, PG6 measurement or OLS entry for a
common-rail pressure *actual* value was found. The only rail-pressure constants
found are the setpoints:

- file `0x77B36` / `0x77B38` (active bank; backup `0x57B36` / `0x57B38`):
  `xcwRDS_p1` = `0x0BB8` (3000 hPa), `xcwRDS_p2` = `0x1770` (6000 hPa).
- `xcwGRRDS_N/T` at file `0x73606` / `0x73608` (and backups).

The 2001 96 kW Audi A3 TDI is likely a PD/unit-injector engine and may not have
a common-rail pressure sensor. Verify the engine code/hardware before treating
any rail-actual channel as present. The detailed report records the full search
scope (CK binary, DAMOS, OLS, PG6).
