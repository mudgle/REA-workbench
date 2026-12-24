# The EEPROM (immo / coding) — separate from the flash

Two different memories are involved and they do not interact:

| memory | holds | tool | file |
|---|---|---|---|
| **flash** (1 MiB, 29F800) | code + calibration + our three-bank multimap | your flasher / `me7sum` | `multimap\out\*.bin` |
| **EEPROM** (512 B, 95040) | immobiliser data, coding, learned adaptations | `me7_95040.exe` | `eeprom\*.bin` |

Fitting the spare ECU means getting **both** right: the flash carries the maps, the EEPROM carries the
immobiliser. This folder only concerns the EEPROM.

## Tools

| tool | what it does |
|---|---|
| `tools\me7_95040\me7_95040.exe` | **ME7_95040 v1.31** – reads the 95040 (OBD or boot mode), writes it in **boot mode only**, prints `SKC` (the PIN), hidden `--immo-off` option |
| `tools\me7_95040\ME7EEPROM.exe` | companion build of the same family, same options |
| `tools\me7_95040\libgcc_s_dw2-1.dll` | MinGW runtime the tool imports; keep it beside the exe |

`me7_95040.exe --help`:

```
-p COMPORT   -b BAUDRATE (9600, 10400, 19200, 57600; default 10400)
   --OBD        read the EEPROM over the OBD port — READ ONLY in this mode
   --bootmode   program the EEPROM in boot mode
-r read      -w write      -s screen
   read:   me7_95040 --OBD -r -p 1 95040.bin
   screen: me7_95040 --OBD -p1 --screen
   write:  me7_95040 --bootmode -wp1 95040.bin
```

`--immo-off` is not in the help text; it is a hidden option that patches the immobiliser state before
writing.

## Do this first, before the original ECU leaves the car

```powershell
cd C:\me71\tools\me7_95040
.\me7_95040.exe --OBD -r -p 3 original_ecu.bin      :: -p <your COM port number>
```

**Reading works over the OBD port**, so this needs no boot mode and no disassembly. That file is your car's
own immobiliser data. With it you can always write it into the spare in boot mode and have a fully matched
ECU — no immo-off, no PIN, no forum dump:

```powershell
.\me7_95040.exe --bootmode -wp3 original_ecu.bin
```

Keep it in two places. It is the single most valuable file in this package.

## The files in `eeprom\`

| file | what it is |
|---|---|
| `donor-2023-4b0907551g-original.bin` | a dump from another car's ECU, found by searching the part number (2023, md5 `b4c36e33…`) |
| `4b0907551g-immo.bin` | that same dump after `me7_95040 --immo-off` (md5 `3988d20b…`) |

Verified by diff: the two differ in **exactly 8 bytes** —

| offset | 2023 dump | immo-off | meaning |
|---|---|---|---|
| `0x012`, `0x022` | `01` | `02` | immobiliser state byte, both record copies |
| `0x01E`, `0x02E` | `3A`, `39` | `39`, `38` | compensating byte, −1 each (record sum stays constant) |
| `0x1CE`, `0x1DE` | `8B 09`, `3A 03` | `7E FB`, `2C F5` | 16-bit trailer fields, recomputed by the tool |

Nothing else in 512 bytes changed, the immo secret area (`0x110`–`0x11F`) is untouched, and the identity
strings `"4B0907551G  "` / `"0001"` are intact. So the patch is the tool's own intended one and the image is
complete and self-consistent.

## What is proven, and what is not

**Proven:** the file is a structurally valid 95040 image for this part number; the immo-off patch is present
and internally consistent; if the file is a readback from the spare, the write landed byte-exactly.

**Not proven:** that this cluster accepts an immo-off ECU. The cluster is the immobiliser master in this
generation, so only the car decides. Signs:

| sign | meaning |
|---|---|
| immo lamp goes out, engine starts | the immo-off is accepted — done |
| immo lamp stays on / no start | cluster refuses; write `original_ecu.bin` into the spare instead |
| DTC **17978** "Engine start blocked by immobiliser" | same conclusion |

## Suggested sequence

1. `me7_95040 --OBD -r -p N original_ecu.bin` with the car's own ECU still fitted. Keep it.
2. Read the spare as well (`--OBD -r` with the spare powered) and keep that too.
3. Write the flash image (`multimap\out\mm_switch2_tunes_mil.bin`) with your flasher.
4. Write the EEPROM: `--bootmode -wp N eeprom\4b0907551g-immo.bin`, then read it back and diff — it must be
   identical to the file.
5. Fit the spare, ignition on, watch the immo lamp and the DTCs.
6. If the cluster refuses it: `--bootmode -wp N original_ecu.bin`, and the ECU is matched properly.
