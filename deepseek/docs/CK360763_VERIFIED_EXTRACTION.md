# EDC15P CK 360763 — firmware-verified extraction

Target image: `Audi_A3_1.9_TDI_2001_Turbodiesel__95.6KWKW_Bosch_0281010308_038906019CK_360763_8F8B.Original` (512 KB).

Conventions: **file offsets** are offsets in the CK image; a CPU address for flash is normally
`file offset + 0x80000`. RAM/Bosch symbol addresses are CPU data addresses. The active
calibration/application bank is **codeblock 2** (`DPP0=0x3C`, `DPP1=0x3D`, `DPP2=0x3E`, `DPP3=3`).
Codeblock 3 is the backup copy (`f=3`); codeblock 1 (`f=1`) is erased in this image.

Status: sections 1–5 are verified from CK firmware code, the CK map definitions, the 370445 OLS
and the Bosch PG6/DAMOS documents. Live execution of the F81A engine tasks was **not** reached
(section 6), so engine-task map reads and engine-RAM writes were not observed dynamically.
The actual rail-pressure measurement is absent from all available artifacts (section 5.3).

---

## 1. Boot and simulator state (verified)

Board model used for execution:

- C167CR, 24 MHz, mask ROM `irom_boot5.bin`
- CS0 flash = CK image; CS4 = 8 KB RAM (`0xC000`–`0xDFFF`)
- `SYSCON=0x0404` (`XPEN`), watchdog frozen, task DPPs 0x3C/0x3D/0x3E/3

Simulation-only boot image `ck_bootapp5.bin` reaches the application. Verified boot sequence:

```
0x91002 (flash boot)
  -> 0x917xx boot checks
  -> 0x914D0/0x91562 (CRC/guard area, simulation patch)
  -> 0x91564 -> 0x2A1E -> 0x91586 -> 0x91592
  -> 0x9169C -> 0x918FC (app CRC/launch)
  -> 0x9190C -> 0x91948  JMPS 8,0x8020 -> vector 0x88020 -> 0x8864C (app entry)
  -> 0x8E060 (app main)
```

Reached app entry and app main at about 903,522 instructions with no reset. The OS-task fallback
at `0x915AA` initializes the task system and runs all 83 task **init** functions (last at
instruction 869,081) and 65 task mains; it does **not** run the F81A engine task mains or the
task0/task82 mains.

The app-main boot path and the OS-task boot path are separate branches. The app main does not
start the OS task system. An OS-initialized-plus-app-main hybrid can run both, but the F81A
engine tasks still do not become ready (section 6).

These are simulation patches/artifacts, not production firmware:

- `ck_bootapp2.bin`: OS-task fallback path bootable
- `ck_bootapp5.bin`: app-main path bootable (boot/CRC/R4.15/RH3 guard patches)

---

## 2. ADC channel-to-slot assignment (verified)

### 2.1 Fast ADC slot layout

The task6 ADC fast-fill routine at `0xAFD46` sets `ADCON=0x102F`, scans P3 MUX values
`0, 2, 4, 6, 8, 0xA`, and writes one 16-bit result to the first word of each slot block:

```
slot bases: 0xE004, 0xE024, 0xE044, 0xE064, 0xE084, 0xE0A4
block size: 0x20 bytes
```

The ADC scan loop at `0xB218C` chooses the P3 value and slot from `E000+E001`:

```
sum 2 -> P3=2, slot 0xE024
sum 3 -> P3=4, slot 0xE044
sum 4 -> P3=6, slot 0xE064
sum 5 -> P3=8, slot 0xE084
sum 6 -> P3=A, slot 0xE0A4
else  -> P3=0, slot 0xE004  (or P3=4/0xE044 when E002 is set)
```

The descriptor resolver is at `0xB1FA4`. The six fast-scan slots are per MUX-group buffers, not
six exclusive per-sensor variables.

### 2.2 Sensor KAN blocks (active bank 2 / codeblock 3 copies)

KAN decode verified from the CK parameter blocks: **high nibble = MUX group, low nibble =
AD channel**.

| Sensor | Active (cb2) file offset | KAN | cb3 copy | Decode | Fast-scan slot |
|---|---:|---:|---:|---|---:|
| PWG pedal | 0x7363A | 0x0030 | 0x5363A | group 3, ch 0 | **0xE044** |
| LDF boost | 0x7360A | 0x0020 | 0x5360A | group 2, ch 0 | **0xE024** |
| WTF coolant | 0x7369C | 0x0002 | 0x5369C | group 0, ch 2 | **0xE004** |
| KTF fuel | 0x7365E | 0x0003 | 0x5365E | group 0, ch 3 | **0xE004** |
| LTF air | 0x7366A | 0x0004 | 0x5366A | group 0, ch 4 | **0xE004** |

The three temperature sensors share the **group-0 slot block `0xE004`**; they are distinguished
by the KAN AD-channel numbers 2/3/4. The exact per-channel byte offset within the 0xE004 block
was not isolated in this work, and is not claimed here.

Other CK KAN blocks: ADF `0x73652=0x0015` (group 1, ch 5), LMM `0x73622=0x00F0` (group F, ch 0),
STF `0x73676=0x0011`, REF `0x73682=0x0010`, BAT `0x7368E=0x00D0`. ADF and LMM fall outside the
six explicit fast-scan slots listed above.

### 2.3 Processed analog values and Bosch scales

The following CK RAM variables were cross-checked against CK code references and Bosch
DAMOS `/REG`/PG6 definitions. The scale is the raw RAM LSB.

| Signal | Bosch symbol | CK RAM | CK code reference(s) | Scale |
|---|---|---:|---|---|
| Pedal raw | `mrmPWG_roh` | 0xC11A | 0x944B4 (read), 0xA458E (write) | 0.01 %/bit; range -327.68..327.67 |
| Boost actual (filtered) | `ldmP_Llin` | 0xC16C | 0x80D24, 0x81B4A, 0x96B5A, 0xA2BB8, 0xB18A6; writes 0xB38A0, 0xB4A64 | 1 hPa/bit |
| Boost actual (raw sensor) | `anmLDF` | 0xC008 | Bosch 019-family RAM map | hPa |
| Boost target | `ldmP_Lsoll` | 0xC1AC | Bosch 019-family RAM map; 0x80D4C/0x81B4A/0xB2C50 area | hPa |
| Coolant temperature | `anmWTF` | 0xC002 | Bosch 019-family RAM map | 0.05 °C/bit, offset -273.14 |
| Fuel temperature | `anmKTF` | 0xC006 | Bosch 019-family RAM map | 0.05 °C/bit, offset -273.14 |
| Air temperature | `anmLTF` | 0xC004 | Bosch 019-family RAM map | 0.05 °C/bit, offset -273.14 |
| Atmospheric pressure | `anmADF` | 0xC00A | Bosch 019-family RAM map; PG6 message 0x0F68 | 1 hPa/bit (pressure family) |
| MAF | `anmLMM` | 0xC00C | Bosch 019-family RAM map | 0..327.67 %, /REG 48; ~0.005 %/bit |

Temperature conversion source: DAMOS `/REG 72 T` range -273.14..3003.56 °C at 0.05 °C/bit;
the offset is -273.14. The PG6 diagnostic display scale for these messages is 0.1 K (a different
display conversion; see section 4).

---

## 3. Injection quantity (IQ), SOI/timing, and rail-related values

### 3.1 IQ

| Signal | Bosch symbol | CK RAM | Scale | Evidence |
|---|---|---:|---|---|
| Actual injection quantity | `mrmM_EAKT` | **0xC01E** | **0.01 mg/Hub per bit** (`/REG 54 M_E`, -327.68..327.67 mg/Hub) | CK refs: 0x80CD2 (read), 0x81EC0 (write); PG6 message 0x0F80; Bosch DAMOS |
| Driver wish quantity | `mrmM_EWUNF` | 0xC136 | 0.01 mg/Hub | CK refs 0x80D4C, 0xC1C3C; PG6 message 0x0F86 |
| Pedal quantity | `mrmM_EPWG` | 0xC142 | not independently scaled in this pass | CK write 0xA7956 |

The IQ runtime variable and scaling are therefore `0xC01E`, `0.01 mg/Hub/bit`.

### 3.2 SOI / timing

| Signal | Bosch symbol | CK RAM | Scale | Evidence |
|---|---|---:|---|---|
| SOI setpoint (Förderbeginn-Sollwert) | `fnmFBsoll` | **0xC166** | **0.0234375 °KW/bit** (`/REG 21 FB_S2`, range -846..689.9766 °KW) | CK refs 0x807B0, 0xB2C50, 0xB3116, 0xB3272, 0xB345C; PG6; DAMOS |
| SOI auxiliary | `fnoGW`, `fnoSOLL1..4`, `fnoSWBGR`, `xcmFSTFBHE` | 0xDDC0, 0xDDD0/DDD2/DDDA/DDE2, 0xDDCE, 0xC184 | SOI/timing family | Bosch `/SRC` symbols; `/REG 29 GRAD_KW` is also 0.0234375 °KW/bit |
| SOI limiter map | — | cb2 file 0x7B3D2 / cb3 0x5B3D2 | map | CK map definitions; OLS reference |
| BIP SOI correction map | — | cb2 file 0x74376 / cb3 0x54376 | map | CK map definitions; OLS reference |

### 3.3 Rail — setpoint calibration vs actual measurement

Verified calibration constants (active cb2 / cb3 copies):

```
xcwRDS_p1  file 0x77B36 / 0x57B36 = 0x0BB8 = 3000 hPa
xcwRDS_p2  file 0x77B38 / 0x57B38 = 0x1770 = 6000 hPa
xcwGRRDS_N file 0x73606 / 0x53606 = 0x02F8
xcwGRRDS_T file 0x73608 / 0x53608 = 0x05DC
```

These match the 370445 OLS rail block (`xcwRDS_p1/p2` at block2 `0x531CE`/`0x531D0`)
and the OLS rail labels. The CK block `0x77AE0..0x77B7F` also contains 0x2328 (9000) and
0x3A98 (15000).

**Actual rail-pressure measurement:** no CK RAM symbol, code reference, ADC KAN entry, or PG6
measurement message for a rail-pressure actual value was found. No 16-bit pointer to
0x77B36/0x7B36 exists (only a code-immediate coincidence at file 0x31711). The old DAMOS has no
rail symbols; the PG6 RDS section (lines 15728–15751) describes the setpoint via `mPQsoll` and
diagnostic Grundeinstellung channel 22, not a measured rail-pressure actual. This item is
therefore **not present / unreachable with the available artifacts**, not an unverified guess.

---

## 4. Diagnostic message-ID table (verified content)

Active table: **file 0x72740** (codeblock 2); identical copy at **file 0x52740** (codeblock 3).
It ends before the VCDS diagnostic maps at file 0x730CC.

Unique message IDs in this table:

```
0x2300, 0x2301, 0x2310, 0x2311, 0x2313, 0x2331, 0x2350, 0x2351, 0x2353
```

Unique measurement message numbers: 0x0F00, 0x0F02, 0x0F03, 0x0F04, 0x0F05, 0x0F08, 0x0F09,
0x0F10, 0x0F11, 0x0F1F, 0x0F30, 0x0F32, 0x0F36, 0x0F40, 0x0F42, 0x0F65, 0x0F68, 0x0F70,
0x0F71, 0x0F74, 0x0F80, 0x0F83, 0x0F86, 0x0F8B, 0x0F94, 0x0FB7.

The table consists of repeated/related 5-measurement groups. The common prefix is `0x0F10`
(rpm), `0x0F80` (IQ), `0x0F08` (vehicle speed); the fourth and fifth entries vary, with
`0x0F86` (driver wish) and `0x0F65` (battery) common in many groups. Other groups include boost,
temperature, air-mass, digital-input, CAN-status, or speed-setpoint messages. Examples (verified
against PG6):

| Measurement | PG6 signal | PG6 display scale / unit |
|---:|---|---|
| 0x0F10 | `dzmNmit` rpm | 1 /min |
| 0x0F11 | `dzmNSEG` secondary rpm | 1 /min |
| 0x0F1F | `zmmSINKsyn` sync status | 1 (status) |
| 0x0F08 | `fgmFGAKT` vehicle speed | 0.1 km/h |
| 0x0F09 | `mrmFG_SOLL` speed setpoint | 0.1 km/h |
| 0x0F30 | `armM_List` air mass actual | 0.1 mg/Hub |
| 0x0F32 | `armM_Lsoll` air mass setpoint | 0.1 mg/Hub |
| 0x0F40 | `ldmP_Llin` boost actual | 1 hPa |
| 0x0F42 | `ldmP_Lsoll` boost target | 1 hPa |
| 0x0F65 | `anmUBATT` battery voltage | 20.372 mV |
| 0x0F68 | `anmADF` atmospheric pressure | 1 hPa |
| 0x0F70 / 0x0F71 | `dimDIGpre1` digital inputs | status |
| 0x0F74 | `camSTATUS0` CAN status | status |
| 0x0F80 | `mrmM_EAKT` current IQ | 0.01 mg/Hub |
| 0x0F83 | `mrmPWGfi` filtered pedal | 0.01 % |
| 0x0F86 | `mrmM_EWUNF` driver wish | 0.01 mg/Hub |
| 0x0F8B | `mrmM_EWUN` synchronized wish | 0.01 mg/Hub |
| 0x0F94 | `gsmGS_Pha` glow phase | status |
| 0x0FB7 | `khmNORAB` shutoff conditions | status |
| 0x0F00 / 0x0F03 | `anmWTF` coolant temperature | 0.1 K (PG6 display) |
| 0x0F02 / 0x0F05 | `anmKTF` fuel temperature | 0.1 K (PG6 display) |
| 0x0F04 | `anmLTF` air temperature | 0.1 K (PG6 display) |
| 0x0F36 | not present in the PG6 list | unmapped |

The dump also contains target/count records with count `0x0005` and target `0xC300`, five
0x0Fxx message numbers, and descriptor/return words such as `0x425D/0x0605`, `0x458E/0x1398`,
`0x4689/0x1649`, `0x4583/0x1387`, and `0x4C83/0x3131`; separators/headers `0xFFFF`/`0x0030`
occur in the table. The exact semantic decoding of the `0x23xx` message IDs (VAG group labels)
and of the descriptor words was not completed. The table's location, message IDs, measurement
lists, and PG6 signal mapping above are verified.

A full annotated word dump of the 0x72740 table is provided as
`CK360763_DIAG_TABLE.csv` in this directory. `0x23xx` and `0x0Fxx` words are annotated with the
PG6 symbol/scale/unit/description; all other table words are included unannotated.

---

## 5. Per-bank map locations

All addresses below are **file offsets** in the CK image. The active bank is codeblock 2;
codeblock 3 is the backup copy. Codeblock 1 is erased, so there is no cb1 map set and no launch
map at file 0x5C0BC.

| Map role | cb2 (active) | cb3 copy | Notes |
|---|---:|---:|---|
| Launch / launch control (`mrwADB_KF`) | **0x6C0BC** | **0x4C0BC** | Signature `10 27 10 27 10 27 10 27 00 07 00 08 00 09 00 0A`; signature occurs only at these two offsets in CK |
| Torque limiter | **0x6CF82** | **0x4CF82** | 370445 OLS labels the corresponding launch/torque family |
| N75 duty cycle | **0x76FCA** | **0x56FCA** | Axes at 0x76FB0/0x76F8C (cb2), 0x56FB0/0x56F8C (cb3) |
| SOI map set (10 maps) | first starts **0x78E48**, last (90 °C) starts **0x79E08**, last ends 0x79FC8 | first **0x58E48**, last starts **0x59E08**, last ends 0x59FC8 | 10 maps, each 0x1C0 bytes (448), 16×14; map temperatures -20,-10,0,10,30,50,60,70,80,90 °C at consecutive 0x1C0 offsets; shared axes 0x7852C/0x78508 (cb2), 0x5852C/0x58508 (cb3) |
| BIP SOI correction | 0x74376 | 0x54376 | |
| SOI limiter | 0x7B3D2 | 0x5B3D2 | |

Related engine maps (same convention):

| Map role | cb2 | cb3 | Notes |
|---|---:|---:|---|
| Boost target | 0x76CBE | 0x56CBE | 16×10 per CK definitions |
| Boost limit | 0x772B4 | 0x572B4 | 10×10 per CK definitions |
| IQ by MAP limiter | 0x6D7B4 | 0x4D7B4 | 16×10 per CK definitions |
| Smoke limiter | 0x6D0C2 | 0x4D0C2 | 16×13 per CK definitions |
| Drag/boost map 1 | 0x6D638 | 0x4D638 | 16×10 per CK definitions |
| Drag/boost map 2 | 0x71FAA | 0x51FAA | 16×10 per CK definitions |
| BIP basic line | 0x742E2 | 0x542E2 | |
| BIP temperature | 0x7442E | 0x5442E | |

The launch-map factor in the CK suite definitions is 0.01 mg; the 370445 OLS labels the
launch-map unit mg/Hub with conversion "quantity". Some CK suite definitions display
placeholder units for N75/boost/SOI maps; use the Bosch OLS/DAMOS scales in section 2/3 for
actual physical units.

The per-bank map **addresses** are verified structurally (active codeblock layout, CK map
definitions, launch signature match and 370445 OLS comparison). Live engine-task reads of these
maps could not be observed because the F81A task mains were not scheduled (section 6).

---

## 6. Engine-task runtime: what ran and the concrete blocker

F81A-class engine tasks in the active cb2 task table (file **0x704A4**, 83 × 12-byte records;
each record: w0, w1, main offset, tag, init offset, segment):

| Task | Init | Main |
|---:|---:|---:|
| 5 | 0xB4A6E | 0xB4B26 |
| 7 | 0xB365A | 0xB2FEA |
| 18 | 0xBE9AA | 0xBEB5A |
| 30 | 0x9F29C | 0x9F2FC |
| 31 (LDR) | 0xA07B8 | 0xA08B6 |
| 32 | 0xB0004 | 0xB033A |
| 33 | 0xBB6A8 | 0xBBFDE |
| 34 | 0xBDE86 | 0xBDF3E |
| 35 | 0xA0004 | 0xA0086 |
| 58 | 0xB17D6 | 0xB1820 |
| 64 | 0xA8190 | 0xA81C0 |

All 83 task **init** functions ran in the OS-task boot path. None of the F81A engine task
mains ran, and task0 (0x9C478) and task82 (0x936A0) mains also did not run.

A separate 19-entry table at file **0x70288** has the form `(0xC350, task-record offset, flags)`.
Its task-record offsets do not include the F81A task offsets
(0x4E0, 0x4F8, 0x57C, 0x60C, 0x618, 0x624, 0x630, 0x63C, 0x648, 0x75C, 0x7A4), consistent with
the F81A class not being in the individually contextualized task set. The exact scheduler
semantics of this table are not fully decoded.

Runtime tests performed in the simulator:

- App-main boot path and OS-task boot path both boot; app-main-plus-OS hybrid runs without reset.
- Forcing app-main `F70A=0`, `F70A=8`, and `F70A=0x10`, with and without `F70A` handlers at the
  app-main modules, never schedules the F81A/task0/task82 mains.
- The app main calls a CAPCOM pulse-test routine at **0x8891E** (CC21/CC30; expected first-to-third
  periods 0x3E–0x42 and 0x62–0x66). Synthetic CC21/CC30 captures make that test return (result
  word 0xC00C observed as 2) but do not enable the engine tasks. The F70A=0x10 modules are not
  the engine map path.
- Forcing the OS event masks at 0xFDF8/0xFDFA/0xFDFC or injecting T5/T6/ADC interrupt request
  flags causes resets (0x2D6) and does not schedule the engine tasks.
- Hijacking an existing task-main call to the LDR task main (0xA08B6) enters the engine path at
  0xA0914 but resets at 0x2D6 after about 16.5k instructions; a map-read watch (application-PC
  reads of the boost/N75/PID maps) observed no reads before that reset. The LDR task needs its
  own task context/stack (or the normal engine startup state).

Capture A (watchpoint pass, OS-task image ck_bootapp2, C167CR): after the 1M boot point, ran a
further 1M instructions with watches on the F81A class block, the F81A task-record fields in
flash, F81A task data, control task records, and the OS event masks, plus breakpoints at all 11
F81A task mains.

- No F81A main breakpoint hit.
- F81A task-table record reads: **0**. F81A task data `0xF700–0xF71F` reads: **0**.
- Control task records were read (task15/task0/task75/task79 record addresses were observed via
  ROM PCs 0x08D6/0x08EA/0x08EE/0x08F2; 3,169 accesses; event masks changed 9,341 times).
- The F81A class block `0xF81A` had 1,007 accesses; the first 40 logged were from application
  PCs (0x97Fxx/0xA7Axx/0xAE1xx), not the OS scheduler. The F892 block had 661,550 accesses,
  mostly from CAN-task code at 0xAFC6x. `0xE009–0xE00B` had 185 accesses from ADC/measurement
  code.
- Interpretation: the F81A class block behaves as shared task data, not as the scheduling gate.
  In the no-engine state the scheduler is not dispatching any F81A task record; the blocker is
  upstream in task activation/ready-list state, not in the class block contents. The next capture
  target is the scheduler's task slot/ready list and what registers the F81A tasks.

Capture artifacts: `C:\REA\captureA\captureA_summary.txt`, `captureA_events.txt`, and the 1M/2M
RAM snapshots in the same directory.

**Blocking condition:** the engine-task class is initialized but never becomes ready in the
reproduced state; the capture shows its task records are not being dispatched by the scheduler.
The required engine-running / startup event (crank/engine state, or the
application's normal engine-start indication) is not present in the boot image/simulator setup,
and forcing the abort/event masks destabilizes the OS. Consequently the live engine-task map
reads and engine-RAM writes needed for a dynamic validation pass could not be observed. This is
the concrete reason the objective's live-execution validation is blocked.

---

## 7. What is proven absent or left unresolved

- **Actual rail-pressure measurement:** no CK symbol, code reference, KAN parameter, or PG6
  diagnostic measurement message; only the setpoint/rail calibration constants in section 3.3
  exist. This is proven absent from the available CK/OLS/DAMOS/PG6 artifacts.
- **Live F81A engine-task execution:** not reached; see section 6. The requested values are
  verified from firmware code/OLS/Bosch, but engine-task map/RAM activity was not dynamically
  observed.
- **Per-temperature byte offsets inside the shared 0xE004 slot block:** the group/slot mapping
  and KAN channels (0 group, channels 2/3/4) are verified; the exact per-channel offsets were
  not isolated.
- **Exact semantic labels of the 0x23xx diagnostic message IDs** and the descriptor words in
  the 0x72740 table: the table, message IDs, measurement lists and PG6 signal mapping are
  verified; the group-label/descriptor semantics were not fully decoded.
- **Codeblock 1:** erased in this image; no map set or launch map exists at file 0x5C0BC.

---

## 8. Evidence files

- `ck_dis.txt` — CK flash disassembly used for the code references and map addresses.
- `_diagdecode.py` — diagnostic-table scan and PG6 annotation.
- `CK360763_DIAG_TABLE.csv` — full annotated word dump of the 0x72740 table.
- `C:\REA\captureA\` — Capture A watch logs, board JSON, and 1M/2M RAM snapshots.
- `RAM_MAP.md` — earlier working notes (rounds 1–12); the later verified CK values are in this
  report.
- `OLS_370445_NOTES.md` — launch/LLR reference and 370445 OLS comparison.
- `EDC15P_PG6_NOTES.md` / `edc15pg6.txt` — Bosch functional/message-number source.
- 370445 OLS: `EDC15P_370445_038906019LJ_0281011222.ols`; DAMOS source: `F41BM000.DAM` /
  `F40BM000.DAM`.
