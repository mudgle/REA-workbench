# EDC15P multimap — reverse engineering notes

Target: Bosch EDC15P (Infineon C167 / C166 core) VAG diesel ECU, 512 KB flash
image. Donor: the working multimap image
`038906019KC / 1037366500 / 0281011204` ("fixed multimap-3-files … .BIN").
Test images: `038906019DF / 1037360018`, `038906019CC / 1037354372`,
`038906019CJ / 1037354461`.

All addresses below are exact unless explicitly marked *inferred*.

---

## 1. Image and memory model

| item | value | evidence |
|---|---|---|
| file size | 0x80000 (512 KB) | all images |
| load base | file offset 0 == CPU address **0x80000** | `CALLS 09 00 A0` at file 0x14784 resolves to the stub at file 0x1A000 in Ghidra (C166:LE:16, `-loader-baseAddr 0x80000`) |
| endianness | little-endian 16-bit words | Ghidra C166:LE disassembles the stub cleanly |
| code window | CPU 0x80000 … ~0x93FFF | vector table at 0x80000, OS + functions |
| calibration banks | CPU 0xD0000 / 0xE0000 / 0xF0000 = file **0x50000 / 0x60000 / 0x70000**, 0xC000 (48 KB) each | DPP0/1/2 = 0x34/35/36, 0x38/39/3A, 0x3C/3D/3E |
| shared tail | 0x5C000-0x5FFFF, 0x6C000-0x6FFFF, 0x7C000-0x7FFFF not switched (DPP3) | stub only writes SFR 0xFE00/02/04 |

C166 data paging: a 16-bit pointer is resolved as
`physical = (DPP[ptr >> 14] << 14) | (ptr & 0x3FFF)`.
DPP0 covers 0x0000-0x3FFF, DPP1 0x4000-0x7FFF, DPP2 0x8000-0xBFFF,
DPP3 0xC000-0xFFFF. The multimap switches **DPP0, DPP1 and DPP2**
(SFR 0xFE00, 0xFE02, 0xFE04) between three 48 KB banks; DPP3 is untouched, so
RAM (0xC000-0xFFFF window) and the shared tail stay where they are.

---

## 2. The hook

The multimap is attached to the routine that builds the **tacho/cluster display
value**, not to the injection path. At the hook the stock code has just computed
a value in `r4` and is about to move it into `r9` (the value the caller stores
for the cluster):

```
09477C  D4 F4 0A 00   mov  r15,[r4+#0xa]
094780  DA 09 02 40   calls 0x094002
094784  08 04         add  r0,#4        <- displaced #1
094786  F0 94         mov  r9,r4        <- displaced #2
094788  F7 F8 FA CA   movb 0xcafa,RL4   <- caller consumes r9/RL4
09478C  F0 49         mov  r4,r9
09478E  BC 84         ashr r4,0x8
...
```

The installer overwrites the two displaced instructions (4 bytes) with
`CALLS seg:off` to the stub. The stub does its work and ends with the same
`add r0,#4 ; mov r9,r4 ; RETS`, so the caller continues as if nothing happened.
Because `r9` is the tacho value, the stub can show the map number / boost / IAT
on the rev counter without touching the cluster code.

Hook signature (12 bytes, `??` = wildcard):

```
08 04 F0 94  F7 F8 ?? ??  F0 49 BC 84
```

Present exactly once in every tested image:

| SW | file offset | CPU |
|---|---|---|
| 1037366500 (KC) | 0x14784 | 0x94784 |
| 1037360018 / 1037360447 (DF) | 0x1461E | 0x9461E |
| 1037354372 (CC) | 0x28298 | 0xA8298 |
| 1037354461 (CJ) | 0x28298 | 0xA8298 |

---

## 3. The donor stub (676 bytes, CPU 0x9A000)

Full listing: [`asm/stub_KC_9A000.txt`](asm/stub_KC_9A000.txt). It is
position-independent: every branch is a relative `JMPR`/`JB`, and it contains no
absolute reference to itself. Its only external absolute dependency is the call
to the ECU's EEPROM byte-write routine (`EE_WRITE`, CPU 0x9036A on KC).

| offset | bytes | instruction | meaning |
|---|---|---|---|
| 0x000 | `E6 F1 FF FF` | `mov r1,#0xffff` | first-call RAM init |
| 0x004 | `42 F1 24 C8` | `cmp r1,0xc824` | pending-save flag == 0xFFFF? |
| 0x00A | `E0 01` / `F6 F1 24 C8` / `F6 F1 26 C8` | clear 0xC824, 0xC826 | cold-boot init |
| 0x014 | `E0 01` `42 F1 24 C8` `2D 1C` | if 0xC824 == 0 skip save | |
| 0x01C | pushes, `E6 07 08 00` `mov 0xfe0e,#8` | | EE write sequence |
| 0x02E | `F2 F1 24 C8` / `F0 51` | `r5 = 0xC824` (map number) | |
| 0x034 | `E6 F2 20 00` | `r2 = 0x20` (EEPROM byte address) | |
| 0x038 | `DA 09 6A 03` | **`calls 0x09036A`** (EE_WRITE) | ← patched per SW |
| 0x03C | `06 F2 00 C8` `B9 A2` | `[0xC820] = RL5` | update EEPROM mirror |
| 0x052 | `00 7F` | `add r7,r15` | leftover of the compiler epilogue |
| 0x054 | `F3 F2 26 C8` | `movb RL1,0xC826` | ← **VIN gate load** |
| 0x058 | `8A F1 7D 00` | `jb r1.0, +0x7D` | bit0 = "VIN already verified" |
| 0x05C … 0x155 | 0xFA bytes | 17 × (`movb RL1,[0xC940+i]`, `xorb RL1,#0xDA`, `cmpb RL1,#imm`, `jmpr cc_NE,exit`) | **VIN lock** |
| 0x150 | `E1 12` `F7 F2 26 C8` | set 0xC826 bit0 | verified |
| 0x156 | `F3 F2 6E C3` | `movb RL1,[0xC36E]` | clutch input |
| 0x15A | `9A F1 58 00` | `jnb r1.0, 0x20E` | clutch not pressed |
| 0x15E | `F3 F2 74 C3` | `movb RL1,[0xC374]` | cruise **SET** input |
| 0x166 | `E1 12` `F7 F2 20 CB` | `[0xCB20] = 1` | "button armed" latch |
| 0x16E-0x188 | | edge detect + `[0xCB21]=0xFF` | tacho flash countdown = 255 calls |
| 0x18A | `F3 F2 20 C8` | `movb RL1,[0xC820]` | saved map number |
| 0x18E-0x19A | `cmpb RL1,#1/#2/#3` | dispatch | |
| 0x19C | `E6 00 34 00` `E6 01 35 00` `E6 02 36 00` | DPP0/1/2 = 0x34/35/36 | map 1 = file 0x50000 |
| 0x1AC | `... 38 39 3A` | map 2 = file 0x60000 | |
| 0x1BA | `... 3C 3D 3E` | map 3 = file 0x70000 | |
| 0x1C8-0x20A | `cmp 0xfe00,#0x34/0x38`, `movb [0xC824],#1/#2/#3` | switch to next map + arm save | |
| 0x20E-0x236 | `[0xCB21]` countdown | show 0x0FA0/0x1F40/0x2EE0 (4000/8000/12000 rpm) for the active map | |
| 0x238-0x29C | `[0xC36E].0` + `[0xC377]` (CANCEL) | gauge toggle; `[0xCB23]` = 0/1/2 | |
| 0x292 | `F3 F2 23 CB` | `movb RL1,[0xCB23]` + dispatch | gauge-off patch: `0D 05` |
| 0x26C | `F2 F4 36 C0` `5C 24` | `r4 = [0xC036] << 2` | display 1 (intake air temperature) |
| 0x274 | `C2 F1 11 CB` `E6 F9 4B 00` `0B 19` `F2 F4 0E FE` `26 F4 C0 12` `5C 24` | `r4 = ([0xFE0E]-0x12C0)<<2` | display 2 (boost pressure, ADC SFR 0xFE0E) |
| 0x29E | `08 04` `F0 94` `DB 00` | `add r0,#4 ; mov r9,r4 ; RETS` | replay displaced code, return |

Behaviour summary:

1. **Key-on / first call** — clears its RAM flags on the first call.
2. **Pending save** — if `[0xC824] != 0`, writes that byte to **EEPROM byte 0x20**
   through the ECU's own `EE_WRITE` and mirrors it at `[0xC820]`.
3. **VIN gate** — until `[0xC826].0` is set, compares the 17-byte VIN copy at
   RAM `0xC940` with a hard-coded string. On mismatch it returns immediately:
   no map switching, no gauge, no EEPROM write. **This is the lock.**
4. **Apply saved map** — `[0xC820]` = 1/2/3 → DPP0/1/2 = 34/35/36, 38/39/3A,
   3C/3D/3E.
5. **Clutch + SET** — falling/rising edge steps to the next map, arms the EEPROM
   save (`[0xC824]`), and flashes the map number on the tacho.
6. **Clutch + CANCEL** — cycles the gauge override: rpm / IAT / boost.
7. **Return** — replays the two displaced stock instructions and `RETS`.

### 3.1 The VIN lock in detail

The constants at stub 0x05C are stored XOR 0xDA:

| stored | 0x8D | 0x8C | 0x8D | 0x80 | 0x80 | 0x80 | 0xE9 | 0x98 | 0x80 | 0xEE | 0x9F | 0xE9 | 0xEA | 0xED | 0xEE | 0xE9 | 0xE3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ^0xDA | W | V | W | Z | Z | Z | 3 | B | Z | 4 | E | 3 | 0 | 7 | 4 | 3 | 9 |

i.e. **`WVWXXXXXXXXXXXXXX`**. The stub is bound to that one car; on any other car
the multimap is inert (silently). Removing the lock is therefore a 4-byte change
at stub 0x054 (`movb RL1,[0xC826]` → `movb RL1,#1`), which makes the `JB r1.0`
at 0x058 always take the "verified" branch. The tool additionally zeroes the dead
0x05C-0x155 compare block so the donor VIN no longer exists anywhere in the image.

### 3.2 Persistence

EEPROM byte 0x20 is the reserved free byte on every EDC15 ECU (same place across
software versions), which is why the donor can use a fixed slot and the patch stays
portable without per-file EEPROM probing.

`0xC820` is the ECU's EEPROM mirror byte at offset 0x20; `0xC824` is the stub's
"pending save" word (0xFFFF on a virgin ECU, 0 otherwise); `0xC826` is the
"VIN verified" flag; `0xCB20`/`0xCB21`/`0xCB22`/`0xCB23` are the stub's edge
latches / counters. They are unused in the tested stock images (only the stub
references them), which is why the same stub can be dropped into each of them.

EE_WRITE is a shape-identical routine in all images; only its absolute address
(and the absolute targets of its inner calls) differ:

```
DA ?? ?? ?? 8A F2 15 F0 C0 54 5C 94 76 F4 80 AC
DA ?? ?? ?? 4D 0E E7 F8 80 00 F1 94
DA ?? ?? ?? 4D 08 E7 F8 80 00 F1 9A
DA ?? ?? ?? 4D 02 DA ?? ?? ?? DB 00
```

| SW | EE_WRITE (CPU) |
|---|---|
| 1037366500 | 0x9036A |
| 1037360018 / 1037360447 | 0x902BE |
| 1037354372 | 0x90CFC |
| 1037354461 | 0x90CFC |

A RAM-only variant is available (`--no-persist`): it turns the "skip save" branch
at stub 0x01A into an unconditional jump, so nothing is ever written to EEPROM
and the map selection reverts at key-off.

### 3.3 Gauge on / off

`[0xCB23]` (0/1/2) selects the tacho override: at 0x292 it is compared to 1 and 2
and the code takes the IAT value (`r4 = [0xC036]<<2`) or the boost value
(`r4 = ([0xFE0E]-0x12C0)<<2`); otherwise it falls through with the stock rpm value.
The "without gauge" build replaces the `movb` at 0x292 with `jmpr cc_UC,0x29E`:
the display dispatch is skipped, the map-number flash and map switching stay intact.
Note that **C166 `JMPR` offsets are word offsets** (`target = addr + 2 + 2*rel`),
so the patch is `0D 05`, not `0D 0A` — this was verified by disassembling the
patched image (see [`asm/gauge_off_patch.txt`](asm/gauge_off_patch.txt)).

---

## 4. Inputs

| signal | address | bit | evidence |
|---|---|---|---|
| clutch | 0xC36E | 0 | read as a byte by stock code in all four images (KC: `F3 F4 6E C3` …; DF: `F3 F8 6E C3` at file 0x173A2, 0x242BE; CC/CJ read 0xC36E as a word) |
| cruise **SET** | 0xC374 | 0 | `F3 F8 74 C3` in CC/CJ at file 0x378F4, in DF at 0x16E9E |
| cruise **CANCEL** | 0xC377 | 0 | `F3 F6 77 C3` in DF at 0x17062, `F3 F8 77 C3` in CC/CJ at 0x37928 |

These live in the ECU's CAN-receive/conditioned-input RAM block (vagsuite's
multimap report calls the source "CAN 0x288 brake group / first non-clutch
switch"). The addresses are **identical across the tested SW versions** even
though the surrounding code and the RAM addresses of unrelated variables differ,
because they belong to the shared EDC15P OS memory map.

Gauge sources: `0xC036` (intake-air-temperature value) and SFR `0xFE0E`
(boost-pressure ADC); both are platform-fixed.

---

## 5. Codeblocks and the start bank

The stock boot code initialises the calibration window with
`mov 0xfe00,#0x3c` in every tested image (KC `0x8DF6` / `0x110E0`, DF/CC/CJ
`0x8DC6` / `0x110E0`), i.e. **the ECU always starts on the DPP 0x3C bank
(file 0x70000)** regardless of coding. This is the car's own (coded) calibration
and is the only trustworthy "source" codeblock when cloning.

The codeblock ID byte at the block's AddressID identifies the map/gearbox
variant: **1 = automatic, 2 = manual, 3 = 4x4** (confirmed with VAGSuite /
EDC Suite on DF, CK 360763 and KC 6500). The same IDs can sit in different DPP
slots on different software; keep the target ID when copying and do not assume
the slot number. Which populated bank the car actually selects is a separate
question. See [`CODEBLOCK_TYPES.md`](CODEBLOCK_TYPES.md).

Bank occupancy of the sample images (48 KB bank, % of erased 0xC3/0xFF):

| image | 0x50000 (DPP34) | 0x60000 (DPP38) | 0x70000 (DPP3C) |
|---|---|---|---|
| KC 1037366500 (donor, multimap) | data 3.7% | data 3.7% | data 3.7% |
| DF 1037360018 | data 3.7% | data 3.7% | data 3.7% |
| CC 1037354372 | data 67.9% (sparse) | data 80.2% (sparse) | data 15.0% |
| CJ 1037354461 | data 67.9% (sparse) | data 80.2% (sparse) | data 15.0% |

A slot is treated as *free* by the tool when ≥98 % of it is erased; copying into
anything else requires `--overwrite`. That is why CC/CJ can be unified but not
grown to a third codeblock (their 0x60000 slot holds checksummed calibration),
while DF can be unified and a single-codeblock image can be grown to three.

---

## 6. Checksums

EDC15P uses a nested rolling hash (Edc15pV41 / Edc15pV41V2). The engine in
`src/edc15p_checksum.py` is a port of the one in `edcweb/checksum.js`, itself a
byte-exact reimplementation of vagsuite's `checksum.rs`. Block layouts:

```
Edc15pV41   : 0x14000 0x4C000 0x50000 0x5C000 0x60000 0x6C000 0x70000 0x7C000
Edc15pV41V2 : 0x14000 0x58000 0x64000 0x7C000        (top block skips >=0x60000 C3 pages)
```

The layout is derived from the file's own stored checksums, so every image is
re-sealed with the layout it was built with. When the checksums are stale or
broken, the block set is recovered from the **checksum trailer tag** (the 2-byte
word at `end-6`, repeated at every block end) — the same method the Alientech KESS
`DEV013.dll` module uses (see `re/VAGSUITE_0.3.57.md` §6.4). That is how the KC
multimap donor, which has 7 broken blocks, is still laid out and re-sealed. Verified on all stock sample images
(re-seal changes 0 bytes; CJ arrived with one stale block and is repaired on the
canonical layout). The KC multimap donor itself has **no valid upper-block
checksums** — it is a bench image with checksum verification disabled — which is
why it is handled by `strip-vin` (no reseal) rather than `install`.

---

## 7. Tool architecture

```
src/edc15p_multimap.py   CLI: info / install / clone / strip-vin / verify
src/edc15p_checksum.py   Edc15pV41 + V2 checksum engine (derive / verify / reseal)
tests/selftest.py        end-to-end regression on the sample images
```

Installer steps:

1. derive checksum layout from the untouched input;
2. locate hook by AOB (`08 04 F0 94 F7 F8 ?? ?? F0 49 BC 84`);
3. locate EE_WRITE by AOB shape;
4. optional codeblock clone (source selectable, targets selectable);
5. find an erased run ≥ 676 B (prefer below the calibration banks), place the
   stub 256-byte aligned;
6. patch the stub: EE_WRITE `CALLS`, VIN gate, optional tacho values, optional
   no-persist;
7. write `CALLS` at the hook;
8. re-seal checksums; write the output.

Nothing else in the image is written — the self-test diffs input against output
and fails if any byte outside {stub, hook, cloned bank, checksum words} changes.

---

## 8. What is proven and what still needs a bench

**Proven statically (Ghidra C166 + byte diffs):**

* the hook site, displaced instructions and stub placement in all three test SWs;
* the stub disassembles identically at the new addresses (relative branches only);
* the EE_WRITE patch points at each image's real routine;
* no VIN constants remain in the output stub;
* checksums validate on every output image;
* codeblock cloning produces byte-identical banks and valid checksums.

**Needs a car/bench (cannot be proven from a flash image):**

* that the CAN input bits at 0xC36E/0xC374/0xC377 behave as clutch/SET/CANCEL on
  a given car (they are the addresses the stock software uses, but the switch
  wiring and coding vary);
* the real gearbox-variant identity of the 0x34 / 0x38 banks on a given file.

EEPROM byte 0x20 is *not* on this list: it is the reserved free byte on every
EDC15 ECU, at the same place.

See [COMPATIBILITY.md](COMPATIBILITY.md) for the per-SW status table.
