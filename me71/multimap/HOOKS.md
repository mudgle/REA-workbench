# Redirecting the calibration reads — how the bank switch is actually wired

**Bottom line:** a baked bank switch needs **no inserted code at all**. The whole redirect is 579
four-byte rewrites of the page constants the compiler emitted. `tools/scripts/mm_build.py` does that in
`--mode lit` (default); `--mode stub` is the WP4 runtime-switching path and is kept correct but unused by
the shipped images.

Everything below is measured from the master `4B0907551G-350241-original.bin` (`2a4202b8…`) with
`tools/scripts/mm_audit_far.py` (`analysis/far_census.txt`).

---

## 1. Page arithmetic

The C167's DPP registers and `EXTP` use **16 KiB pages**: `address = page << 14`. The calibration block is
`0x810000–0x81FFFF`, exactly four pages:

| page | CPU range | used by |
|---|---|---|
| `0x204` | `0x810000–0x813FFF` | near path: `mov DPP0,#0x204` |
| `0x205` | `0x814000–0x817FFF` | near path: `mov DPP1,#0x205` |
| `0x206` | `0x818000–0x81BFFF` | far path: `mov r13,#0x206` / `mov r15,#0x206` |
| `0x207` | `0x81C000–0x81FFFF` | far path: `mov r13,#0x207` / `mov r15,#0x207` |

A bank slot 64 KiB higher (bank 2 at `0x888000`) is therefore exactly `page + 0x1E`; bank 3
(`0x898000`) is `page + 0x22`. One constant per slot, both paths — that is the whole trick.

## 2. The census

| what | count |
|---|---|
| `mov DPP0,#0x204` | **37** |
| `mov DPP1,#0x205` | **5** |
| `mov r13,#0x206/0x207` | **479** (397 / 82) |
| `mov r15,#0x206/0x207` | **58** (55 / 3) |
| **total redirected constants** | **579** |
| pointer pairs `(r12=offset, r13=page)` followed by `CALLS` | 484 |
| pointer pairs `(r14=offset, r15=page)` followed by `CALLS` | 58 |
| far helper routines reached from those pairs | 24 |
| accumulated `EXTP` instructions (all page registers, `0x800000–0x88FFFF`) | 421 |

## 3. The far helpers use two register conventions

Twenty helpers take the table offset in `r12` and the page in `r13`. **Four take an additional *axis*
pointer in `r14`/`r15`** — their body starts with `extp r15` on the axis and then switches to `extp r13`
for the table:

| helper | callers via r13 | callers via r15 | registers the stub must shift |
|---|---|---|---|
| `0x8045CA` | 45 | 34 | r13 + r15 |
| `0x80463E` | 10 | 9 | r13 + r15 |
| `0x8046B2` | 15 | 9 | r13 + r15 |
| `0x80474E` | 6 | 6 | r13 + r15 |
| the other 20 | 1–84 each | 0 | r13 only |

This is why `analysis/far_regs.json` exists and why a single global "add r13" is wrong: it would leave the
breakpoints of those four 2-D tables on bank 1 while the table values came from bank N. With the literal
rewrite this distinction disappears (the page constant itself moves), which is one more reason for the mode
chosen below.

## 4. Decision: rewrite the constants, do not hook the helpers

| | **lit** (default, used) | **stub** (WP4 only) |
|---|---|---|
| mechanism | rewrite `mov <page>,#0x204..0x207` → `+#delta` in place | `CALLS stub` at 24 helper entries + 42 DPP sites |
| code inserted | **0 bytes** | 24 × 12–14 B stubs + 2 near stubs + 42 CALLS |
| instruction-boundary risk | none beyond the immediate itself (4 B → 4 B) | 66 inserted calls, each needing a safe insertion point |
| `EXTP` armed across `RETS` | impossible | must be avoided per site |
| register side effects | none — the compiler's own constant changes | shifts `r13`/`r15` for the caller too |
| repeated call through the same register | correct (constant already moved) | would shift twice |
| runtime switching | no (delta is baked) | yes — that is what WP4 needs |

Measured hazard for the stub route: **0** page loads are shared by two helper calls
(`analysis/far_census.txt` §6), so a double shift would not happen today — but it is one code change away
from happening, and the literal route cannot have the problem at all. Hence: `lit` for the baked images,
`stub` kept for the driver layer.

## 5. What must *not* be redirected

The image also builds **absolute** far pointers into the calibration with

```
mov r4,#lo ; mov r5,#0x206|0x207      (32-bit pointer)
mov r8,#lo ; mov r9,#0x206|0x207      (far pointer for the CRC walker)
```

87 such immediates exist (1 `r4`, 82 `r5`, 3 `r8`, 1 `r9`). They build the absolute pointers used by the
ECU's own checksum walker, which must keep reading bank 1 and comparing against bank 1 values — if these were
shifted, a bank switch would make the ECU compare bank N contents against bank 1 CRCs and fail.
`mm_verify.py` step 4 asserts all 87 are byte-identical to the master.

Likewise untouched: `r12`/`r14` (they hold *offsets*, not pages), and the 21 loads of `0x204`/`0x205` into
`r15`, which are constants rather than page registers (no `EXTP` and no pointer pair follows).

## 6. Known gaps (the remaining half-switch surface)

| gap | count | assessment |
|---|---|---|
| `EXTP`-fed calibration page loads in **r3 / r7 / r9** (`0x8220F4`, `0x8222A4`, `0x85F932`, `0x86C07E`, `0x86C184`, `0x85FA26`, `0x801E7E`) | 7 | not part of either pointer convention; likely one-off routines reading a single table. Review before WP6, and confirm by logging the affected map. |
| calls to a far helper whose page register is not set within 26 bytes (inherited) | 8 | `0x8048F8`, `0x80491A`, `0x80493C`, `0x80495C`, `0x86BBE0`, `0x86BC0E`, `0x870CBE`, `0x858B2A` — all have `r13 = 0x206|0x207` within 240 bytes, i.e. the caller sets it earlier; the literal rewrite covers them automatically because the loader itself was patched. |

The literal approach makes the second row a non-issue (the constant moves wherever it is loaded). The first
row is real: those 7 sites would keep reading bank 1.

## 7. Stub mode (WP4) — corrected encodings

The previous builder emitted the near stub as `E6 F2 xx xx ; F6 02 00 FE`, i.e. it encoded
`mov 0xFE00,r2` as `F6 <low nibble>` — Ghidra decodes `F6 02 00 FE` as `mov 0xfe00,0xfe04` (a
memory-to-memory form), **not** a DPP0 store. The verified encodings are:

| instruction | bytes | source |
|---|---|---|
| `mov 0xfe00,#0x204` (DPP0) | `E6 00 04 02` | stock code at `0x800616` |
| `mov 0xfe02,#0x205` (DPP1) | `E6 01 05 02` | stock code |
| `mov 0xfe00,r2` | `F6 F2 00 FE` | Ghidra assembler (`AsmStub.java`), not `F6 02 00 FE` |
| `mov r1,#delta` | `E6 F1 <lo> <hi>` | assembler |
| `add r13,r1` / `add r15,r1` | `00 D1` / `00 F1` | assembler |
| `rets` | `DB 00` | stock code |
| `calls <seg>:<off>` | `DA <seg> <lo> <hi>` | stock code |

Stub mode now writes DPP0/DPP1 with the *stock* immediate form (10-byte near stub, no register involved) and
shifts the helper's own register set from `analysis/far_regs.json` (12–14 bytes per far stub, stride 16).
`mm_verify.py --mode=stub` re-derives all 24 stubs from the master and passes.
Evidence: `analysis/stub_disasm.txt` (Ghidra dump of the generated stubs) and `analysis/asm_check.txt`
(encodings produced by Ghidra's own assembler). One caveat for WP4: the stub writes **both** DPP0 and DPP1 at
a `dpp0` site, whereas the literal rewrite changes only the pointer the compiler set; keep that in mind if a
routine is ever found that relies on DPP1 holding something else.

## 8. Reproduce

```powershell
python tools\scripts\mm_audit_far.py            # -> analysis/far_census.txt, far_regs.json
python tools\scripts\mm_build.py --master <master> --bank2 <t2> --bank3 <t3> --delta 0x1E --out out\mm_bank2.bin
python tools\scripts\mm_verify.py <master> out\mm_bank2.bin 0x1E          # lit mode (default)
python tools\scripts\mm_verify.py <master> out\_stub.bin 0x1E --mode=stub # WP4 path
```

## 9. Level selector (`--mode sel2`) — the 2-bank switchable build

`mm_switch2_vendor.bin` / `mm_switch2_carread.bin` replace the "baked delta" with a live decision:

```
jnb 0xFD7E.15, stock    ; S_fgrhs = cruise main switch, bit 15 of that IRAM word
ON  -> page 0x222 (bank 2)  [or 0x226 for bank 3 in the carread build]
OFF -> page 0x204..0x207 (stock)
```

26 stubs, ~500 bytes: the 42 near sites (`DPP0/DPP1` write) and the 24 far helpers (`r13`, plus `r15` for the
four 2-D helpers). All of the page logic is in the stub, so the data path is unchanged from the baked build.

`--off-delta` gives the OFF position its own bank instead of the stock page, so the same stubs switch between
**two tunes** ("only the two Stage1 files"): `mm_switch2_tunes.bin` = OFF vendor / ON car-read, and
`mm_switch2_tunes_inv.bin` for the opposite polarity. The far stub then carries two shift blocks (24-28 bytes);
the near stub stays 16 bytes because both paths are a single immediate.

**Why a bit instruction, not a memory read.** `mov r2,[0xFD7E]` (the `F2` mem form) is *DPP3-relative*: if
DPP3 is not the system page at that moment, the read lands in flash and the selector would read noise. Bit
addressing on the C167 works on the physical system area (IRAM `0xFD00-0xFDFF`, SFR `0xFE00-0xFFFF`) and is
therefore DPP-independent. Encodings, from Ghidra's assembler:

| instruction | bytes | note |
|---|---|---|
| `jnb 0xfd7e.15,<target>` | `9A 3F <rel> F0` | rel in words from the end of the instruction |
| `mov 0xfe00,#page` | `E6 00 <lo> <hi>` | DPP0 |
| `mov 0xfe02,#page` | `E6 01 <lo> <hi>` | DPP1 |
| `mov r1,#delta` / `add r13,r1` / `add r15,r1` | `E6 F1 <lo> <hi>` / `00 D1` / `00 F1` | |
| `rets` | `DB 00` | |

The built stubs were disassembled back from the image (`analysis/sel2_disasm.txt`):

```
0A9000  9A 3F 03 F0   jnb 0xfd7e,0xf,0x0a900a
0A9004  E6 00 22 02   mov 0xfe00,#0x222      ; switch ON  -> bank 2
0A9008  DB 00         rets
0A900A  E6 00 04 02   mov 0xfe00,#0x204      ; switch OFF -> stock
0A900E  DB 00         rets

0AA240  DC 4F         extp r15, #0x1          ; displaced instruction, replayed
0AA242  A9 4E         movb RL2,[r14]
0AA244  9A 3F 05 F0   jnb 0xfd7e,0xf,0x0aa252
0AA248  E6 F1 1E 00   mov r1,#0x1e
0AA24C  00 D1         add r13,r1
0AA24E  00 F1         add r15,r1
0AA250  DB 00         rets
0AA252  DB 00         rets
```

**Fail-safe by construction:** both branches write a valid page (`0x204`/`0x222` …) or, in the far stubs, either
add the delta or return untouched. A wrong bit address therefore cannot produce an invalid pointer — the worst
case is "always stock" or "always the other bank".

**Limits:** two banks only (the switch position *is* the state — nothing is latched, nothing persists beyond
it), no MIL display, and no overrun gating: the change applies the instant the switch moves, so the driver rule
is "toggle at light load". The 3-bank build replaces the bit test with `delta = table[bank]` and a stored index.

## 10. MIL indication (`--mil`)

Tells the driver which map the switch selected, without leaving a lamp on.

| event | lamp |
|---|---|
| key-on, switch in the OFF position | nothing |
| key-on, switch already in the ON position | one flash (only if the state block was lost, e.g. battery disconnected) |
| switch OFF -> ON | **1 flash** |
| switch ON -> OFF | **2 flashes** |

**Implementation.** A 204-byte stub at `0x8AC000`, hooked at `0x85C81C` — the entry of the
input-mirror block (`bmov 0xfd7e…`/`bmov 0xfd80…` -> `0xFDE4…0xFDEE`), which is called once per main-task
pass from `0x800E60` and `0x8010B2`. The hook replaces its first instruction (`bmovn 0xfd7e,0x3,0xffc0,0xc`,
a 4-byte `bmov`) and the stub **replays it first**, so the block behaves exactly as stock.

**State block** at `0x383F42`–`0x383F49` (DPP2-relative `0xBF42`–`0xBF49`):

| addr | use |
|---|---|
| `0x383F42` | magic `0xA5` = initialised |
| `0x383F43` | previous switch state (0/1) |
| `0x383F44` | call counter (word) |
| `0x383F46` | flashes still to do (word) |
| `0x383F48` | lamp phase, 0 = off, 1 = on (word) |

The region is the free tail of the 16 KiB external RAM: our `[Measurements]` list ends at `0x383F16`, and
phila_dot used `0x383F42`–`0x383F79` on the L-box, whose variable map ends at `0x383F26`. **DPP2 is only
ever written with `0xE0` in this image** (15 writes), so absolute `0xBFxx` operands reach `0x383Fxx`.

**Lamp.** `B_mil` = `0xFD1C` bit 13, driven with `bset 0xfd1c,0xd` / `bclr 0xfd1c,0xd` — but only *inside a
burst*: one `bset` when a flash starts, one `bclr` when it ends, and **nothing at all outside a burst**. That is
deliberately different from the 2012 routine, which owns the bit continuously; here a genuine MIL fault is
never masked outside the ~0.6 s of a flash.

**Timing.** No timer is read: the phase counter counts calls of the hooked block, exactly as phila_dot did
(`0x20` on his single-call-site block). Ours has **two** call sites, so the default is `0x40` calls per
half-flash, i.e. roughly 320 ms if the task runs at 10 ms. Adjust with `--mil-phase 0xNN` — that is the one
constant that may need a bench tweak.

**Fail-safe.** A clobbered state block is caught by the magic byte and re-initialised; the worst case is a
stray flash, never a bad pointer. The stub saves and restores `r2`/`r3` and touches no other register.

**Encodings** (each verified with Ghidra's assembler, then re-checked by disassembling the built image):

| instruction | bytes |
|---|---|
| `movb RLn,mem` / `movb mem,RLn` | `F3`/`F7 <0xF0|byte-reg> lo hi` — **RL3 is field 6, not 3** |
| `movb RLn,#imm8` / `cmpb RLn,#imm8` | `E7`/`47 <0xF0|byte-reg> imm 00` |
| `mov rn,mem` / `mov mem,rn` | `F2`/`F6 <0xF0|n> lo hi` |
| `mov rn,#imm4` | `E0 <imm4><reg>` — **imm in the high nibble**, unlike `add`/`sub`/`cmp` |
| `add`/`sub`/`cmp rn,#imm4` | `08`/`28`/`48 <reg><imm4>` |
| `cmp rn,#data16` | `46 <0xF0|n> lo hi` |
| `jb`/`jnb bit` | `8A`/`9A wordcode disp (bit<<4)`; `wordcode = (word-0xFD00)/2` |
| `bset`/`bclr bit` | `(0x0F|bit<<4)`/`(0x0E|bit<<4) wordcode` |
| `push rn` / `pop rn` | `88 <n><0>` / `98 <n><0>` |

Two of these bit me on the first build (`movb` came out as `RH1`, and `mov r2,#0` came out as `mov r0,#2`,
which would have clobbered the stack pointer). Both were caught by disassembling the generated stub — which is
why that step is not optional.
