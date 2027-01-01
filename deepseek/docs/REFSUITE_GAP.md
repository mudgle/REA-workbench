# Reference suite vs EDC Suite Web - feature gap analysis

Source: `tools/referencemapeditor` (RefSuite.exe 0.3.57, RefSuite.pdb, two manuals).
The PDB lists the original source files, which is the most reliable feature map.
Manuals are image-only (no extractable text).

## Implemented new in this pass

| refsuite module | our equivalent | status |
|---|---|---|
| hexviewer.cs | Maps > Hex panel with address jump and map-range highlight | done |
| frmgoto.cs | Maps > Hex address field | done |
| xdfwriter.cs | Maps > Export XDF (TunerPro, per-map axes + MATH) | done (best effort) |
| excelinterface.cs | Maps > Export maps CSV; per-map Export CSV | done (CSV) |
| frmdecodevin.cs | File > VIN card (WMI, check digit, model year, plant) | done (shows when a VIN exists in flash) |

## Missing, feasible later

| refsuite module | what it does | effort |
|---|---|---|
| frmeepromeditor.cs + edc15p_eeprom.cs | EEPROM image editor | done (raw byte editor tab; structure map not modelled) |
| frmbinmerger.cs | merge two bins by map | done (Compare > copy changed maps from reference) |
| frmsearchmaps.cs | search maps by name/size/value | low |
| frmpartnumberlookup.cs + partnumberconverter.cs | part number database lookup/conversion | low (we have a vehicle DB) |
| frmprojectlogbook.cs, projectlog.cs, transactionlog.cs | project/session logbook | low (localStorage) |
| frmfirmwareinfo.cs | firmware info viewer | mostly covered by File tab |
| ctrlcompressormap.cs | compressor map plot | medium (needs compressor data) |
| performanceresults.cs + charts | dyno-style performance graphs | medium |
| frmrebuildfileparameters.cs | rebuild file parameters | low-medium |
| scannedfile.cs | batch scan of a folder | we have batch CLI |

## Missing, not planned

| module | why |
|---|---|
| edc15m/edc15c/edc15v/edc15p6/edc16/edc17/msa15/msa6 file parsers | map catalogues for those families; we do identification only. EDC16/17 would need definition packs - and the corpus only has 512 KB images, i.e. truncated halves of 1-2 MB dumps, so there is no valid reference data either |
| edc15vm_checksum.cs, msa15_checksum.cs | checksum algorithms for EDC15VM / MSA15 not reversed |
| symboltranslator.cs (OLS/def symbols) | partial: .edcdef packs for Simos18 and BMW EDC15M only |
| excelinterface.cs (real xls via Office interop) | replaced by CSV |
| updater/settings/about/project transaction DB | desktop-app plumbing, not needed for a static web suite |

## Notes

- The manuals are pure images (vector-drawn text), so no text was extracted; the PDB
  was used instead.
- `chip1.bin` / `chip2.bin` in that folder are 128 KB flash fragments filled with
  0xC3, not EEPROM dumps.
