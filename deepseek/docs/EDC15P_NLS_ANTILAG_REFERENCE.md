# EDC15P NLS / rolling antilag — external reference survey

Status: **not ported**. This note records a public reference that could unblock
the work; it is not a validated implementation for EDC15P Web.

## Why this exists

`VAGSUITE_NEW_FEATURES.md` concluded that the vendor's launch/NLS/antilag code
patches are not recoverable from the vendor binary alone: they need per-SW
pre/post-patch bins or a bench ECU. A public community project now provides a
partial, readable alternative implementation to study.

## Reference project

- Repository: <https://github.com/jumers11-ai/Multimap>
- Commit inspected: `f86fc61d4e15477c5fc17442ebc144e92ece01da`
  (2026-12-29, `docs: rozpisany listing procedur dla układu A`)
- Browser engine: `web/core.js` (C166 assembler, patch source generator,
  checksum helpers, layout table)
- Generated listing: `docs/listing_ukladA.asm`
- Tests: `web/test.js`, `web/sim.js`

It advertises EDC15P/P+ support for:

- multimap switching;
- **launch control** — clutch held, speed 0, RPM target;
- **RPM lock** — hold the current RPM while the brake is pressed;
- **rolling ALS** — WOT driving state with throttle/brake/clutch gates, timed;
- **standing ALS** — stationary, clutch pressed, throttle >= 90 %, timed.

This is close to our missing **rolling antilag**, but it is not the same feature
as VAGTuner's switch-operated "rolling antilag": VAGTuner describes a cruise
switch gate, a timed late-fuel phase after lift-off, and an automatic-off after
the next pull. The public project also does **not** implement a distinct
**no-lift shift** feature.

## What the reference reveals about a port

- It generates actual C166 code at runtime and uses fixed EDC15P code-block
  windows (`0x4C000`, `0x5C000`, `0x6C000`).
- Layout records carry the per-SW RAM inputs: RPM, speed, clutch, brake, pedal,
  km/h, AC, lamp, map switch, SOI hook, IQ hook and the tick hook.
- The tables cover several layouts (`pplus`, `fgq`, `fg5`, `ck`, `pd14_c1`,
  `pd14_c2`, `ep1442`). They are explicit per-layout address facts rather than a
  generic address discovery algorithm.
- The patch uses a tick hook, IQ hooks and (for ALS) an SOI hook. A naive port
  therefore needs more than a map edit: it needs replacement stubs, hook
  installation and checksum sealing for every covered layout.

## Licence / use boundary

The repository has **no licence file** (GitHub API reports `license: null`).
It can be read as a technical reference, but its code should not be copied into
this public repository without the author's permission. A future port should be
an independent implementation of the same documented algorithm, or use the
project under an explicit licence/permission.

## What is still needed before the tool can offer it

1. Decide which EDC15P layout/SW to support first and confirm the per-layout
   RAM addresses against a bench ECU or a known-good before/after image.
2. Separate rolling-antilag behaviour from WOT ALS semantics; a switch-gated
   rolling antilag still has to be designed.
3. Design a distinct no-lift-shift path. No reference implementation was found
   in the inspected project.
4. Validate an independently written stub in the C166 simulator and then on a
   bench ECU. Do not flash an unvalidated launch/NLS/antilag stub to a car.

## Useful source facts already known in this workspace

- `docs/RAM_MAP.md` — confirmed/per-SW RAM candidates and access methods.
- `docs/EDC15P_PG6_NOTES.md` — Bosch functional names: `dimKUP`, `fgmFGAKT`,
  `dzmNmit`, `mrmPWG_roh`, HGB/rev limiting.
- `docs/RAM_VARIABLES_HOWTO.md` — how to recover the per-SW inputs statically.
- `docs/VAGSUITE_NEW_FEATURES.md` — why the vendor binary alone is insufficient.
