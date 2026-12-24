# ME7.1 multimap — prior art, measured analysis, and a build plan

> **Historical note.** This file records the analysis that produced the first design (24 far + 42 near
> `CALLS` stubs). Measurement later showed the redirect needs no inserted code at all: the compiler's page
> constants are rewritten in place (579 sites). The current mechanism, its census and the trade-offs are in
> [`HOOKS.md`](HOOKS.md); the passages below that mention 69 hooks describe the superseded design.

**Target:** Bosch ME7.1 `4B0907551G` / HW `0261206380` / SW `1037350241`, Audi A6 2.7T **tiptronic**, 1 MiB
flash, Infineon **C167CR** (C16x core).
**Reference implementation:** the EDC15P multimap in `fixed multimap-3-files ….BIN` (`038906019KC`),
reverse-engineered in `docs/REVERSE_ENGINEERING.md`.
**Car owner requirement:** 3 tunes, switchable. Ideally on the move, but parked is acceptable.

`[measured]` = read out of the binaries in this workspace. `[public]` = someone else's published work.
`[inferred]` = my reasoning. `[unknown]` = needs a car or bench.

---

## 1. Verdict

**It is possible, and it has been done before on this exact engine family — but not by whole-bank switching.**

Two independent facts now frame the build:

1. **[public] A full multimap already exists for ME7.1 on the 2.7T** (`8D0907551L`/`M`, the B5 S4 boxes of
   the same generation as your `4B0907551G`): 4 map sets, switched from the cruise stalk, display on the
   MIL/EPC lamps, working "ignition on, engine running, and while driving"
   ([NefMoto, phila_dot 2012](http://nefariousmotorsports.com/forum/index.php?topic=2872.0)).
   So the *feature* is proven; only the *implementation approach* is a choice.
2. **[public] The cruise main switch alone has been used as the selector on ME7** — a 4-byte patch on an
   ME7.5 that switches between `LDRXN` and `LDRXNZK` with the "cruise control main switch on/off — only that
   is needed" ([NefMoto 2025](http://nefariousmotorsports.com/forum/index.php?topic=23971.0)). That is exactly
   the input you asked for, and it is a *binary* switch, not a multimap.

3. **[measured] Your image supports the EDC15P-style whole-bank switch** — 64 KiB calibration bank at
   `0x810000`, ~489 KiB free flash for two clones, and only two addressing paths to redirect (~69 hook sites).
   No public ME7 work uses this route; it is the one thing here that is new.

So: the feature is not speculative, the trigger is proven, and the bank mechanism is the part that would be
novel. §6 compares the two viable implementations and says which I would build.

---

## 2. Prior art — what has already been done

| # | Source | Platform | Mechanism | Trigger | Feedback | Persistence | While driving |
|---|---|---|---|---|---|---|---|
| 1 | [phila_dot, "Map Switching Routine", NefMoto 2012](http://nefariousmotorsports.com/forum/index.php?topic=2872.0) | **ME7.1, 2.7T `8D0907551L`/`M`** | 4 map **sets**; duplicate maps in free space; **computed address table** per set ("the way phila_dot is calculating the address table" — later post in the thread); maps: KRKTE, KFZW(2), KFLBTS, KFLAMKRL, LAMFA, LDRXN | cruise **SET** = next set, **RES** = show current without switching | **MIL + EPC flash**; also flashes 3× on knock above a threshold | not stated — sets are RAM-side, original = set 1 on RAM clear | **yes** ("anytime the ECU has power… and while driving") |
| 2 | [BlackT, same thread family, NefMoto 2025](http://nefariousmotorsports.com/forum/index.php?topic=23971.0) | ME7.5 1.8T (`8E0909518AF`) | **4 bytes** at `0x8B616`: `9A 52 0D A0` → `9A 08 0D B0` — a conditional branch that picks `LDRXN` vs `LDRXNZK`, keyed on a bit | **cruise main switch on/off, nothing else** | none | none (level, not latched) | effectively yes — the branch is evaluated continuously |
| 3 | [Automatic MultiMap Patcher, NefMoto 2026](https://nefariousmotorsports.com/forum/index.php?topic=24844.0) | ME7.5 1.8T | `python MapSwitch_ME7.py input.bin` — automatic patcher, "compatible with different ECU software versions" | n/a | n/a | n/a | n/a — tooling is appearing, no technical detail published |
| 4 | [Audi-Sport.net "Switchable maps", APR + Unicorn Motor Developments + a vendor pedal method](https://www.audi-sport.net/xf/threads/219415/) | ME7 VAG | commercial switchable maps | cruise stalk (APR); "press the pedals for a certain time" (vendor) | **rev counter shows the selected map set** | yes | yes |
| 5 | [US 7,047,128](http://www.freepatentsonline.com/7047128.html) (cited on NefMoto) | ME7 | external device writes a control value over the diagnostic port; ECU interpolates stock↔performance | tester | none | via tester | n/a — this is *map blending*, not switching |
| 6 | [Bosch ME7 map switching, Tuning Wiki](https://tuning.wales/wiki/a/bosch-me7-map-switching) | generic | methodology: identify exact HW/SW, decide scope (selected vs shared tables), input, indication, persistence, speed condition, checksums, recovery route | — | — | — | — (provenance unclear; use as a checklist only) |

### What the prior art tells us

* **The gesture you want is already shipping.** Cruise main switch as the only input is used in practice
  (#2), and the SET/RES stalk is the community default (#1, #4). Nothing needs inventing on the input side.
* **MIL/EPC blinking is the standard display**, not the tacho — which is good news, because the tacho path was
  the weakest part of my earlier design **[measured note: `nmot` exists at `0xF876`, but nobody in the public
  record hooks it; two implementations use the lamps instead]**.
* **Switching while driving is possible but not free.** The 2012 author shipped standstill-only first
  ("pressing the Set button only while the car isn't moving"), and another contributor's own routine
  "would die after about 5 seconds" when switching with the engine running (#1, reply by imolasb5). The
  shipped version does work while driving, but it was earned. §5.6 treats this as a design constraint.
* **Set 1 = stock on RAM clear** is the community convention — a useful default (if the battery is
  disconnected, you go back to stock, not to your most aggressive tune).
* **Nobody published whole-bank switching on ME7.** All public work duplicates *selected maps* (~4 KB fits
  four sets of `KFMIRL`). That is a deliberate trade: less code, but the tuner must know which maps matter.
* **Space is not the constraint.** "There is tons of free space… no problem even on 29F400 (512 KiB) ECUs"
  (#1, prj). Your image has 489 KiB free **[measured]**.

---

## 3. The EDC15P reference mechanism, in one paragraph

One 4-byte hook; a 676-byte position-independent stub; three 48 KiB calibration banks already present; the
stub writes **`DPP0/DPP1/DPP2`** (`0x34/0x38/0x3C`) to select the bank, because every calibration read on
EDC15P goes through those three page pointers. Clutch + SET steps the map, clutch + CANCEL cycles the tacho
display, EEPROM byte `0x20` persists it (`docs/REVERSE_ENGINEERING.md` §1–§3) **[measured]**.

The elegance is that **one write switches 48 KiB**, because the compiler used the DPPs as a fixed window.
ME7.1 does not work that way — see next section.

---

## 4. Your ME7.1 image, measured

### 4.1 Memory

| item | value |
|---|---|
| flash | `0x800000–0x8FFFFF`; content ends at `0x8856CF`; `0x8856D0–0x8FFFDF` erased, checksum pair at `0x8FFFE0` |
| calibration bank | CPU `0x810000–0x81FFFF` — **64 KiB, pages `0x204–0x207`** |
| code in the calibration bank | **none** — zero `CALLS`/`JMPS` with segment `0x81`; it is pure data, safe to clone |
| checksums | 48 × 16 KiB block records at CPU `0x81FC00` covering `0x80C000–0x8ABFFF`, plus the main pair |
| free flash | **489 KiB**, two clean 64 KiB banks at `0x888000` and `0x898000` |

### 4.2 Two addressing paths

| path | cover | mechanism | sites |
|---|---|---|---|
| **A — near** | `0x810000–0x817FFF`, 44 of 137 located objects (**KFZW, KFZW2, KFZWOP, KFMIOP, KFMIRL, KFMI_UM, KFMRES, MLHFM, KFKHFM, TVUB, ESKONF, NMAX** …) | 16-bit pointers under `DPP0=0x204` / `DPP1=0x205` | 37 + 5 immediate writes |
| **B — far** | `0x818000–0x81FFFF`, 93 objects (**LDRXN, LDRXNZK, KFLDRL, KFTARX, KFLDRQ2, LAMFA, KFNW, FKKVS, KRKTE, KFTSRL, NLLM, NFSM** …) | page loaded into `R13`, consumed by `extp r13,#n` inside 27 table-access routines | 484 pointer pairs, all pages `0x206/0x207`; `EXTP` has no immediate form anywhere |

That split is why the port needs two hook classes: the far half is ignition/torque/MAF, the near half is
boost/lambda/knock/idle — a multimap that switches only one half is a half-multimap.

### 4.3 Signals available on the automatic **[measured from `definition/4B0907551G-350241.ecu`]**

| signal | RAM | bit | note |
|---|---|---|---|
| `S_fgrhs` cruise **main switch** | `0x00FD7E` | 15 | the input you asked for; also `B_fgrhsc` (condition) |
| `S_fgrsv` cruise **SET / decel tip** | `0x00FD80` | 0 | free second button |
| `S_fgrwb` cruise **RES / accel tip** | `0x00FD80` | 1 | free third button |
| `S_fgrat` cruise **OFF tip** | `0x00FD7E` | 14 | = "cancel" |
| `B_br` brake **test** switch | `0x00FD52` | 0 | closes first; **inhibits GRA** exactly like a clutch |
| `B_bl` brake light switch | `0x00FD50` | 15 | later in travel |
| `B_fs` "Fahrstufe" | `0x00FD44` | 6 | 0 in P/N, 1 in D/R |
| `vfzg` / `vfil_w` vehicle speed | `0x380982` / `0x380E10` | — | 1.25 km/h · LSB / 0.0078 km/h · LSB |
| `gangi` actual gear | `0x380AF7` | — | "vom CAN bei AT" — confirms this SW is the automatic variant |
| `nmot` / `nmot_w` engine speed | `0x00F876` / `0x00F878` | — | 40 rpm · LSB / 0.25 rpm |
| `Z_grbh` stalk cycle flag | `0x383BBE` | 1 | candidate periodic hook, fires when the stalk changes |

Clutch (`B_kuppl`) exists in the software but is irrelevant on this car — §5.3 replaces it.

---

## 5. The design

### 5.1 Banks

| bank | CPU range | pages | delta |
|---|---|---|---|
| 1 (stock / tune A) | `0x810000–0x81FFFF` | `0x204–0x207` | `0x00` |
| 2 (tune B) | `0x888000–0x897FFF` | `0x222–0x225` | `+0x1E` |
| 3 (tune C) | `0x898000–0x8A7FFF` | `0x226–0x229` | `+0x22` |

A bank is **the 64 KiB calibration block taken verbatim from a tune file** for the same software version —
i.e. `file[0x10000:0x20000]` of a stage-1/stage-2 binary. No map knowledge required, everything inside a
bank stays mutually consistent, and adding a fourth bank is a copy-paste. Page-aligned and contiguous means a
**single constant delta** serves both addressing paths **[inferred from the measured layout]**.

### 5.2 Injection points

1. **27 far hooks** — `CALLS stub` inserted where the displaced 4 bytes are a self-contained pair; the stub
   replays them, does `add r13,#delta`, returns. Insertion must not leave an `EXTP` prefix armed across a
   `RETS` (e.g. at `0x803FCE` hook at `0x803FD0`, taking `extp r13,#1` + `movb RL1,[r12+]` together).
2. **42 near hooks** — replace each `mov dpp0,#0x204` with `CALLS stub` that writes `DPP0 = 0x204+delta` and
   `DPP1 = 0x205+delta`; the 5 standalone `mov dpp1,#0x205` sites get a 2-instruction variant.
3. **One 6-byte helper**: `delta = bank_table[bank]`.

All 69 hooks are generated by one script and then **re-disassembled at every site** to prove the patch landed
on instruction boundaries — that check is the deliverable, not an afterthought.

### 5.3 Trigger — cruise on/off only (your requirement)

```
ignition on, bank = saved value (or 1 after RAM clear)
cruise main switch  OFF -> ON  (rising edge, debounced, >= 2 s of "off" first)
        => bank = bank+1 (1->2->3->1)
        => MIL/EPC flash the bank number (1/2/3 flashes)
        => save to EEPROM (or keep in RAM until key-off)
```

No clutch, no brake, no second button. Because the switch is a **level**, the stub keeps the last state and
only acts on a transition; holding it on does nothing, and a key-on with the switch already on does nothing
(the value changes only on an edge).

**Interference with real cruise:** the switch is only ever *read*. Selecting a tune uses the same lever the
driver uses to arm cruise, so the two must never collide → see the transition policy (§5.6).

**Do not make this a level-based hack.** The ME7.5 4-byte patch (#2) is a *level* selector: cruise on = other
map, cruise off = stock. It is clever and tiny, but it means you cannot use cruise control without changing
tune, and nothing is persisted. We want edge + latch + persistence.

### 5.4 Display — MIL/EPC, as the community does

Flash the lamp `bank` times (1/2/3) on selection, then normal. This is what both published implementations use
**[public]**, it needs no cluster work, and it removes the tacho finding from the critical path. The tacho
(`nmot` override) stays as an optional later nicety — the EDC15P stub does that, but nobody has done it on ME7.

### 5.5 Persistence

* **RAM-only** — reverts to bank 1 at key-off. Zero risk, no EEPROM work. Good for the first build.
* **EEPROM** — ME7 95040, its own write routine (`0x38xxxx` kernel path) **[unknown until traced]**. The
  EDC15P trick of "byte `0x20` is always free" has no ME7 equivalent; the slot has to be found.

Community convention is worth copying: **RAM clear = stock**, so a flat battery leaves the car on tune A, not
on the aggressive map.

### 5.6 Switching while driving — the design constraint

Prior art says it works (§2 #1) but that people broke engines/no-start conditions getting there (§2 #1 reply).
The hazard is a *mixed* bank during one calculation: torque structure reads `KFMIOP` from bank 1 and
`KFMIRL` from bank 2 in the same 10 ms cycle, and the torque model goes inconsistent for a moment.

Policy, in order of preference:

1. **Latch the request, apply it at a safe moment** — overrun (`Schubabschaltung`: injectors off, no torque
   being produced) or idle. A bank change during overrun cannot change engine torque, because there is none.
   This is the one that makes "switch while driving" defensible.
2. **Apply on every hook independently** — what a naive implementation does; fine at standstill, risky under
   load.
3. **Standstill only** (`vfzg == 0`) — the EDC15P behaviour, safest, and what the 2012 implementation
   shipped first.

Recommendation: build (3) first because it is trivial, then add (1) once logging shows which flag
(`B_schub`-equivalent / load threshold) is reliable on this calibration. The user-visible behaviour then
matches what you asked for: switchable while driving, but never mid-boost.

### 5.7 Checksums

The two extra banks sit inside `0x80C000–0x8ABFFF`, so their blocks and the main pair must be re-stamped:
`tools/me7sum/me7sum.exe` recomputes, `ME7Check.exe` verifies (both already in `me71/tools/`) **[measured
present]**. Same "patch then re-seal" flow as the EDC15P tool, different layout.

---

## 6. The two viable implementations, compared

| | **A — map sets + address table** (community, proven) | **B — whole-bank page switch** (this design, novel) |
|---|---|---|
| what switches | only the maps you duplicate (KRKTE, KFZW, KFZW2, LDRXN, LAMFA, LDRXNZK, …) | **all 64 KiB**, 137 objects at once |
| flash cost | ~4 KiB per set | 64 KiB per bank (we have room for 2 more) |
| code cost | per map: find every lookup, add an address-table indirection | 69 generic hooks, generated once |
| tuner knowledge needed | must decide which maps define a "tune" — a missed map mixes tunes | none: drop in the calibration block of each tune file |
| blast radius | contained to the maps you patch | 69 hooks in shared routines — a mistake breaks everything |
| public evidence | yes, ME7.1 2.7T, driving, lamps | none on ME7 (only the EDC15P analogue) |
| risk of "half-switched tune" | real (ignition switched, lambda forgotten) | eliminated by construction |
| effort | per-map, repeated per tune | front-loaded, then any tune file works |

**My recommendation: B, with A's user interface.** The argument for B is not elegance, it is that "three
complete tune files" is exactly how tunes arrive — a stage-1 file is a *whole calibration*, not a curated map
list. B makes the multimap "3 files in, one file out", and it makes a mixed tune impossible. The argument for A
is that it is proven; if B fails on the bench, A is the fallback and it is known to work on this engine family.

---

## 7. Risks

| # | Risk | Mitigation |
|---|---|---|
| 1 | The application may verify calibration through the same `R13` helpers → banks 2/3 fail a self-check | trace the verifier first; if it uses `R13`, force delta = 0 on that path |
| 2 | `EXTP` prefix armed across a stub `RETS` | per-site insertion point + disassembly audit of all 69 hooks |
| 3 | Near-path coverage gaps → partially switched tune | audit: for each of the 137 objects, confirm which path reads it |
| 4 | RAM budget for bank/edge/save state | external RAM `0x38xxxx` or a proven-free IRAM hole |
| 5 | Switch while driving under load | §5.6 policy — overrun/idle application, never mid-boost |
| 6 | Flash loader rejects a non-standard layout | flash on the bench over boot mode; keep the stock read as master |
| 7 | No bench proof from a file alone | Stage 0 lamp test on the car first (§8) |

---

## 8. Staging

| stage | content | patch sites | risk | effort |
|---|---|---|---|---|
| **0 — lamp test** | hook a periodic routine, blink the MIL `n` times when the cruise switch is toggled; no calibration change, no bank | 1 hook + ~60 B stub | very low | 0.5 day |
| **1 — far-half POC** | 2 × 32 KiB clones at `0x888000`/`0x890000` (deltas `+0x1C`/`+0x1E`), 27 hooks, fixed bank, re-sealed | 27 | medium | 1–2 days |
| **2 — full 3-bank** | 2 × 64 KiB clones, + 42 near hooks, delta table | 69 | medium | +3–5 days |
| **3 — driver layer** | switch main-switch edge, MIL display, RAM persistence, then overrun-gated application | ~1 stub | medium | +2–4 days |
| **4 — validation** | ME7Check both images, byte-diff audit, bench, then car; log first drives | — | — | +2–3 days |

Stage 0 is worth doing even if you skip everything else: it proves on your own car, with the stock tune, that
the cruise-switch bit reads correctly, that a stub in free flash runs, and that the re-sealed image is accepted
by the ECU. Everything after that builds on a proven hook and a proven checksum flow.

---

## 9. What I need from you

1. **Two more tune files** for this exact software (`1037350241`) to become banks 2 and 3. Three identical
   copies would work for bench testing, but the point is to have real tunes.
2. **A bench ECU, or accept the risk on the car.** The image can be proven structurally here; only hardware can
   prove it runs.
3. **A decision on persistence** for stage 3: RAM-only (safe) or EEPROM (needs the ME7 EEPROM path traced).
4. Optional but valuable: a **me7logger log** of `B_fs`, `S_fgrhs`, `vfzg`, `B_br` while you toggle the stalk
   in P, N and D — confirms the gate behaviour on your actual car before anything is flashed.

---

## 10. Evidence produced by this analysis

| file | content |
|---|---|
| `work/dppscan.py` / `.txt` | DPP census, erased-run map, free space |
| `work/ptrscan.py`, `ptrscan2.py` / `.txt` | 743 `R12/R13` pairs, 484 in the calibration bank, 27 callee routines |
| `work/bankscan.py` / `.txt` | DPP prologue blocks, per-page write counts, `EXTP` census |
| `work/hooks.py` / `.txt` | all 42 near-path hook addresses with context bytes, 12 helper entry byte dumps |
| `work/ghidra/ME7Survey.java` | Ghidra C166 headless script used for the import |

## 11. Sources

* NefMoto — *Map Switching Routine* (phila_dot, 2012, ME7.1 2.7T, 4 map sets, SET/RES, MIL/EPC):
  <http://nefariousmotorsports.com/forum/index.php?topic=2872.0>
* NefMoto — *Multimap routine on ME7.5* (BlackT's 4-byte cruise-switch patch, 2025):
  <http://nefariousmotorsports.com/forum/index.php?topic=23971.0>
* NefMoto — *Automatic MultiMap Patcher for 1.8T ME7.5* (2026 tooling):
  <https://nefariousmotorsports.com/forum/index.php?topic=24844.0>
* Audi-Sport.net — *Switchable maps* (APR cruise-stalk switching, Unicorn Motor Developments, pedal method
  with rev-counter display): <https://www.audi-sport.net/xf/threads/219415/>
* US 7,047,128 — multiple-map selection / blending via the diagnostic port:
  <http://www.freepatentsonline.com/7047128.html>
* Tuning Wiki — *Bosch ME7 map switching* (checklist; provenance unclear):
  <https://tuning.wales/wiki/a/bosch-me7-map-switching>
* s4wiki — *Tuning* (M-box/L-box map locations; L-box is the tiptronic variant):
  <https://s4wiki.com/mediawiki/index.php?title=Tuning>
