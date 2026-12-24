# ME7.1 multimap — consolidated plan

**ECU:** Bosch ME7.1 `4B0907551G` · HW `0261206380` · SW `1037350241` · Audi A6 2.7T **tiptronic** · 1 MiB
flash · Infineon C167CR (C16x).
**Master binary:** `2a4202b8f8bc2b7ae70210460c79f2af` (`X22k6` / `Dstb1g` / 270599) — the read from your car.
**Goal:** 3 selectable tunes, switched from the **cruise main switch** (no clutch — the car is automatic),
ideally also while driving.

This plan merges four independent information sources:

| layer | source | what it gives us |
|---|---|---|
| 1. reference mechanism | the EDC15P multimap in `fixed multimap-3-files ….BIN` (`docs/REVERSE_ENGINEERING.md`) | the *concept* — clone calibration, switch pages, hook, persist, display |
| 2. platform prior art | NefMoto ME7 threads (2012–2026), Audi-Sport commercial switchable maps | proven UI, proven trigger, proven failure modes |
| 3. definitions | `files.s4wiki.com/defs/`, `me7info` v0.1.1 (local) | verified map lists for the reference boxes, incl. `8D0907551L-0001` "verified 100%" |
| 4. this image | byte-level scans in `analysis/` | the exact addressing paths, hook counts, free space, signals |

---

## 1. What is established

| # | Fact | Confidence | Evidence |
|---|---|---|---|
| 1 | A 3+ map multimap on **ME7.1 2.7T** is a solved problem in public: 4 map sets, cruise stalk, MIL/EPC display, works while driving | public | [NefMoto 2872](http://nefariousmotorsports.com/forum/index.php?topic=2872.0) — built on `8D0907551L`/`M` |
| 2 | **Cruise main switch alone** has been used as the selector on ME7 (4-byte patch, `LDRXN`↔`LDRXNZK`) | public | [NefMoto 23971](http://nefariousmotorsports.com/forum/index.php?topic=23971.0) |
| 3 | Switching while the engine runs is possible but was *earned*: one contributor's routine "would die after about 5 seconds" | public | same thread, reply by imolasb5 |
| 4 | Calibration bank is `0x810000–0x81FFFF` (64 KiB, 4 pages), pure data, no code executed from it | measured | 0 `CALLS`/`JMPS` with segment `0x81` |
| 5 | Two addressing paths: near (`DPP0=0x204`, 37 sites; `DPP1=0x205`, 5 sites) and far (`R13` + `extp r13,#n`, 27–35 helper routines, 484 pointer pairs) | measured | `analysis/ptrscan2.txt`, `analysis/hooks.txt` |
| 6 | **The architecture is family-wide, the addresses are not**: 4B0G, 4B0T and 8D0L all have exactly 37 `DPP0=0x204` and 5 `DPP1=0x205` writes and the same page set, but the helper routines sit at different addresses (G `0x803FCE`, T `0x80481E`, L `0x80481A`). T and L are actually the **`22m` layout** (`40/1/ME7.1/5/6005.0x//22m/…`), a different code build from your `X22k6` — same architecture, unrelated addresses | measured | `analysis/family.txt`, `analysis/hookmap_*.json` |
| 7 | 489 KiB free flash, two clean 64 KiB banks at `0x888000` / `0x898000`, inside checksum coverage | measured | `analysis/dppscan.txt` |
| 8 | 93 of 137 located objects are on the far path (boost/lambda/knock/idle), 44 on the near path (ignition/torque/MAF) | measured | `analysis` + 4B0G model |
| 9 | All needed driver signals exist on the automatic: cruise main/SET/RES/OFF, brake switch, P/N, speed, gear, rpm | measured | `4B0907551G-350241.ecu` |
| 10 | A `verified 100%` definition exists for the reference box `8D0907551L-0001` (automatic, 212 maps); we regenerated 386 located maps locally | verified + measured | `defs/8D0907551L.json` |
| 11 | `me71/stock/4B0907551G.bin` is a **different software** (`X22kb`, 23.11.1999), not your file — must not be used as a bank | measured | ID block compare |

---

## 2. Architecture decision

**Primary: whole-bank page switching** (clone the 64 KiB calibration block of each tune, shift page deltas).

| criterion | bank switch (primary) | map-set address table (fallback) |
|---|---|---|
| how a "tune" is supplied | **the calibration block of any tune file for this SW** — no map knowledge | curated list of maps, duplicated |
| risk of a half-switched tune | **eliminated** — all 137 objects switch together | real (ignition switched, lambda forgotten) |
| code cost | 579 in-place page constants, no code inserted | patches per map, per tune |
| flash cost | 64 KiB / tune (we have 2 slots) | ~4 KiB / set |
| public precedent | none on ME7 (only the EDC15P analogue) | yes, on this engine family |
| blast radius of a mistake | 579 page constants are shared by every calibration read | contained to the patched maps |

Rationale: a tune arrives as a *whole file*, not a map list. Bank switching makes the feature
"3 files in → 1 file out", and makes a mixed tune impossible. The map-set route stays as the documented
fallback and — importantly — as the **source of the proven user interface** (trigger, display, conventions).

**Decision:** build the bank switch; borrow the UI from the map-set work; keep `8D0907551L` as the
cross-check reference because it is the verified, automatic box that the public multimap was built on.

---

## 3. Technical design

### 3.1 Flash map and banks

| bank | CPU range | pages | delta | content |
|---|---|---|---|---|
| 1 | `0x810000–0x81FFFF` | `0x204–0x207` | `0x00` | master / stock (kernel's own copy) |
| 2 | `0x888000–0x897FFF` | `0x222–0x225` | `+0x1E` | tune A |
| 3 | `0x898000–0x8A7FFF` | `0x226–0x229` | `+0x22` | tune B |

* Stub, delta table and state go in `0x8A9000+` (still erased, outside the banks).
* A bank = `file[0x10000:0x20000]` of a tune binary for **SW 1037350241 only**.
* Bank 1 is never rewritten; if the whole feature is ignored, the car runs stock.

### 3.2 Self-locating installer (no fixed offsets, ever)

From fact #6: addresses differ between images, so the installer derives everything per image:

1. **Bank-1 boundaries** — from the block-checksum table at `0x81FC00` / the `0x81`-segment reference scan.
2. **Far hooks** — find all `mov r12,#lo` + `mov r13,#0x206|0x207` + `CALLS target` patterns; the distinct
   targets are the helper routines (35/35/33 found in G/T/L). Emit one hook per target.
3. **Near hooks** — every word-aligned `E6 00 04 02` (`mov dpp0,#0x204`) and `E6 01 05 02`; 37 + 5 expected.
4. **Sanity gate** — refuse to build if the counts deviate from the reference band (e.g. 30–40 DPP0 sites,
   25–40 helpers), or if any hook address falls inside the calibration bank.

This makes the tool portable across the whole 4B0/8D0 ME7.1 family and is the exact discipline the public
checklist demands ("do not copy hook offsets from another binary").

### 3.2a Addressing map derived for the master (WP1 output)

`mm_locate.py` + `mm_audit_far.py` on `2a4202b8` → `analysis/hookmap_4B0907551G.json`,
`analysis/far_census.txt`:

| class | count | addresses / notes |
|---|---|---|
| near `dpp0,#0x204` | **37** | `0x800616 … 0x878C44` |
| near `dpp1,#0x205` | **5** | `0x80DC08 … 0x878C20` |
| far `r13,#0x206/0x207` | **479** | 397 × `0x206`, 82 × `0x207` |
| far `r15,#0x206/0x207` | **58** | 55 × `0x206`, 3 × `0x207` — the *axis* pointer of four 2-D helpers |
| **total redirected page constants** | **579** | see [`HOOKS.md`](HOOKS.md) |
| far helper routines | **24** | `0x803D9A … 0x804EA8`; 20 take r12/r13, 4 also take r14/r15 |

The same tools on the other two images find 37+5 near sites and a 25-target far path at different addresses
(`22m` layout) — which is why the *counts* are validated but every address is re-derived per image.

### 3.3 Redirect mechanism — rewrite the page constants

**Measured finding that replaces the original hook design** (details and evidence in [`HOOKS.md`](HOOKS.md)):
the redirect needs no inserted code at all.

* **Baked builds (WP2/WP3, shipped):** rewrite the compiler's own page constant in place —
  `mov DPP0,#0x204` → `+#delta`, `mov DPP1,#0x205` → `+#delta`, `mov r13,#0x206|0x207` → `+#delta`,
  `mov r15,#0x206|0x207` → `+#delta`. **579 four-byte rewrites, zero bytes of new code.** No instruction
  boundary risk beyond the immediate itself, no register side effects, idempotent by construction, and no
  way to leave an `EXTP` prefix armed across a `RETS`.
* **Must not be redirected:** the 87 absolute calibration pointers built in `r4`/`r5` and `r8`/`r9` for the
  ECU's own checksum walker. Shifting those would make the ECU verify bank N against bank 1 values.
  `mm_verify.py` asserts they stay byte-identical to the master.
* **Runtime switching (WP4):** `--mode stub` inserts `CALLS` stubs so a RAM value can be added at run time.
  The stub must shift the helper's *own* page register set (`analysis/far_regs.json`): 20 helpers need
  `r13`, four also need `r15`. Correct encodings are in `HOOKS.md` §7 — the previous stub encoding of
  `mov 0xfe00,r2` was wrong (`F6 02 00 FE` decodes as `mov 0xfe00,0xfe04`).
* Every site is re-disassembled after patching (Ghidra C166 headless) and compared against the original.

### 3.4 Trigger — cruise main switch only

```
bank = EEPROM value, else 1 (stock) at every key-on / RAM clear
rising edge on S_fgrhs (0xFD7E.15), debounced, >= 2 s of "off" before it counts
   -> bank = (bank % 3) + 1
   -> MIL flashes bank times
   -> save
```

Nothing else needed: no clutch (car is automatic), no second button, no brake. Level-hold and
key-on-with-switch-already-on both do nothing. Optional later: `S_fgrsv` (SET) to step, `S_fgrwb` (RES) to
show the current bank without changing it — both are free bits.

### 3.5 Display — MIL/EPC

Flash the lamp `bank` times on selection. This is what both public implementations use and it removes the
tacho hook (the weakest unknown in the first draft) from the critical path. Tacho (`nmot` @ `0xF876`) is an
optional later nicety.

### 3.6 Safe transition (the "while driving" answer)

Policy ladder, each stage testable:

1. **Latch and apply when the engine is not loading** — overrun (injectors off) or idle. A bank change during
   overrun cannot alter torque, so it is invisible. This is the acceptable "on the move" behaviour.
2. **Apply immediately** (naive) — only acceptable at standstill; keep it for the bench.
3. **Standstill only** (`vfzg == 0`) — the EDC15P behaviour; ship this first.

Implementation: the stub sets a `request` flag; the apply step (delta write) happens only when the gate is
true. The gate bit is a calibration constant so it can be moved later without re-deriving the hooks.

### 3.7 Persistence

* **Stage 1: RAM-only.** Reverts to bank 1 at key-off. No EEPROM work, no wear risk, zero unknowns.
* **Stage 2: EEPROM.** ME7 95040 through its own write routine (`0x38xxxx` kernel path). The slot must be
  found — the EDC15P "byte 0x20 is always free" trick does not carry over. Convention: RAM clear = stock.

### 3.8 Checksums

Every emitted image is sealed and rejected unless `ME7Check.exe` passes (`me71/tools/me7sum/`). Both banks
live inside `0x80C000–0x8ABFFF`, so the multipoint records and the main pair are re-stamped.

**`me7sum` cannot seal these images and this is expected, not a bug in the build.** 68 of the 74 checksum
fields of this software live *inside* the calibration block (main program range table `0x81E39A`, multipoint
table `0x81FBD2`, CRC32 table `0x81E3AA`, param pair `0x81B710`). Cloning the block duplicates every
descriptor, `me7sum` finds two candidates for each, and refuses to write (`UNDEFINED`) — with or without
code hooks (`analysis/seal_matrix.txt`). The sealing is therefore done by
[`tools/scripts/mm_seal.py`](tools/scripts/mm_seal.py) from a **74-record map taken from the unmodified
master** (`out/checksums.json`), with the exact arithmetic of `csum__common.c`; it self-tests by reproducing
every record of the master. Full treatment: [`SEALING.md`](SEALING.md).

Gate for every build:

1. `mm_seal --self-test --master <master>` prints PASS (the model reproduces the master exactly).
2. Build with `mm_build.py` (it seals; `--no-seal` for raw experiments only).
3. `mm_verify.py <master> <image> <delta>` passes all six checks, including all 74 checksum records.
4. `ME7Check.exe <image>` reports "No errors found".
5. Byte-diff against the master shows only: hooks, stubs, banks, mapped checksum fields.

### 3.9 Failure behaviour

* Bad checksum → ECU refuses to flash/run (fail-safe, no drive-away).
* Bad hook → hard fault at first call; bench-only until proven.
* Mixed bank during a calculation → the single hazard the gate in §3.6 exists to remove.
* Recovery: bench boot-mode flash of the master read. The master is never modified.

---

## 4. Work packages

| WP | deliverable | acceptance criteria |
|---|---|---|
| ~~**WP0 — lamp test**~~ | *skipped — MIL indication already proven on this car* | — |
| **WP1 — locator + auditor** | **delivered** — [`tools/scripts/mm_locate.py`](tools/scripts/mm_locate.py) | G: 37+5 near, 24 far · T: 37+5, 25 · L: 37+5, 25; `--strict` rejects a non-`X22k6` bank (verified on T) |
| **WP2 — far-half bank** | **built** — full-bank images already exceed the POC: 2 × 64 KiB clones at `0x888000`/`0x898000`, 579 page constants redirected, baked delta, sealed | ME7Check clean (done); bench: starts, idles, drives |
| **WP3 — full 3-bank** | **built** — `out/mm_delta0.bin` (neutral), `out/mm_bank2.bin` (`+0x1E`), `out/mm_bank3.bin` (`+0x22`); 74/74 checksum records verified on all three | bench: boost/lambda/ignition follow the bank |
| **WP4 — driver layer** | trigger, MIL display, RAM persist, overrun gate | switching works parked; then on the move during overrun; no fault codes, no stall |
| **WP5 — EEPROM persist** | bank survives key-off | 20× power cycles, value stable; EEPROM untouched elsewhere |
| **WP6 — validation** | bench, then car; logs; report | no DTCs, boost/lambda/ignition match the selected tune bank for bank |

**Sequence:** WP1 → WP2 → WP3 → WP4 → (WP5) → WP6. WP0 was the "does a stub run on this ECU at all" test;
with the MIL path already proven on the car, WP2 becomes the first hardware step — so WP2/3 images must be
proven on a bench before the car.

---

## 5. Test plan

**Bench (no car):**
1. Disassemble every patched site, diff against the original instruction.
2. Static audit: simulate the bank arithmetic over all 579 redirects; assert every `(page,offset)` lands inside the
   intended 64 KiB bank.
3. Checksum: `me7sum` then `ME7Check` on every image.
4. Byte-diff: only stub, hooks, banks, checksum words differ from master.

**Car, in this order:**
1. WP0 on the stock tune — the MIL counts, cruise unaffected.
2. WP2 image with both banks filled with *stock* data — switching is a no-op; confirms no runtime damage.
3. WP2 with a real tune in bank 2 — logs: boost target, lambda, ignition per bank.
4. WP4 — switching parked, then during overrun at light load.
5. Only then test switching under load, if at all.

**Rollback at every step:** master read `2a4202b8…` + ME7Check, bench boot-mode if OBD fails.

---

## 6. Risks

| # | Risk | Severity | Mitigation |
|---|---|---|---|
| 1 | App-level checksum verification may read through the shifted pages → banks 2/3 fail self-check | high | trace the verifier in WP1 before any bench flash; force delta 0 on that path if found |
| 2 | A hook lands on a non-instruction boundary or an armed `EXTP` | high | 4-byte-boundary rule + per-site disassembly audit + refuse-to-build gate |
| 3 | Near-path coverage gap → half-switched tune | high | WP3 acceptance requires reading all 137 objects through both banks |
| 4 | Switch under load → torque-model inconsistency, stall (public failure mode) | high | overrun/idle gate, never mid-boost |
| 5 | Flash loader rejects non-standard layout | medium | bench boot-mode flash; keep bank 1 + hooks inside checked regions |
| 6 | RAM state collides with a live variable | medium | state in `0x8A9xxx`/external RAM, never IRAM without a free-hole proof |
| 7 | Wrong base software used as a bank (e.g. `stock/4B0907551G.bin` = X22kb) | medium | installer refuses banks whose ID block ≠ `X22k6/Dstb1g` |

---

## 7. Open decisions

1. **Persistence:** RAM-only for the first build (recommended) or EEPROM from the start.
2. ~~Third tune~~ **resolved** — the three banks are fixed: original (base), vendor Stage1 `0c64340f`, and the
   car-read Stage1 `d4fbc104`. See [`banks.json`](banks.json) / [`BANKS.md`](BANKS.md).
3. **Transition:** standstill-only first (recommended) or overrun-gated from the start.
4. **Display:** MIL (recommended) or tacho.
5. **Bench vs car for WP2/WP3:** an image that hooks shared routines should be proven on a bench ECU first.

---

## 8. Binary assignments

| file | hash | role |
|---|---|---|
| `definition/4B0907551G-350241-original.bin` (= `me7.1-autosta luettu.bin`) | `2a4202b8` | **bank 1 — base, car starts here**; never modified |
| `gen/4B0907551G-350241-stage1.bin` (= vendor `.Stage1`) | `0c64340f` | **bank 2** — boost/limiter stage 1 |
| `Downloads/1796672848_me7.1-autosta_luettu_Stage1.bin` (= `tuner/tuner-stage1.bin`) | `d4fbc104` | **bank 3** — car-read stage 1, 2387 B of calibration |
| `candidate/…stage1c.bin` | `75243827` | earlier experimental build — not used |
| `stock/4B0907551G.bin` | `309f3888` | **different software (X22kb)** — reference only, never a bank |
| `pack/me71/8D0907551L.bin` | `146d346e` | verified **automatic** reference box (public multimap target) |
| `stock/4B0907551T.bin` | — | second A6 automatic image for locator generality |

Authoritative machine-readable version of this table: [`banks.json`](banks.json); readable: [`BANKS.md`](BANKS.md).

---

## 9. Sources

* NefMoto — *Map Switching Routine* (phila_dot, 2012; ME7.1 2.7T, 4 map sets, SET/RES, MIL/EPC, driving):
  <http://nefariousmotorsports.com/forum/index.php?topic=2872.0>
* NefMoto — *Multimap routine on ME7.5* (cruise-main-switch 4-byte patch, 2025):
  <http://nefariousmotorsports.com/forum/index.php?topic=23971.0>
* NefMoto — *Automatic MultiMap Patcher for 1.8T ME7.5* (2026 tooling):
  <https://nefariousmotorsports.com/forum/index.php?topic=24844.0>
* Audi-Sport.net — *Switchable maps* (APR cruise-stalk switching, Unicorn Motor Developments, pedal method
  with rev-counter display): <https://www.audi-sport.net/xf/threads/219415/>
* `files.s4wiki.com/defs/` — generated map definitions; `8D0907551L-0001` marked *verified 100%, automatic,
  212 maps*: <https://files.s4wiki.com/defs/>
* s4wiki — *Tuning* (M/L box map locations; L = tiptronic): <https://s4wiki.com/mediawiki/index.php?title=Tuning>
* US 7,047,128 — multiple-map selection via the diagnostic port (background only):
  <http://www.freepatentsonline.com/7047128.html>
* Tuning Wiki — *Bosch ME7 map switching* (checklist; provenance unclear):
  <https://tuning.wales/wiki/a/bosch-me7-map-switching>
