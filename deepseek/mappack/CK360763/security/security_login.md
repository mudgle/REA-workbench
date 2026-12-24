# CK 360763 (EDC15P, 512 KB) — security / login / immobiliser / EEPROM

Date: 2026-12-17
Target image: `sources\ck360763.bin` (512 KB, read-only; SHA-256 recorded at the end of this file).
Source of truth for code/data: the prior Ghidra program `ck360763.bin`
(`C:\REA\deepseek\ghidra_ck_full\CK_FULL`, copied read-only to
`research\ghidra_work\CK_FULL` for headless decompilation).
Prior context: `C:\REA\deepseek\docs\CK360763_VERIFIED_EXTRACTION.md`,
`CHECKSUM_TABLES.md`.

Conventions:

* **CPU address = flash file offset + 0x80000** (e.g. file `0x11550` = CPU `0x91550`).
* RAM/SFR addresses are 16-bit CPU data addresses.
* Near-pointer tables use the C166 DPP window. In the application tasks
  DPP0/DPP1/DPP2/DPP3 = `0x3C/0x3D/0x3E/0x03`, so a near pointer `0x2FBC`
  resolves to CPU `0xF2FBC` (file `0x72FBC`), and `0x138A` resolves to CPU
  `0xF138A` (file `0x7138A`).
* Confidence labels used below: **[V]** verified directly from the 512 KB image
  (instruction or bytes), **[I]** inference from that evidence, **[U]** unresolved /
  needs data outside this image.

---

## 1. Executive summary (verified findings)

1. **The real vehicle identity / immobiliser data is not in the 512 KB flash.**
   The flash boots by reading a **512-byte image from an external serial EEPROM**
   into RAM `0xC800–0xC9FF`. The code at CPU `0x91440` (`boot_entry` →
   `FUN_092a26`) performs this read. The decoded layout matches the VAGSuite
   external-EEPROM layout: key/coding at 0x131, VIN at 0x140, immobiliser byte at
   0x1B0, mileage at 0x1BF. The flash contains only placeholder ASCII
   (`V4.11234567890…`) and no real VIN. **[V]**

2. **`FUN_0902be` is not CCP, CAN or the on-chip UART.** It is a bit-banged
   serial-EEPROM byte-write function on C167 Port 2 (P2.8 data, P2.9 clock,
   0xFFC0/0xFFC2), with the EEPROM address in `r2` and the data byte in `r5`.
   `FUN_0902f2` is the companion read routine that reads a byte block into RAM.
   **[V]**

3. **The "immobiliser records" previously located at file `0x52FC4` / `0x72FC4`
   are not immobiliser state records.** They are fields at offset +8 of a
   16-bit timing/configuration block whose real start is CPU `0xF2FBC`
   (file `0x72FBC`; backup at CPU `0xD2FBC`, file `0x52FBC`). The bytes
   `70 17 70 17 30 75 08 00 2C 01 …` are the 16-bit fields
   `0x1770, 0x1770, 0x7530, 0x0008, 0x012C, …`; the byte called "state +9 = 0x01"
   is simply the high byte of the 16-bit timeout `0x012C` at structure+0x10.
   No code reads it as a byte or compares it with 0x01/0xFF, and the block has no
   writers. **[V]** The code reads it as timing values (e.g. elapsed-time
   comparisons at `0xA5E4C` and `0xA7562`). **[V]**

4. **The actual immobiliser state is an EEPROM byte.** EEPROM offset `0x1B0`
   (432, the VAGSuite immobiliser byte) is copied by the boot to RAM
   `0xCA14` → `0xC394` → `0xC2FC`. `task00_init` accepts `0x73` / `0x33` as
   "immobiliser present/active", uses `0x60` as the off value, and writes `0x53`
   if the VIN/key/coding consistency check fails. **[V]** The meaning
   `0x60=off, 0x73=on` also comes from the VAGSuite EEPROM documentation. **[I]**

5. **There is a real immobiliser code check in the flash, but it is not KWP
   service 0x27 and not a seed/key exchange.** In `task63` at CPU `0xA561E` a
   32-bit value built from four bytes of a received buffer (pointer at `0xDC14`)
   is compared with a 16-bit value `0xCE84`. `0xCE84` is computed at
   `0xA5570–0xA5584` from the EEPROM 16-bit code (`0xC13E` / `0xC3AA`) and two
   hard-coded constants (`0xA542`, and the word `0x4281` stored at CPU `0xF33E8`).
   On a match the code sets the immobiliser status to `0x73` (or `0xF3` if CPU
   `0xF101A` bit 0 is set; in CK it is 0), sets flags and invokes the message
   helper `0x96A12`.
   This is the only byte/word authentication comparison found in the image.
   **[V]** for the mechanics, **[I]** for calling it "immobiliser
   authentication/learning".

6. **No VIN, key/SKC, "login", or seed/key ASCII or obvious algorithm exists in
   the 512 KB flash.** A full printable-string scan and the Ghidra reference
   index found no `VIN`, `SKC`, `IMMO`, `LOGIN`, `SEED`, `KEY`, `SECURITY`, or
   VIN-prefix strings. The app's KWP-style service dispatcher
   `FUN_08a874` recognizes service IDs 0x1F–0x27 (and 0x70), but its service
   table at CPU `0x8A814` has a **zero entry for 0x27**; only 0x10, 0x11, 0x12,
   0x1C and 0x20 have descriptors. No 0x27 handler, seed/key compare, or
   4-digit login constant was found. **[V]**

7. **The site at CPU `0x91550` ("CK verify") is an external-EEPROM signature
   check, not the 512 KB checksum.** `cmpb RL4,#0xD1` compares the return byte
   of `FUN_092a26`, which is the EEPROM byte at buffer offset `0x4F`
   (`0xC84F`), with `0xD1`. The mask-ROM hash routine `0x1584` called before it
   uses only r0/r1/r3/r6 (simulator ROM) and leaves r4 unchanged. The real flash
   checksum gate is earlier at CPU `0x914D0` (32-bit hash equals the seed
   `0xEFCD8631`). **[V]**

8. **The image-layout rolling checksums match the VAGSuite layout at the five
   primary block ends** (0x14000, 0x4C000, 0x50000, 0x50B80, 0x5C000); the
   mirrored copies at 0x70000 / 0x70B80 repeat the 0x50000 / 0x50B80 values and
   do not match a recomputation over the full range. The 0x7C000 stored value
   also does not match. See section 5 and `checksum_layout.csv`. **[V]**

---

## 2. External EEPROM path (`FUN_0902be`, `FUN_0902f2`, `FUN_092a26`)

### 2.1 The boot read

```
0x91434  mov r1,#0x8631
0x91438  mov r6,#0xefcd
0x9143c  mov r3,#0xc000
0x91440  calla cc_UC,0x092a26      ; -> FUN_092a26 (boot EEPROM read/check)
```

`FUN_092a26` (file 0x12A26):
* reads the 512-byte EEPROM block into RAM `0xC800`:
  * `0x92A74 mov 0xfe0e,#0x8` (MDL = 8),
  * `0x92A7E mov r5,#0x200`,
  * `0x92A82 mov 0xfe0c,#0xc800` (MDH = 0xC800),
  * `0x92A86 calls 0x0902f2` (block read),
  * `0x92AA6` checks the last byte `0xC9FF`; if it is not `0xFF` it retries
    (the read is retried up to a small retry counter in `0xCAC0`).
* writes a byte back to the serial device:
  * `0x92AB2 mov r2,#0x1ff; 0x92AB6 calls 0x0902be` with `r5=0` → writes
    `0x00` to EEPROM address `0x1FF`;
  * `0x92AF0 mov r2,#0x3d; 0x92AF4 calls 0x0902be` → writes the running
    counter byte at `0xC83D` to EEPROM address `0x3D`.
* validates the three redundant 16-bit values/check bytes at buffer offsets
  0x40/0x50/0x60, computes internal flags, and returns with
  **`RL4 = [0xC84F]`** (`0x92E84 movb RL4,0xC84F; 0x92E8C ret`).
* it stores the incoming `r1/r6` (hash seed) in `0xCAD4/0xCAD2` and uses the
  boot-supplied ranges later; the call is made with the rolling-hash seed
  `0xEFCD:0x8631`.

`FUN_0902f2` (file 0x102F2) is the read-block entry; it sends the serial address
sequence and reads bytes with `FUN_090282` into the destination pointer carried
in MDH (`0x902AC/0x9032A`). `FUN_0902be` (file 0x102BE) is the byte-write
entry; it sends three 16-bit frames via `FUN_090222` → `FUN_090264` (bit-banged
P2.8/P2.9) and ends with `FUN_090246`. `r2` = 16-bit EEPROM address, `r5` =
data byte. **[V]**

Callers of `0x0902BE` (from the Ghidra reference index):

| caller | function | meaning |
|---|---|---|
| 0x92AB6 | FUN_092a26 (boot) | write 0x00 to EEPROM address 0x1FF |
| 0x92AF4 | FUN_092a26 (boot) | write retry counter to EEPROM address 0x3D |
| 0x92F92 | task00_init | write one byte into the EEPROM at descriptor address |
| 0x93610 | FUN_0935e8 | write one byte (repair of a redundant EEPROM field) |

`FUN_0935e8` (file 0x135E8) is the block-write helper: it stores the byte at
`[r7]` to `0xC800+r8`, then calls `0x0902BE` with `r2=r8`, `r5=byte`, looping over
`r9` bytes while incrementing `r7/r8`.

The same low-level bit timing is also implemented in the application I2C driver
at CPU `0x8B6xx` (file 0xB6xx): `0x8B620` idles P2.8/P2.9, `0x8B7C2` start,
`0x8B80C` stop, `0x8B856` write byte with ACK, `0x8B8DC` read byte. Those
functions use the standard I2C device addresses **0xA0/0xA1** and address field
`(arg+0x600)` with command bytes. This is the app-side EEPROM access path used by
the diagnostic service dispatcher (`FUN_08a874`); it is **separate** from the
boot `0x0902BE` driver, although both use P2.8/P2.9. The exact physical
device/part number and whether the two drivers address the same chip is not
encoded in the flash. **[V]** for the driver instructions, **[U]** for the
physical device identity.

### 2.2 EEPROM field map read by the flash

The 512-byte EEPROM image is copied to `0xC800+i`. Field offsets below are
EEPROM offsets; RAM column is the copy (`0xC800+offset`).

| EEPROM offset | size | RAM copy | first code use | role |
|---:|---:|---:|---|---|
| 0x04F (79) | 1 | 0xC84F | 0x91550, 0x93540 | signature byte; compared with 0xD1 |
| 0x12E (302) | 2 | 0xC92E | 0x932AC | 2-byte field, XOR-check key 0x55, copy at +0x32 |
| 0x131 (305) | 14 | 0xC931 | 0x932BE | **key/coding** (VAGSuite 305); copy at 0x163; check byte at 0x13F |
| 0x140 (320) | 17 | 0xC940 | 0x932D0 | **VIN** (VAGSuite 320); copy at 0x172; check byte at 0x151 |
| 0x152 (338) | 3 | 0xC952 | 0x932E4 | 3-byte field, XOR-check key 0xA5, copy at +0x32 |
| 0x19C (412) | 0x2E | 0xC99C→0xCA00 | 0x93204 | 46-byte block copied to RAM; selector 0xC99B chooses output slot |
| 0x1AA (426) | 2 | 0xCA0E→0xC13E | 0x9330A | **16-bit immobiliser code** used by task63 auth |
| 0x1AC (428) | 2 | 0xCA10→0xC1CC | 0x93326 | 16-bit value to engine RAM |
| 0x1AE (430) | 2 | 0xCA12→0xC1DE | 0x93316 | 16-bit value to engine RAM |
| 0x1B0 (432) | 1 | 0xCA14→0xC394→0xC2FC | 0x93274, 0x93302 | **immobiliser byte** (VAGSuite 432); copy at 0x1DE |
| 0x1B1 (433) | 1 | 0xCA15→0xC39A | 0x93336 | byte to 0xC39A |
| 0x1BF–0x1C2 (447–450) | 4 | 0xCA23..0xCA26 → 0xC018..0xC01B | 0x933C4 | **mileage** (VAGSuite 447–450) |
| 0x1C6 (454) | 1 | 0xCA2A | 0x9323E | nibble-swapped byte to 0xC5B6/0xC52A |
| 0x03E / 0x042 / 0x052 | 2 each | 0xC83E / 0xC842 / 0xC852 | 0xA5352 | three redundant immobiliser-code copies, majority-voted |
| 0x040 / 0x050 / 0x060 | 2 each | 0xC840/0xC850/0xC860 | 0x92B66–0x92BCA | set-A redundant 16-bit values; check bytes at 0x04E/0x05C/0x067. Additional set-B/other validated words and the 0x068 byte have checks at 0x05D/0x05E/0x05F/0x064/0x065/0x066/0x069 and 0x0C7; see `../eeprom/README.md` |
| 0x1F8 | 7 | 0xC9F8→0xCAB6 | 0x93560 | 7-byte block copied to RAM |

The offsets 0x131/0x140/0x1B0/0x1BF agree with the VAGSuite external EEPROM
layout in `CHECKSUM_TABLES.md` (“key/coding 305 and 355; VIN 320 and 370; coding
word 352; immobiliser byte 432 and 478; mileage 447..450”). The flash
independently references the 14-byte 0x131 field, 17-byte 0x140 field and
0x1B0/0x1BF fields at exactly those addresses. **[V]**

Not directly referenced by the stock CK flash: the VAGSuite **coding word at
EEPROM offset 0x160 (352)** has no `0xC960` reference in the Ghidra index, and
the **immobiliser-byte copy at 0x1DE (478)** is not read directly; the code
reads the primary 0x1B0 byte. The 16-bit values at 0xC840/0xC850/0xC860 are
separate fields from the VAGSuite coding word and are not at 0x160. The
diagnostic I2C service code can read EEPROM address ranges supplied by its
descriptor table, but no stock code reference to 0x160 was found. **[V] for the
absence of a direct reference; [U] whether an indirect/runtime path reads it.**

### 2.3 Consistency checks and repair (task00_init)

`task00_init` (file 0x12E8E) reads the immo byte and the duplicated fields:

```
0x93274  r3 = 0xCA14 ; 0xC394 = byte[0xCA14]          ; EEPROM 0x1B0
0x93298  RL0 = 0xC394 & 0x7F
0x932A0  if RL0==0x73 or RL0==0x33:
           0x932B6  validate field 0xC92E  (len 2,  check 0x55)
           0x932C8  validate field 0xC931  (len 14, check 0xBA)  ; key/coding
           0x932DC  validate field 0xC940  (len 17, check 0xAE)  ; VIN
           0x932EE  validate field 0xC952  (len 3,  check 0xA5)
           if any fails: 0x932F6  0xC394 = 0x53
0x932FE  r0 = 0xC394 ; 0xC2FC = RL0
```

`FUN_093648` (file 0x13648) calls `FUN_0900A6` for the base field and for the copy
at +0x32. `FUN_0900A6` (CPU 0x900A6, file 0x100A6) XORs all length bytes and the following
check byte, then subtracts the check constant; the field is valid when the result
is zero. For the VIN (`r10=0xC940`, `len=0x11`, `r12=0xAE`) and key/coding
(`r10=0xC931`, `len=0x0E`, `r12=0xBA`) the check constants are therefore 0xAE and
0xBA. The checks are run on both the base and the +0x32 copy. If exactly one copy
is valid, `FUN_093648` calls `FUN_0935e8` to **rewrite the invalid copy into the
EEPROM** via `0x0902BE` (e.g. `0x93680` and `0x93698 callr 0x935e8`). **[V]**

`FUN_0935e8` writes bytes from `[r7]` to EEPROM addresses `r8`, with the
destination being the invalid copy's address. So the flash actively repairs the
redundant EEPROM key/VIN copies. The VIN is only checked for its own copy
consistency; **the stock CK image does not compare the VIN against a hard-coded
string** — no literal VIN exists in the flash. **[V]**

The 16-bit fields at 0x3E/0x42/0x52 are read by `FUN_0b506e`/`FUN_0a5352`
(see section 4.2) and majority-voted. The boot routine also validates the
redundant 0x40/0x50/0x60 values with check bytes:
`(lo(word) + hi(word) + check_address) ^ 0xDA == check_byte` (for example
`0x92B7C–0x92B8A` checks word 0xC840 against byte 0xC84E with 0xDA). **[V]**

### 2.4 Default-EEPROM initialisation path

At `0x92EF6` the code tests the 16-bit word at `0xC832` against `0xD0D0`. If
equal, it enters a 243-entry descriptor loop at `0x92F18–0x92FB4`:

* descriptor table: CPU `0x90402` (file `0x10402`), 4 bytes per entry
  (`dest` word, then flags word);
* source table: CPU `0xF1408` (file `0x71408`), addressed by `flags & 0x1FF`;
* each entry produces one byte for EEPROM address `dest` (and stores it at
  `0xC800+dest` first) and calls `0x0902BE`;
* flag bit 13 (0x2000) means the previous byte is reused (fill);
* flag bit 15 (0x8000) means the two source bytes are read as a word and a
  checksum byte is computed.

Facts from this table (file `0x10402`, `research\eeprom_init_descriptors.csv`):
* entries 0x40/0x50/0x60 load the two bytes of word `0x35C6` from CPU
  `0xF1408`; check entries at 0x04E/0x05C/0x05D/0x05E/0x05F/0x064/0x065/0x066/0x067/0x069/0x0C7
  (flags 0x8000/0xC01B) write the corresponding checksum byte. The word-0x050
  check is 0x05C, not 0x05E; 0x05E belongs to the word at 0x046;
* entries 0x1B0 and 0x1DE (the immo byte and its copy) have flags `0x0019`, so
  they load the source byte at CPU `0xF1408+0x19` = `0xF1421` = **0x36**;
* 0x1BF–0x1C2 (mileage) are among the 0x2000 "repeat previous" entries.
The loop is only entered in the `word[0xC832]==0xD0D0` case; in the sample
EEPROM used by the suite (`out\eeprom_sample.bin`) that word is `0xFFFF`, so
normal data follows a different path. The runtime behaviour of the large
descriptor list was not observed; the entries whose `dest` exceeds the 512-byte
EEPROM address range (e.g. 0xC9AA) are **unresolved** — they may be for a
different memory-mapped path or a handling not modelled here. **[V] for table
contents and the entry condition; [U] for full runtime effect.**

The 512-byte read at boot and the main field decode are therefore verified. The
boot does **not** hold VIN/data in the flash; the VIN/key/immo/mileage values
exist only in the external device and in the RAM copy `0xC800`.

---

## 3. The "flash immobiliser records" at file 0x52FC4 / 0x72FC4 — correction

### 3.1 Real structure address and bytes

The bytes are part of the parameter block:

* pointer table at CPU `0xF138A` (file `0x7138A`) holds `0x2FBC`; with DPP0 =
  0x3C this maps to CPU **`0xF2FBC`**, file `0x72FBC` (backup CPU `0xD2FBC`,
  file `0x52FBC`).
* bytes at file `0x72FBC` (identical in `0x52FBC`):

```
file 72FBC: 16 00 02 00 16 00 20 00  70 17 70 17 30 75 08 00
            2C 01 08 00 05 CC 70 17  E0 2E F4 01 C8 00 12 00
            08 00 08 00 37 00 18 00  74 04 64 00 4B 00 02 C3 ...
```

as 16-bit little-endian fields:

| structure offset | CPU address | value |
|---:|---:|---:|
| +0x00 | 0xF2FBC | 0x0016 |
| +0x02 | 0xF2FBE | 0x0002 |
| +0x04 | 0xF2FC0 | 0x0016 |
| +0x06 | 0xF2FC2 | 0x0020 |
| +0x08 | 0xF2FC4 | 0x1770 |
| +0x0A | 0xF2FC6 | 0x1770 |
| +0x0C | 0xF2FC8 | 0x7530 |
| +0x0E | 0xF2FCA | 0x0008 |
| +0x10 | 0xF2FCC | 0x012C |
| +0x12 | 0xF2FCE | 0x0008 |
| +0x14 | 0xF2FD0 | 0xCC05 |
| +0x16 | 0xF2FD2 | 0x1770 |

The previously reported record bytes `70 17 70 17 30 75 08 00 2C 01 08 00`
start at CPU `0xF2FC4` = structure+8; they are `0x1770, 0x1770, 0x7530, 0x0008,
0x012C, 0x0008`. **The byte at record+9 (`0x01`) is the high byte of the
16-bit field 0x012C at structure+0x10; it is not a standalone state byte.**
Neither the 0x01 byte nor any other byte of this block is compared with
0x01/0xFF by code; the block is read only as 16-bit timing values and as two
bytes at offsets 0x14/0x15 (the 0xCC05 word). There are no writes to the block
in the image. **[V]**

### 3.2 Who reads it

All 47 reference sites are in `research\immo_record_readers.csv`. The unique
functions are:

| function | entry | role/reads |
|---|---|---|
| task63_main | 0xA5D4E | `[base+8]` timeout compare at 0xA5E4C; `[base+0x10]` at 0xA5E84 |
| task62_main | 0xA746A | `[base+8]` timeout compare at 0xA7562; `[base+0x10]`; `[base+0x15]` |
| task62_init | 0xA605A | `[base+0x15]` compared with 0x27 at 0xA6166 (gates a variant→immo-state mapping) |
| FUN_0a5810 | 0xA5810 | +0x0A, +0x0C |
| FUN_0a59dc | 0xA59DC | +0x0E, +0x10 |
| FUN_0a6544 | 0xA6544 | +0x15 |
| FUN_0a66a6 | 0xA66A6 | +0x12 |
| FUN_0a68d6 | 0xA68D6 | +0x0E, +0x10 |
| task59_main | 0xA84AA | +0x1C..+0x3C (the overlapping record from pointer 0x2FD8 etc.) |

The reads are timing/parameter reads. Examples:

* `0xA5E48 r5=[0x138A]=0x2FBC; 0xA5E4C r2=[r5+8]=0x1770; 0xA5E50 cmp
  r4,r2; 0xA5E52 jmpr cc_C` — elapsed time must be at least 6000.
* `0xA7562` is the identical test in task62.
* `0xA5E84 r5=[0x138A]; r5=[r5+0x10]=0x012C` — 300 used as a timeout.
* `0xA58CA` reads +0x0A (=0x1770), `0xA58D4` +0x0C (=0x7530=30000).

The code uses the value at +0x15 (`0xCC`) as a **configuration enable code**
(compared with 0x27 at 0xA6166). In this image it is 0xCC, so the variant-to-
immo-state table at 0xA6170–0xA61DE is skipped. This shows the block is a
parameter/configuration record used by the immobiliser/diagnostic tasks; it is
not the immobiliser state itself. **[V]**

The overlapping pointer entries at CPU `0xF138C` (`0x2FD8`), `0xF138E`
(`0x2FF0`), etc. are views into the same parameter area; the reads at
0xA84AA use those offsets. Those extra bytes are not analysed as a separate
immobiliser record here.

---

## 4. Actual immobiliser logic in the flash

### 4.1 State source and value encoding

`task00_init` (CPU 0x92E8E) performs the decode:

* `0x93274 r3=0xCA14; RL4=[r3]; 0xC394=RL4` (EEPROM offset 0x1B0 byte);
* `0x93298 RL0=[0xC394]&0x7F`;
* `0x932A0 cmpb RL0,#0x73` / `0x932AA cmpb RL0,#0x33` — if neither, no
  VIN/key check; if either, the key/VIN/coding fields are validated as in §2.3;
* if validation fails: `0x932F6 mov r0,#0x53; 0x932FA movb 0xC394,RL0`;
* `0x932FE movbs r0,0xC394; 0x93302 movb 0xC2FC,RL0`.

`0xC2FC` is therefore the live immobiliser status used by tasks 62/63.
Observed values in the code are `0x60` (off; tasks 62/63 return immediately),
`0x73` (on / accepted), `0x33`, `0x53` (invalid after VIN/key failure), `0x0F`
and `0xF3`. The code does **not** use 0x01 or 0xFF as an immobiliser state. **[V]**

The variant/config byte at CPU `0xF33E4` (file `0x733E4`) is 0x01 in the active
bank. `task62_init` reads it via the near pointer at `0xF13AE`
(value `0x33E4`): at `0xA614C` it compares it with 0x69; if equal it forces
`0xC3C0` and `0xC2FC` to 0x60 (immobiliser off). For CK the value is 0x01, so
that branch is not taken. The further mapping at `0xA6170` is gated by the
parameter byte +0x15 = 0x27 and is skipped here (0xCC). **[V]**

The record at CPU `0xF33E4` also holds a word used by the authentication:
`0xF33E4+4 = 0xF33E8` = **0x4281** (file bytes `81 42`). The pointer table
entry 0x13AE at file 0x713AE is `0x33E4`. **[V]**

### 4.2 Immobiliser code check (task63)

Relevant code:

* `FUN_0a5352` (CPU 0xA5352, file 0x25352):
  * `0xA5380–0xA53C4` reads three 16-bit values from EEPROM image offsets
    0x3E, 0x42, 0x52 (`0xC83E/0xC842/0xC852`) and compares them. It selects the
    majority value into `0xCE7E` (and the two other values into 0xCE78/0xCE7A/
    0xCE7C used for retries).
  * `0xA5428 r4=[0xC13E]; if r4!=0 use it, else use the voted 0xCE7E`
    (`0xA5434`); it calls `FUN_0a5472` on the chosen value and writes the
    result back to `0xC13E`.
* `FUN_0a5472` (CPU 0xA5472) is a 16-bit bit transform (shift right 1,
  XOR/bit-rotate on r5, conditional bit insertion, move into r4.15). It is not
  a cryptographic routine; it is keyed only by the current word.
* `FUN_0a5506` computes the expected check word:
  * `0xA5570 r4=[0x13AE] = 0x33E4; 0xA5574 r5=[0x33E4+4] = 0x4281`;
  * `0xA5578 r2=[0xC3AA]; 0xA557C r2 |= 0xA542; 0xA5580 r2 ^= r5;
    0xA5582 cpl r2; 0xA5584 [0xCE84]=r2`.
  So **expected = ~((code | 0xA542) ^ 0x4281)**.
* `FUN_0a5506` also constructs an outbound message around `0xDC10/0xDC12`.
* `FUN_0A55FC` handles the received value and comparison at `0xA561E`:
  * `r6 = [0xDC14]` (pointer to received data), reads 4 bytes, builds a 32-bit
    value big-endian, shifts left one bit, and compares the high 16 bits with
    `0xCE84` at `0xA5668`;
  * on equality: `0xD910 |= 0x40`, invokes `0x96A12` (thunk to `FUN_087f88`)
    with `0x1544/0x16FE/0xA8`, `0xCE87=1`, `0xC3B2=0x73`
    (`0xA56C4`); if `[0xF101A] & 1` (CK byte = 0xC4 → bit0 = 0) it would use
    0xF3; then `0xA56EE 0xC2FC = 0xC3B2`;
  * on inequality: retries the other redundant values (0xCE78/7A/7C) and calls
    `FUN_0a5506` again.

The only hard-coded "key" involved is the 16-bit `0x4281` (plus the OR constant
0xA542); the variable is the EEPROM word at offset 0x1AA (loaded into 0xC13E) or
the 0x3E/0x42/0x52 triple. This is a **fixed 16-bit code check**, not a
seed/key challenge with a generated seed and a key algorithm. The value 0x4281 is
the word at the variant record `0xF33E8`. **[V] for mechanics; [I] that this
is the immobiliser authentication/learning step (WFS) — the peer/message names
are not in the flash.**

The success path writes 0x73 (or 0xF3) into the live immo status, which is the
same value VAGSuite's EEPROM documentation calls "immobiliser on". The failure
path does not set 0x53 here; it retries other copies. The boot's key/VIN failure
path sets 0x53. **[V]**

The task 63 route that reaches this check is gated by 0xC2FC:
`task63_main` at 0xA5DD4 checks `0xC3B2 == 0x60` and returns at 0xA5DDC when
the immobiliser is off. If 0xC2FC is not 0x60, the state machine runs. **[V]**

### 4.3 Other calls in the check path

`FUN_0a5352` and the task62 equivalents use pointers to the EEPROM image via
`FUN_0b506e` (a small wrapper around `0x0900C6`: it returns a pointer
`0xC800 + argument`). For example `0xA5352` calls `FUN_0b506e(0x52,0xDC16)`,
`FUN_0b506e(0x42,0xDC16)`, `FUN_0b506e(0x3E,0xDC16)`; the received values are
0xC852/0xC842/0xC83E. This confirms the 0x3E/0x42/0x52 offsets are EEPROM image
fields, not flash constants. **[V]**

The code `0xA51xx/0xA53xx` also calls mask-ROM routine `0x96A12`
(thunk to `FUN_087f88`) to copy/build messages. The data 0x1544/0x1546/0x1548
used as arguments are near addresses in the flash/parameter area; the exact
protocol/message identifiers were not identified. **[U]**

---

## 5. Verify / checksum code around CPU 0x91550

### 5.1 Boot flash-checksum gate at 0x914D0

After the EEPROM read, `boot_entry` calls the mask-ROM rolling-hash routine
`0x1584` at several sites:

```
0x9146E  xor r1,#0x8631
0x91472  add r6,#0x1033
0x91476  call 0x1584          ; DPP0/1=0x20/0x21, r3=0, r0=0x8000
0x9147A  sub r1,#0x79cf
0x9147E  sub r6,#0x1033

0x91486  DPP0/1=0x22/0x23, r3=0,r0=0x7FFE
0x91496  xor r1,#0xd565
0x9149A  add r6,#0x308a
0x9149E  call 0x1584
0x914A2  sub r1,#0xbf00
0x914A6  sub r6,#0x4583

0x914AE  DPP0=0x3c, r3=0,r0=0xb80
0x914B8  call 0x1584
0x914C4  call 0x1584
0x914C8  sub r1,#0x8631
0x914CC  subc r6,#0xefcd
0x914D0  jmpr cc_EQ,0x914f8         ; pass
; else: error path 0x914D2..0x914F4 (writes 0x28, calls ROM 0x2A1E, reset)
```

The expected `r6:r1` after the final subtraction is zero, i.e. the rolling hash
of the selected flash ranges must return `0xEFCD8631`. The seed pair
`0x8631/0xEFCD` and the hash routine at `0x1584` are the same pair used by the
VAGSuite EDC15P image checksum (`CHECKSUM_TABLES.md`, seeding over
`[0x10000, end)`). The exact original mask-ROM implementation is not in the
512 KB image; the available `irom_boot5.bin` is simulator-patched and is not
used here as proof of original ROM code. **[V] for the flash-side call
parameters; [U] for the original ROM algorithm.**

A separate boot-block hash is at `0x9105C–0x91080`:
`DPP2=0x24, r3=0, r0=0x8000`, seed `r6:r1=0:0`, `call 0x1584`, then
`sub r1,#0x800c; subc r6,#0x800e; jmpr cc_EQ,0x910e0`. The expected 32-bit
result is `0x800E800C`; this is a boot-block integrity check distinct from the
stored image checksum table. **[V]**

### 5.2 The `0x9152A` trailer guard

```
0x9152A  extp #0x3C,#2          ; page 0xF0000 for next 2 instructions
0x9152E  mov r0,0xB76           ; r0 = word [0xF0B76]   (= file 0x70B76)
0x91532  cmp r0,0xB78           ; compare with word [0xF0B78]
0x91536  subc r0,#0xD33D
0x9153A  jmpr cc_EQ,0x91548     ; trailer guard pass
0x9153C  movb RL0,#0x0; 0x9153E movb 0xCAED,RL0;
         0x91542 movb RH3,#0x1F; 0x91546 jmp 0x9155A
0x91548  movb RL0,#0xD1; 0x9154C movb 0xCAED,RL0; 0x91550 cmpb RL4,#0xD1
0x91554  jmpr cc_EQ,0x9155AA
```

The words at 0xF0B76 and 0xF0B78 are both **0xC3C3** in this image (they are in
the 10-byte 0xC3 filler immediately before the `0xE094` tag at 0xF0B7A and the
32-bit checksum at 0xF0B7C). Therefore `0xC3C3 - 0xC3C3 - 0xD33D` is not zero
and the equality branch is **not** taken. This is not a comparison against the
stored 4-byte block checksum at `0x70B7C`; it is a separate guard on the trailer
filler. Its intended meaning is unresolved without the original ROM/EEPROM
context, but the raw code and the resulting branch are verified. **[V]**

### 5.3 The `0x91550` comparison is the EEPROM signature

No instruction between `0x91440` (the `calla 0x92a26`) and `0x91550` writes r4
on the success path. `FUN_092a26` ends with `0x92E84 movb RL4,[0xC84F]; ret`,
and the mask-ROM routine `0x1584` uses only r0/r1/r3/r6. Hence the byte checked
at `0x91550` is the **EEPROM image byte at offset 0x4F**, not a flash checksum.
It must equal 0xD1 for this gate to pass. The same byte is checked again by
`task00_init` at `0x93540`:

```
0x93540 movb RL0,[0xC84F]
0x93544 cmpb RL0,#0xD1
0x93548 jmpr cc_NE,0x93556
0x9354A mov r0,#0x17
0x9354E add r0,0x1002
0x93552 movb 0xC013,[r0]     ; if signature valid, load CPU 0xF1019 byte
```

in CK `[0xF1019] = 0x1A` (file 0x71019); the code at 0x93532 first clears
0xC013 to 0, so the signature gates this calibration value. **[V]**

If the `RL4==0xD1` gate fails, the code at `0x91556` sets RH3=0x2A and checks the
second hash pass result at `0x9155A–0x91562` (`sub r1,#0x8631; subc r6,#0xEFCD;
jmpr cc_EQ,0x9155AA`). If that also fails, `0x91564` calls ROM `0x2A1E` and
follows the reset/error path; if the hash equals the seed it still goes to
`boot_os_setup` at `0x915AA`. The later `0x91592` path checks r4.15 before
calling `0x918FC`. **[V]**

### 5.4 Application-block signature/checksum at 0x918FC/0x91960

`0x918FC` (file 0x118FC) is the application verify/launch. It calls
`FUN_091960`, which:

* sets page `0x22` and checks **"TSW V"** at CPU `0x88000` and CPU `0x8FFE0`;
* uses the first four bytes at `0x88000` as the initial 32-bit state
  (`r1=word[0x88000]=0x5354`, `r6=word[0x88002]=0x2057`; instructions
  `0x91924 mov r1,[r3+0]`, `0x91928 mov r6,[r3+2]` with r3=0 after
  DPP0/1=0x22/0x23, i.e. `0x20575354` = bytes `54 53 57 20` "TSW ");
* hashes the range `[0x88000, 0x88000+0x7FFE)` with `0x1584`;
* compares the result to `0x35504531` after subtracting `0x4531/0x3550`;
* on success jumps to `0x88020` (the application vector table, which leads to
  `0x8864C`, app entry).

The app image itself starts with `TSW V2.10 071298 3115 CC556/ESB ` at file
0x8000 and ends with `TSW V2.10 071298 3115 CC553` at file 0xFFE0. This block is
not in the VAGSuite 11-block checksum table (which begins at file 0x10000); it
has its own signature and hash. **[V]**

### 5.5 Image-layout checksum tables

VAGSuite's documented EDC15P 512 KB layout has eleven block ends
(`0x14000, 0x4C000, 0x50000, 0x50B80, 0x5C000, 0x60000, 0x60B80, 0x6C000,
0x70000, 0x70B80, 0x7C000`). Every valid trailer consists of `… C3 C3 C3 C3 C3
C3 C3 C3 C3 C3 94 E0 <32-bit checksum>`; the 2-byte tag at end-6 is `0xE094`
and the checksum is stored little-endian at end-4. The rolling hash is seeded
with the same 0x8631/0xEFCD pair.

I recomputed the documented rolling hash on the CK image
(`research\checksum_layout.csv`). Results (low16/high16):

| end (file) | tag at end-6 | stored | computed | result |
|---:|---:|---|---|---|
| 0x14000 | 0xE094 | 0xC336:0x781E | 0xC336:0x781E | **match** |
| 0x4C000 | 0xE094 | 0xCD55:0x7F11 | 0xCD55:0x7F11 | **match** |
| 0x50000 | 0xE094 | 0x5923:0xC026 | 0x5923:0xC026 | **match** |
| 0x50B80 | 0xE094 | 0xBCB9:0x9206 | 0xBCB9:0x9206 | **match** |
| 0x5C000 | 0xE094 | 0xD4EF:0x91E2 | 0xD4EF:0x91E2 | **match** |
| 0x60000 | 0xC3C3 | placeholder | 0xCCEE:0x5B22 | no checksum |
| 0x60B80 | 0xC3C3 | placeholder | 0xCE72:0x8E77 | no checksum |
| 0x6C000 | 0xC3C3 | placeholder | 0xE2DF:0x421F | no checksum |
| 0x70000 | 0xE094 | 0x5923:0xC026 (same as 0x50000) | 0x2A91:0xC48E | mismatch |
| 0x70B80 | 0xE094 | 0xBCB9:0x9206 (same as 0x50B80) | 0x2E61:0x426D | mismatch |
| 0x7C000 | 0xE094 | 0xFD0D:0x5BEE | 0xAA70:0x855B | mismatch |

The VAGSuite engine treats 0x70000/0x70B80 as mirrored codeblock copies of the
0x50000/0x50B80 checksums (stale under full-range recomputation). The 0x7C000
value is not explained by the plain rolling hash either; whether a skip rule
(e.g. skipped all-0xC3 pages) or a different family layout applies is unresolved.
What is verified is the exact bytes, tags, stored values and the five matching
primary blocks. **[V]** for the bytes/hash results; **[U]** for the intended
0x7C000 rule.

---

## 6. Search for login, service 0x27, seed/key, SKC, VIN

Search scope and result:

* **Full-image printable-string scan** (all ASCII runs ≥4/≥5 bytes in the 512 KB
  image) and the Ghidra `strings.txt`: no `LOGIN`, `SKC`, `IMMO`, `VIN`, `SEED`,
  `KEY`, `SECURITY`, `WVW`, `WAU`, `1J0` or similar vehicle-identity/JC strings.
  Only:
  * `TSW V2.10 071298 3115 CC556/ESB ` at file 0x8000 and `…CC553` at 0xFFE0;
  * the ECU ID `038906019CK 1,9l R4 EDC SG 1343 28SA5000 0281010308
    FD6DC400 038906019CK 11/00` at file 0x5336A (backup) and 0x7336A (active);
  * placeholder/template data `V4.11234567890…` at 0x13FC4, 0x5BFCA, 0x7BFCA
    (not a real VIN and not the external EEPROM contents).
* **Ghidra references** to service-0x27 immediate compares: only
  `0x8A972` (the dispatcher described below), `0x8AD00` (its 0x20..0x27 range
  filter), and unrelated data comparisons in 0xA61xx/0xA6Fxx etc. None is a
  seed/key implementation.
* **KWP-style service dispatcher** `FUN_08a874` (file 0xA874) is the only
  service table found. It uses a request buffer at `0xFAD2` (`SID` byte,
  masked with 0x7F):
  * compares service IDs 0x1F–0x27 and 0x70 (`0x8A922–0x8A97A`);
  * for 0x20–0x27 sets a flag and indexes a 24-entry descriptor table at CPU
    `0x8A814` (file 0xA814) with `(service-0x10)*4`;
  * the table entry for service 0x27 is **`0x0000/0x0000`**; populated entries
    exist only for 0x10 (0x0026,0x000A), 0x11 (0x0030,0x0001), 0x12
    (0x0031,0x0001), 0x1C (0x0032,0x0002) and 0x20 (0x0032,0x0002).
    There is therefore no service-0x27 handler in this dispatcher;
  * the dispatcher's handlers use the app-side I2C EEPROM routines
    `0x8B6D2`/`0x8B636` (see §2.1) to read/write EEPROM data, not a seed/key
    algorithm.
* **Boot loader at file 0x7C000–0x7FFFF** (CPU 0xFC000–0xFFFFF): no 0x27
  handler or service table was found by the same search. It is outside the
  512 KB application/checksum blocks (it appears to be the C166 flash boot
  block), and not part of this task's application logic.
* **The only code-level "login"-like comparison** is the immobiliser check in
  §4.2: 16-bit `0xCE84` derived from the EEPROM word and the hard-coded
  `0x4281`, compared with a 16-bit value derived from four received bytes.
  It is not a KWP SecurityAccess (0x27) seed/key exchange. The flash contains
  the fixed constant 0x4281 and the OR constant 0xA542, but no 4-digit SKC or
  ASCII login.
* **VAGSuite's "Login key"/4-digit immobiliser login/SKC**: this is a tool-side
  field associated with the separate external EEPROM/immobiliser workflow, not a
  string or constant found in the 512 KB flash. The documented external EEPROM
  layout contains VIN/key/coding/immo/mileage only; no login/SKC field is
  documented there either. **[V] for absence from this flash; [U] for the
  tool's internal login computation, which was not run.**

---

## 7. Verified findings, confidence, unresolved items

### 7.1 Summary table

| finding | confidence | evidence |
|---|---|---|
| 512-byte external EEPROM read at boot into 0xC800 | **V** | 0x91440 → 0x92A26; 0x92A82/0x92A86; 0x902F2 |
| FUN_0902BE = byte write, r2=EEPROM address, r5=data | **V** | 0x92AB2, 0x92F92, 0x93610 call sites; 0x902BE/0x902D4–0x902E6 |
| FUN_0902BE is a bit-banged P2.8/P2.9 interface, not UART/CCP/CAN | **V** | 0x90222/0x90264/0x90246 use P2=0xFFC0, DP2=0xFFC2 |
| Flash reads VIN (0x140) and key/coding (0x131), validates and can repair copies | **V** | 0x932BE/0x932D0; 0x93648; 0x935E8; 0x900A6 |
| Flash reads immobiliser byte 0x1B0 → 0xC394 → 0xC2FC | **V** | 0x93274, 0x932FE, 0x93302 |
| Flash reads mileage at 0x1BF–0x1C2 | **V** | 0x933C4–0x933EA |
| 0x91550 compares EEPROM byte 0xC84F (offset 0x4F) with 0xD1 | **V** | 0x92E84; 0x91550; 0x1584 call sequence; 0x93540 |
| 0xF2FBC is a timing/config block; 0xF2FC4 is +8; byte +9 of record is high byte of 0x012C, not a state | **V** | pointer 0xF138A=0x2FBC; bytes 0xF2FBC..; no code compare |
| No writes to the 0xF2FBC block; no 0x01/0xFF state encoding | **V** | references index; all uses are timing/parameter reads |
| Task62/63 implement the immobiliser state/authentication logic | **I** | 0xC2FC gating; 0xA5668 check; task names |
| 0xA5668 compares a received 4-byte-derived value with `~( (code \| 0xA542) ^ 0x4281)`; match sets 0x73/0xF3 | **V** | 0xA561E–0xA566C, 0xA5570–0xA5584, 0xA56BE–0xA56EE |
| No KWP 0x27 handler; table entry 0x27 is zero | **V** | 0x8A922–0x8AD2C; table at 0x8A814 |
| No real VIN/SKC/login string or service-0x27 seed-key routine in flash | **V** | full ASCII scan; refs/index; dispatcher |
| Boot/app rolling hash uses seed 0xEFCD8631 and is the VAGSuite EDC15P hash | **V** | 0x91434, 0x914C8, 0x91924; documented table |
| 5 primary checksum blocks match; 0x7C000/mirrored 0x70000 blocks do not | **V** | checksum_layout.csv |
| Original mask-ROM 0x1584/0x2A1E/0x2D12 semantics | **U** | ROM not in image; only simulator-patched ROM |
| Physical EEPROM type and whether boot/app drivers share one chip | **U** | flash code shows pins/addresses, not hardware |
| Real EEPROM contents (VIN, key, immo state, code at 0x1AA) | **U** | not in 512 KB image |
| Meaning of 0xD1 signature byte and the 0xD33D trailer guard | **U** | code only; no spec/source |
| Exact peer/message format of the 0xA5668 authentication and whether it is release or adaptation | **U** | received buffer pointer 0xDC14; peer not identified |

### 7.2 Unresolved questions and exact data needed

1. **External EEPROM content.** Dump the 8th-pin serial EEPROM (512 bytes) from
   a known CK vehicle or bench ECU. Needed to obtain:
   * byte 0x4F (must be 0xD1 in a bootable unit),
   * 0x131/0x140 key/VIN and copies/checks,
   * 0x1B0 immo byte and 0x1AA 16-bit code,
   * 0x1BF–0x1C2 mileage,
   * the 0x3E/0x42/0x52 triple and 0x40/0x50/0x60 triple.
   A dump with a known immo state (on/off) is required to confirm the
   `0x60/0x73/0x33/0x53` semantics.
2. **Original mask ROM.** A verified, unpatched 32 KB C166 mask-ROM dump plus the
   original ROM for the CK hardware. The workspace only has
   `irom_boot5.bin` and other simulator-patched ROMs; the routines at `0x1584`,
   `0x2A1E`, `0x2D12` and the `0x96A12` thunks therefore cannot be presented as
   original ROM.
3. **Live bus capture around tasks 62/63.** A K-line/CAN capture of an
   immobiliser-adaptation or engine-start session, synchronized with the ECU
   state. The flash-side code uses message buffers at `0xDC10/0xDC12/0xDC14`,
   `0xF93E`, `0x1544/0x1546/0x1548`, and pointer variables 0xDC14/0xDC16.
   The peer, message IDs and whether the 0xA5668 compare is the immobiliser
   release or adaptation step cannot be determined from the flash alone.
4. **Bench run with an EEPROM model.** Observe the boot with a known valid EEPROM
   image to confirm:
   * the 0x91550 `0xD1` path (and whether the 0x9155A hash path is a fallback),
   * the 0x9152A trailer guard and `0x7C000` checksum rule,
   * whether the `0xC832==0xD0D0` default table path is actually entered and how
     the >0x1FF destination entries are handled.
5. **Hardware/schematic.** Identify the external EEPROM part number and the
   board connection of P2.8/P2.9. The boot bit-bang protocol and the app I2C
   driver both use the same two pins but have different frame handling; confirm
   whether they address the same device and what the 0x600 offset means.
6. **VAGSuite internals** for the 4-digit "Login key"/SKC field. The flash does
   not contain it; the tool's source/algorithm is not part of this image.

### 7.3 What not to conclude

* The 512 KB flash does **not** contain the EEPROM contents; the VIN/key/immo
  values are read at boot from the external device into RAM `0xC800`.
* The 0xF2FBC/0xF2FC4 bytes are **not** a 0x01/0xFF immobiliser state flag.
* The 0x91550 comparison is **not** the 512 KB image checksum; it is an
  EEPROM signature check. The flash checksum gate is at 0x914D0.
* The fix/repair writes to the EEPROM are real code paths, but the physical
  external data and the original mask-ROM checksum implementation are
  unverified here.

---

## 8. Evidence files

All under `C:\REA\deepseek\mappack\CK360763\research\`:

* `security_login.md` — this report.
* `immo_records.json` — structure base/fields, prior-claim comparison, all
  reader references.
* `immo_record_readers.csv` — 47 reference sites with function names.
* `eeprom_field_map.csv` — EEPROM offsets, RAM copies, first code use.
* `eeprom_call_graph.csv` — direct call edges for the EEPROM path.
* `eeprom_init_descriptors.csv` — 243-entry default-EEPROM descriptor table.
* `checksum_layout.csv` — stored vs computed rolling checksums for the 11 VAGSuite
  block ends.
* `asm/` — extracted Ghidra disassembly slices for every cited function/range.
* `decomp_serial.c`, `decomp_boot.c`, `decomp_task63.c`, `decomp_i2c.c`,
  `decomp_app_diag.c` — Ghidra decompiler output (with decompiler warnings noted
  where DPP/ROM context is incomplete).
* `func_092a26.asm`, `func_0a5d4e.asm`, `func_0a746a.asm`, etc. — source
  function dumps.
* `slicedis.py`, `slicerange.py`, `q_refs.py`, `q_funcs.py`, `hexdump.py`,
  `make_aux.py`, `make_checksum_csv.py`, `q_cksec.py`, etc. — reproducible
  extraction scripts.
* `ghidra_work\` — private copy of the Ghidra project used for read-only
  headless decompilation.

Image digest used for this analysis:
`C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin`
SHA-256: `DD9ECB871DB324D4248240CACC3401EC3EDEA172B7A0CAF4EA9467B02CF72D24`

---

*End of report.*
