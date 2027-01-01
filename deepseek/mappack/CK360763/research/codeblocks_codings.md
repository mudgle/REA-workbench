# CK 360763 — physical codeblocks, headers, boot selection, variant labels, checksums

Target image: `sources/ck360763.bin` (512 KiB). Convention: **file offset** into the image;
**CPU address = file offset + 0x80000**. Evidence is from the Ghidra exports, the full linear
disassembly `C:\REA\ck_dis.txt`, the mask ROM `C:\REA\irom_boot5.bin`, the CK-specific
catalogue `C:\REA\deepseek\catalogue\edc15p_maps.json` key `1037360763`, the CK definitions
`C:\REA\deepseek\suite\edc15defs.js`, and the prior verified report. Dynamic statements are
marked as from the prior simulator trace.

> **Integration note (lead):** the later `security_login.md` report confirms that CPU
> `0x91550` is an external-EEPROM signature check (EEPROM byte 0x4F == `0xD1`), not the flash
> checksum gate at `0x914D0`. The CK catalogue's four switch-map names do contain the word
> `manual`; the general CK `edc15defs` map titles do not. Either way, the `manual`/`4x4`
> labels are external definition metadata, not firmware fields. A later Ghidra pass seeded the
> boot-block code at file `0x7C000–0x7D1AF` (12 functions/entries); its role remains unresolved.

---

## 1. Physical layout

The image is the 512 KiB flash at CPU 0x80000–0xFFFFF. It is built from a boot/main region, three
0x10000 codeblock windows, and a final 0x4000 region:

| file range | CPU range | content | notes |
|---|---|---|---|
| 0x00000–0x13FFF | 0x80000–0x93FFF | boot/loader + app entry area | "boot region"; checksum boundary 0x14000 |
| 0x14000–0x4BFFF | 0x94000–0xCBFFF | main application code/data (OS tasks, CAN/UART/engine code) | checksum boundary 0x4C000 |
| **0x4C000–0x4FFFF** | 0xCC000–0xCFFFF | map/parameter half of **CK codeblock 3** | identical to 0x6C000–0x6FFFF |
| **0x50000–0x5BFFF** | 0xD0000–0xDBFFF | body/header of **CK codeblock 3** | 0xC000; DPP0 0x34 |
| **0x5C000–0x6BFFF** | 0xDC000–0xEBFFF | **CK codeblock 1** | **entirely 0xC3 (erased)**, incl. 0x60000 body |
| **0x6C000–0x6FFFF** | 0xEC000–0xEFFFF | map/parameter half of **CK codeblock 2** | identical to 0x4C000–0x4FFFF |
| **0x70000–0x7BFFF** | 0xF0000–0xFBFFF | body/header of **CK codeblock 2** | 0xC000; DPP0 0x3C; active boot bank |
| 0x7C000–0x7FFFF | 0xFC000–0xFFFFF | code/data **outside the three codeblock map windows** | disassembles as code (e.g. 0xFC000 `BSET 0xFDF6.3`, calls); `V4.1` at 0x7FF74 |

Verified byte facts:
* 0x5C000–0x6BFFF is **all `0xC3`** (65,536 bytes, one unique byte) → CK codeblock 1 is erased;
  the 0x60000 body, the 0x604A4 task table and the 0x60B80 checksum trailer are all erased.
* 0x4C000–0x4FFFF is byte-identical to 0x6C000–0x6FFFF (map/parameter data).
* The 0x50000 and 0x70000 bodies (0xC000 each) differ in only **14 bytes** (section 2.2), so the
  two populated codeblocks are near-duplicates and their maps are the same.
* The prior report's "tails" at 0x4C000/0x5C000/0x6C000 are the first 0x4000 of each codeblock
  window (map data); the 0x7C000 region is not a parameter tail for these map sets — it is code.

The 0x7C000–0x7FFFF region is not included in the three CK map windows and has no entry in the
CK map catalogue. Its role was not decoded; it contains code which accesses the event/task RAM
(0xE6xx, 0xF7xx–0xF8xx) and calls mask-ROM routines. It is a separate shared code area.

---

## 2. Headers, bank IDs, and the 14-byte difference

### 2.1 Body headers

Both populated bodies start with the same header:

```
file 0x50000 / 0x70000:  F9 67 FF FF FF FF FF FF  56 34 2E 31 ...
                          0x67F9                 "V4.1" at +8
```

The word **0x67F9** is the bank magic checked by the boot routine. `V4.1` also occurs at
0x13FC4 (boot region), 0x5BFCA, 0x7BFCA and 0x7FF74 (version/part strings).

The **firmware's own codeblock number** is stored as one byte at body offset **0x1B62**:

| bank | file address | byte | meaning |
|---|---|---:|---|
| CK codeblock 3 | **0x51B62** | **0x03** | codeblock 3 |
| CK codeblock 1 | 0x61B62 | 0xC3 | erased |
| CK codeblock 2 | **0x71B62** | **0x02** | codeblock 2 (active) |

This is the only field that directly proves the firmware's numbering of the two populated
banks. The rest of the CK catalogue's variant labels are external definition metadata.

### 2.2 All 14 differing bytes (0x50000 vs 0x70000 banks)

| cb3 file | cb2 file | cb3 | cb2 | comment |
|---|---:|---:|---:|---|
| 0x51B62 | 0x71B62 | 0x03 | 0x02 | codeblock ID |
| 0x52218 | 0x72218 | 0x1A | 0x43 | body data/code difference |
| 0x5221A–0x5221E | 0x7221A–0x7221E | CD 01 CD 02 B3 | 1E 02 13 03 F8 | 5-byte difference |
| 0x524A0–0x524A1 | 0x724A0–0x724A1 | 9A 29 | 34 33 | 2-byte difference |
| 0x533A4 | 0x733A4 | 0x45 | 0x43 | 1-byte difference |
| 0x5BFFC–0x5BFFF | 0x7BFFC–0x7BFFF | EF D4 E2 91 | 0D FD EE 5B | stored checksums |
| **total** | | | | **14 bytes** |

`codeblock_diffs.csv` is the machine-readable form. The body differences are not in any CK
map (no catalogue map covers 0x52218/0x524A0/0x533A4), so they are code/data differences, not
a drivetrain calibration switch.

---

## 3. Boot-bank selection and validation

All addresses in this section are CPU addresses (file = CPU − 0x80000).

### 3.1 Candidate-bank scan (0x92A26)

The boot calls `0x92A26` at 0x91440. In that routine (0x92B20–0x92B5A) there is a loop that
sets DPP0/1/2 to

```
(0x34,0x35,0x36)  -> file 0x50000 bank   (CK codeblock 3)
(0x38,0x39,0x3A)  -> file 0x60000 bank   (CK codeblock 1)
(0x3C,0x3D,0x3E)  -> file 0x70000 bank   (CK codeblock 2)
```

`r0` starts 0x34, is incremented by 4 and compared with 0x3C; for each candidate the code
loads `r4=0x67F9` and subtracts the word at logical address 0 (the candidate bank's first
word with the newly set DPP0), testing the 0x67F9 header magic. It also builds a small table in RAM in the
0xCA92–0xCAA8 region from the scan. Thus the boot **enumerates and header-validates all three banks**.
The final selection decision inside this routine (coding, checksum, or status) was not fully
decoded; the executed path has DPP0 = 0x3C.

### 3.2 The executed boot path

* At 0x910E0 the boot executes `MOV 0xFE00,#0x3C` (DPP0=0x3C) and at 0x910E4
  `MOV 0xFE02,#0x3D` (DPP1=0x3D) — the active window is **CPU 0xF0000 / file 0x70000**
  (CK codeblock 2). The prior simulator trace confirmed DPP0=0x3C at 0x914D0/0x91564 and
  through the app/task path.
* The boot then runs flash integrity checks (section 5) and the guard at **0x9152E/0x91550**:
  `EXTP #3C,#2; MOV R0,0B76h; CMP R0,0B78h; SUBC R0,#0D33Dh; JMPR cc_Z,0x91548`; the success
  path sets a flag and then executes the CK-verify check at **0x91550**
  (`47 F8 D1 00` = `CMPB RL4,#0xD1`). The exact algebraic meaning of the CMP/SUBC pair and of
  RL4's producer was not confirmed; the simulator used a guard patch here (file 0x11550).
* **0x91562** (`JMPR cc_EQ,0x915AA`): after subtracting the checksum seed at 0x9155A–0x9155E,
  a zero result branches to the OS setup at 0x915AA. Other paths go through the error/guard
  sequence and then to the application launch at 0x918FC.
* **0x915AA** (`boot_os_setup`) sets the initial OS RAM state (e.g. 0xC013/C010, 0xF908=0x8000,
  0xF90A=0x24, 0xC014/C002=0x8022, 0xC358/C595 from 0xF66F, 0xD2E4=8, 0xD2E6..0xD2EA=0) and
  executes `EINIT`; the prior trace showed it reaches the mask-ROM task scheduler and runs the
  83 task init functions.
* **0x918FC** (`boot_app_crc_launch`) checks for the `"ST W V"` magic at address 0/0x3FE0
  (FUN_091960), compares a 32-bit CRC with 0x4531/0x3550 and, on success, executes
  `JMPS 8,0x8020` → vector 0x88020 → `0x8864C` (app entry). This is the app-main path, not the
  OS-task fallback.

Net result: the **active boot bank is CK codeblock 2 (file 0x70000, DPP0=0x3C)**. The bank is
selected by the boot's DPP setup; the MAP/MAF and Left Foot Brake switches are identical in the
two banks and are not selectors.

### 3.3 What is a "codeblock" here

A CK codeblock is a 0x10000 window: 0x4000 of map/parameter data followed by a 0xC000 body.
CK codeblock 3 = 0x4C000–0x5BFFF, codeblock 1 = 0x5C000–0x6BFFF, codeblock 2 =
0x6C000–0x7BFFF. The suite/`mm_core` only names the 0xC000 body offsets (0x50000/0x60000/
0x70000) and calls the 0x4000 prefixes "tails"; both descriptions refer to the same physical
bytes.

---

## 4. Codeblock naming conflict and variant labels

### 4.1 CK-specific numbering (firmware + CK catalogue)

The CK catalogue `edc15p_maps.json` key `1037360763` (138 maps) assigns:

* **cb=3** to 67 maps at **0x4C636–0x5B3D2** (CK codeblock 3 window);
* **cb=2** to 67 maps at **0x6C636–0x7B3D2** (CK codeblock 2 window);
* four 1×1 switch maps with `cb=null` and explicit names:
  * `MAP/MAF switch (0 = MAF, 257/0x101 = MAP)codeblock 3, 4x4` at **0x51B4A**;
  * `Left Foot Brake Switch (1 = ON (default), O = OFF)codeblock 3, 4x4` at **0x51D74**;
  * `MAP/MAF switch ...codeblock 2, manual` at **0x71B4A**;
  * `Left Foot Brake Switch ...codeblock 2, manual` at **0x71D74**.

The firmware ID bytes at 0x51B62=0x03 and 0x71B62=0x02 independently confirm the codeblock
numbers 3 and 2 for those windows. The CK catalogue does not label any map `codeblock 1`;
0x60000 is erased, so codeblock 1's contents are unrecoverable from this image.

### 4.2 Conflict with the suite and the ExternalMapEditor reference pack

| physical window | CK catalogue / firmware | suite `mm_core.js` CODEBLOCKS | ExternalMapEditor reference pack (`Mappack work_multimap.json`) |
|---|---|---|---|
| 0x4C000–0x5BFFF | **codeblock 3, 4x4** (ID 0x03) | cb2 (DPP 0x34) | `[codeblock 2, manual]` |
| 0x5C000–0x6BFFF | **codeblock 1**, erased | cb3 (DPP 0x38) | `[codeblock 3, 4x4]` |
| 0x6C000–0x7BFFF | **codeblock 2, manual** (ID 0x02, active) | cb1 (DPP 0x3C) | `[codeblock 1]` (stock, no suffix) |

* Suite `mm_core.js` defines cb1=0x70000/DPP 0x3C, cb2=0x50000/DPP 0x34, cb3=0x60000/DPP 0x38
  (i.e. **suite cb1 = CK cb2, suite cb2 = CK cb3, suite cb3 = CK cb1**).
* The reference pack labels by the suite order and adds `manual` to the 0x4C000–0x5BFFF set
  and `4x4` to the erased 0x5C000–0x6BFFF set. This conflicts with the CK catalogue, which
  puts 4x4 on 0x4C000–0x5BFFF and manual on 0x6C000–0x7BFFF.
* The CK mappack build script (`tools/build_mappack.py`, BANKS) already carries the conflict:
  `cb3_4x4` is given `reference_codeblock=2, reference_variant="manual"` while its own variant
  is `"4x4"`; `cb2_manual` is given `reference_codeblock=1, reference_variant="manual"`;
  `cb1_erased` is given `reference_codeblock=3, reference_variant="4x4"`.

### 4.3 Can the variant labels be verified from the flash?

**Codeblock number: yes** (the ID bytes). **manual/4x4: no direct firmware field was found.**

* The two switch maps (the only CK maps whose names carry the explicit variant suffix) hold
  **identical values in both banks**:
  * 0x71B4A = 0x0000 and 0x51B4A = 0x0000 → MAF;
  * 0x71D74 = 0x0001 and 0x51D74 = 0x0001 → Left Foot Brake ON.
  They therefore do not encode the variant.
* The two populated codeblocks are near-identical (14 differing bytes, section 2.2), so the
  map/calibration content does not distinguish manual from 4x4 either.
* The CK definition file (`suite/edc15defs.js`, key 1037360763) itself names the 0x4xxxx/0x5xxxx
  boost maps `Boost map , 4x4] 0004D638/00051FAA ...` and the 0x6xxxx/0x7xxxx copies without the
  4x4 suffix. This is independent CK-definition support for "4x4 = 0x50000/cb3".
* The string `manual` does **not** occur in the CK definition names for key 1037360763. The
  "manual" label for the 0x70000 bank is therefore an external label assigned by the CK mappack
  build script (it is not the reference pack's label either — the reference pack calls the
  0x4C000–0x5BFFF window "manual"). It is not firmware-verified. "4x4" for cb3 has partial
  CK-definition support, but the actual switch values are identical and no drivetrain coding
  byte was located.
* Conclusion: treat the CK catalogue's **codeblock numbers** as firmware-verified identity.
  Treat "manual" on CK codeblock 2 as unverified metadata; "4x4" on CK codeblock 3 is supported
  only by the CK map definition titles. The multimap reference should not be used to relabel the
  CK banks.

The MAP/MAF and brake switch values are calibration data read by code (see task report):
MAP/MAF switch 0x71B4A read by task24_init/main; brake switch 0x71D74 read by task47_main;
SVBL Boost limiter 0x71B96 read by task56_main. No direct xref was found to the cb3 copies
because the Ghidra DPP context resolves the active bank only. (Other claimed xrefs — 0x71FAA
and 0x71D24, and the cb3/other-bank refs — were register-indirect DPP false positives and are
not used.)

---

## 5. Checksum / verify code

### 5.1 Rolling hash core (mask ROM 0x1584)

The boot calls the mask-ROM routine at CPU 0x1584. Its loop is the EDC15P rolling hash:

```
001584  XOR  R1,[R3+]
001586  ROL  R1,R6
001588  SUBC R6,[R3+]
00158A  XOR  R6,R1
00158C  CMP  R3,R0
00158E  JMPR cc_NC, 159E   ; exit when R3 >= R0
001590  SUBC R1,[R3+]
001592  ADD  R1,#0DAADh
001596  XOR  R6,[R3+]
001598  ROR  R6,R1
00159A  CMP  R3,R0
00159C  JMPR cc_C, 1584    ; loop
00159E  RETS
```

The boot loads the seeds **R1=0x8631, R6=0xEFCD** (e.g. 0x91506/0x9150A, 0x91434/0x91438)
and the final result is in R6:R1. The supplied suite implementation
(`deepseek/src/edc15p_checksum.py`) reproduces the stored CK values at the lower boundaries
byte-for-byte, which independently confirms that the suite's "same rolling hash over
[0x10000,end)" model matches this ROM routine.

### 5.2 Stored values and boundaries

The CK image uses the EDC15P V4.1 layout: 11 end boundaries
`0x14000, 0x4C000, 0x50000, 0x50B80, 0x5C000, 0x60000, 0x60B80, 0x6C000, 0x70000, 0x70B80, 0x7C000`
(RefSuite table; tag word at `end-6` = 0xE094, stored 32-bit value at `end-4`).
Machine-readable: `checksum_boundaries.csv`.

| end | stored at end-4 | tag at end-6 | suite hash over [0x10000,end) | result |
|---:|---|---|---|---|
| 0x14000 | 0x781EC336 | 0xE094 | 0x781EC336 | match |
| 0x4C000 | 0x7F11CD55 | 0xE094 | 0x7F11CD55 | match |
| 0x50000 | 0xC0265923 | 0xE094 | 0xC0265923 | match |
| 0x50B80 | 0x9206BCB9 | 0xE094 | 0x9206BCB9 | match |
| 0x5C000 | 0x91E2D4EF | 0xE094 | 0x91E2D4EF | match |
| 0x60000 | 0xC3C3C3C3 | 0xC3C3 | — | erased (codeblock 1) |
| 0x60B80 | 0xC3C3C3C3 | 0xC3C3 | — | erased (codeblock 1) |
| 0x6C000 | 0xC3C3C3C3 | 0xC3C3 | — | erased (codeblock 1) |
| 0x70000 | 0xC0265923 | 0xE094 | 0xC48E2A91 | **mismatch**; value equals 0x4FFFC |
| 0x70B80 | 0x9206BCB9 | 0xE094 | 0x426D2E61 | **mismatch**; value equals 0x50B7C |
| 0x7C000 | 0x5BEEFD0D | 0xE094 | 0x855BAA70 | **mismatch** |

Interpretation (verified facts):
* The RefSuite V41 `[0x10000,end)` model reproduces the CK stored values exactly for the
  lower five boundaries (0x14000–0x5C000).
* The 0x60000/0x60B80/0x6C000 trailers are erased because the whole codeblock-1 window
  (0x5C000–0x6BFFF) is erased.
* The 0x70000 and 0x70B80 trailers contain **copies** of the 0x50000/0x50B80 values, not
  hashes of the cumulative file up to those ends. The 0x7C000 trailer is also not the
  cumulative V41 hash. So the suite's simple cumulative model does **not** validate the active
  upper bank as-is, even though the file's trailer tag (0xE094) identifies the V41 layout.
* This is a real property of the image, not a parsing artifact: the codeblock-2 body is a
  near-copy of codeblock-3 with its own checksums (the 14-byte diff includes the two trailer
  values). Whether the CK boot accepts these as "copied/alternate" trailers or validates
  per-codeblock ranges is unresolved.

### 5.3 What the boot code verifies (static)

The boot code around 0x91434–0x91562 makes repeated ROM-0x1584 calls:

| call site | args / setup | region indicated |
|---|---|---|
| 0x91074 | r3=0, r0=0x8000, seeds 0, DPP0/1 = 0/1 | mask ROM 0x00000–0x07FFF; compared to words at 0x9000C/0x9000E |
| 0x91452 | DPP2 loop, r3=0x8000, r0=0xC000, seeds 0x8631/0xEFCD | with DPP2 = 0x24…0x32 → file 0x10000–0x4BFFF (the main app region) |
| 0x91476 | DPP0/1 = 0x20/0x21, r3=0, r0=0x8000, seed transformed | file 0x00000–0x07FFF (boot/vector area) |
| 0x9149E | DPP0/1 = 0x22/0x23, r3=0, r0=0x7FFE, seed transformed | file 0x08000–0x0FFFF |
| 0x914B8 | DPP0=0x3C, r3=0, r0=0xB80 | file 0x70000–0x70B7F (active codeblock-2 header) |
| 0x914C4 | after restoring DPP0, r3=0, r0=0xB80 | second 0xB80 window; DPP0 at this point comes from the scxt save at 0x914AE |
| 0x91512 / 0x91522 | r0=0xBFFE, seeds 0x8631/0xEFCD, DPP2 ±3 | further DPP2-window regions in `boot_flash_crc` |

At the end, 0x9155A–0x9155E subtract 0x8631/0xEFCD from r1/r6 and 0x91562 branches to
0x915AA when the result is zero. This proves the boot compares the accumulated checksum
against the 0xEFCD8631 seed state and uses the same rolling-hash core. The **exact** mapping of
every call to a [start,end) region is not fully decoded because it depends on the runtime DPP
values; the table above uses the disassembly's DPP setup and the prior trace's DPP snapshot
(DPP0=0x3C, DPP1=0x3D, DPP2=0x24 at 0x914D0). This is a static inference, not a dynamic
per-call confirmation.

## 6. Unresolved

* The boot's exact per-region checksum decomposition (which bytes are covered by each call and
  whether the 0x70000/0x70B80 copied trailers are validated by a separate per-bank scheme).
* The final result of the 0x92A26 candidate-bank selection and the criteria that pick a bank
  (the executed path fixes DPP0=0x3C, but the routine scans all three).
* Meaning of the 0x9152E CMP/SUBC guard and RL4 at 0x91550 (simulation used patches here).
* Role of the 0x7C000–0x7FFFF region.
* The true manual/4x4 association: CK definitions support 4x4 on 0x4C000–0x5BFFF, but the
  "manual" label and the reference pack's reversed association are not firmware-verifiable.
* Any drivetrain/drivetrain-coding field in the flash: none located; the only variant-like
  switches store 0 (MAF) and 1 (brake ON) in both banks.

## 7. Artifacts

* `checksum_boundaries.csv` — boundaries, stored values, tags, suite hashes, match flags.
* `codeblock_diffs.csv` — all 14 differing bytes.
* `tasks_table.csv`, `tasks_schedule_70288.csv` — task table / schedule.
* `verify_suite_checksums.py`, `checksum_ranges.py`, `diff_banks.py`, `scan_ptrs.py`,
  `scan_diag_ptrs.py`, `scan_rom.py`, `make_ck_aids.py`.
* Raw disassembly: `C:\REA\ck_dis.txt` and Ghidra exports.
