# Bosch ME7.1 tune analysis — Audi A6 2.7T Biturbo (4B0907551G)

**Source archive:** `C:\Users\redacted\Downloads\me7.1.zip` (1,075,391 bytes, 4 × 1 MB flash dumps)
**Analysed:** 2026-12-07 · **Work folder:** `C:\REA\me71`
**Method:** byte-level diff, C166 little-endian word decoding, table/axis geometry reconstruction, and a
full re-computation of the ECU's own checksum block table (see §5). No DAMOS/A2L or XDF definition for this
exact software version was available offline, so map *names* in §4 are reasoned inferences — every number,
offset and checksum result in this report is measured, not guessed.

---

## 1. Verdict up front

| # | Finding | Evidence |
|---|---|---|
| 1 | **Your car currently runs the stock file.** The dump "read from the car" is byte-for-byte identical to the supplied `.Original`. | MD5 `2a4202b8…` on both, 0 differing bytes |
| 2 | **The Stage1 is a genuine derivative of that stock file** — 358 bytes changed (0.034 %), all of it calibration data. No code, ID or axis changes. | 68 differing byte runs, 10 areas |
| 3 | **The Stage1's checksums are internally consistent** — all 48 block checksums and the main checksum pair verify. | §5, 0 bad blocks in both files |
| 4 | **`me7.1-irtoecusta luettu.bin` is a different ECU and is not usable** — part `4Z7907551D`, Bosch HW `0261207137`, SW `1037360858`. 52 % of its bytes differ from your file. | §2.3 |
| 5 | **The tune is a limiter/target-curve file, not a full map pack.** It moves 10 small blocks by +2 % … +39 %; there are no code, ID, DTC/immo or axis edits anywhere in the diff. | §4, §6 |

If the question is "is this file safe to flash?" — the file is structurally sound (checksums consistent, no
code patched), but its *content* was never validated against a definition, so the honest answer is
**"technically clean, functionally unverified"**. §8 lists exactly what to do before it goes into the car.

---

## 2. The four files

### 2.1 Inventory

| File | Size | MD5 | 8-bit sum tag | What it is |
|---|---|---|---|---|
| `…_4B0907551G__350241_97D7.Original` | 1,048,576 | `2a4202b8f8bc2b7ae70210460c79f2af` | `0x0BFC97D7` | Stock (ORI) flash for 4B0907551G / SW 1037350241 |
| `…_4B0907551G__350241_D8BF.Stage1` | 1,048,576 | `0c64340f99b3bfdb4ea956a41128ab12` | `0x0BFCD8BF` | Modified (Stage 1) version of the same file |
| `me7.1-autosta luettu.bin` ("read from car") | 1,048,576 | `2a4202b8f8bc2b7ae70210460c79f2af` | `0x0BFC97D7` | **Identical to the Original** — what is in the car now |
| `me7.1-irtoecusta luettu.bin` ("read from loose ECU") | 1,048,576 | `61723a369ca056f6425e5cd8beb8e9c0` | `0x0B9D43D3` | **Different ECU** — 4Z7907551D / 0261207137 (see 2.3) |

The `97D7` / `D8BF` suffixes in the file names are not part of the ECU data: they are the **last four hex
digits of the 8-bit sum of the whole file**, a naming convention used by commercial file databases
(`0x0BFC97D7` → `97D7`, `0x0BFCD8BF` → `D8BF`). This confirms the pair came from the same source as a
matched stock/modified set.

### 2.2 Identification of the target ECU (from the binary itself)

```
Part number   : 4B0907551G        (VAG)
Hardware      : 0261206380        (Bosch)
Software      : 1037350241        ("350241" in the file name)
Engine        : 2.7l V6/5VT       (2.7 biturbo, 169 kW / 230 hp)
Version       : 0001
ECU family    : ME7.1             (ASCII "ME7.1" @ 0x01425A)
Bosch ID block: "42/1/ME7.1/5/6010.01//X22k6/Dstb1g/270599/"  @ 0x014250
```

`X22k6` is the code-layout family (useful when hunting for a matching XDF/DAMOS: look for an *X22k6*
definition, not a generic 2.7T one), and `270599` is the data-stand date (27.05.1999).

### 2.3 The "loose ECU" file is the wrong ECU

```
me7.1-irtoecusta luettu.bin:   Part 4Z7907551D   HW 0261207137   SW 1037360858   "2.7l V6/5VT"   version 0002
your file:                     Part 4B0907551G   HW 0261206380   SW 1037350241   "2.7l V6/5VT"   version 0001
```

* `4Z7…` is the **A6 allroad (C5)** part number; `4B0…` is the A6 (C5) saloon/avant.
* Hardware `0261207137` ≠ `0261206380` — different PCB revision, different pinout/peripherals.
* **Half the file is different**: 524,504 of 1,048,576 bytes differ (50.0 %) in 13,412 runs — the two images
  share only the common ME7.1 boilerplate, not a calibration or a code layout.

**Do not flash this file, and do not keep it as your "backup".** Your backup is the
`…_97D7.Original` / `autosta luettu` file. A cross-flash of the allroad file into a 4B0 ECU will at best
fail to start and at worst leave the ECU in a boot loop that needs bench recovery.

---

## 3. What the Stage1 actually changed

* 358 bytes differ (0.034 % of 1 MB), in 68 runs, falling into **10 areas** (11 diff clusters).
* They sit in **4 checksummed pages**: `0x810000–0x813FFF`, `0x814000–0x817F4F`,
  `0x81C000–0x81FFFF` and `0x870000–0x873FFF`, plus the block-checksum table itself and the main
  checksum pair at the top of flash.
* Every change is a **data** change: no branch targets, no strings, no ID fields, no axis tables
  outside the listed blocks.
* The image is a **1 MB device with 512 KB of used content**: bytes `0x000000`–`0x087FFF` carry the
  boot/calibration/program, `0x088000`–`0x0FFFDF` are erased (`0xFF`), and the only content in the upper
  half is the 8-byte main checksum pair at `0x0FFFE0`. Nothing is hidden there, and the tune did not touch
  the blank area.

| Area | File offsets | Bytes | Structure | Change |
|---|---|---|---|---|
| **A** | `0x011A54`–`0x011B2E` | 20 | one column (10 words) of a 10 × 12 16-bit block at `0x011A40` | **+8.1 % … +10.2 %** |
| **B** | `0x0132D2`–`0x0132E6` | 10 | 5 words in a small block at `0x0132D0` | **+5.0 %, +6.2 %, +10.0 %, +10.0 %** |
| **C** | `0x014F9A`–`0x014FC8` | 24 | 8-bit block at `0x014F80` (values 126…134) | **+1 … +5 counts** |
| **D** | `0x01D340`–`0x01D472` | 82 | 16 × 10 16-bit block, flat cells of **19,000** | **19,000 → 19,376 / 19,570 / 19,766 / 19,964** (+2.0 … +5.1 %) |
| **E** | `0x01D656`–`0x01D6D6` | 120 | 8 × 8 Q15 block (`0x8000` = 1.000) | top-left 1.000 → **1.030**, other cells −2/−3 counts |
| **F** | `0x01D878`–`0x01D898` | 32 | 16-point 16-bit curve | **× 1.388 (+38.8 %)** |
| **G** | `0x01D8BA`–`0x01D8DA` | 32 | identical second copy of F | **× 1.388 (+38.8 %)** |
| **H** | `0x01FC1A`–`0x01FC51` and `0x01FD9A`–`0x01FDA1` | 20 | block-checksum table entries | re-stamped for the four edited pages |
| **I** | `0x073C78`–`0x073C88` | 12 | 6 words in a 6-byte-record table in page `0x870000` | values replaced wholesale |
| **J** | `0x0FFFE0`–`0x0FFFE7` | 6 | main checksum pair (v, ~v) | re-stamped |

![Stage1 vs Original](stage1_curves.png)

### 4.1 Area A — `0x011A54`, a 10-point column lifted ~10 % (confidence: high on geometry, medium on function)

The block at `0x011A40` is 10 rows × 24 bytes (12 words). Only the **11th word of every row**
(`row + 0x14`) changed — a single 10-point series:

```
orig   9631  9378  9309  9318  9049  8934  8853  8906  8894  8893
stage1 10414 10338 10262 10272  9976  9849  9759  9818  9804  9803
delta   +783  +960  +953  +954  +927  +915  +906  +912  +910  +910   (+8.1 % … +10.2 %)
```

A flat multiplicative lift of one 10-point curve is the classic signature of a **raised target or limit**
(boost demand, torque demand or an air-mass cap). It is the second-largest percentage change in the file.

### 4.2 Area B — `0x0132D0`, a handful of scalars/curve points +5…10 %

```
0x0132D2  27,200 → 28,896  (+6.2%)
0x0132D6  27,200 → 28,560  (+5.0%)
0x0132D8  27,200 → 28,560  (+5.0%)
0x0132E2  18,400 → 20,240  (+10.0%)
0x0132E4  19,600 → 21,560  (+10.0%)
```

The block sits immediately behind a monotonic axis (`0x0132B0`: 427, 768, 1152, 2133, 2645, 3157, 4139,
5376, 6443, 7040, 7893) and mixes `0xFFFF` sentinels with values in the 18,400–27,200 range. Two of the
five changes are exactly **+10.0 %**, which again points at scaled limits rather than a re-shaped map.

### 4.3 Area C — `0x014F80`, an 8-bit block nudged +1…+5 counts

Values around `0x7E`–`0x86` (126–134) — the `0x80` (128) centre is typical of ME7 8-bit
correction/efficiency maps where 128 = 1.00. The edit raises a few cells by 1–5 counts (≈ +1…+4 %) and
leaves the rest untouched, i.e. a *trim*, not a re-shape.

### 4.4 Area D — `0x01D340`, a 16 × 10 limiter block raised from 19,000 to ~20,000 (confidence: medium-high)

> **Update (pack review):** this area is now **identified** — it is the interior of **KFLDRL**, the boost
> pressure control linearisation (wastegate duty cycle), which starts at `0x1D332`. The `19,000` plateau is
> **95.0 %** duty and the Stage1 raised the ceiling to **96.9 / 98.8 / 99.8 %**. See
> [`pack_report.md`](C:/REA/me71/pack_report.md) §5.

This is the most structured change. The block is 16 rows of 20 bytes (10 words); column 3 of every row is
a constant `0x0000` separator, the other columns hold limits and a rising ramp:

```
row 0x01D368   orig   19000 19000 19000     0  6600  8816 10788 12344 13572 14600
               stage1 19376 19570 19964     0  6824  9120 10820 12416 13772 14896
```

44 words were edited: every `19,000` cell became 19,376 / 19,570 / 19,766 / 19,964, and the ramp cells were
lifted by +0.3 % … +8.1 %. The flat `19,000` plateau across 16 rows is the profile of a **global limiter**
(the numeric value 19,000 suggests a quantity scaled ×100 — e.g. 190.0 km/h, or 1.900 bar — but without the
DAMOS factor this cannot be decided). Note the tuned cells all stop just short of **20,000**: a deliberate
"raise to ~200" rather than "remove the limit".

### 4.5 Area E — `0x01D656`, 8 × 8 Q15 table, top-left corner +3 %

> **Update (pack review):** this map is byte-identical to S4 offset `0x1DAD2`, an unnamed 8×8 Q15
> LDR/torque factor map that sits between KFFLLDE and KFTARX; it is not one of the named Bosch maps in the
> generated definition. See [`pack_report.md`](C:/REA/me71/pack_report.md) §5.

Eight identical 16-byte rows in stock (`0x8000 0x8000 0x7C02 0x7900 0x7601 0x72FF 0x7000 0x6D01`), i.e.
Q15 factors 1.000, 1.000, 0.969, 0.945, 0.922, 0.898, 0.875, 0.852. In the Stage1 the first cell becomes
`0x83D3` (1.030) and the remaining seven drop 2–3 counts (≈ 0.006 %). The table is still row-identical, so
this is a single-corner correction; likely a multiplicative correction map (charge/efficiency), effect
tiny.

### 4.6 Areas F and G — `0x01D878` and `0x01D8BA`, two 16-point curves × 1.388

> **Update (pack review):** these are **LDRXN** (`0x1D878`, maximum specified load / boost target) and
> **LDRXNZK** (`0x1D8BA`, the same target during continuous knock) — the 0x42-byte gap and the identical
> axis layout match the S4 definition exactly. The load target went from **130 % to 181 %** at the peak.
> See [`pack_report.md`](C:/REA/me71/pack_report.md) §5.

```
orig    4437 5131 5461 5559 5500 5493 5397 5309 5319 5280 5348 5389 5362 5120 4839 4550
stage1  6468 7124 7583 7717 7636 7626 7492 7413 7444 7400 7425 7482 7444 7109 6717 6316
```

Both copies are byte-identical in stock and both were scaled by **+38.8 %** (first point +45.8 %), with the
second copy edited slightly differently in three cells — so they are two *separate* maps that happen to
share a stock calibration, not one map stored twice by accident. **This is the largest functional change in
the whole file** and, of everything here, the one most likely to change power delivery. It has the shape of
a torque/air-mass ceiling curve (smooth bell, peak around point 4 of 16).

### 4.7 Area H — `0x01FC00` block-checksum table re-stamped (see §5)

Four entries changed: `0x01FC10` (block `0x810000–0x813FFF`), `0x01FC20` (`0x814000–0x817F4F`),
`0x01FC40` (`0x81C000–0x81FFFF`) and `0x01FD90` (`0x870000–0x873FFF`) — **exactly the four blocks that
contain the edited maps**, and no others.

### 4.8 Area I — `0x073C78`, six words in a 6-byte-record table (confidence: low)

The surrounding page (`0x870000`) mixes C166 code with small record tables; the edited words sit in records
that terminate with `0x00DB`/`0x00DD` markers and the values were *replaced* (not scaled):
`0xB16C→0xEF11`, `0x0B3D→0x540B`, `0x42A5→0x5417`, `0x80D3→0xDB48`, `0xE171→0xA22F`, `0x31F6→0x800A`.
That pattern (irregular values swapped wholesale, neighbouring records untouched) is consistent with a
re-computed auxiliary table — e.g. a secondary checksum/signature descriptor — rather than a fuel/ignition
calibration. It cannot be positively identified without a definition for this SW.

### 4.9 Area J — `0x0FFFE0`, the main checksum pair

```
orig    v = 0xC09ACB14   ~v = 0x3F6534EB
stage1  v = 0xC09BCC40   ~v = 0x3F6433BF
```

A 32-bit value followed by its exact one's complement — the ECU's "main program word sum" record. The
tool that produced the Stage1 updated it.

---

## 5. Checksums — fully verified, not just "looks updated"

ME7.1 keeps a **block checksum table** at `0x01FC00`: 48 records of 16 bytes, each

```
+0x00  u16  unidentified per-block field (identical in both files -- not a checksum)
+0x02  u32  block start address (flash, LE)
+0x06  u32  block end address   (flash, LE)
+0x0A  u16  low  word of the 32-bit sum of 16-bit LE words over the block
+0x0C  u16  high word of that sum
+0x0E  u16  one's complement of the low word
```

The 48 records cover `0x80C000`–`0x8ABFFF` in 16 KB blocks (the first is 15 KB). Everything above
`0x8ABFFF` is erased flash, apart from the main checksum pair at `0x8FFFE0` — which is why the table stops
there and the main pair is verified separately.

Re-computing all 48 blocks from the raw data gives:

| File | Blocks checked | Checksum mismatches |
|---|---|---|
| `.Original` | 48 | **0** |
| `.Stage1` | 48 | **0** |

This includes the self-referential block `0x81C000–0x81FFFF`, which contains the table itself — it also
verifies, so the tool solved that correctly rather than leaving a stale entry.

**What this proves:** the Stage1 is internally consistent — every edited page was re-stamped with the
correct checksum, and no page was left stale. That is the single most common way a home-made tune bricks
an ME7 ECU, and it did not happen here.
**What it does not prove:** that the ECU accepts the image (RSA signature / ROMSYS header / byte-sum
checks are separate), or that the calibration is sensible.

---

## 6. What the tune does *not* touch

Useful as much for what it says about the vendor as for safety:

* **No code changes** — no branch, jump table or routine was patched. The only edit inside the
  `0x870000` page (area I) sits in a 6-byte record table between `0x00DB` markers, not in the instruction
  stream, but this is the one change I would want a definition to confirm.
* **No ID/EPK strings, no VIN, no immo, no DTC configuration, no ESKONF** changes.
* **No separate axis arrays were modified** — every changed byte sits inside a map body listed in §4, so
  each map's operating grid is unchanged.
* **Only 10 small blocks changed.** A main fuel or ignition grid edit would show up as a large 16 × 12 or
  16 × 16 block (hundreds of words in one contiguous run); nothing of that shape is present. The blocks
  that did change are flat-limit and monotone-curve shapes — limiters, targets and corrections.
* No rev-limiter, launch/antilag or DTC-disable areas were touched.

In other words: **this file is in the shape of a limiter/target tune, not a "stage 1 map pack"**. On a 2.7T,
a full stage 1 normally also reshapes the torque-structure maps (KFMIOP/KFMIRL), the boost demand and duty
maps (LDRXN/KFLDRL), the ignition maps, the lambda target and the component-protection limits. That work
would leave a much larger, differently shaped footprint. The ECU's closed-loop lambda and torque model are
still fully in charge, which is why a file like this tends to feel "a bit stronger but mostly stock".
Whether areas A–G are boost limits, torque limits or something else can only be settled with the
definition — see §8 item 4.

---

## 7. Effect and risk

| Aspect | Assessment |
|---|---|
| Magnitude | **Moderate to large on boost.** LDRXN/LDRXNZK (load target) +38.8 % — 130 % → 181 % — and the KFLDRL duty ceiling opened from 95 % to ~100 %. Everything else is +2…+10 %. |
| Nature | Boost target and boost-duty work. No fuel, ignition or torque-structure changes accompany it. |
| Expected feel | A real step up in mid-range boost if the torque model allows it; the rest of the file is cosmetic. |
| Mechanical risk | **The main risk in this file.** K03 turbos on a 2.7T at a 181 % load request with stock timing/lambda margins and no component-protection changes want a careful log: boost actual vs. specified, EGT, knock retard. |
| Drivability risk | If the raised targets exceed what the torque/air model expects, expect limiter oscillation or a soft limp; the LDRXNZK edit means the boost request stays high even while the ECU is retarding for knock. |
| Legal/insurance | Any change of this kind is a modification; in Finland it is not emissions-legal unless type-approved. |
| File risk | Checksums are correct, so flashing risk is low — but the file has never been validated in an editor. |

An honest caveat: without a DAMOS/XDF for SW 1037350241, **no one — including me — can tell you the exact
Bosch names of areas A–G from the raw bytes**. Any claim that "this is KFLDRL" would be a guess. The map
geometry, deltas and checksums in this report are measured facts; the functional labels are inference.

---

## 8. What to change / update — recommended sequence

**Before flashing**

1. **Keep the stock file as your master backup** (`…97D7.Original` = what is in the car now). Copy it
   somewhere safe and off the tuning laptop; verify its MD5 is `2a4202b8f8bc2b7ae70210460c79f2af`.
2. **Delete/ignore the `4Z7907551D` dump** — it is a different ECU (allroad, HW 0261207137) and is the one
   file here that could actually damage the car if flashed by mistake.
3. **Run a proper checksum gate**: `ME7Check.exe image.bin` (and `me7sum image.bin out.bin` if it complains).
   My 48-block verification is strong evidence, but ME7Check also covers the ROMSYS header, the 4 × CRC32
   slots, RSA and the byte-sum — use it as the final word.
4. **Open the Stage1 in WinOLS/TunerPro with a 4B0907551G (X22k6) definition** and confirm what A–G are
   before trusting the tune. Ask the vendor for the map list they changed — a legitimate Stage1 vendor can
   produce it in one minute, and its absence is itself information.
5. **Take a fresh read of your own ECU** immediately before writing, and compare it to the Original — if it
   is not identical, something else has been flashed in the meantime.

**Flashing and after**

6. Write the Stage1, then **read it back and diff it** against the file you wrote (must be 0 bytes).
7. Log the first drives: boost actual vs. specified, lambda actual vs. specified, ignition retard per
   cylinder, EGT, and any torque-limiter or "load" faults. If boost overshoots or timing pull appears,
   stop and revert.
8. Revert plan: your stock file + ME7Check-verified checksums; keep a bench-recovery option available
   (these ECUs are not always recoverable over OBD once a bad image is in).

**If you want an actual stage 1**

9. A proper 2.7T stage 1 is a *map set*, not a limiter nudge: torque structure (KFMIOP/KFMIRL), boost
   demand/duty (LDRXN/KFLDRL) with the pressure sensor scaling matched, ignition (KFZW/KFZW2), lambda
   target, component protection and the rev limiter — all edited together and verified on a dyno or with
   logs. Ask for that, or have the current file completed by someone who has the X22k6 definition.
10. Consider the hardware first: on a 2004 2.7T, a healthy stage 1 is ~+30…40 hp; the same money spent on
    a boost-leak check, fresh DV/MAF and a proper log often yields more than this file does.

---

## 9. Appendix

**Files produced in `C:\REA\me71\`**

| File | Contents |
|---|---|
| `report.md` | this report |
| `stage1_word_changes.csv` | every one of the 192 touched 16-bit words: offset, area tag, old/new value, delta, % |
| `stage1_curves.png` | before/after plot of areas A, C, D, E, F, G |
| `work/` | the analysis scripts (`a1…a21`) — diff, table decoder, checksum verifier, chart generator |

**Reproduce the key numbers**

```python
# checksums: 32-bit sum of 16-bit LE words over each block in the table at 0x01FC00
import struct
b = open('....Stage1', 'rb').read()
for k in range(48):
    tag, start, end, lo, hi, nlo = struct.unpack_from('<HIIHHH', b, 0x01FC00 + 16*k)
    vals = struct.unpack_from('<%dH' % ((end - start + 1)//2), b, start - 0x800000)
    assert (sum(vals) & 0xFFFF) == lo and ((sum(vals) >> 16) & 0xFFFF) == hi
```

**References used**

* ME7Sum (checksum schemes, block table, main word sum): <https://github.com/nyetlabs/ME7Sum>
* me7-logger / me7info (ME7 map locating, layout blocks): <https://github.com/nyetlabs/me7-logger>
* s4wiki tuning & ME7.1 documentation: <https://s4wiki.com/wiki/Tuning>
* ME7.1 part/software listing for 4B0907551G 350241: <https://tunerpad.com/original-ecu-files/audi/a6/bosch-me7.1/4b0907551g-0261206380-350241-0001>
