# EDC15P RAM map (work in progress)

Generated from the 314-file dump corpus. `docs/ram_map.json` has the per-file
raw data; this page tracks what is known and what is still missing.

## What is located

### CAN buffers - 218 of 235 EDC15P files

The init sequence `mov rX,#0x280 ; mov CAN_280,rX` (same for 0x288/0x380/0x480)
gives the RAM buffer base of each CAN frame. Example rows:

```
1037362702     03890601 280=CB16 288=CB22 380=CB2E 480=CB46
1037350849     03890601 280=C5D4 288=C5E0 380=C5EC 480=C604
1037350848     03890601 280=C5D4 288=C5E0 380=C5EC 480=C604
1037360044     03890601 280=C732 288=C73E 380=C74A 480=C762
1037360763     03890601 280=C732 288=C73E 380=C74A 480=C762
1037350850     03890601 280=C5D4 288=C5E0 380=C5EC 480=C604
```

The frames carry: `0x280` rpm + clutch bit (byte 0 bit 4), `0x288` brake,
`0x380/0x480` other status. The buffer address is the anchor for finding the
global variables that feed those bits.

### Known signal globals (community + our trigger table)

```
1037366500/6501  clutch 0xC36E  cancel 0xC374
1037363162       clutch 0xC349 / 0xC34F
1037360018       clutch 0xC36E  encoded SET 0xC377  cancel 0xC379
1037360447       clutch 0xC31D  brake 0xC320  throttle 0xC3F2
1037363166       clutch 0xC361 / 0xC364
1037354607       brake  0xC1F6  throttle 0xD284
```

### Engine speed

No RAM address needed for the launch/NLS stub: our multimap hook runs in the
tachometer/CAN writer where `r4` already holds the live rpm. The stub reads it
directly.

## What is still missing

- **Vehicle speed `fgmFGAKT`** - 16-bit word; anchor: the map `mrwCWTFKOR`
  (water-temp weighting = f(temp, speed)) whose second axis is speed.
- **Accelerator `mrmPWG_roh`** - per-SW word; anchor: driver-wish map input
  and the LLR 'Anfahren' condition (pedal > 0).
- **Brake global per SW** - the `0x288` frame writer copies it; same chain as
  clutch.
- **Coolant temp, boost, IQ** - not needed for the current features; can be
  added later via the same CAN/frame route.

## Method (what the scanner does)

1. `tools/ramscan.js` finds the CAN buffer init and writes `ram_map.json`.
2. For a target SW, take `can280`; find code references to `can280+2` (frame
   byte 0) - that is the clutch bit writer.
3. The writer loads a temporary from the global; follow xrefs back one level
   (community example: temp `0xC94B` -> global `0xC370`).
4. Validate against the known table for the 7 SWs above, then signature the
   chain and scan the rest.

## Port pins - the universal switch inputs

The PG6 description says the digital inputs are read centrally into `dioROH1`:
clutch = `dioROH1.7`, brake = `dioROH1.4`. In the code the CAN writers read the
pins directly, and those pins are **the same on every file**:

| signal | pin | coverage |
|---|---|---|
| clutch | `0xFD02.4` (`jnb 0xfd02.4`) | 218/218 |
| brake (candidate) | `0xFD26` (nonzero = pressed) | 187/218 |
| second input (candidate) | `0xFD1A` | 218/218 |

In the `0x280` writer:

```
1455e: jnb 0xfd02.4, 1456a
14562: movb RL4,#0x10
14566: orb 0xc734,RL4      ; set clutch bit in the frame
```

and in the `0x288` writer:

```
14cc2: movb RL4,0xfd26
14cc6: jmpr cc_EQ,14cce
14cc8: movb RL5,#0x4
14cca: orb 0xc742,RL5      ; set brake bit
```

This means **clutch and brake can be read in a stub without any per-SW RAM
address**: the pin addresses are hardware, not software. Only vehicle speed and
pedal still need per-SW variables.

`ram_map.json` now records, per file: `can280/288/380/480` and
`pins.clutch/brake26/pin1a`.

## RAM layout appears shared across the 019 family

Comparing 360447 and 360763, the same absolute RAM words are referenced at the
same code sites:

```
0xC3D8 referenced at 0x0DAA / 0x1572 ...
0xC3DE referenced at 0x15138 / 0x151C8 ...
0xC3DC referenced at 0x15156 / 0x1518E ...
```

That is strong evidence the RAM map is **fixed across SWs of the same family**,
not per-SW. If it holds, one RAM table serves all 019 files, and only the
calibration addresses shift.

### Candidate vehicle-speed words (0x480 ABS/frame writer)

```
15136: mov r4,0xC3DE ; cmp r4,#0x1388 (5000) ...
15154: mov r4,0xC3DC ; cmp r4,#0x1388 ...
15144: mov r5,0xC3D8 ; cmp r5,#0x2710 (10000) ...
```

0x1388 (5000) and 0x2710 (10000) look like speed thresholds; these three words
are the best current candidates for `fgmFGAKT` / wheel speeds. They are read in
the 0x480 frame writer, so they are speed-related, not torque.

Next: confirm which of the three is the vehicle speed the LLR/gear logic uses
(`mrwLLR_UBR` comparison), then treat it as the universal speed word.

## Pedal

Not solved yet. The `0xFEB0` reads turned out to be the diagnostic/CCP transmit
register, not ADC. The pedal path has to be followed from the driver-wish map
interpolation instead (or from the ADC channel used by the pedal).

## Shared-RAM evidence, quantified

Scanning all 314 files for the candidate RAM addresses in the code region:

```
0xC3D8 / 0xC3DC / 0xC3DE   227 files
0xC3C0                     227 files
0xC370                     230 files
0xC36E                     225 files
0xCB20                     221 files
```

Those words are referenced by essentially the whole 019 family, which supports
the single universal RAM table. (0xC31D shows 303 because the byte pair also
occurs by coincidence.)

## How the multimap trigger stub tests the bits

Disassembling the stub shows the trigger addresses are read as bytes and tested
at **bit 0**:

```
0156: movb RL1,0xc36e
015a: jnb  r1.0, 0x020e     ; clutch bit
015e: movb RL1,0xc374
0162: jnb  r1.0, 0x016e     ; cancel/set bit
```

So the existing trigger profiles need a RAM byte whose bit 0 carries the
signal. The port pin `0xFD02.4` is a **bit 4** input, so a pin-based trigger
needs a small stub variant (`movb RL1,0xFD02 ; jnb r1.4`) rather than just
another address. That is the next concrete patch to build; until then the pin
value is still useful for launch/NLS stubs that we write ourselves.

## Round 4 corrections

- **Speed candidates withdrawn**: disassembling the early code that writes
  `0xC3D8` shows those bytes are CAN *status bits* (`movb 0xC3D8,#1` / `#0xFF`),
  not a 16-bit speed word. The `0x480` writer compares words at `0xC3DE`, but
  that area is a status structure, so it is not safe to call it `fgmFGAKT`.
  Speed is still unresolved; next attempt is via the gear-ratio / LLR path.
- **Pin trigger stub**: the ECU's own instruction `9a 01 04 40` is
  `jnb 0xfd02.4, +0x40`. Patching the stub with the same bit-address bytes and a
  recomputed relative offset is possible, but Ghidra decodes the patched
  instruction inconsistently (`0xfd02.0xb`), so the encoding needs a real C166
  assembler before we ship a pin-trigger profile. Not worth risking a bricked
  trigger for a cosmetic feature.

## ADC raw values - fixed RAM slots

The ADC scan routine (0x2FD8C in 360447) converts six channels and stores each
result in RAM with a 0x20 stride:

```
2FDA0: mov 0xffa0,#0x102f      ; ADCON: start conversion
2FDA8: mov r1,#0xfea0          ; ADDAT
2FDA4: mov r0,#0xe004          ; slot 0
2FDB4: mov [r0+],[r1]          ; copy result
...
slots: 0xE004, 0xE024, 0xE044, 0xE064, 0xE084, 0xE0A4
```

These are **absolute RAM addresses** - the same hardware scan runs on every
EDC15P, so they are universal like the pins. Each slot holds the 16-bit raw ADC
value of one channel.

Pedal parameter block from the OLS (bank 1):

```
anwPWG_KAN  0x538AE  = 0x0030   (group + channel)
anwPWG_MAX  0x538B0  = 0x03C3   (963 raw max)
anwPWG_MIN  0x538B2  = 0x0000
anwPWG_GEB  0x538B4  = 0x0001
```

KAN = 0x0030 means AD channel 0, MUX group 3 (bits: low nibble channel, high
nibble group). That points at the first ADC slot, `0xE004`, as the pedal raw
value. To confirm, the next step is to find the PWG linearisation code that
reads one of the slots and applies `anwPWG_KL`; whichever slot it reads is
`mrmPWG_roh`.

The other slots are the other analog sensors (boost, IAT, coolant, fuel temp,
atmospheric), so this one routine gives us most of the "may need in future"
analog values at fixed addresses.

## Round 6: PWG parameter block per bank (370445)

```
bank 1      bank 2      bank 3
0x538AE     0x638AE     0x738AE   anwPWG_KAN  (0x0030)
0x538B0     0x638B0     0x738B0   anwPWG_MAX  (0x03C3)
0x538B2     0x638B2     0x738B2   anwPWG_MIN  (0x0000)
0x538B4     0x638B4     0x738B4   anwPWG_GEB  (0x0001)
```

`KAN = 0x0030` means AD channel 0 / MUX group 3, which points at the first ADC
slot `0xE004` as the likely pedal raw value. Confirmation is still pending: the
PWG linearisation code that reads the slot and applies `anwPWG_KL` has not been
isolated yet (the obvious `0xE004` references so far were byte coincidences in
unrelated code).

`ram_map.json` now has a top-level `universal` section with the pins, the six
ADC slots and the 370445 PWG parameters, plus the 218 per-file CAN tables.

## Round 8: ADC slot selector

There is a channel-index routine at `0x39C40` that picks the slot for the next
conversion:

```
index 0 -> bfldl 0 -> 0xE004
index 2 -> bfldl 2 -> 0xE024
index 3 -> bfldl 4 -> 0xE044
index 4 -> bfldl 6 -> 0xE064
index 5 -> bfldl 8 -> 0xE084
index 6 -> bfldl A -> 0xE0A4
```

(there are also `0xE0C4` and `0xE0E4` slots for the higher indices).

`anwPWG_KAN = 0x0030` decodes as MUX channel 3 / AD channel 0, and MUX 3 maps
to **`0xE044`** in the selector. So the pedal raw value is most likely
`0xE044`, not `0xE004` as earlier guessed. Both remain candidates until the
PWG linearisation caller is found; `0xE044` now has the better evidence.

This mapping also assigns the other sensors: the six slots are the six analog
channels in scan order, so once the pedal caller is isolated the remaining
slots (boost, IAT, coolant, fuel temp, atmospheric) can be labelled by
elimination.

## Round 9: ADC pointer and the xref wall

The selector routine stores the chosen slot pointer in **`0xD35C`**:

```
39CAE: mov 0xD35C,r0     ; r0 = 0xE004/0xE024/...
39CB2: mov 0xfece,#0x211 ; start conversion
```

So the current conversion target is readable at `0xD35C` (16-bit pointer), and
consumers can follow it instead of hard-coding a slot. A diagnostic message-ID
table also surfaced (`0x527EC`: `04 00 05 00 0B 00 0C 00 0D 00 0F 00 10 00
11 00`), which is the KWP message list from PG6 - a possible route to the
`fgmPGAKT` address later.

The wall: this Ghidra project has no code references (the C166 loader/analyser
did not build a reference database), so `FindRefsTo` returns nothing and we
cannot walk callers automatically. Finding the PWG caller therefore needs
manual call-pattern scanning, which is the next step.

## Round 10: ADC read function and its callers

The ADC read helper is at `0x39A44` (CPU `0x0B9A44`), reached with
`calls 0x0B9A44` (`da 0b 44 9a`). It takes a channel index, computes the slot
address as `0xE004 + 0x20*channel`, reads the raw value and masks it to 10 bits.

Only **three** call sites exist, all in the diagnostic block:

```
0x3B3CE  calls 0x0B9A44
0x3B436  calls 0x0B9A44
0x3B442  calls 0x0B9A44
```

So the "read arbitrary ADC channel" path is diagnostic-only. The normal sensor
processing reads the slots inline (`mov r0,#0xE0xx`), which is why searching
callers of the helper does not lead to the pedal code.

This also explains the earlier xref wall: the engine uses `calls` with the
segment encoded in the high address byte, and Ghidra's reference database did
not record them. Scanning the raw call bytes works.

## Where this leaves pedal

Pedal processing is inline code reading one of the slots, not a call to
`0x39A44`. The next step is to search the inline slot readers (0x39C40 region
callers) and match the one that applies `anwPWG_KL`, which pins down `0xE044`
vs `0xE004`.

## Consolidated status (round 11)

Confirmed and universal:

```
clutch          0xFD02.4      bit set = pressed         218/218
brake           0xFD26        nonzero = pressed         187/218
second input    0xFD1A                                  218/218
ADC slots       0xE004 + 0x20*k  six channels, raw 16-bit
ADC slot ptr    0xD35C        live pointer to chosen slot
ADC read fn     0x39A44       channel -> raw (diagnostic only)
CAN buffers     0x280/288/380/480 per SW  (218 files in ram_map.json)
shared RAM      absolute addresses identical across the 019 family
```

Open:

```
pedal mrmPWG_roh   candidate 0xE044 (anwPWG_KAN=0x30), 0xE004 still possible
speed fgmFGAKT     not resolved; diagnostic msg-id 0x000D table found at 0x527EC
coolant/boost/IAT  assign from ADC slots after pedal
IQ / rail          not started
```

The engine dispatches sensor processing through scheduler tables rather than
direct calls; direct `calls` to the ADC helpers exist only in the diagnostic
block, so caller tracing is exhausted for now without an emulator or a bench
read of the slots.

## How to finish the last two signals (bench probe)

Static tracing is exhausted for the sensor dispatch. The remaining step needs
the ECU live for a minute:

1. Load a known file and connect over CCP/KWP.
2. Read these RAM words while pressing the accelerator:
   - `0xE044` (pedal candidate from anwPWG_KAN=0x30)
   - `0xE004` (first slot, earlier candidate)
   - `0xD35C` (live ADC slot pointer - tells you which slot is being converted)
   The one that rises smoothly 0..~963 is the pedal raw value.
3. Read the engine speed words around `0xF962`/`0xF960` and compare against a
   tach reading to label `dzmNmit`.
4. For speed, read the candidate words in the 0x480 block and log the car
   rolling; the word that tracks km/h is `fgmFGAKT`.
5. The remaining ADC slots then fall out by elimination: boost rises with
   load, IAT/coolant move with temperature, fuel temp slowly.

Once those are labelled, the same `ram_map.json` `universal` block gets the
missing entries and the launch/NLS/antilag stubs can be written against fixed
addresses rather than per-SW guesses.

## What is still missing after 12 rounds

- pedal `mrmPWG_roh` (candidate 0xE044, needs bench confirmation)
- speed `fgmFGAKT` (needs bench confirmation)
- coolant / boost / IAT assignment (elimination after pedal)
- IQ / rail (not started)

## CAN signal map solves pedal and speed

The CAN frame spreadsheet (Motor 1/2/3) gives the byte layout:

```
0x280 Motor1  b0 torque bits | b1 engine torque | b2 rpm hi | b3 rpm lo
              b4 pedal 0-255 | b5 mech loss | b6 torque loss | b7 torque demand
0x288 Motor2  b0 mux | b1 coolant temp | b2 health | b3 vehicle speed
              b4 cruise target | b5 target idle | b6 actual torque
0x380 Motor3  b0 bits | b1 pedal % | b2 IAT | b3 wheel torque | b5 desired rpm
```

The ECU itself builds those frames, so the values are readable in the CAN
transmit buffer at a known per-SW address:

```
pedal          can280 + 2 + 4      (byte, 0-255)
rpm            can280 + 2 + 2/3    (word, /4)
vehicle speed  can288 + 2 + 3      (byte)
coolant temp   can288 + 2 + 1      (byte)
IAT            can380 + 2 + 2      (byte)
```

For 360763 that is pedal `0xC738`, VSS `0xC743`. This bypasses the unknown
`mrmPWG_roh` / `fgmFGAKT` RAM variables entirely and works on all 218 files
with a CAN buffer. The Tools card now shows these addresses per file.

Bench note: the frames are rebuilt every cycle, so the bytes follow the live
signals; the ECU's own scaling is in the spreadsheet (coolant = 0.75*v-48,
RPM = (hi*256+lo)/4, etc.).

## Correction: authoritative CAN layout (P127-PEA pages 10-12..10-18)

The spreadsheet had the Motor 1 byte off by one. Bosch's own layout:

```
0x280 Motor 1 (20 ms)
  b0 bits: S_KUP(3) S_KIK(2) F_PWG(1) S_LGS(0) + Q_ASR/S_ABS/S_EGS/F_MOM
  b1 MD_INN engine torque
  b2 N_MOT low
  b3 N_MOT high
  b4 MD_IN_O_EX torque without external interventions
  b5 PWGPBM pedal position (0-255, 0xFF error)
  b6 MD_ME_VERL mechanical loss
  b7 MD_REL relative driver torque

0x288 Motor 2
  b1 T_WTF coolant temp
  b2 brake/clutch/GRA bits (S_BRE bit0, S_BRK bit1, ...)
  b3 V_AKT_MO2 vehicle speed (0-255, 0xFF error)
  b5 N_LLBAS idle setpoint

0x380 Motor 3
  b1 T_AUS air temperature (IAT)
  b2 PWG_ROH raw pedal position
  b6 N_WUNSCH desired rpm
```

So the correct access is:

```
pedal (PWGPBM)     can280 + 2 + 5
pedal raw (PWG_ROH) can380 + 2 + 2
rpm                can280 + 2 + 2/3
vehicle speed      can288 + 2 + 3
coolant            can288 + 2 + 1
IAT (T_AUS)        can380 + 2 + 1
```

For 360763 (can280=0xC732, can288=0xC73E, can380=0xC74A) that is pedal
`0xC739`, raw pedal `0xC74E`, VSS `0xC743`, coolant `0xC741`, IAT `0xC74D`.
The in-app RAM card and `ram_map.json` were updated to these bytes.

## CK 360763 firmware-verified extraction (latest)

See [CK360763_VERIFIED_EXTRACTION.md](CK360763_VERIFIED_EXTRACTION.md) for the verified
ADC KAN→slot map (PWG 0xE044, LDF 0xE024, WTF/KTF/LTF group-0 block 0xE004), the Bosch
RAM signals/scales (IQ 0xC01E = 0.01 mg/Hub; SOI 0xC166 = 0.0234375 °KW/bit; boost actual
0xC16C = 1 hPa/bit; temperatures 0.05 °C/bit with -273.14 offset; pedal 0xC11A = 0.01 %/bit),
the diagnostic 0x23xx/0x0Fxx table at 0x72740, per-bank map addresses, and the remaining
engine-task runtime blocker. The older pedal candidates and the round 8–12 “open” items above
are superseded by that report.
