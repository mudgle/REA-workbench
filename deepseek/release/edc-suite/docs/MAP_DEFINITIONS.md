# EDC15 map definitions

The suite carries map names/addresses/axes for **233 software versions** (19,420 maps),
extracted from Reference suite's own "Detected maps" database, not guessed.

## Where it comes from

RefSuite's embedded managed assembly (`RefSuite.EDC15PFileParser.NameKnownMaps`) contains
a hard-coded definition per software version. Rather than mining 5,000 IL instructions,
the assembly is loaded with .NET reflection and its parser is called directly:

```powershell
# 32-bit PowerShell, tools/vs_extract_symbols.ps1
$asm = [Reflection.Assembly]::Load([IO.File]::ReadAllBytes('refsuite_embedded.exe'))
$parser = New-Object RefSuite.EDC15PFileParser
$symbols = $parser.parseFile($file, [ref]$null, [ref]$null)
# each symbol: Varname, Category, Flash_start_address, Length, X/Y axis length+address, units
```

`tools/vs_extract_symbols.ps1` runs that over `dump/`, `tools/build_edc15_catalogue.py`
turns the CSVs into `suite/edc15defs.js`.

## Coverage

- 745 corpus files carry a part number and software number in the name; **735 (98.7%)**
  have a definition entry.
- DE (`1037363698`): 132 named maps, from `EGR`/`Driver wish`/`Smoke limiter` to
  `Injector duration 00..05`, `N75 duty cycle`, `Boost limit map`, plus 1x1 scalars
  (`MAP/MAF switch`, `SVBL Boost limiter`, `Left Foot Brake Switch`, `VCDS ... limits`).

## How it is used

On load the app looks up `S.info.sw` in `EDC15_DEFS`:

- maps the structural locator already found at a defined address are renamed and tagged
  `defs` (high confidence);
- defined maps the locator missed (mostly scalars and odd tables) are added, so they are
  visible and editable.

Measured on DE: 729 -> 789 maps, 284 -> 370 named, 72 renamed + 60 added.

## Limits

- Definitions exist for EDC15P only (the other RefSuite parsers - EDC15V/M/C/VM/P6,
  MSA15/6, EDC16/17 - are separate classes and have not been harvested yet).
- Names are RefSuite's, including its `[codeblock N]` annotations which are shown as the
  map's `cb` and stripped from the label.
- Address/axis come from RefSuite; the data itself is still read and scaled by our engine.
