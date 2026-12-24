# Features: report, search, charts, tweaks, XDF, calculators

## Deployment

`index.html` is the app; it loads four sibling files: `mm_core.js`, `locator.js`,
`stage1.js`, `dtc_generic.js`, `defs.js`, `tuning.js`, `data.js` are still inlined, but
`edc15defs.js` (map catalogue), `lookup.js` (part/SW table) and `extras.js` (report,
search, charts, tweaks, calculators) are loaded as separate files, so keep the whole
folder together when self-hosting and let the browser cache them.

## Tune report (File tab)

"Download tune report" writes a standalone HTML file:

- file name, family, part number, software, image size, checksum status, applied preset;
- every named map that differs from the loaded file: address, size, changed cells,
  largest and mean scaled delta, plus a heat thumbnail of the new shape;
- changed bytes outside named maps (checksums, switches, code) as address ranges.

It is deliberately plain HTML with heat thumbnails. **Download PDF** writes a real PDF
(text summary, changed-map table and JPEG thumbnails of up to 24 maps, multi-page);
**Print** opens the HTML report in a print window.

## Map search (Maps tab)

- `by name` - substring over map name and symbol (as before);
- `by value` - find every map containing a scaled value, e.g. `50`, `0.5`, `1000`.
  Comparison uses the map factor/offset/signedness.

## 2D / 3D views (map editor)

`Heat` (editable table), `2D` (one line per row, min/max labels) and `3D`
(isometric surface, colour = value). Charts read the live buffer, so edits show up
immediately when switching back to Heat.

## Quick tweaks (Tuning tab)

| button | maps matched | effect |
|---|---|---|
| Torque limiter +% | `Torque limiter`, `Torque limiter - Min map PI` | scale cells by +N% |
| Smoke limiter +% | `Smoke limiter` | scale by +N% |
| Driver wish +% | `Driver wish`, `Inverse driver wish` | scale by +N% |
| Boost limit +% | `Boost limit map` | scale by +N% |
| EGR off | `EGR`, `EGR 01` | set 0 |

Every tweak pushes an undo entry, re-seals the checksums and reports the cells/maps it
touched. They are blunt tools: check the result in the map editor and on the bench.

## Map arithmetic and axis rescale (map editor)

Below the map there is a second toolbar:

- **cells**: `Scale +%` multiplies every cell's scaled value, `Add offset` adds to it,
  `Smooth 3x3` replaces each cell with the 3x3 neighbourhood average. All three are
  undoable, clamped to 0..65535 and re-seal the checksums.
- **axis**: pick X or Y, give a factor and an offset, `Rescale axis` rewrites the axis
  breakpoints (for a different MAP sensor or injector set), keeping the map data.

The report and undo labels record which operation ran and how many cells changed.

## Copy / paste, compare, blend (map editor)

- `Copy` stores the map's raw cells (size, bit width and name) in a clipboard; `Paste`
  writes them into the selected map when the dimensions match, with undo + reseal.
- `compare original` shows the loaded file's values in a second read-only table under
  the editable heat table.
- `Blend with original N%` interpolates every cell between the original and the current
  value (0 % = original, 100 % = current), for dialling a change back.

## Tweak preview (Tuning tab)

A tweak no longer applies immediately: it computes a dry-run plan and shows, per map,
the changed/total cells and the current -> new value range. `Apply` writes it (with an
undo entry), `Cancel` leaves the file untouched.

## Project bundle (File tab)

`Export project` writes JSON with the note, imported XDF definitions, software/part, image
size and an FNV-1a hash of the current buffer. `Import project` restores the note and the
XDF definitions and warns when the software or image size does not match the loaded file.

## XDF import / export (Maps tab)

- Export XDF writes every named map with axes and units.
- Import XDF parses TunerPro `.xdf` tables: `EMBEDDEDDATA` address and row counts,
  **8-bit and 16-bit** elements, and `MATH` equations. Linear forms are applied as a
  factor/offset; non-linear formulas (e.g. `X*X`) are evaluated per cell and edited
  through a numerical inverse (monotonic formulas). Imported definitions are merged with the built-in VAGSuite catalogue and
  stored in localStorage per software number.

## Pre-flash safety check (File tab)

Computed on the current buffer: checksum state, VIN present, multimap status, immo
switch, EGR-off vs P0401, disabled DTC count, IQ peak vs injector cap, boost target vs
turbo envelope, smoke limiter vs driver wish, non-monotonic axes, unnamed edited maps,
and a final verdict. The same table is included in the HTML/PDF report.

## Log analyser (Tools)

Load a VCDS / ME7Logger / generic CSV log; columns are detected by name (rpm, boost,
target, iq, maf, lambda, n75). It plots boost/target/IQ, reports boost max, overboost
samples and estimated power from IQ x rpm (cylinder count and efficiency configurable).

## Similarity naming for unknown software

When a file's software has no definition, maps are matched against a signature table
built from the corpus (dimensions, axis step, value range per map name). Matches are
labelled `≈ Name` with source `similarity` and low confidence - a starting point, not a
substitute for a definition pack.

## Snapshots (File tab)

Save named copies of the current buffer in the browser and restore/delete them.

## Map tags and tagged tweaks

In the map editor pick a tag (`speed`, `startiq`, `idle`, `torque`) and save it with the
map; tags are stored per software in the browser and travel in the project bundle.
Quick tweaks then include tagged maps: `Speed limit (tagged) +%` scales whatever map you
tagged, which is how you handle limiters the catalogue does not name.

## Scaling presets (Tools)

`Scale by percentage` for MAF maps, injection duration, N75 and boost limit, applied to
the whole family in one click.

## CSV import

`Import CSV` fills the selected map from a semicolon/tab/comma table. Our exported format
(`name;…` header with a y-label column) is detected automatically; a plain numeric grid
is read as-is. The cell count must match the map (the error reports both counts).

## Compare against a reference

The Compare tab already diffs every map against a loaded stock file; each row now has
**Use reference**, which copies just that map and re-seals the checksums.

## Batch processing (Tools)

Also `Verify only (summary)`, which writes a checksum report without output images.

## Batch processing (Tools)

Pick several 512 KB images, choose `Stage 1/2/3 preset`, `DTC off (captured tables)` or
`Reseal checksums only`, and download one ZIP with the results and a summary text.

## Project ZIP and session autosave

- `Project ZIP` bundles the bin, report.html, project.json, note.txt and defs.json.
- Every edit is autosaved to the browser (debounced); reopening the same file offers
  `Restore it`, which brings back buffer, maps, tags and checksum state.

## Definition pack library (Defs tab)

Opened `.edcdef` packs are remembered; the tab lists saved packs with `Load` / `Delete`.

## DTC bulk actions

`Select all shown` / `Clear` next to the captured-code filter; the generic scan already
has per-row checkboxes.

## EEPROM editor (EEPROM tab)

A working editor for 512 B - 4 KB EEPROM dumps:

- raw hex byte editing per 256-byte page with a Go-to address box;
- structured **EDC15P fields** (from VAGSuite's EDC15P_EEPROM): VIN (320 + copy 370),
  key/coding (305 + copy 355), coding word (352), immobiliser byte (432 + 478),
  mileage read-only;
- **immobiliser**: `Delete immobiliser` writes 0x60 (off) to bytes 432/478, `Enable`
  writes 0x73, with an option to blank the key/coding bytes to 0xFF;
- VIN decoder (make, model year, plant, check digit) under the VIN field;
- **mileage** edit (byte 447-450, top flag bit preserved) with a warning;
- **immo templates**: save the key/coding + immo block under a name and apply it later;
- `Revert` restores the file as loaded, `Download edited` saves;
- the edited dump is never uploaded.

Flash-side immobiliser (code patch in the 512 KB image) stays in the Tools tab.

## Notes (File tab)

A per-software text note stored in the browser (localStorage key `edc.note.<sw>`), for
"what this file is", customer, date, etc. Nothing is uploaded.

## Calculators (Tools tab)

- **Compressor / airflow**: displacement, rpm, VE, boost, IAT -> pressure ratio, g/s,
  lb/min, cfm, manifold density and a rough crank power from target AFR (default 18:1)
  and diesel BSFC 0.45 lb/hp/h.
- **Injector / power**: injection quantity (mg/stroke), rpm, cylinders, efficiency ->
  fuel g/s and kW/hp. Diesel LHV 42.7 MJ/kg; the default 38% efficiency is a guess,
  treat the number as an order of magnitude.

## Part / software lookup (Tools tab)

Offline table built from the corpus: 250 part/SW entries with family, number of files
and whether the map catalogue covers that software. Search by part, software or family.

## Tests

`tests/suite_test.js` covers diff/report, value search, tweak writes and both
calculators; the browser harness exercises the tweaks, charts, lookup and tools end to
end.
