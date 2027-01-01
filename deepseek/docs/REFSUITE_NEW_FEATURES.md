# New Reference suite build — launch / NLS / antilag

Source: `refsuite.exe` (39,120,896 bytes, 64-bit native, Rust, 2026-12-11).
It is a different codebase from the old .NET RefSuite: native Rust UI (wry),
with an embedded MCP server (`rmcp`, `/mcp`) for AI clients.

## Features present

- **Launch control** – holds a set rpm with the clutch pressed and the pedal
  floored, below a low speed limit, so boost builds before launch.
  Parameters: launch rpm 2000-5000, speed limit 1-15 km/h, pedal 30-100 %,
  injected quantity hold in mg.
- **Flat shift / NLS** – holds engine speed while the clutch is pressed at full
  throttle, so boost is kept through the gear change.
  Parameters: flat-shift speed 5-80 km/h, pedal 50-100 %, drop rpm 200-1500.
- **Antilag** – pulses the rev limit during a launch or flat-shift hold and
  pulls timing / adds fuel to keep the turbo spooled.
  Parameters: drop rpm 200-1500, period 1/2/4/8, timing retard, fuel percent.
  Requires launch or flat-shift to be active.

## How it is implemented (as far as the binary shows)

These are **code patches**, not map edits:

- an RPM-hook stub and a main-loop hook,
- a rev-limit block (SVRL) modified,
- clutch input as a RAM bit, vehicle-speed input with a 0.01 or 0.1 km/h scale,
- timing and fuel hooks for antilag, an antilag codeblock switch,
- free RAM for the limiter block and free flash for the routines.

The app refuses to build when, for example:

- the file already has launch / flat shift / antilag,
- the main-loop hook holds something unexpected,
- the banks' rev-limit blocks differ,
- no free RAM / free flash,
- the clutch switch or the vehicle-speed input is missing/not usable,
- the ECU is not an EDC15P (PD TDI) file.

It also has a **factory launch limiter** path: a torque-limit map whose axes are
engine speed and the ratio between vehicle and engine speed, output = maximum
allowed IQ. That one is a map edit, not a patch.

## Why it is not in our tool yet

- The feature is **licence-gated** ("Launch control is a paid add-on"; "Sign in
  to use launch control, flat shift and antilag") and the definitions are
  cloud-backed (`edcpl.us`, "binHash") - the per-file patch data is not stored
  in the binary in an extractable form.
- Map addresses for those SWs are not embedded in the executable (searched: no
  literals for known map addresses or SW numbers).
- The patch compiler is Rust code; the hook/CALLS builder is at
  `0x1402b07c1` (builds the 4-byte C166 `calls` and the `08 04 F0 94` hook
  pattern), but the launch/NLS/antilag stubs and their per-SW inputs still need
  to be recovered.

## Practical route to add them

1. With a licensed session, produce before/after bins for each feature on a
   known SW (launch only, flat-shift only, antilag only).
2. Diff them: hook sites, stub bytes, RAM cells, rev-limit block changes.
3. Port the diff into `mm_core` as new patch builders (the multimap stub
   framework already writes C166 code and hooks).
4. For the factory launch limiter, identify the torque-limit map by its axes
   (rpm x vehicle/engine speed ratio) and add it as a map preset.

Until then our tool keeps the map-level tools (SVRL rev limiter, torque limiter,
smoke limiter) and does not pretend to offer launch/NLS/antilag.

## Legacy RefSuite launch activation (implemented)

The old .NET RefSuite (`ReferenceMapEditor/RefSuite.exe`, `btnActivateLaunchControl`)
activates launch control with a masked byte patch:

- 16-byte pattern, 16-byte mask (1 = byte must match, 0 = wildcard):
  `FF FF 02 00 80 00 00 0A FF FF 02 00 00 00 70 17`
  mask `00 00 01 01 01 01 01 01 00 00 01 01 01 01 01 01`
- at every hit it writes a 30-byte (15-word) road-speed table at `hit + 2`:
  `0E 00 00 00 14 00 28 00 3C 00 50 00 64 00 78 00 8C 00 A0 00 B4 00 C8 00 DC 00 F0 00 04 01`
- the checksums are re-sealed afterwards.

Verified black-box by running the real handler on a copy of `038906019CK 360763`:
the bytes it wrote match the table above byte-for-byte. It hits two sites per file
(one per codeblock, e.g. `0x4C0AC` and `0x6C0AC`).

Corpus check: **215 of the 235 non-BMW EDC15P 512 KB originals** contain the site;
all 215 patch and re-seal with `verifyAuto` = 0 bad. The remaining 20 are the
18 hook-less early variants plus 2 without the pattern.

In the app: Tools -> "Activate launch control (legacy patch)" appears when the
pattern is present.

**Validated:** the RefSuite launch activation has been road-tested and works
100%. Our `legacyLaunch()` writes the identical bytes at the same sites and
re-seals, so the port is field-proven by construction.
