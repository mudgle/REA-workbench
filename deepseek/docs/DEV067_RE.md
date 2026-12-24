# DEV067 (EDC16/17, KESS) - static RE notes

`tools/lsuite/Dll/DEV067.dll` is UPX-packed (unpack with `upx -d`; unpacked size 40,960 B),
PE32, exports `_DefDLLProc@12` (stdcall, 3 args). Imports KERNEL32, MFC80, MSVCR80.

## Dispatch (VA 0x10002E10)

Commands 0x64..0x83 map to FUN_* handlers. Relevant ones:

| cmd | handler | meaning |
|---|---|---|
| 0x64 | FUN_10001000 | init/registry object (arg is a string/struct) |
| 0x65 | FUN_100022a0 | checksum run on struct {0, HGLOBAL, size, offset} |
| 0x70 | FUN_100029a0 | load/identify the image |
| 0x71 | FUN_10002370 | checksum run (needs init flag FUN_10001160) |
| 0x73 | FUN_10001bd0 | returns the checksum table (count + pairs) |
| 0x83 | FUN_10001250 | another run/verify variant |

All checksum handlers first call `FUN_10001160()` (a global "initialised" flag) and do
nothing when it is 0. The flag is set by the init path (cmd 0x64 / internal object),
which is why a raw call sequence returned 0 without touching the buffer.

## Block table (found in the image itself)

`FUN_10001900` searches the loaded buffer for the 8-byte marker

```
FA DE CA FE CA FE AF FE
```

Each marker is preceded by two **big-endian 32-bit** words: start and end (inclusive).
On the 2 MB 03G906021AB image:

```
0x18003C: 00 18 00 00 00 1B FF FF  ->  [0x180000, 0x1BFFFF]
0x1C003C: 00 1C 00 00 00 1F DF FF  ->  [0x1C0000, 0x1FDFFF]
```

The checksum is stored little-endian at `end - 4` (0x1BFFFC and 0x1FDFFC), which is
exactly where LSuite's corrected file differed. So EDC16 does **not** use the EDC15
rolling hash; each region carries its own descriptor in flash.

## Hash

The region hash (`FUN_10001850`) uses a context initialised by `FUN_10001260` with five
32-bit words:

```
C68866F7 4E00EE7F 39779908 B1FF1180 621FA406
```

and a 64-byte block compression (`FUN_100012a0`) fed by `FUN_10001fd0`, i.e. a
SHA-1-like construction with a custom IV. A second pass (`FUN_10002040`) feeds
`0x1E0000..end` and writes five result words at `0x1FFFEC..0x1FFFFF`.

Not yet reversed: the compression function and padding, and the exact init sequence for
calling the DLL directly. Until then EDC16/17 checksums stay with LSuite.

## SOLVED - implementation

The per-region checksum is **not** a hash: `FUN_10001850` is a 32-bit sum.

```
region descriptor : 8 bytes before marker FA DE CA FE CA FE AF FE
                    = big-endian start, end (inclusive)
checksum offset   : ck = start + ((end - start) & 0xFFFFFFFC)
sum               : S = sum over [start, ck) of bswap32(LE u32)
stored (LE u32)   : bswap32(-(S + 0x2FE01B00) mod 2^32)
```

`FUN_100012a0`/`FUN_10001780` are a SHA-1-like digest used only for the separate
five-word trailer at 0x1FFFEC.., not for the two region checksums.

Implemented in `suite/mm_core.js` (`e16Regions/e16Verify/e16Reseal`) and in the CLI
(`verify` on a 2 MB image, `edc16 <in> <out>`). Validation: raw 03G906021AB original
verifies clean, the stale Stage1 corrects to a file **byte-identical** to the one LSuite
saved, and the synthetic test in `tests/suite_test.js` passes.
