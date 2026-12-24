# Build status — 2026-12-08

## Verdict

Three images are built, sealed and verified, and the redirect mechanism no longer inserts any code:

| image | delta | redirect | `ME7Check` | `mm_verify` |
|---|---|---|---|---|
| `out/mm_delta0.bin` — bank 1 (must behave like stock) | `+0x00` | 579 constants | **No errors found** | PASS |
| `out/mm_clone_stock.bin` — bank 2 = verbatim stock calibration | `+0x1E` | 579 constants | **No errors found** | PASS |
| `out/mm_bank2.bin` — vendor Stage1 calibration active | `+0x1E` | 579 constants | **No errors found** | PASS |
| `out/mm_bank3.bin` — car-read Stage1 calibration active | `+0x22` | 579 constants | **No errors found** | PASS |
| `out/mm_switch2_tunes_mil.bin` — tunes selector **+ MIL flash** | `+0x22`/`+0x1E` | 26 stubs + 1 driver | **No errors found** | PASS |

Which to flash first, and why: [`FLASH.md`](FLASH.md).

Two documents explain the two hard parts:
[`HOOKS.md`](HOOKS.md) (how the calibration reads are redirected) and [`SEALING.md`](SEALING.md)
(why `me7sum` cannot seal these images and what does).

## Done

| item | state |
|---|---|
| bank assignment | fixed (`banks.json`): 1 original, 2 vendor Stage1, 3 car-read Stage1 |
| locator (WP1) | `mm_locate.py` — 37+5 near, 24 far on this image; validated on 4B0T / 8D0L |
| **far-path census** | `mm_audit_far.py` — 421 `EXTP`, 542 pointer pairs, 24 helpers, 2 register conventions |
| redirect design | **579 in-place page-constant rewrites**, no inserted code (see `HOOKS.md`) |
| builder (WP2/WP3) | `mm_build.py` — clone banks, redirect constants, seal, in one step |
| sealing (was blocked) | `mm_seal.py` — 74-record map from the master, self-tested, idempotent |
| verifier | `mm_verify.py` — identity, banks, redirects, checksum-pointer safety, 74 checksums, diff whitelist |
| stub mode (WP4 path) | `mm_build.py --mode stub` — 24 far + 42 near stubs, correct encodings, verified |

## What changed in this round

1. **Sealing unblocked.** `me7sum` refuses to seal any image containing a cloned calibration block: 68 of the
   74 checksum fields live *inside* `0x810000–0x81FFFF`, so cloning duplicates every descriptor and its
   pattern search gives up (`UNDEFINED`) without writing. `mm_seal.py` seals from the master's record map
   instead; it rewrites exactly the 74 mapped fields and proves its model by reproducing all 73 computed
   records of the untouched master. Details: [`SEALING.md`](SEALING.md).
2. **The redirect was redesigned after measurement.** The plan called for 66 inserted `CALLS` stubs. The
   census showed the compiler's page constants can simply be rewritten: 4 bytes → 4 bytes, 579 sites, no
   code, no register side effects, idempotent. Evidence and trade-off table: [`HOOKS.md`](HOOKS.md).
3. **A real defect was found and fixed.** Four of the 24 far helpers (`0x8045CA`, `0x80463E`, `0x8046B2`,
   `0x80474E`) take a second pointer in `r14`/`r15` for the *axis*; a stub that only shifted `r13` would
   have read the table from bank N and its breakpoints from bank 1. The literal rewrite covers them
   automatically; the WP4 stub path now shifts the per-helper register set.
4. **A second defect was found in the old near stub.** `mov 0xfe00,r2` had been encoded `F6 02 00 FE`, which
   Ghidra decodes as `mov 0xfe00,0xfe04` — the stub never wrote DPP0/DPP1. The verified encoding is
   `F6 F2 00 FE`; stub mode now uses the stock immediate form (`E6 00 <lo> <hi>`, 10-byte near stub).
   The shipped images do not use stubs at all.

## Verification gates (all green, reproducible)

```
mm_seal --self-test on the master ........ 73/73 records reproduced, PASS
seal the clean master .................... output byte-identical (idempotent)
flip 1 byte in a bank, then verify ....... 71/74 records, RESULT: FAIL  (gate is not vacuous)
mm_delta0 / mm_bank2 / mm_bank3 .......... 37+5+479+58 redirects, 87 checksum pointers untouched,
                                           74/74 checksums, 0 bytes outside whitelist
ME7Check on all three .................... No errors found. File is OK.
stub mode build + verify ................. 24/24 far stubs, 42/42 near hooks, 74/74 checksums
```

## Next steps

| # | step | gate |
|---|---|---|
| 1 | bench-flash `out/mm_delta0.bin` | starts, idles, drives like stock, no DTCs — proves banks + redirect + seal are harmless |
| 2 | bench-flash `out/mm_bank2.bin` | boost target / lambda / ignition follow bank 2; no DTCs |
| 3 | log `B_fs`, `S_fgrhs`, `vfzg`, `B_br` with me7logger while toggling the stalk in P/N/D | confirms the switch bits on this car |
| 4 | review the 7 unexplained `EXTP` page loads in `r3`/`r7`/`r9` (`HOOKS.md` §6) | no map left on bank 1 when a bank is selected |
| 5 | WP4 driver layer (`--mode stub` + RAM delta) | switching parked, then overrun-gated |
| 6 | WP5 EEPROM persistence | 20 power cycles, value stable |

## Open decisions

1. Persistence: RAM-only for the first build (recommended) or EEPROM from the start.
2. Transition: standstill-only first (recommended) or overrun-gated from the start.
3. Descriptor normalisation inside the clones: not needed if the app's verifier keeps using absolute
   pointers; implement only if a bench test shows a selected bank tripping a checksum complaint
   ([`SEALING.md`](SEALING.md) §5).

## Selector builds (2 banks, live switching)

| image | behaviour | access | `ME7Check` |
|---|---|---|---|
| `out/mm_switch2_vendor.bin` | cruise main switch OFF = stock, ON = vendor Stage1 | 26 stubs (`jnb 0xFD7E.15`) | No errors found |
| `out/mm_switch2_carread.bin` | same, ON = car-read Stage1 | 26 stubs | No errors found |

`mm_verify.py --mode=sel2` passes on both (24/24 far stubs, 42/42 near hooks, 74/74 checksums, clean diff) and
the stubs were disassembled back from the images (`analysis/sel2_disasm.txt`). Design and limits:
[`HOOKS.md`](HOOKS.md) §9; usage and the toggle-at-light-load rule: [`FLASH.md`](FLASH.md) §4a.

## MIL indication (`--mil`)

| event | lamp |
|---|---|
| key-on, switch OFF | nothing |
| switch OFF -> ON | 1 flash |
| switch ON -> OFF | 2 flashes |

204-byte driver at `0x8AC000`, hooked at `0x85C81C` (entry of the input-mirror block, replayed), state in the
free RAM tail at `0x383F42`, lamp = `B_mil` `0xFD1C.13`, written only during a burst. Built and verified:
`out/mm_switch2_tunes_mil.bin` and `..._mil_inv.bin`. Design, addresses and the encoding traps:
[`HOOKS.md`](HOOKS.md) §10. The only bench-tunable constant is `--mil-phase` (flash timing).
