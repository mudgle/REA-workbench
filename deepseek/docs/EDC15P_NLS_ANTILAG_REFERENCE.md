# EDC15P NLS / rolling antilag — external reference survey

Status: **Rolling ALS and a no-lift-shift extension are integrated as
experimental Codings pages; neither is bench-tested.** This note records the
public reference, its reuse boundary and the limits of the implementation.

## Why this exists

`REFSUITE_NEW_FEATURES.md` concluded that the vendor's launch/NLS/antilag code
patches are not recoverable from the vendor binary alone: they need per-SW
pre/post-patch bins or a bench ECU. A public community project now provides a
partial, readable alternative implementation to study.

## Reference project

- Repository: <https://example.invalid/removed-reference>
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
as Reference tool's switch-operated "rolling antilag": Reference tool describes a cruise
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
- `docs/REFSUITE_NEW_FEATURES.md` — why the vendor binary alone is insufficient.

## Check against our actual GQ 1037366929 original

The reference's `PROFILES` table lists GQ `1037363213` (pplus), not our
`1037366929`. Adding the software row
`["038906019GQ","0281010941","1037366929","pplus"]` locally made
`identify()` accept the real
`...038906019GQ_366929_AD89.Original`: the V4.1 hooks at the pplus layout
match.

With that profile row added only in the untracked external checkout:

- `build(original, {sw:"cruise", count:3, launch:0, lock:0, rolling:7,
  standing:0})` produced a 646-byte code patch, 6,173 changed bytes and
  three checksum-fix areas; the reference's own checksum checks then
  reported every block OK.
- Hooks were the tick hook, two IQ hooks and the SOI hook from the pplus
  layout.
- The reference's `node web/test.js` suite passed all 45 tests (simulator).

This proves the rolling-ALS generator can be exercised on our actual GQ
original. It does **not** prove the patch on a bench ECU, and that build did
not include no-lift shift. The generated prototype was kept outside the repository as
`C:\REA\_external\test_gq6929_rolling_als.bin` and is not a supported release
file.

## Integration in EDC15P Web (experimental)

`suite/vendor_multimap.js` contains the public reference builder with an
attribution header. `suite/app.html` loads it and adds a Codings page
**Rolling ALS (experimental)**. The page identifies a supported factory-hook
image, previews the reference `build()` result, then replaces the working
buffer with the built multimap + rolling ALS and re-seals via the builder.

Verified in headless Chrome on our GQ `1037366929` original:

- preview: 646 code bytes, 6,173 changed bytes, checksum fixes 3,
  hooks `TICK, IQ, IQ, SOI`;
- Apply: modified 6,173 bytes, our checksum view stayed `checksums OK
  (10 blocks)`;
- the page warns that it is not a bench-tested patch, uses an unlicensed
  public reference, and replaces the reference's own multimap.

No-lift shift is **not** part of the upstream builder. It is our independent
extension of its pplus IQ governor (`nls` option in the vendored copy):

- triggers when clutch is pressed, pedal is above the threshold, road speed is
  inside a window, and initial RPM is inside a window;
- captures current RPM into the builder's existing `LOCK` word;
- cuts requested IQ above that captured RPM through the existing `GOV`
  function, so it can only reduce fuel, never add it;
- releases when the clutch is released, pedal falls below threshold, speed
  leaves the window, or RPM is outside the capture window;
- builds a separate `nls` Codings page with preview and Apply; it swaps out the
  reference's multimap and does not include rolling ALS at the same time.

The new page was tested in headless Chrome on our GQ original: preview reported
488 code bytes, 6,013 changed bytes, hooks `TICK, IQ, IQ`; Apply left our
checksum view at `checksums OK (10 blocks)`. A Node simulation using the
reference `sim.js` also confirmed capture/limit/release behaviour at
`nls=7`, pedal 5,000-10,000, speed 5-80 km/h and RPM 1,500-5,000.

This is **not** Reference tool's NLS and is **not bench-tested**. It should be treated
as a race-only experimental patch; do not flash it to a road car without a
bench validation.

## Other public sources checked

- [ExternalMapEditor](https://example.invalid/removed-reference) (GPL-3.0): has launch
  control, not a rolling-antilag or NLS implementation found in the tree.
- [ReferenceMapEditorPlus](https://example.invalid/removed-reference)
  (GPL-3.0) / related EDC15P map editors: no NLS/antilag generator found.
- [ExternalTuningService RACE15 PD](https://example.invalid/removed-reference)
  advertises launching/rolling start and **no-lift shift cut**, but it is a
  commercial tool and no source is published.
- An [ecuedit EDC15P NLS thread](https://www.ecuedit.com/hex-patch-edc15p-nls-script-t29153)
  links a MEGA folder with before/after files and a script; the thread says
  the files are not visible to our session, and MEGA navigation was blocked
  from the browser relay. Its software is `038906019DD`, not our GQ file.
- An MHH Auto thread on EDC15P antilag+NLS returned HTTP 403 from the fetch
  relay.

## 0.4.12 static follow-up: SOL1 is a server-supplied stub

A targeted Capstone xref sweep and a Ghidra decompilation of Reference tool 0.4.12
`sub_140364410` show that the rolling-antilag path consumes a server/licence
payload tagged `SOL1` (vane sweep uses `VNS1`). The parser is actually an
installer:

- it requires `SOL1` at payload offset +2 and rejects a plan bound to another
  file (`The plan is for another file.`);
- it checks expected C166 tail bytes and routine patterns with messages such as
  `The stub does not end the way it must.` and `The rolling antilag routines
  are not the ones asked for.`;
- it copies the SOL1 bytes into a free-flash area of the image and rewrites
  the factory hook with a C166 `CALLS` (`0xDA`) to the installed stub;
- it patches additional hook sites and the per-codeblock rev-limit locations;
- it is only reached from the Solutions UI through `sub_1416DF5B0`.

No `SOL1`/`VNS1` record is cached in the local Reference tool AppData/project files,
the known EDC15P SW numbers are not embedded in the executable (string or
little-endian integer form), and the fixed stub-tail byte pattern appears once
in `.text` as the validator's comparison immediate, not as a starter blob.
The executable therefore contains the generic installer and the schema checks,
but not an obvious local copy of the per-file rolling-antilag/NLS machine code.
Obtaining an actual SOL1 payload (from a licensed build/response) or the
vendor's server-side definitions would be necessary to reproduce those patches
exactly.

A later decompile of `sub_140365E20` (the 6.3 KB helper called from the
Solutions UI, which calls place validator `sub_140362E00`) shows the local side
is more substantial than the installer alone: it scans the candidate image for
hook words (`0x94F00408` / C166 `CALLS` `0xDA` targets), checks rev-limit
locations and gathers map/hook/switch places into a target context. It also
contains hard-coded per-software exceptions. So the local code can locate and
validate at least many of the patch sites; the exact split between locally
found places and addresses arriving in the server SOL1 stub remains to be
nailed down. The missing part is still the actual C166 stub code bytes.

The next decompile closed that gap: `sub_1416DF5B0` passes the local plan
builder's result to `sub_1415ADD70` before invoking the SOL1 installer.
`sub_1415ADD70` runs anti-debug checks, copies the target context into its
request state, performs the licence-server round trip, and returns the payload
that is passed straight to `sub_140364410`. Its error paths say `The licence
server did not respond. Nothing was applied.` and `Sign in to use launch
control, flat shift and antilag.` The resulting data flow is:

`Solutions UI -> local place builder -> licence-server request -> server SOL1
bytes -> SOL1 installer`.

The local builder's file-specific findings are sent to the server; the server
returns the finished stub. That explains why the executable needs no universal
C166 template for every software version. A valid licensed SOL1 response is the
missing artifact for reproducing the vendor's exact patch.
