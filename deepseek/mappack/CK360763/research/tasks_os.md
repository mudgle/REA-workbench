# CK 360763 (EDC15P, 512 KiB) — task table, OS structure, diagnostic-table path

Target image: `sources/ck360763.bin` (512 KiB, file view).
Convention: **file offset** is the offset in the 512 KiB image; **CPU address = file offset + 0x80000**

> **Integration note (lead):** the codeblock numbers 2 and 3 are firmware-verified by the ID
> bytes at file 0x71B62 (2) and 0x51B62 (3). The `manual`/`4x4` labels used in task-table
> headings are CK catalogue metadata, not firmware fields; the two populated banks are
> near-identical and no drivetrain coding byte was found.
(the flash is mapped at CPU `0x80000–0xFFFFF`). Ghidra project `CK_FULL`, program `ck360763.bin`,
C166:LE:16, analysed read-only via the provided exports plus the existing mask-ROM dump
`C:\REA\irom_boot5.bin` and prior simulator evidence. Secondary evidence is marked as such.

Method: parsed both task tables and the 0x70288 schedule directly from the image; resolved the
record layout from the mask-ROM task-switch code and the recorded simulator watch log
(`C:\REA\captureA`); classified tasks from the Ghidra disassembly, call graph and memory-region
references; searched flash, task code and mask ROM for task-table / diagnostic-table access paths;
checked every claimed map-data xref through its pointer chain in raw bytes.

---

## 1. Task table

### 1.1 Location and shape

| | CK codeblock 2 (manual, active) | CK codeblock 3 (4x4) | CK codeblock 1 |
|---|---|---|---|
| file offset | **0x704A4** | **0x504A4** | 0x604A4 (erased) |
| CPU address | **0xF04A4** | **0xD04A4** | 0xE04A4 |
| size | 83 × 12 = 996 bytes (0x3E4) | identical | all `0xC3` |

Both populated task tables are **bit-identical in all six words of all 83 records** (verified).
The 0x60000/0x604A4 copy is erased with the whole codeblock-1 window.

### 1.2 Record layout (verified)

From the mask-ROM task-switch routine (`irom_boot5.bin`, CPU `0x008C6–0x008F2`):

```
008C6  MOV R3,[R2+#0x4E]
008CA  MOV R3,[R3]                 ; R3 = pointer to the task context record
008D6  MOV STKOV,[R3]              ; +0
...
008EA  MOV R0,[R3+]                ; +2
008EE  MOV R1,[R3+]                ; +4
008F2  MOV CP,[R3]                 ; +6
```

The watch log `captureA_events.txt` observed exactly these reads against the task records
(e.g. task15 = 0xF0558/0xF055A/0xF055C/0xF055E, task0 = 0xF04A4/0xF04A6), i.e. the mask ROM
loads words +0,+2,+4,+6 into STKOV, R0, R1 and CP. The table therefore is a **saved task
context plus entry fields**:

| word | offset | prior name | meaning supported by evidence |
|---|---:|---|---|
| 0 | +0 | w0 | task stack limit (loaded into STKOV) |
| 1 | +2 | w1 | task R0 context / status word |
| 2 | +4 | main | main entry offset; `(seg<<16)|main` is executable code for 81/83 tasks |
| 3 | +6 | tag | task CP (context pointer); groups tasks (0xF81A = engine class) |
| 4 | +8 | init | init entry offset; `(seg<<16)|init` is executable code for 83/83 tasks |
| 5 | +10 | seg | 8-bit segment (0x08–0x0C), high byte of the entry address |

The exact instruction that turns the restored R1 (`main`) into the task PC was not decoded;
what is proven is the address arithmetic `(seg<<16)|main` / `(seg<<16)|init`, because it lands
on the `taskNN_main`/`taskNN_init` functions for essentially all records, and the init and main
functions are distinct, valid code.

### 1.3 Function seeding / anomalies

SeedCK created `taskNN_main`/`taskNN_init` for **81/83 mains and 83/83 inits**.
Two records are exceptional and are not missing-data errors:

* **task19** — `task19_main = 0xAF09E` lies **inside `task15_main`** (`0xAEE56–0xAF782`), so
  Ghidra already had a function covering it and did not create a separate one. It is a real
  code entry; treat it as an alternate entry point into task15_main's code. `task19_init`
  (`0xAFF7A`) is a normal seeded function.
* **task60** — `task60_main = 0xCE5E6` maps to **file 0x4E5E6**, which is inside the erased
  codeblock-3 window (bytes `C3 C3 …`). There is no main code at that address. `task60_init`
  (`0xC0002`) is a valid seeded function. This task has an init but an **unpopulated main** in
  this build (or a main pointer that is deliberately dead).

The 11 F81A "engine" records are indices 5, 7, 18, 30, 31, 32, 33, 34, 35, 58, 64
(`tag = 0xF81A`); this agrees with the prior verified extraction.

### 1.4 Full table (active bank; backup bank identical)

`main`/`init` are CPU addresses. Seed names are `taskNN_main`/`taskNN_init` unless noted.
A machine-readable version, including file offsets, seed names, bank-identity flag and
role/evidence columns, is `tasks_table.csv`.

| # | w0 | w1 | main (CPU) | init (CPU) | tag | seg | role / note |
|---:|---|---|---|---|---|---:|---|
| 0 | 0xF77E | 0xD80A | 0x9C478 | 0x92E8E | 0xF892 | 9 | main 0x9C478 is 12 bytes; role unresolved |
| 1 | 0xF734 | 0xF009 | 0x97FD4 | 0x97FBA | 0xF850 | 9 | unclassified |
| 2 | 0xF752 | 0xC009 | 0x926C0 | 0x92002 | 0xF85E | 9 | unclassified |
| 3 | 0xF7AC | 0xD80A | 0xA1550 | 0xA13DE | 0xF892 | 10 | unclassified |
| 4 | 0xF75C | 0xC00B | 0xBC74A | 0xBC3D6 | 0xF85E | 11 | unclassified |
| 5 | 0xF708 | 0xE00B | 0xB4B26 | 0xB4A6E | 0xF81A | 11 | engine (tag F81A) |
| 6 | 0xF6D2 | 0x800B | 0xA20CC | 0xAFD42 | 0xF804 | 10 | ADC fast-fill/sensor scan (init 0xAFD42 includes 0xAFD46 ADC setup) |
| 7 | 0xF708 | 0xE00B | 0xB2FEA | 0xB365A | 0xF81A | 11 | engine (tag F81A) |
| 8 | 0xF75A | 0xC00B | 0xB245E | 0xB3416 | 0xF85E | 11 | unclassified |
| 9 | 0xF7A0 | 0xD80B | 0xB3A24 | 0xB36E4 | 0xF892 | 11 | unclassified |
| 10 | 0xF764 | 0xC00B | 0xB5AD6 | 0xB5290 | 0xF85E | 11 | unclassified |
| 11 | 0xF766 | 0xC00B | 0xB1170 | 0xB0FE2 | 0xF85E | 11 | unclassified |
| 12 | 0xF75A | 0xC00B | 0xB8204 | 0xB63E2 | 0xF85E | 11 | unclassified |
| 13 | 0xF7A8 | 0xD80B | 0xBA714 | 0xBA69C | 0xF892 | 11 | unclassified |
| 14 | 0xF766 | 0xC00A | 0xAF782 | 0xAF71C | 0xF85E | 10 | unclassified |
| 15 | 0xF6AC | 0xA00A | 0xAEE56 | 0xAEBDE | 0xF8C6 | 10 | unclassified |
| 16 | 0xF762 | 0xC009 | 0x90A92 | 0x90900 | 0xF85E | 9 | flag/event task (calls FUN_090934/FUN_0909A2); role unconfirmed |
| 17 | 0xF6BE | 0xB00B | 0xBF3EE | 0xBF314 | 0xF7E4 | 11 | unclassified |
| 18 | 0xF70C | 0xE00B | 0xBEB5A | 0xBE9AA | 0xF81A | 11 | engine (tag F81A) |
| 19 | 0xF698 | 0x500B | 0xAF09E | 0xAFF7A | 0xF7D8 | 10 | **main entry 0xAF09E lies inside task15_main (alternate entry)** |
| 20 | 0xF75A | 0xC009 | 0x9FB78 | 0x9F9A8 | 0xF85E | 9 | unclassified |
| 21 | 0xF72C | 0xF00A | 0xAE1D4 | 0xAE182 | 0xF850 | 10 | unclassified |
| 22 | 0xF732 | 0xF00A | 0xAEA00 | 0xAE9BA | 0xF850 | 10 | unclassified |
| 23 | 0xF75E | 0xC009 | 0x974DC | 0x973E2 | 0xF85E | 9 | unclassified |
| 24 | 0xF75C | 0xC009 | 0x95A2A | 0x95800 | 0xF85E | 9 | reads MAP/MAF switch 0x71B4A (0x958D0 init, 0x95B6E main, pointer chain via 0xF1000) |
| 25 | 0xF760 | 0xC008 | 0x87638 | 0x875A6 | 0xF85E | 8 | unclassified |
| 26 | 0xF7A4 | 0xD809 | 0x96BE8 | 0x96B1E | 0xF892 | 9 | unclassified |
| 27 | 0xF75E | 0xC00B | 0xBDC4C | 0xBDC02 | 0xF85E | 11 | unclassified |
| 28 | 0xF760 | 0xC00B | 0xBC9B8 | 0xBC8FE | 0xF85E | 11 | unclassified |
| 29 | 0xF764 | 0xC00B | 0xBB062 | 0xBAAD8 | 0xF85E | 11 | unclassified |
| 30 | 0xF704 | 0xE009 | 0x9F2FC | 0x9F29C | 0xF81A | 9 | engine (tag F81A) |
| 31 | 0xF700 | 0xE00A | 0xA08B6 | 0xA07B8 | 0xF81A | 10 | engine LDR (tag F81A; prior verified) |
| 32 | 0xF712 | 0xE00B | 0xB033A | 0xB0004 | 0xF81A | 11 | engine (tag F81A) |
| 33 | 0xF704 | 0xE00B | 0xBBFDE | 0xBB6A8 | 0xF81A | 11 | engine (tag F81A) |
| 34 | 0xF712 | 0xE00B | 0xBDF3E | 0xBDE86 | 0xF81A | 11 | engine (tag F81A) |
| 35 | 0xF70C | 0xE00A | 0xA0086 | 0xA0004 | 0xF81A | 10 | engine (tag F81A) |
| 36 | 0xF766 | 0xC008 | 0x84A4A | 0x84004 | 0xF85E | 8 | unclassified |
| 37 | 0xF75E | 0xC009 | 0x981C6 | 0x98006 | 0xF85E | 9 | unclassified |
| 38 | 0xF764 | 0xC00A | 0xAD2CA | 0xACECA | 0xF85E | 10 | CAN message helper caller (calls 0xB51D8 -> 0x82084) |
| 39 | 0xF75C | 0xC009 | 0x9426C | 0x940AA | 0xF85E | 9 | unclassified |
| 40 | 0xF766 | 0xC009 | 0x99D24 | 0x99C48 | 0xF85E | 9 | unclassified |
| 41 | 0xF754 | 0xC009 | 0x9A758 | 0x9A402 | 0xF85E | 9 | unclassified |
| 42 | 0xF754 | 0xC008 | 0x86D4A | 0x86CA2 | 0xF85E | 8 | unclassified |
| 43 | 0xF74C | 0xC009 | 0x9EAC0 | 0x9E9D8 | 0xF85E | 9 | unclassified |
| 44 | 0xF6C6 | 0xB00A | 0xAF8F2 | 0xAF850 | 0xF7E4 | 10 | unclassified |
| 45 | 0xF7A8 | 0xD809 | 0x9989A | 0x99844 | 0xF892 | 9 | unclassified |
| 46 | 0xF768 | 0xC009 | 0x99752 | 0x9970C | 0xF85E | 9 | unclassified |
| 47 | 0xF75A | 0xC009 | 0x9CFB6 | 0x9CD46 | 0xF85E | 9 | reads Left Foot Brake switch 0x71D74 (0x9E108, pointer chain via 0xF1220) |
| 48 | 0xF7AE | 0xD808 | 0x87434 | 0x873EE | 0xF892 | 8 | unclassified |
| 49 | 0xF7AE | 0xD80A | 0xAE43E | 0xAE2E4 | 0xF892 | 10 | unclassified |
| 50 | 0xF7A6 | 0xD80A | 0xA1D2C | 0xA1CD6 | 0xF892 | 10 | unclassified |
| 51 | 0xF768 | 0xC009 | 0x97CDE | 0x97C90 | 0xF85E | 9 | unclassified |
| 52 | 0xF75E | 0xC008 | 0x80756 | 0x806EC | 0xF85E | 8 | unclassified |
| 53 | 0xF75A | 0xC008 | 0x81AE0 | 0x81A86 | 0xF85E | 8 | unclassified |
| 54 | 0xF754 | 0xC008 | 0x80C92 | 0x80B46 | 0xF85E | 8 | unclassified |
| 55 | 0xF760 | 0xC008 | 0x82D1A | 0x82CBC | 0xF85E | 8 | unclassified |
| 56 | 0xF75A | 0xC008 | 0x83D94 | 0x83D4E | 0xF85E | 8 | reads SVBL Boost limiter 0x71B96 (0x83FC8/0x83FD2, pointer chain via 0xF1122) |
| 57 | 0xF754 | 0xC008 | 0x83182 | 0x830CE | 0xF85E | 8 | unclassified |
| 58 | 0xF70A | 0xE00B | 0xB1820 | 0xB17D6 | 0xF81A | 11 | engine (tag F81A) |
| 59 | 0xF6D6 | 0x800A | 0xA84AA | 0xA839A | 0xF804 | 10 | USART/KWP serial driver (S0CON 0xFFB0, S0BG 0xFEB4, S0TBUF 0xFEB0, S0RBUF 0xFEB2) |
| 60 | 0xF746 | 0xC00B | 0xCE5E6 | 0xC0002 | 0xF85E | 12 | **main 0xCE5E6 points to erased flash (0xC3); init valid** |
| 61 | 0xF750 | 0xC00A | 0xAC30C | 0xAA014 | 0xF85E | 10 | unclassified |
| 62 | 0xF75A | 0xC00A | 0xA746A | 0xA605A | 0xF85E | 10 | CAN message helper caller (calls 0xB51D8 -> 0x82084) |
| 63 | 0xF75C | 0xC00A | 0xA5D4E | 0xA50A6 | 0xF85E | 10 | unclassified |
| 64 | 0xF714 | 0xE00A | 0xA81C0 | 0xA8190 | 0xF81A | 10 | engine (tag F81A); main uses USART S0TBUF/S0RBUF |
| 65 | 0xF732 | 0xF00A | 0xA79F6 | 0xA798C | 0xF850 | 10 | unclassified |
| 66 | 0xF7A4 | 0xD80A | 0xA2B68 | 0xA295A | 0xF892 | 10 | unclassified |
| 67 | 0xF7A6 | 0xD80A | 0xA487C | 0xA480E | 0xF892 | 10 | unclassified |
| 68 | 0xF760 | 0xC00B | 0xB6126 | 0xB609C | 0xF85E | 11 | unclassified |
| 69 | 0xF764 | 0xC008 | 0x829E2 | 0x828A0 | 0xF85E | 8 | CAN register/driver layer (calls 0x8200E..0x820D8; CAN SFR 0xEF00) |
| 70 | 0xF6D2 | 0x8008 | 0x82BB6 | 0x82B98 | 0xF804 | 8 | CAN message helper user (main calls 0x82132/0x8213C) |
| 71 | 0xF764 | 0xC008 | 0x8263E | 0x8218C | 0xF85E | 8 | CAN message transmit (main calls FUN_0825A2; FUN_0825A2 calls 0x820EA/0x82084) |
| 72 | 0xF7A4 | 0xD80A | 0xA3A90 | 0xA3950 | 0xF892 | 10 | unclassified |
| 73 | 0xF7A4 | 0xD809 | 0x9670C | 0x966A6 | 0xF892 | 9 | unclassified |
| 74 | 0xF7B2 | 0xD80A | 0xA780E | 0xA77C8 | 0xF892 | 10 | unclassified |
| 75 | 0xF7AE | 0xD80A | 0xAFA0E | 0xAF9C0 | 0xF892 | 10 | unclassified |
| 76 | 0xF7A4 | 0xD80A | 0xA2538 | 0xA24F2 | 0xF892 | 10 | unclassified |
| 77 | 0xF7A4 | 0xD809 | 0x97F0A | 0x97EC4 | 0xF892 | 9 | unclassified |
| 78 | 0xF7B2 | 0xD80B | 0xBC7D2 | 0xBC784 | 0xF892 | 11 | unclassified |
| 79 | 0xF7AE | 0xD80A | 0xAE7C4 | 0xAE77E | 0xF892 | 10 | unclassified |
| 80 | 0xF766 | 0xC00A | 0xAE69C | 0xAE67A | 0xF85E | 10 | unclassified |
| 81 | 0xF6BE | 0xB00C | 0xC4D66 | 0xC4218 | 0xF7E4 | 12 | unclassified |
| 82 | 0xF6E8 | 0x9009 | 0x936A0 | 0x919C0 | 0xF80C | 9 | init/main; calls mask-ROM 0x066E and 0x2FAA; role unresolved |

### 1.5 Roles verified from code

**Engine class (tag 0xF81A)** — tasks 5, 7, 18, 30, 31, 32, 33, 34, 35, 58, 64.
This is the F81A engine class reported previously; task 31 is the LDR engine task.
New observation: **task64_main (0xA81C0) reads/writes USART registers S0TBUF/S0RBUF**; it is the
only F81A task with direct serial-SFR references (3 refs). That is a plausible engine-to-KWP
measurement path, but a link to the diagnostic table is **not** proven.

**CAN** — low-level CAN register access is confined to functions 0x8200E–0x820E9, which are the
only functions referencing the C167 CAN block `0xEF00–0xEFFF` (8 references, 6 functions).
Task roles:
* **task69** — `task69_init` (0x828A0) calls 0x8200E/0x82044; `task69_main` (0x829E2) calls
  0x820C6; both call `FUN_08296C`, which calls 0x8200E/0x8206E/0x82084/0x820BC. These are the
  CAN register/driver layer (the only functions touching the CAN block 0xEF00).
* **task71** — `task71_main` (0x8263E) calls `FUN_0825A2` 13 times; `FUN_0825A2` calls
  0x820EA (→ CAN) and 0x82084. CAN message/transmit path.
* **task70** — `task70_main` (0x82BB6) calls 0x82132/0x8213C, both of which call 0x82084 (CAN).
* **task38** and **task62** — both call `FUN_0B51D8` (0xAD354/0xAD3AA/0xAD51E in task38_main;
  0xA761E/0xA76CA in task62_main); `FUN_0B51D8` calls 0x82084 (CAN).
* `FUN_0A703A` and `FUN_0ACF2E` also call 0xB51D8; they are not task mains.

**USART / KWP serial** — **task59** (`task59_init` 0xA839A, `task59_main` 0xA84AA) is the serial
task: it references USART SFRs **S0CON 0xFFB0, S0BG 0xFEB4, S0TBUF 0xFEB0, S0RBUF 0xFEB2**
(84 refs in main, 4 in init), while host-port bits are P2/P3 (0xFFC0/0xFFC2, 0xFFC4/0xFFC6).
No task other than task59 (and task64's use of S0TBUF/S0RBUF) has direct USART SFR access in the
analysed code. The KWP service parser/dispatcher was not isolated inside task59 in this pass.

**ADC** — **task6** (init 0xAFD42, main 0xA20CC): the previously verified fast-ADC fill routine
starts at 0xAFD46, immediately inside task6_init; the ADC scan loop (0xB218C) and descriptor
resolver (0xB1FA4) belong to this sensor chain (prior verified extraction). No other task has a
verified ADC role. task15 and task59 have ESFR/ADC/XRAM reference clusters but their semantics
were not resolved.

**Diagnostic table / DTC** — see section 3. No flash task is verified to reference the
diagnostic table; no DTC table or DTC strings were identified in the 512 KiB flash. Fault
storage is expected in the separate external EEPROM (VAGSuite EEPROM model), not in this flash.

**Mask-ROM service users** — task82_main calls mask-ROM functions 0x066E (7 call sites) and
0x2FAA (4 call sites); task64_main calls 0x380C; task16 and task24/task47 call several mask-ROM
helpers (0x0CB2/0x0CDC/0x0D08/0x0D5A/0x0E20/0x10F2/0x1126 etc.). The semantics of these mask-ROM
helpers were not decoded.

Confidence: the F81A grouping, CAN low-level functions, task59 USART, task6 ADC and the
map-switch reads are high confidence (instruction-level evidence). "Unclassified" does not mean
no role; it means no code-level role was verified in this pass.

---

## 2. Period / activation schedule at 0x70288–0x704A3

Immediately before the task table the active bank contains a schedule of 16-bit triples
`(period, task-record-offset, flags)`. A record offset is relative to the task table start
0x4A4, so `task_index = (offset-0x4A4)/12`. Confirmed groups:

* **0x70288 – 0x702F9: 19 entries, all period 0xC350**, task indices
  `{0,9,13,3,66,67,49,48,50,72,45,73,74,75,26,76,77,78,79}`; flags 0 except task79 = 0xFF88.
  (This is the "19-entry table" of the prior report; it does not contain the F81A tasks.)
* **0x702FC – 0x703EB: 40 entries** with mixed periods (0x0ABE, 0x2710, 0x1388, 0x1D4C, …).
* **0x703EE – 0x70405: 4 entries, period 0x1388** (tasks 1, 65, 21, 22; last flags 0xFFE8).
* **0x70408 – 0x70449: the 11 F81A engine tasks**, one entry each:
  task5 (0xBB8), task7 (0x5DC), task30 (0x6D6), task31 (0x2710), task32 (0x6D6),
  task33 (0x6D6), task34 (0x6D6), task35 (0x6D6), task58 (0x2710), task18 (0xBB8),
  task64 (0xBB8, flags 0xFFBE).
* Further entries continue through 0x70499 (tasks 82, 59, 6, 70, 81, 44, 17, 15, etc.).

**Correction to the prior report:** the F81A engine tasks *are* present in the schedule region;
they are just in a later group (0x70408), not in the first 19-entry group. The earlier statement
"the 19-entry table ... does not include the F81A task offsets" is true only of that first group.

The schedule's exact semantics (period units, the meaning of the 0xFFxx flags, and how the
unidentified 2-byte separator/header words split the groups) are not fully decoded. The
machine-readable list of the verified groups is `tasks_schedule_70288.csv`. The mask ROM's
watch log also shows it uses the event masks 0xFDF8/0xFDFA/0xFDFC and RAM task descriptors.

---

## 3. Diagnostic table 0x23xx / 0x0Fxx — access path (negative result)

### 3.1 What is proven to exist

* Active table: **file 0x72740 (CPU 0xF2740)**, backup **file 0x52740 (CPU 0xD2740)**;
  both inside codeblock 2 / 3. It is a data table of `0x23xx` message IDs and `0x0Fxx`
  measurement numbers; full annotated dump: `..\docs\CK360763_DIAG_TABLE.csv`.
* Confirmed direct references in flash code to the table start: **none**. Searches of the full
  linear disassembly for every DPP-window form of the address
  (`0x2740`, `0x6740`, `0xA740`, `0xE740`) found no memory operand to the table.
* Searches of the raw image and mask ROM for pointers to the table start
  (`0x000F2740`/24-bit `0F2740`, or 16-bit `0x2740`) found no pointer. The only 16-bit
  `0x2740` occurrence in the image is the instruction `cmp r2,r7` at file 0x99E6 — not a pointer.
* Searches of the mask ROM for the same table-address forms found none. The mask ROM has no
  direct reference to the table either.

### 3.2 Ghidra references inside the table range are false positives

`references.csv` contains 445 references whose target falls in 0xF2740–0xF30C0, all of the form
`MOV [Rx],…` / `MOV Rx,[R4+#…]`. Every one is a register-indirect access, not an immediate.
They arise because Ghidra resolves register-indirect bases with DPP0=0x3C regardless of the
base's true window. Two concrete examples:

* `08089C  mov [r4],0xc3ae` with `r4 = #0xE916` is reported as a write to 0xF2916; the real
  effective address is 0x0E916 (DPP3=3), i.e. RAM, not flash.
* `0958D0  movb RL5,[r4+#0x1C]` with `r4 = [0xF1000] = 0x1B2E` is a real read of 0xF1B4A.
  The same instruction shape is therefore trustworthy only when the resolved 16-bit base lies
  in the DPP0 window (0x0000–0x3FFF).

No reference to the diagnostic table survives that base-register test. This is the same
artifact that produced the false map-data xrefs (0x71FAA, 0x71D24) reported to the lead.

### 3.3 What this means

* The table definitely exists in the flash and is part of the CK codeblock-2/3 data.
* No code in the supplied 512 KiB flash and no code in the supplied mask ROM dump
  (`irom_boot5.bin`) has a verified direct or pointer-slot link to it. It is therefore
  **unresolved** whether the ECU's own diagnostic service reads it, or whether it is consumed by
  an off-image/mask-ROM service, a boot loader, or tool metadata. We can state only that the
  table's location/content is verified; the consumer is not.
* The USART/KWP-capable task is task59 (S0CON/S0TBUF/S0RBUF/S0BG) and task64 (an engine task)
  also touches S0TBUF/S0RBUF, but **neither is proven to read the 0x23xx/0x0Fxx table**.
  Likewise no DTC table in flash was identified.
* The prior runtime trace established the mask ROM dispatches flash tasks, but it never
  observed any read of the diagnostic table (the watch sets did not include it). This is a
  concrete gap, not evidence of use.

Confidence: high confidence in the negative flash/ROM search and in the Ghidra false-positive
diagnosis; the actual consumer of the table remains unknown.

---

## 4. OS structure — verified summary

1. **Task table in flash, scheduler in mask ROM.** The 83×12 table at 0xF04A4 is read by the
   mask-ROM task-switch routine (0x008C6–0x008F2), which restores STKOV/R0/R1/CP from record
   words +0/+2/+4/+6. The watch log recorded ROM PCs 0x008D6/0x008EA/0x008EE/0x008F2 reading
   task records; no flash instruction references the table address.
2. **Event-driven dispatch.** The ROM reads event masks 0xFDF8/0xFDFC and manages per-task RAM
   descriptors; the flash schedule at 0x70288 supplies periods and per-task flags. Period/flag
   semantics are not fully decoded.
3. **Task entries.** `(seg<<16)|init` / `(seg<<16)|main`, with seg 8–0x0C, is the standard entry
   arithmetic. Segment 12 contains task60_init, task81_init/main. Task60 has no populated main.
4. **No flash task is verified to own the diagnostic table.** The diag table is plain data in
   the active/backup codeblock. KWP/USART is task59; CAN is tasks 69/70/71 (+38/62 helpers);
   engine is the 11 F81A tasks; ADC is task6.
5. **No DTC data table in flash was found.** DTCs are not in the 0x23xx/0x0Fxx table (that is
   a measurement/message table).

## 5. Unresolved / next steps

* The consumer of the diagnostic table (0x23xx/0x0Fxx): search other mask-ROM dumps or a
  different CK image in which the KWP handler is in flash; the current 32 KiB ROM dump has no
  link. A runtime watch on 0x72740–0x730CC during a service 0x21 request would resolve it.
* Semantics of the period/flags in 0x70288–0x704A3 and the group separators.
* Meaning of the 0xF7xx/0xF8xx context/tag values and the task class numbering beyond F81A.
* Role of the many unclassified tasks; several may be engine sub-functions, CAN edge tasks,
  or diagnostic helpers.
* Whether task60 is intentionally disabled or its main pointer is stale.
* Exact mask-ROM service helpers called by task82/task16/task82 etc.

## 6. Artifacts

* `tasks_table.csv` — all 83 records × both banks, addresses, seed names, identical flag,
  role/evidence.
* `tasks_raw.csv` — raw word dump of both banks + seed names.
* `tasks_schedule_70288.csv` — verified period/task-offset/flags triples.
* `codeblock_diffs.csv` — the 14 differing bytes between 0x50000 and 0x70000 banks.
* `checksum_boundaries.csv` — see `codeblocks_codings.md`.
* scripts: `parse_tasks.py`, `task_refs.py`, `make_aids.py`, `timer_tables.py`,
  `table19.py`, `scan_ptrs.py`, `scan_diag_ptrs.py`, `scan_rom.py`, `check_ptr_refs.py`.

## 7. Confidence / corrections

* High: task table location/shape, both-bank identity, 0x60000 erase, record-field use by the
  mask-ROM scheduler, F81A grouping, CAN/UART/ADC task identifications, MAP/MAF and brake-switch
  reads, F81A presence in the period schedule.
* High (negative): no flash/ROM direct reference or pointer to the diagnostic table;
  Ghidra's 445 table-range references are DPP artifacts.
* Medium: register roles w0/w1/main/tag as STKOV/R0/R1/CP (the ROM loads are certain; the
  higher-level semantic naming is inferred from the C166 register meaning).
* KWP/diagnostic service dispatch is **not** located.
