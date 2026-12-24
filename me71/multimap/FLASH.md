# Files to flash on the spare ECU

Every file here is a **complete 1 MiB image**: it already contains all three tunes (bank 1 = stock at
`0x810000`, bank 2 = vendor Stage1 at `0x888000`, bank 3 = car-read Stage1 at `0x898000`), the 579 page
constants that make a selected bank active, and valid checksums. The only thing that differs between them is
**which bank the reads point at** — i.e. which tune is active.

| file | active bank | what it proves | risk |
|---|---|---|---|
| `mm_delta0.bin` | 1 (stock) | new layout + checksums are accepted; nothing else changed | **none** — reads still land on bank 1 bytes |
| **`mm_clone_stock.bin`** | 2, **filled with a verbatim copy of stock** | **the whole redirect works** — every calibration read goes through the shifted page, and the data is byte-identical to stock | **none** — same calibration, only the address path changes |
| **`mm_switch2_vendor.bin`** | **switchable: OFF = stock, ON = vendor Stage1** | the whole feature: two tunes, chosen live by the cruise main switch | tuned map only while the switch is ON; toggle at low load |
| **`mm_switch2_tunes.bin`** | **switchable: OFF = vendor Stage1, ON = car-read Stage1** | both Stage1 tunes in one image, no stock position | both positions are tuned; toggle at low load |
| `mm_switch2_tunes_inv.bin` | switchable: OFF = car-read, ON = vendor | same, other polarity | same |
| **`mm_switch2_tunes_mil.bin`** | same as `mm_switch2_tunes` **+ MIL flash** | tells you which tune you just selected | one lamp flash during a change |
| `mm_switch2_tunes_mil_inv.bin` | same, inverted, + MIL flash | same | same |
| `mm_switch2_carread.bin` | switchable: OFF = stock, ON = car-read Stage1 | same, with the second tune | same |
| `mm_bank2.bin` | 2 (vendor Stage1, `0c64340f`) | the tune itself, baked | real tune — boost/limiter changes |
| `mm_bank3.bin` | 3 (car-read Stage1, `d4fbc104`) | the second tune, baked | real tune |

| file | size | md5 |
|---|---|---|
| `mm_delta0.bin` | 1048576 | `124ca78349bca7e5ad491a39a5aad6c0` |
| `mm_clone_stock.bin` | 1048576 | `fe80c030c55b98cc323a60bd9e734601` |
| `mm_switch2_vendor.bin` | 1048576 | `1919a0b34480ab0637cd9b68fad92a7b` |
| `mm_switch2_carread.bin` | 1048576 | `94897c672cbe71ce391885f338004c2d` |
| `mm_switch2_tunes.bin` | 1048576 | `7e0c95047a963b6ce67aaf4dfdc407f3` |
| `mm_switch2_tunes_inv.bin` | 1048576 | `efd41a3cac398b33937f0c634d6fdc68` |
| `mm_switch2_tunes_mil.bin` | 1048576 | MD5 in `MANIFEST.md5` |
| `mm_switch2_tunes_mil_inv.bin` | 1048576 | MD5 in `MANIFEST.md5` |
| `mm_bank2.bin` | 1048576 | `404d2f25cbd97ca5382251be56af5521` |
| `mm_bank3.bin` | 1048576 | `55e4f2cadb3033d0f9e132ba532784f7` |

All eight pass `ME7Check.exe` ("No errors found") and `mm_verify.py` (74/74 checksums, 0 bytes outside the
whitelist).

## 4a. The switchable build (2 banks)

`mm_switch2_vendor.bin` / `mm_switch2_carread.bin` are the same images as the baked ones plus **26 stubs**
(42 near sites, 24 far helpers) that do:

```
jnb 0xFD7E.15, stock      ; S_fgrhs, the cruise main switch. It is a level, not a tap.
ON  -> page 0x222 (bank 2)  or 0x226 (bank 3, carread build)
OFF -> page 0x204..0x207 (stock)
```

26 stubs, ~500 bytes of code, everything else untouched; `ME7Check` clean, and every stub was disassembled
back from the built image to prove the branch lands where intended.

**How it behaves**

* switch **OFF** → stock calibration, exactly as the car is today.
* switch **ON** → every calibration read comes from the selected bank. This happens the moment the switch
  changes, so it is equally "cruise main switch = tuned".
* The switch is the *level* of the stalk main switch, so there is nothing to latch and nothing to persist:
  key-on with the switch on = tuned; key-on with it off = stock.
* **Toggle it at idle or at light load, not under boost.** A level selector applies immediately: a switch
  while the engine is making boost can leave one calculation with a mix of the two calibrations (the torque
  model reads several tables in one pass). That is the known hazard the edge-triggered 3-bank design gates
  with overrun. As a driver rule: flip the switch, then drive.

**Fail-safe**

If the bit never reads as set, the car simply stays on stock — no bad pointer, no hard fault: the stub always
writes one of two valid page values. So the worst case is "the switch does nothing", which the log tells you
immediately.

**How to test it on the spare ECU**

1. Flash `mm_switch2_vendor.bin`, leave the stalk switch OFF. Expect stock behaviour, no DTCs.
2. Start the log (`multimap\log\cruise_switch.cfg`), watch `S_fgrhs`, flip the main switch, and watch
   `rl_w` / boost: the engine should start using the tuned calibration while the switch is on.
3. If it does not switch, the log shows whether `S_fgrhs` ever goes to 1 — if it never does, the bit is not
   where the definition says, and the log is exactly what is needed to move it.

**MIL indication**

`mm_switch2_tunes_mil.bin` adds the lamp tell to the tune-to-tune selector:

| event | lamp |
|---|---|
| key-on with the switch OFF | nothing |
| switch OFF -> ON | **1 flash** (car-read Stage1 selected) |
| switch ON -> OFF | **2 flashes** (vendor Stage1 selected) |
| key-on with the switch ON, after the battery was off | one flash |

The lamp is only driven for the duration of a flash and is left alone otherwise, so a real MIL fault is never
hidden. If the flash rate looks too fast or too slow on the car, it is one constant (`--mil-phase`), and a
rebuilt image is a minute's work. Mechanism, addresses and encodings: [`HOOKS.md`](HOOKS.md) §10.

**Tune-to-tune variant (no stock position)**

`mm_switch2_tunes.bin` puts **both Stage1 calibrations** under the switch:

| switch | page | tune |
|---|---|---|
| OFF | `0x222` (bank 2, `+0x1E`) | vendor Stage1 (`0c64340f`) |
| ON | `0x226` (bank 3, `+0x22`) | car-read Stage1 (`d4fbc104`) |

`mm_switch2_tunes_inv.bin` is the same with the two positions swapped. Build either with
`--delta <ON> --off-delta <OFF>`; the stubs then carry two page constants:

```
0A9000  9A 3F 03 F0   jnb 0xfd7e,0xf,0x0a900a
0A9004  E6 00 26 02   mov 0xfe00,#0x226      ; switch ON  -> car-read
0A9008  DB 00         rets
0A900A  E6 00 22 02   mov 0xfe00,#0x222      ; switch OFF -> vendor
0A900E  DB 00         rets
```

Both positions are a tuned calibration, so there is no "stock" fallback in the switch itself — recovery is
always flashing the master back. Nothing else changes: bank 1 still holds the stock calibration untouched.

**What this build is not**

* only **two** banks (stock + one tune); the third tune needs a state byte and edge detection.
* no MIL display, no persistence beyond the switch position.
* the 7 unexplained `EXTP` page loads in `r3`/`r7`/`r9` (`HOOKS.md` §6) are still on bank 1 — if one of them
  feeds a map you are tuning, that map will not follow the switch.

## Suggested test order

1. **`mm_clone_stock.bin`** — the one file that answers "is the redirect right" with no tuning risk.
   *Expect:* starts, idles, drives exactly like stock; no DTCs; no MIL.
   *Why it matters:* the redirect is fully armed (`+0x1E`), so every one of the 579 calibration reads now
   goes to `0x888000…` instead of `0x810000…`. If that copy is byte-identical to stock, the engine must
   behave identically — so any difference means the redirect is wrong, not the tune.
2. If it misbehaves, flash `mm_delta0.bin` instead: redirect inert (`+0x00`), only the layout and checksums
   are exercised. It isolates "layout/seal accepted" from "redirect correct".
3. **`mm_switch2_vendor.bin`** — the actual feature: switch OFF = stock, ON = vendor Stage1, decided live by
   the cruise main switch. *Expect:* no change with the switch off; with it on, boost target and limiter
   follow the tuned calibration. Log `S_fgrhs` + `rl_w` while flipping it (see `log/`).
4. `mm_switch2_carread.bin` — same, with the second tune; use it if the car-read stage 1 is the one you want
   to drive.
5. `mm_bank2.bin` / `mm_bank3.bin` — baked single-bank versions. Only useful to compare "switched" against
   "always tuned" if something looks off.

## Recovery

The master read is never modified:
`C:\REA\me71\definition\4B0907551G-350241-original.bin` (md5 `2a4202b8f8bc2b7ae70210460c79f2af`, verified by
`ME7Check`). Keep it and the original read of the spare ECU (`me7.1-autosta luettu.bin`) at hand; any of these
images can be replaced by flashing the stock read back in boot mode.

## What is *not* in these files yet

* **A third bank.** The selector is two-position (stock / one tune). Three tunes need a stored bank index
  (a RAM byte that must be proven free), edge detection on the switch, and the MIL display — WP4 proper.
  The stub machinery, the encodings and the fail-safe switch test are all in place, so this is a layer on
  top, not a new mechanism.
* **Overrun gating.** The level selector applies the moment the switch moves. The 3-bank design gates the
  change to overrun/idle; until then the rule is "toggle at light load".
* **MIL indication** of the selected bank.
* **The 7 unexplained `EXTP` page loads** in `r3`/`r7`/`r9` (`HOOKS.md` §6). They stay on bank 1. If one of
  them feeds a map you care about, that map will not follow the switch — which is the one thing a log would
  show up.

What is worth logging on the spare ECU now, for the 3-bank step, while you are in there: `S_fgrhs` (cruise
main switch), `S_fgrsv` (SET), `S_fgrwb` (RES), `B_br` (brake test switch), `B_fs` (P/N vs D), `vfzg` (speed)
while toggling the stalk in P, N and D. A ready-to-run session is in [`log/README.md`](log/README.md).
