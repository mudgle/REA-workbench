# Reference suite 0.3.57 — reverse-engineering report

Static analysis of the binary imported into this workspace (`deepseek/refsuite.exe`),
plus the data extraction behind the self-hosted web suite in [`../suite/`](../suite/).
No part of the binary was executed.

| | |
|---|---|
| file | `deepseek/refsuite.exe` |
| size | 39,706,112 bytes (37.9 MiB) |
| SHA-256 | `d39ef5af10e66bf9106531f7d0033221de6aef6aabea8c279165a16544d7ac25` |
| version | **0.3.57**, internal name `vag-edc-suite`, product "Reference suite" |
| previous build in workspace | 0.3.47 (29,989,888 bytes) — 0.3.57 adds ~9 MiB of `.rdata` |

---

## 1. Binary anatomy

PE32+ x86-64, 6 sections:

| section | VA | size | content |
|---|---|---|---|
| `.text` | 0x1000 | 25.7 MB | Rust code (egui UI, core), no exports |
| `.rdata` | 0x1992000 | 11.8 MB | string/table literals, embedded gzip packs, vtables |
| `.data` | 0x24D6000 | 12 KB | globals |
| `.pdata` | 0x24DA000 | 800 KB | unwind info (Rust panic paths) |
| `.rsrc` | 0x259E000 | 207 KB | icon, manifest, version |
| `.reloc` | 0x25D1000 | 66 KB | relocations |

No CLR header (native), no packer: the `.rdata` is plain literals and compressed
resources, `.text` disassembles as normal Rust code.

## 2. Technology stack

Rust with a very large dependency graph (1,074 distinct source paths in panic
messages, most of them crates):

* **GUI**: `egui`/`winit` (`platform_impl\windows\window.rs`, repaint/event-loop strings).
* **Async/network**: `tokio`, `hyper`, `tower`, `reqwest` — used for the licence
  service and the built-in MCP server (`streamable_http_server`,
  `resources/subscribe`, `tools/list`, JSON-RPC error strings).
* **Serial/live**: `edc-kline` crate (`live.rs`, `trace.rs`) — K-line/VCDS-style
  live data and tracing.
* **Emulator**: `edc-emu` (`emu.rs`) — the app can run a simulated ECU.
* **i18n**: `crates\edc-core\src\i18n\mod.rs`, language files embedded as
  `"key"  = "translation"` blocks (English and German present).
* **Persistence**: projects/history/transactions (`transaction.rs`), settings store
  (`settings`, `autostart`, `load_last` keys in the registry-style string table).

## 3. Module map (from the app's own panic paths)

`crates\edc-core\src\…`:

* `parser\` — `edc15v.rs`, `edc15c_bmw.rs`, `edc16u34.rs`, `engine.rs`,
  `naming.rs`, `layout_align.rs`, `layout_transfer.rs`, `coolant_heater.rs`
* `multimap\` — `codeblocks.rs`, `banks.rs`, `carlock.rs`, `detect.rs`,
  `existing.rs`, `placement.rs`, `stubgen.rs`
* `stage1\` — `maps.rs`, `fuel.rs`, `boost.rs`, `injection.rs`, `turbo_fit.rs`
* `dtc\` — `edc16.rs` (+ the shared DTC core)
* checksums — `checksum.rs`, `checksum_me7.rs`, `checksum_v31.rs`
* tuning features — `antilag.rs`, `antilag_hooks.rs`, `antilag_bank.rs`,
  `revlimit.rs`, `rpmscale.rs`, `eoi.rs`, `turbo.rs`, `airmass.rs`, `solutions.rs`,
  `tuning.rs`, `cbsync.rs`, `lint.rs`, `firmware_info.rs`, `map_data.rs`,
  `detect.rs`, `vcds.rs`
* `crates\edc-gui\src\ui\…` — `multimap.rs`, `compare.rs`, `app_multimap.rs`
* `crates\edc-kline\src\…`, `crates\edc-emu\src\emu.rs`

This is not an EDC15P-specific tool: it is a multi-family suite.

## 4. Supported families

Found verbatim in a string table at `0x19D44C8`:

```
EDC15P EDC15P6 EDC15C EDC15M EDC15V MSA15 MSA6 EDC16
EDC16U1 EDC16U31 EDC16U34 EDC17 Simos18 Unknown
```

## 5. Feature inventory (evidence strings)

| area | what the strings say | web port |
|---|---|---|
| multimap | "Set up and open the multimap wizard (includes the 'activate 3 codeblocks' prep)", "No free codeblock slot. A multimap switches 3 maps", codeblock copy, gauge toggle, VIN/carlock, "the codeblock ID did not read back" | **done** (this workspace's engine) |
| maps | "Detected maps", map catalog, axis editing, "Apply to {n} axes", linearisation | **done** (locator + catalog) |
| DTC | "DTC disable… List fault codes and turn them off. Re-seals checksums", EDC16 control-byte table | **done** — byte-exact for 3 captured SWs + generic value-located scan for any EDC15P file |
| stage 1 | "Auto Stage 1", `stage1\*`, torque/boost/fuel targets, turbo fit | **conservative port** — preset-driven limiter/boost transform with review; full torque/air model, SOI re-phase and lambda window not replicated |
| antilag / launch / rev limit / smoke | "Antilag works on the launch or flat-shift hold", "Activate multi smoke limiters" | not ported |
| immo / EGR / DPF | "Immo off", EGR/DPF solutions | not ported |
| live | K-line live data, VCDS-style traces, dyno gatecheck | not ported (needs hardware/bridge) |
| emulator | `edc-emu` simulated ECU | not ported |
| AI assistant | MCP server + endpoint/token settings | not ported (online component) |
| projects | history/transactions, compare, "Reload", language packs | partial (compare not ported) |

Keyword counts over the string table (indicative of code volume): `egr` 1251,
`gear` 399, `checksum` 292, `codeblock` 196, `multimap` 164, `token` 161,
`launch` 122, `dtc` 102, `vin` 96, `immo` 89, `stage 1` 70.

## 6. Embedded data assets

### 6.1 Definition packs (gzip, `edcdef` format)

Three gzip members were found in `.rdata` — they are the only compressed resources
(no zip/zstd/xz, no encrypted packs; the high-entropy blocks are just these
streams' payloads):

| offset | compressed | decompressed | content |
|---|---|---|---|
| `0x1B4A724` | 2,226,549 | **16,669,420** | `simos-sc8f90.edcdef`: 17 Simos18 definitions, 118,789 map objects |
| `0x1D6A0FE` | 193,126 | 1,150,712 | `bmwpack`: EDC15M `4ZB1379` / SW 1037351513, 1,536 `#!hex` signature rows |
| `0x1D993B0` | 12,178 | 63,101 | `bmwdde3`: EDC15M 7786887, pointer table + 136 slots |

Extracted to [`assets/edcdefs/`](assets/edcdefs/) with a parsed index in
[`assets/edcdef_index.json`](assets/edcdef_index.json).

### 6.2 Text tables in `.rdata`

142 printable runs ≥ 2 KB (1.1 MB total), extracted verbatim to
[`assets/text/`](assets/text/) with [`assets/text_index.json`](assets/text_index.json).
The ones that matter:

| offset | size | content |
|---|---|---|
| `0x19D469F` | 120 KB | engine/ECU catalog: `code, scope, family, displacement, cylinders, …, stock_hp, stock_nm, notes` — 71 engine rows with the full tuning dataset → [`assets/engines_full.tsv`](assets/engines_full.tsv) (fields: engine, scope, injection, cc, cyl, bore, stroke, CR, injector PN, nozzle, turbo, VNT, boost bar, redline, torque rpm, spool, stock hp, stock Nm, stock IQ, …) |
| `0x1D9E1D8` | 123 KB | `EDC_DEFINITIONS`: engine → hp/Nm table (82 rows) |
| `0x19F1B0F` | 33 KB | VAG fault-code list (5-digit, P-code, description) — 694 rows → [`assets/dtc_vag.tsv`](assets/dtc_vag.tsv) |
| `0x19FA218` | 8 KB | EDC16 DTC control bytes (`P0072 101 106 1`) — 511 rows → [`assets/dtc_edc16_control.tsv`](assets/dtc_edc16_control.tsv) |
| `0x1A62AE8` | 17 KB | EDC15P native map-name/shape audit table (`name, rows×cols, cell span, axis spans`) |
| `0x1A720D4`, `0x1A8E2E2`, `0x1A93FEB`, `0x1A9F0EC`, `0x1AAEABE` | 10–26 KB | "Detected maps" rule sets (map detection DSL + metadata) |
| `0x1B126A0` | 53 KB | EDC16U1 reference records + German UI strings |
| `0x2031AD1`, `0x201E962`, `0x203E237`… | 20–27 KB | i18n language packs (`"key" = "translation"`) |
| `0x1DCEFB8` | 23 KB | live-tuning gatecheck notes |

### 6.3 What is *not* embedded

No EDC15P definition pack: EDC15P support is structural (the parser/locator and
the "Detected maps" rules), which is why the web port uses a structural locator
for EDC15P rather than a per-SW address table. Checksum algorithms are code, not
data; only the EDC15P ones were reverse-engineered in this workspace.

## 6.4 `DEV013.dll` — Alientech KESS checksum module

Separate from the suite, the workspace contains the KESS checksum module for this
family. It was analysed statically and **corroborates the checksum engine used
here**.

| | |
|---|---|
| file | `DEV013.dll`, 22,528 bytes, SHA-256 `9abf3033…f49a73` |
| type | PE32 x86 DLL (2011-02-04), exports **`_DefDLLProc@12`** (stdcall, 3 args) |
| identity | `BOSCH EDC15P,EDC15V,EDC15VM 4.1 - VAG` |
| imports | KERNEL32, MFC80, MSVCR80; also references `DSCK0013.dll` |

`_DefDLLProc(cmd, p1, p2)` dispatches commands 100…129 through a jump table at
`0x100022E8`; `FUN_10001770` is the verify-and-correct entry: for a 512 KB image it
starts at `0x13FFA`, and its worker `FUN_10001250` is the rolling hash.

**The hash is the same one this workspace uses** (decompiled from the DLL, compared
instruction by instruction with `src/edc15p_checksum.py`):

```
A ^= w0;  rol16(A, B & 0xf) ; carry
B  = (B - w1 - carry) ^ A
A  = A - w2 - 0x2554
B  = rotr16(w3 ^ B, A & 0xf)
low  = A - 0x8631 - 0x2554
high = B ^ 0xDF9B          (0xDF9B = rotl16(0xEFCD, 1))
```

with seeds `0x8631` / `0xEFCD` — identical to the refsuite-derived engine
(`docs/REVERSE_ENGINEERING.md` §6).

**Block discovery.** Every block trailer is `[filler][2-byte tag][32-bit checksum]`.
The tag word at `0x13FFA` repeats at every block end, and the module finds blocks by
scanning for it (in `0x80`-byte steps) instead of assuming fixed offsets. Observed
tags: `0xE094` (Edc15pV41, DF), `0xE124` (V2, CC/CJ), `0xE441` (the KC donor).
This workspace now uses the same idea as a layout fallback: the block set can be
recovered even when the stored checksums are stale or broken — which is how the KC
multimap donor (previously "layout incomplete") became fully re-sealable.

**Not executable here:** the module is 32-bit and needs MFC80/MSVCR80 (not present)
plus the KESS host protocol, so it is a static corroboration only. Its arithmetic
and layout agree with the engine that is validated against real sealed images.

## 6.5 Immo off — recovered from a donor image

The suite's immo switch is a **single calibration byte per bank**. The supplied
"IMMO OFF FLASH" image differs from the working multimap donor by exactly three
bytes (`0x53189`, `0x63189`, `0x73189`: `0x01` → `0xFF`, one per bank) and left the
checksums stale, so it is a clean ground truth.

The byte lives in a 12-byte record that repeats once per calibration bank:

```
70 17 70 17 30 75 08 00 2C 01
                           ^^ switch: 01 = immo on, FF = immo off
```

Locating by the `70 17 70 17 30 75 08 00 2C` signature (switch at +9) finds:

| image | records |
|---|---|
| KC donor 1037366500 | 0x53180, 0x63180, 0x73180 |
| DF 1037360018 | 0x52FC4, 0x62FC4, 0x72FC4 |
| CC 1037354372 / CJ 1037354461 | 0x5EB16, 0x76B16 |

Applying `01 → FF` at those offsets to the original donor reproduces the supplied
immo-off image **byte-for-byte**, which is the acceptance test in
`tests/selftest.py`. The tool then re-seals the checksums (the supplied image left
them stale); `immo --on` restores `FF → 01`.

## 6.6 Boot checksum-verify switch

EDC15P images carry the boot checksum verification at one site:

```
47 F8 D1 00 2D     cmpb RL4,#0xD1 ; jmpr cc_EQ, verify-ok     (verify ACTIVE)
47 F8 D1 00 0D     ...                                        (verify BYPASSED)
```

`0x2D` is stock; `0x0D` is what flashers use to boot an image with stale block
checksums. The supplied KC multimap donor already carries `0x0D` — which is why its
block sums are broken yet it runs. The suite exposes delete/restore and treats a
verify-deleted image as flash-ready.

## 6.7 Other families and definition packs

The suite embeds definition packs in the `edcdef` text format: Simos18 SC8F90
(17 definitions, ~119k objects) and two BMW EDC15M blocks (4.7k objects each, byte
addresses inside a 512 KB image). The web app parses the same format from any
`.edcdef` file, matches it against the loaded image (`#!software` / `#!match
project` / id) and edits its objects by address and scaling. Block/pointer packs
(`#!bmwpack` hex + `#!slot` tables) are parsed but not editable. Checksums for these
families are not implemented and are left to the user.

## 6.8 ExternalMapEditor Stage 2 reference (Passat 038906019KC)

`passat.ori` is the stock image of the same SW as the multimap donor
(038906019KC / 1037366500 / 0281011204). Its ExternalMapEditor "STAGE 2 EGR OFF" counterpart
differs in 7,106 bytes over 1,774 runs; mapped per object:

| object | stock → ExternalMapEditor |
|---|---|
| Smoke limiter (0x6DC68) | 47.1 → **64.5 mg** |
| Torque limiter 0x4D932 / 0x6D932 | 66.2 → **60**, 46.2 → **60** (flattened) |
| Boost limit map 0x57174 / 0x77174 | 2250 → **2385**, 2050 → **2300** |
| Boost target map 0x56B7E / 0x76B7E | 2200 → 2088, 1950 → **2110** (reshaped flat) |
| IQ by MAP limiter 0x4E3AE | 60 → **70** |
| Injector duration 00 0x5460E / 0x7460E | 34.4 → 34.6, 32.0 → 33.3 |
| Driver wish 0x4D21A / 0x55786 | 66 → 62, 58 → 60 |
| EGR 01 0x6C116 | 850 → 1050 (**EGR off — not applied by the suite**) |

The suite's **Stage 2** preset follows that recipe: fuel = stock × 1.45 (64.7 mg for
ATD), torque limiters capped at 0.93 × fuel (60.1), boost limit at boost + 35 mbar
(2385), duration +2 %, N75 untouched, boost-target map untouched, EGR untouched.
Run against `passat.ori` it reaches 64.7 mg on the smoke limiter and a 60.1 torque
plateau — the same numbers as the ExternalMapEditor file within rounding.

## 6.9 EK stage ladder (038906019EK, 1037362051)

A VW Passat 1.9 TDI PD set (0281010667 / 038906019EK / 362051) with Original,
Stage 1, Stage 2 and Stage 3 images. Map-level deltas against the original:

| object | stock | Stage 1 | Stage 2 | Stage 3 |
|---|---|---|---|---|
| Smoke limiter 0x6D0B2 | 47.1 | 57.8 | 57.8 | **64.6** |
| Torque limiter 0x4CF80/0x6CF80 | 46.2 | 58.9 | 58.9 | 58.8 |
| Boost target 0x56CBE/0x76CBE | 1950 | 2110 | 2110 | **2166** |
| Boost limit 0x572B4/0x772B4 | 2050 | 2153 | 2153 | 2152 |
| SOI limiter (temperature) 0x5B3D2/0x7B3D2 | 30.0 | 25.6 | 25.6 | — |
| Driver wish 0x4C8F6/0x6C8F6 | 62 | 66 | 66.4 | 68.2 |
| MAF airmass correction 0x4D638 | 1000 | 1100 | 1100 | — |
| EGR 01 0x55624/0x75624 | 850 | — | — | 870 |

Stage 1 and Stage 2 are nearly identical in this provider (Stage 2 only nudges the
driver wish); Stage 3 is the real step (fuel +37 % over stock, boost +11 %). The
suite maps this to a preset ladder: **Stage 1** (refsuite preset, ~+23 %),
**Stage 2** (ExternalMapEditor KC recipe, +45 % with a torque plateau), **Stage 3** (EK-style,
+55 % capped), **Max** (cap/ceiling) and **Custom** (user fuel/boost). EGR is never
changed by a Stage preset — it stays a separate Tools action.

## 6.10 Ported from the refsuite tool set

| refsuite module | suite implementation |
|---|---|
| `turbo.rs` compressor envelopes | turbo-fit check in the Stage-1 review (VNT15/17/20/22, GT1749/1752, K03/K04 envelopes, bar gauge → mbar abs) |
| `airmass.rs` MAF scaling | Tools → MAF/airmass scaling (all `airmass`/`MAF` maps, factor %, sanity that they are 16-bit 2-D maps) |
| `cbsync.rs` codeblock sync | Tools → Codeblock sync (same name + size + scaling, one bank into the others) |
| `rpmscale.rs` | axis scaling helper (map axis values × factor, zero origin kept) |
| `stage1` Smoky character | Stage-1 preset "Smoky" — λ 1.08, boost target −300 mbar (the string table's own description) |

`eo i.rs` (SOI re-phase + EOI trim) is **not** ported yet: it needs a validated SOI map
and an end-of-injection limit; the SOI maps we can name are limiters, so a write
would be guesswork.

## 6.10b Deep idle

The N75 duty map is stored inverted on many SWs (`fac = -0.01`, `off = 100`, so raw 0
= 100 %). "Deep idle" writes 100 % into the low-rpm / low-IQ corner (rpm ≤ 1000,
IQ ≤ 15 mg by default) across all N75 copies, which holds the VNT closed at idle.
Implemented in `tuning.js` (`deepIdle`), Tools → Deep idle, CLI `deepidle`.

## 6.10c Turbo choo (VNT flutter)

refsuite's own description: "N75 zero-load column, 11 rpm rows below idle
(~1150-3507) → 0 % duty". Implemented as `tuning.vntFlutter`: it finds the zero-load
index on the IQ axis of every N75 map and writes 0 % duty for the rpm rows in the
given range (10 rows on the DF image because its axis starts at 1200). Tools →
Turbo choo, CLI `flutter --rpm-min/--rpm-max`.

## 6.12 Rev limiter (SVRL) — recovered from a hand-made image

A 038906019DE image with the limiter changed 5300 → 4500 differs in exactly two
bytes: `0x541A2` and `0x741A2` (one per populated bank). The block carries a fixed
6-byte prefix and the limiter at +6:

```
40 42 27 07 00 0E | B4 14 | 32 00 | 70 17
                  ^ rpm    ^ hyst   ^ second threshold
```

The prefix is stable across every EDC15P image surveyed (DE, DF, CC, CJ, KC, EK),
with the same stock value **5300 rpm**, so it is the locator:

| image | sites | value |
|---|---|---|
| DE 363698 | 0x541A2, 0x741A2 | 5300 |
| DF 1037360018 | 0x540F0, 0x640F0, 0x740F0 | 5300 |
| CC / CJ | 0x6073C, 0x7873C | 5300 |
| KC / EK | 0x540F0/0x54262 | 5300 |

Tools → Rev limiter, CLI `svrl --rpm`; `svrl --show` lists the addresses. Writing
4500 reproduces the supplied image **byte-for-byte**.

## 6.10d Multimap trigger profiles

The default stub triggers on **clutch + cruise** (SET steps maps, CANCEL cycles the
gauge). A user-supplied image uses **brake + accelerator** instead: a 258-byte stub
at the same hook site that reads `0xC320` bit 0 and compares `0xC3F2` against
`10000`, switches DPP0 `0x34/0x38/0x3C`, and shows the active map on the tacho
(r9 = 4000/8000/12000). It has no EEPROM write and no boost/IAT gauge.

The suite ships that stub as a second profile ("Brake + accelerator", Tools →
Multimap). Its carlock/VIN abort at stub+0x8C is neutralised (`jmpr cc_UC`), so it
runs on any car. Limits: no persistence, no gauge.

A second user image of the same tune (`rikumatinsofta_mod_v3.bin`, 038906019DF /
1037360447) differs only in the stub (142 B) and its checksum: that one triggers on
**clutch + SET** via `0xC31D.0` and `0xC323.0`, no carlock. So the trigger RAM
addresses are software-specific — the KC donor uses `0xC36E`/`0xC374`, the A3 uses
`0xC31D`/`0xC323`. The full stub's two trigger operands are therefore patchable at
install time (`--trigger-bits 0xC31D,0xC323`), and the two compact stubs are
offered as "clutch+SET" (needs the stalk's SET button) and "brake+accelerator"
profiles — the latter is the one for cars with no cruise stalk at all.

The brake profile's two operands are also patchable: a 038906019AN (1037354607)
image supplies brake = `0xC1F6`, throttle = `0xD284`, so the stub is installed with
`--brake-bits 0xC1F6,0xD284` (throttle threshold default 10000, `--throttle` to
change). This is how the same brake+accelerator stub is moved to another software
version.

## 6.11 Dump survey — 773 images, 130 EDC15P part numbers

A 773-image corpus (314 originals, 299 Stage 1, 119 Stage 2, 30 Stage 3, 7 Stage 4,
plus EDC16/EDC17 files) was indexed with the tooling in this repository. Coverage:

| metric | result |
|---|---|
| EDC15P images | 592, **130 distinct part numbers**, 168 software versions |
| multimap hook signature | found in **551/592** images (120/130 original parts) |
| checksum layout recoverable | 563/592 |
| boot-verify site present | 551 |
| immo record present | 572 (2 or 3 per image) |
| multimap install + reseal + verify | **39/40** sampled part numbers clean |

Per-map medians over 289 original→stage pairs (peak / area ratios):

| object | Stage 1 | Stage 2 | Stage 3 |
|---|---|---|---|
| Smoke limiter | 1.19 / 1.04 | 1.19 / 1.06 | 1.17 / 1.12 |
| Torque limiter | 1.29 / 1.24 | 1.27 / 1.26 | 1.27 / 1.27 |
| Driver wish | 1.08 / 1.05 | 1.08 / 1.05 | 1.08 / 1.05 |
| Injector duration 00 | 1.00 | 1.03 / 1.01 | 1.03 / 1.01 |
| N75 duty cycle | 1.00 | 1.00 | 1.00 |
| IQ by MAP limiter | 1.00 | 1.00 | 1.00 |

So in this corpus: the **smoke limiter moves ~+19 %**, the **torque limiter ~+28 %**
(area +24..27 % — it is the map tuners raise most), the driver wish ~+8 %, duration
+0..3 % only for Stage 2+, and **N75 / IQ-by-MAP are left alone**. Stage 1/2/3 barely
differ in peak — the stages differ in how much of the map is raised (area) and in
other maps. The suite's "Measured" preset follows these medians (fuel ×1.20,
torque ×1.30, driver wish ×1.08, duration 0, N75 off).

## 6.13 The original EDC15 multimap guide

The ECU Connections thread `t=51373` ("EDC15 multimap") is the ancestor of the stub we
ship. It is members-only, but the full text is mirrored on Nefarious Motorsports
(topic 12637) and on a blog. Useful facts it documents:

| item | value |
|---|---|
| CAN 0x280 buffer | RAM `0xC744` (id at `0xC744`, length at `0xC746`, rpm low/high at `0xC748`/`0xC749`) |
| rpm write routine | hooked right after `calls 9, sub_94002` — the same `0x94784` site our stub uses |
| rpm scaling | passed value = **rpm x 4**, so 2000 rpm is `0x1F40`; a displayed 1000/2000/3000 rpm is raw 4000/8000/12000 |
| free flash | `0x1A000` (call opcode `DA 09 00 A0`) — our stub's placement |
| clutch global | `0xC370` in that file (CAN 0x280 byte 0 bit 4 is the temporary copy) |
| cruise cancel | `0xC379`; cruise status arrives on CAN `0x388/0x38A`, brake on `0x288` |
| DPP blocks | `0x34/35/36`, `0x38/39/3A`, `0x3C/3D/3E` |
| free RAM | `0xC820-0xC82F` "free on all the EDc15s" — where our debounce/persist counters live |
| debounce | set a RAM byte on button press, act on release — the same pattern as our stub |
| part 2 | EEPROM persistence over ignition cycles — the feature our `0x20`-slot logic implements |

This confirmed the design and caught a bug of ours: the tacho immediates are the raw
`r4` value (rpm x 4), so "flashes 1000/2000/3000 rpm" means writing 4000/8000/12000,
not 1000/2000/3000. Fixed in both the JS and Python stub builders.

## 6.14 What the thread's later pages add

Reading the saved pages of the thread (14/16/19/22/24) gives the field experience our
stub lacks:

- **Trigger addresses vary per software and never transfer**: reported values include
  `0xC370/0xC379` (nihalot), `0xC36E/0xC374` (KC donor), `0xC375/0xC37E` (mirah),
  `0xC349/0xC34F`, `0xC31D/0xC323`, `0xC361/0xC364`. The `EDC15_Multimap_Studio`
  database and `--extract` are the reliable way to get them from a working image.
- **Brake + full throttle** is a known no-stalk combo: the throttle global is 16-bit,
  100 % = `0x2710` (10000). That is exactly the brake profile's compare.
- **Startup false trigger**: without a 5 s delay or a one-time zeroing of the brake /
  throttle globals, the ECU can enter the switch routine at ignition because those
  globals read as pressed/max during init. Several posts hit this; our brake profile
  has no such guard yet — bench-check it and add a delay if needed.
- **Persistence**: the ECU writes EEPROM at ignition-off anyway, so storing the map
  there is safe; XRAM survives ignition but not battery disconnect. Our `0x20` slot
  write matches this.
- **Checksum off**: the thread uses four `3D D3`/`CD EF` jumps changed to `0D`; our
  tool uses the single `cmpb RL4,#0xD1` site. Both are valid on the images we tested.

## 6.15 All 24 pages — the no-stalk recipes and the variables

Parsing every saved page gives the concrete recipes people actually use:

**Brake + throttle (no stalk needed).** Two forms appear:

```
; word form — throttle global compared against 100 %
movb rl1, 0xC364          ; brake switch (alternatives: 0xC29E, 0xC320, 0xC4B8)
jnb  r1.0, needle
mov  r1, #0x2710          ; 100 % throttle
cmp  r1, 0xC0BC           ; throttle word (alternatives: 0xC3F2, 0xC43C)
jmpr cc_nz, needle
...
; byte form
movb rl1, 0xC06E          ; throttle pedal byte
cmp  rl1, #0xFA           ; ~100 %
jmpr cc_nz, needle
movb rl1, 0xC29E          ; brake pedal
jnb  r1.0, ...
```

That is exactly the brake profile's logic (`0xC3F2` compared against `0x2710`), so the
suite's brake+accelerator trigger is the "brake + full throttle" combo, not part
throttle. The comparison value is fixed at `0x2710` (100 %) in the UI; the CLI still
exposes `--throttle` for cars whose throttle global does not reach `0x2710`. The suite now **generates** that stub with `c166asm.py`: 5 s startup guard, brake
byte + throttle word + threshold as install-time operands, tacho 1000/2000/3000,
DPP 0x34/0x38/0x3C. When the SW has an EE_WRITE routine it uses the 266-byte variant
that also saves the pending map to EEPROM slot `0x20` (SREQ → `calls EE_WRITE`,
EE address patched at stub+0x1B); otherwise it falls back to the 220-byte RAM-only
variant. It replaces the fixed 258-byte blob whose trigger operands were at
different offsets and which had no startup guard. The save half is the Studio's
proven SREQ → EE_WRITE → PMAP sequence; the restore-at-key-on half is the same
`0xC820` read our fixed stub uses, so it needs the same bench check (change map,
key off, key on).

**Startup false trigger.** Without a guard the routine fires at ignition because the
brake/throttle globals read as pressed/max during init. The threads' fix is a delay
counter (`movb rl1,#0x7F` → ~5 s at 40 ms per loop) plus, in one case, a one-time
zeroing of the two globals. Several users report the "steering pump runs / needle
moves at key-on" symptom. Our brake stub has no such guard — bench-check it.

**Variables seen in the wild** (all in `0xC000-0xC9FF` RAM): brake `0xC4B8` (from the
CAN 0x288 path), `0xC29E`, `0xC364`, `0xC320`; throttle word `0xC0BC`, `0xC3F2`,
`0xC43C`; throttle byte `0xC06E`; clutch `0xC370`, `0xC36E`, `0xC349`, `0xC31D`,
`0xC361`; stalk `0xC379`, `0xC374`, `0xC34F`, `0xC323`. No pair transfers between
software versions.

**Persistence.** The ECU writes EEPROM on ignition-off anyway, so storing the map is
safe (XRAM survives ignition, not battery disconnect). Our `0x20` slot matches.

**Checksum off.** Four `3D D3` / `CD EF` jumps set to `0D`; our single
`cmpb RL4,#0xD1` site is a different (also valid) method on the images tested.

## 6.16 Studio probe, heat scale, EDC16 identity

- The Studio's `--probe` image is a 778-byte unrolled scan of `0xC340..0xC37F`: it parks
  the tacho at `(index+1)*100` for the first non-zero switch byte, so `addr =
  0xC340 + rpm/100 - 1`. The suite ships that blob and installs it with the same hook
  mechanism (Multimap → Trigger probe, CLI `probe`); the file must then be replaced by
  the normal flash.
- The map view heat colours now accept a **fixed range** (map bar: scale auto/fixed),
  so maps are comparable between files.
- EDC16/EDC17 images are recognised by part number in the UI and in `info`
  (`family: EDC16 … identification only - maps via a .edcdef pack, checksums
  external`). No EDC16 map catalogue or DTC control-zone signature exists yet, so
  that is as far as it goes without definitions.

## 6.17 Ghost cam (lope idle)

EDC15 has no cam phasing, so a "ghost cam" is a lope/chop idle. Two levels ship:

- **Map-level chop** (Tools → Ghost cam → *Chop idle in cb 0x34*): raises the idle
  target maps of a bank to `+80 rpm` with a `±60 rpm` zig-zag across cells, so that
  bank's idle sits differently from the boot bank.
- **Stub-level lope** (*Install ghost cam*, CLI `ghost`): a 72-byte routine hooked at
  the multimap CALLS site. Below 1500 rpm it alternates DPP `0x34` / `0x3C` every
  16 calls (~640 ms at 40 ms/call), so the engine follows two calibration banks;
  above 1500 rpm it stays on `0x3C`. It replaces any multimap, so the two cannot
  coexist until merged.

Installing the stub now also shapes the idle in both banks in the same click:
`0x34` gets `+100 rpm` with a `±60 rpm` zig-zag (27 cells on DE), `0x3C` gets `−30 rpm`
(25 cells), and the image is resealed — so the alternation is audible without a
second step. The manual "chop" button remains for a stronger edit. This is a
bench-car feature: the idle governor fights it, cold idle may stall and idle-control
DTCs are possible.

## 6.18 Four DPP in the Tuning selector

The three switchable codeblocks are DPP `0x34` / `0x38` / `0x3C` (files `0x50000`,
`0x60000`, `0x70000`). Maps also exist in the **fixed** calibration area at file
`0x40000-0x4FFFF`, addressed through DPP `0x30`; that segment is always mapped and is
not a codeblock. The Tuning selector builds its list from map addresses, so it shows
that fourth entry — now labelled `DPP 0x30 - fixed bank (shared)` with a note, while the
File tab still lists only the three codeblocks.

## 6.19 Checksums: merged with Reference suite's own table

`RefSuite.exe` turned out to be a native loader with the managed assembly embedded at
`0xB3614`. Extracting it (`C:\REA\refsuite_embedded.exe`) and disassembling
`RefSuite.EDC15P_checksum.tdi41_checksum_search` revealed the real V4.1 location table:

```
0x10000  start of the hashed range
0x14000  0x4C000  0x50000  0x50B80  0x5C000  0x60000  0x60B80
0x6C000  0x70000  0x70B80  0x7C000
```

i.e. **11 checksums**, not 8: the usual block trailers plus three codeblock
checksums at `+0xB7A` (file `0x50B7C`, `0x60B7C`, `0x70B7C`). Each value is the same
rolling hash over `[0x10000, end)` with seeds `0x8631`/`0xEFCD` and constant `0x2554`,
stored little-endian at `end-4`.

Verified: with this table every checksum matches on DF (E094), on the KC donor
(E441) and on `out/correct chk.bin` produced by refsuite; a file resealed by the
suite now satisfies all 11. Families with tag `0xE124` (DE/CC/CJ/AN) use the V2
layout and keep the derived block list; `0xE094`/`0xE441` use the 11-entry table.
`KC_orig.bin` is genuinely stale (10 of 11 fail), not a layout mismatch.

## 7. The `edcdef` text format

Plain UTF-8 text, directives + tab-separated rows. One file can hold several
definitions (`#!file` starts a new one).

```
#!file simos-sc8f90.edcdef
#!id simos-sc8f90
#!ecu Simos18
#!name SC8F90.V1.0
#!source SC8F90.V1.0.xdf (verified 99.7% against an image)
#!endian little
#!base 0x200000
#!match project SC800F90
#!objects
addr    kind symbol label category nx ny vtype colmajor corr off units description xaxis yaxis countvtype
0007C2  C    ldp_posn_dif_bpa_abs_neg  …  Airflow  6 1 u16 0 0.00610352 -400 %   …  axis_0007C2
```

* `kind`: `V` value/scalar, `C` curve/map, `A` shared axis.
* `nx`/`ny`: dimensions; axes are referenced by symbol in the `xaxis`/`yaxis` columns.
* `corr`/`off`: value = raw × corr + off; `vtype` is `u8/s8/u16/s16/u32/s32`.
* `#!base`: file offset ↔ address base for that definition.

BMW packs use a different header: `#!bmwpack 1` / `#!software`, `#!block <addr> <len>`,
and `#!hex <pattern>` — a byte signature used to recognise a matching image, plus
`#!objects` rows. `#!bmwdde3` uses `#!ptrtable` and `#!slot` lines (pointer-table
based calibration).

## 8. Map detection DSL

The "Detected maps" blocks are the catalog the locator uses. Each row carries the
map metadata followed by a predicate over the candidate block:

```
Driver wish [{DNB}]  … 13 11 … Detected maps  &(&(len=286,
   !(&(len>=18,&(len<=70,&(&(xid16=3098,yid16=3779),tempx)))),
   !(len=570), !(len=480), … &(xlen=13,ylen=11))
```

`len`, `xlen`, `ylen`, `xid16`, `yid16` describe a structurally detected block;
the expression accepts/rejects it and the metadata (name, category, units,
scaling, axis names) is attached. The web port uses the same idea: structural
axis-block detection + a signature catalog (the workspace's `refsig`), which
reproduces 871 maps on a DF image, 577–579 on CC/CJ.

## 9. DTC formats

* **VAG list**: `00530 <TAB> <TAB> Throttle Position Sensor -G88`. Rendered in
  the suite's DTC tab as a searchable reference.
* **EDC16 control bytes**: `code <TAB> primary_offset <TAB> alt_offset <TAB> enabled_value`,
  offsets from the start of the control zone; the VAG number is `16384 + digits`.
* **EDC15P disable**: per-software captured records used by the app (the workspace
  has three: 1037354372, 1037354461, 1037360018) — `[file offset, enabled bytes,
  disabled bytes]`, applied in every codeblock copy and re-sealed.

## 10. Licensing and online behaviour

The binary gates paid features behind a licence service:

* `"…the licence server at startup"`, `"Your session ended. Please sign in again."`,
  `"Login service stopped."`, `"Work offline — … Multimap, DTC disable, Auto Stage 1
  and the paid add-ons stay locked until you're back online."`
* Settings keys `token`, `endpoint`, `mcp_pin`, `autostart`, `load_last`.
* An embedded **MCP server** (JSON-RPC `tools/list`, `resources/subscribe`) so AI
  clients can drive the app; AI endpoint/token configured in the UI.

None of this is reproduced in the web suite: it is a local, offline tool with no
account, no telemetry and no network calls.

## 11. Porting assessment

| refsuite capability | portable to a static web app? | status here |
|---|---|---|
| open/identify EDC15P image, checksums | yes — algorithm already ported | **done** (`suite`, `web`) |
| map detection + browse/edit (EDC15P) | yes — structural locator + catalog | **done** (871 maps on DF) |
| multimap (3 maps, gauge, EEPROM, codeblock copy, VIN-free) | yes — engine ported and bench-derived | **done**, byte-identical to the CLI |
| DTC disable | yes where byte-exact records exist | **done** for 3 SWs |
| engine/vehicle catalog, DTC reference | yes — extracted data | **done** |
| definition-pack editor (Simos18, EDC15M) | data is extracted; needs per-family checksum algorithms | **data extracted, editor not wired** |
| stage 1 | preset-driven base map is portable; the full transform chain needs the torque/air model | **conservative port** (fuel/boost limiters, N75, duration, clamped to stock caps) |
| smoke limiters / EGR | map-level transforms | **done** (duplicate smoke limiter across banks, EGR setpoint → 0) |
| MAP sensor linearisation (3/4/6 bar) | map-level transform | **done** (rewrites the boost-sensor curve top point) |
| axis editing / linearisation | map-level | **done** (editable axis cells + linearise X/Y in the map editor) |
| projects / undo / compare | UI + snapshotting | **done** (undo/redo stack, reference compare) |
| antilag / launch / no-lift | C166 code stubs + hooks, generated in code | **not portable from the binary alone** — no byte template exists in the image and no donor file with them installed, so there is nothing to diff |
| rev limit (SVRL) | the binary looks for an **SVRL pointer in code** leading to a per-bank rev-limit block ("the SVRL pointer does not lead to a rev-limit block"; "the banks' rev-limit blocks differ (lower bound / ceiling)") | needs a donor image with a changed rev limiter, or the pointer/block layout reversed from one |
| immo off | one calibration byte per bank | **done** — verified byte-for-byte against the supplied immo-off image |
| DPF solutions | content is DTC/description data; the strategy is family-specific | not applicable to EDC15P |
| K-line live data, VCDS, emulator, dyno gatecheck | no — needs a hardware/bridge layer | not ported |
| licence service, AI/MCP assistant | deliberately not reproduced | — |

## 12. Method / reproducibility

* Strings and UTF-16 extraction over the whole image → `re/strings_ascii.txt`,
  `re/strings_utf16.txt` (377,780 + 517 strings).
* Section/entropy map to find compressed resources; gzip members decompressed
  with `zlib` (`16+MAX_WBITS`), full streams extracted.
* Text runs ≥ 2 KB dumped verbatim; structured tables parsed into TSV/JSON.
* Static only: the executable was never launched. Ghidra 12.2 with the C166
  extension was used for the ECU side, not for this binary (no need — the data is
  plain and the Rust panic paths expose the module map).

### Legal note

The binary embeds GPL-3.0 code from **ExternalMapEditor** (`example.invalid/removed-reference`,
release 1.2.6) for the EDC16 DTC control table, with attribution retained in
`assets/dtc_edc16_control.tsv`. The extracted tables are factual data; the suite
itself is an independent implementation.
