# Modified-file audit and checksum confidence

This page describes what the browser reports for a third-party or staged tune,
as opposed to a stock reference report.

## Checksums

`MM.verifyAuto` now checks for the explicit E094/E441 marker before running the
generic DEV013 block heuristic. The V4.1 trailer tag repeats at several block
ends, which previously made an E441 KC image look like a DEV013 image.

The result is deliberately three-state:

- **verified** — every retained stored block matched its computed hash;
- **mismatch** — the layout was identified and one or more stored blocks did not
  verify; this is not safe to describe as checksum-valid;
- **layout not recovered** — no automatic seal is possible.

For the supplied KC 1037366500 files the identified layout is `v41` / `E441`
with 11 blocks. The stock `KC_orig.bin`, the WinOLS Stage 2 EGR-off image and its
modified CANBOOST derivative report mismatches on this checker. The stock image
was already known to have stale checksums in the earlier reference-suite
research, so this is reported as a real warning rather than being hidden.
"Structurally verified" never means checksum-valid.

## Known custom-code signature

The X-ray recognises the CANBOOST V3 4BAR style patch by the author marker
`MOD.BY.CH4IST0` together with its C166 routine structure:

- stub at file `0x1A200`, length `0x72`;
- injected `CALLS` at file `0x15324`;
- reads RAM words `0xC738` and `0xC034` (0xCB17 is the result byte);
- writes byte `0xCB17`, which is CAN `0x380` Motor_3 byte 7, normally Bosch
  `DK` / throttle angle;
- restores `R4 = 0x1226` before returning.

The report labels this a **known custom code signature**, not a stock Bosch
feature. A marker without the expected routine structure is reported only as an
unverified custom marker. No match does not prove a file is unmodified.

## Compare tab

When a reference image is loaded, Compare now classifies every changed range as:

- stored checksum field
- identified map span
- known custom-code stub/hook
- outside identified maps (modified code, immediates or unknown data)

It shows up to 120 ranges, changed maps with example old -> new values, and a
downloadable text audit containing SHA-256 hashes of both images and all
classifications. Ranges outside maps are highlighted as a warning.

The pre-flash safety table repeats the custom-code warning and, when a
reference is loaded, warns about changes outside identified maps. These are
offline aids and do not replace checksum verification or bench testing.
