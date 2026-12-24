# START HERE — at the car

Everything you need for the bench/car session, laid out for **`C:\me71`**. Extract the zip so it becomes
`C:\me71\` (not `C:\me71\me71\`), then the paths in this file and in every document are already correct.

## 1. First, unblock the tools

Windows marks files that came from a zip as "downloaded" and may refuse to run them:

```powershell
Get-ChildItem C:\me71 -Recurse -File | Unblock-File
```

If Defender quarantines `me7logger.exe` or `me7sum.exe` (unsigned Go/C binaries), allow them — nothing here
touches the network except the serial port.

## 2. Check the images before you flash anything

```powershell
cd C:\me71
.\tools\me7sum\ME7Check.exe .\multimap\out\mm_clone_stock.bin
.\tools\me7sum\ME7Check.exe .\multimap\out\mm_bank2.bin
```

Each must print `No errors found. File is OK.` If one does not, stop — do not flash it.

| image | MD5 | what it is |
|---|---|---|
| `multimap\out\mm_clone_stock.bin` | `fe80c030c55b98cc323a60bd9e734601` | redirect active, bank 2 = byte copy of stock |
| `multimap\out\mm_delta0.bin` | `124ca78349bca7e5ad491a39a5aad6c0` | redirect inert, layout test only |
| `multimap\out\mm_switch2_vendor.bin` | `1919a0b34480ab0637cd9b68fad92a7b` | **switchable: switch OFF = stock, ON = vendor Stage1** |
| `multimap\out\mm_switch2_carread.bin` | `94897c672cbe71ce391885f338004c2d` | switchable, ON = car-read Stage1 |
| **`multimap\out\mm_switch2_tunes.bin`** | `7e0c95047a963b6ce67aaf4dfdc407f3` | **both Stage1 tunes: OFF = vendor (`0c64340f`), ON = car-read (`d4fbc104`)** |
| `multimap\out\mm_switch2_tunes_inv.bin` | `efd41a3cac398b33937f0c634d6fdc68` | same, polarity swapped: OFF = car-read, ON = vendor |
| **`multimap\out\mm_switch2_tunes_mil.bin`** | `7bf20c8305ea663d34f16af66eb45ae0` | same as `mm_switch2_tunes` **plus the MIL flash** - recommended |
| `multimap\out\mm_switch2_tunes_mil_inv.bin` | `8c0299aaa2ca6e0bf3765a5d2ce698e4` | same, inverted, plus MIL flash |
| `multimap\out\mm_bank2.bin` | `404d2f25cbd97ca5382251be56af5521` | vendor Stage1 active |
| `multimap\out\mm_bank3.bin` | `55e4f2cadb3033d0f9e132ba532784f7` | car-read Stage1 active |

Verify any of them with `Get-FileHash <file> -Algorithm MD5`. `MANIFEST.md5` lists the MD5 of every file in
this folder, so the copy on the laptop can be checked as a whole:

```powershell
cd C:\me71
Get-Content .\MANIFEST.md5 | ForEach-Object { $h,$p = $_ -split '\s+',2; if ((Get-FileHash $p -Algorithm MD5).Hash -ne $h) { "MISMATCH $p" } }
```

## 3. Flash order

1. **`mm_switch2_tunes_mil.bin`** — both Stage 1 tunes, chosen by the cruise main switch, and the MIL
   flashes to confirm the change (1 flash = ON position, 2 flashes = OFF position):
   OFF = vendor Stage1 (`0c64340f`, the one already running), ON = car-read Stage1 (`d4fbc104`).
   Only two positions, both tuned, no stock fallback — recovery is flashing the master back.
   Use `mm_switch2_tunes_inv.bin` if the polarity feels backwards.
2. **`mm_clone_stock.bin`** — the zero-risk control: start, idle and drive exactly like stock, no DTCs.
   It proves the redirect with a byte-identical copy. Worth one flash if anything ever looks off.
3. If anything is odd, flash `mm_delta0.bin` to separate "layout accepted" from "redirect correct".
4. `mm_switch2_vendor.bin` — stock vs vendor Stage1 (OFF = stock, ON = tune). Useful if you ever want a
   stock position in the switch. Toggle it at idle or light load, never under boost.
5. `mm_bank2.bin` / `mm_bank3.bin` — baked single-bank versions, to compare "switched" against
   "always tuned" if something looks off.

Details and expectations: `multimap\FLASH.md`.

## 4. Log the cruise switch

```powershell
cd C:\me71\multimap\log
$L = "C:\me71\tools\me7logger\me7-logger-0.1.1-windows-amd64\me7logger.exe"

# find the cable / port
& $L usb

# smoke test: connect, ident only
& $L -c 0 cruise_switch.cfg

# the log (Ctrl-C to stop)
& $L cruise_switch.cfg
```

Then summarise the CSV:

```powershell
python summarize.py logs\cruise_switch_<date>_<time>.csv
```

No Python on the laptop? The CSV opens in Excel; the `TIME` column is seconds, the switch columns are 0/1.
Send me the CSV and I will do the analysis. Python is only needed for `summarize.py` and for rebuilding
images (section 7).

What to do during the log (standstill, note engine on/off): 10 s with the switch off → ON for 5 s → OFF 5 s →
SET tap → SET tap → RES tap → brake press → SET with the switch on → switch OFF and select D.
Full walkthrough and troubleshooting: `multimap\log\README.md`.

## 4a. The switchable image

`mm_switch2_vendor.bin` = **cruise main switch OFF → stock, ON → vendor Stage 1**, decided live by 26 tiny
stubs that test `S_fgrhs` (bit 15 of `0xFD7E`) at every calibration page load. Fail-safe: if the bit never
reads as set, the car simply stays stock — no invalid pointer is possible.

Test it with the logger running: flip the switch and watch `S_fgrhs` (should follow) and `rl_w` (load).
If the map does not change, the log tells you whether the bit is where the definition says.
Usage rules, limits (2 banks, no gating, no MIL) and the diagnostic path: `multimap\FLASH.md` §4a.

## 4b. The EEPROM (immo / coding)

Separate from the flash, and the thing that decides whether the spare ECU will actually start the car:

```powershell
cd C:\me71\tools\me7_95040
.\me7_95040.exe --OBD -r -p 3 original_ecu.bin     :: do this BEFORE the original ECU leaves the car
```

Reading works over the OBD port; writing needs boot mode. Keep `original_ecu.bin` - with it you can always
write your own immo data into the spare and have a matched ECU, whatever else happens.
Files and full detail: `EEPROM.md`, `eeprom\`.

## 5. Recovery

`definition\4B0907551G-350241-original.bin` is the untouched stock read (MD5 `2a4202b8f8bc2b7ae70210460c79f2af`,
`ME7Check` clean). Flash it back over boot mode if an image misbehaves. Keep the read of the spare ECU too if
you have it.

## 6. What is in here

```
C:\me71\
  START-HERE.md              this file
  definition\
    4B0907551G-350241.ecu    me7logger measurement list for this exact SW (HW 0261206380 / SW 1037350241)
    4B0907551G-350241-original.bin   stock master = recovery image
  multimap\
    out\                     the four flash images + checksum map
    log\                     cruise_switch.cfg, summarize.py, README.md (walkthrough)
    FLASH.md                 flash order, expectations, recovery
    HOOKS.md                 how the redirect works (579 page constants, no inserted code)
    SEALING.md               why me7sum cannot seal these and what does
    STATUS.md, PLAN.md, ...  full project record
    tools\scripts\           mm_build / mm_seal / mm_verify / mm_locate / mm_audit_far
    analysis\                the census and audit evidence
  tools\
    me7logger\me7-logger-0.1.1-windows-amd64\   logger (keep config\ beside the exe)
    me7sum\                  me7sum.exe + ME7Check.exe
    me7_95040\               EEPROM reader/writer + DLL (immo, SKC, --immo-off)
  eeprom\                   the donor dump and the immo-off image
  EEPROM.md                 immo/coding: what to read first, what was verified
  gen\, tuner\               the two tune files, so the build script still runs from here
```

## 7. Rebuilding an image (only if needed)

```powershell
cd C:\me71\multimap
python tools\scripts\mm_build.py --master C:\me71\definition\4B0907551G-350241-original.bin `
    --bank2 C:\me71\gen\4B0907551G-350241-stage1.bin `
    --bank3 C:\me71\tuner\tuner-stage1.bin --delta 0x1E --out out\mm_bank2.bin
python tools\scripts\mm_verify.py C:\me71\definition\4B0907551G-350241-original.bin out\mm_bank2.bin 0x1E
```

This needs Python 3.8+ (no third-party packages). `banks.json` already points at the paths above.

## The MIL flash

`mm_switch2_tunes_mil.bin`:

* key-on with the switch OFF -> nothing
* switch OFF -> ON -> **one flash** (the ON-position tune is now active)
* switch ON -> OFF -> **two flashes** (the OFF-position tune is now active)

Nothing stays lit, and the lamp is only driven for the duration of a flash, so a genuine fault light is not
hidden. If the flashes look too fast or too slow, tell me - it is one constant (`--mil-phase`) and a rebuild.
