# LSuite / KESS DEV*.dll checksum modules

`tools/lsuite` is LSuite 1.2, a Qt GUI that hosts Alientech/KESS checksum modules
(`Dll/DEV001.dll` .. `DEV157.dll`, one per ECU family). `DEV013.dll` is
"BOSCH EDC15P,EDC15V,EDC15VM 4.1 - VAG" and exports a single entry,
`_DefDLLProc@12` (stdcall, 3 args), dispatching commands 100..129.

## What was tested

Driving the GUI with pywinauto works for loading a file and running the check
(`Identification: OK`, `Checksums: RECALCULATED`), but the `Save` button writes the
loaded buffer back unchanged: single-byte corruptions in four different checksum
blocks (0x12000, 0x4D0B2, 0x50C00, 0x5D0B2) produced no changed checksum bytes in the
saved file. So LSuite is **not usable as a headless checksum oracle** through its UI.

Calling `DEV013.dll` directly is possible in principle (32-bit host, 32-bit PowerShell
or a 32-bit helper) but needs the KESS host protocol and the MFC80/MSVCR80 runtimes,
and the command struct has to be reversed from `_DefDLLProc`.

## EDC16/17

LSuite does carry EDC16/17 libraries and works when it gets a complete file. With the
full 2 MB `03G906021AB / 1037382417` pair (Original and Stage1) it reports
`Identification: OK`, `Checksums: -` (nothing to correct), and the same partial-data
metrics (0x180000-0x1FE000). The earlier "No applicable library found" was the
truncated 512 KB half file.

LSuite auto-selected **DEV067.dll** for this SW and its Save produced a corrected file
(`edc16_stage1_chk_ok.bin`) that differs from the input in exactly **8 bytes**: the two
EDC16 checksums at `0x1BFFFC` and `0x1FDFFC` (blocks ending `0x1C0000` and `0x1FE000`).
So DEV067 is the EDC16 module for 03G906021AB, and its layout has those two sites.

Our rolling hash does not reproduce those values over any obvious range (0..end,
0x180000..end, 0x1C0000..0x1FE000), so the EDC16 algorithm is a different one - it has
not been reversed. The practical route for EDC16/17 stays: edit -> LSuite (auto-detect
picks the DEV dll) -> Run -> Save.

The suite still identifies EDC16/17 (part, SW, size) and leaves their checksums alone;
the 512 KB warning (`full EDC16/17 images are 1-2 MB, probably truncated`) stays for
half files.

## What it changed in our engine

Nothing: the EDC15P checksum model was merged from Reference suite's own assembly
(`RefSuite.EDC15P_checksum.tdi41_checksum_search`), which gave the V4.1 11-checksum
table and matched every value on refsuite-corrected files. That is the validated
path; the DEV dll set remains a possible source for families we do not support yet
(EDC15VM, MSA15, EDC16...), each needing its own reverse-engineering.

The probe script used for these experiments is `tools/lsuite_probe.py`.
