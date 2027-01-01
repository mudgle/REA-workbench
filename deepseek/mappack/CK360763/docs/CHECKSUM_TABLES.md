# Checksum tables recovered from Reference suite (RefSuite.exe)

Extracted from the embedded managed assembly (`C:\REA\refsuite_embedded.exe`,
found at file offset 0xB3614 of `tools/referencemapeditor/RefSuite.exe`) with dnfile/dncil.

Every table is a `uint[]` of start/end boundaries; the value is the rolling hash over
`[0x10000, end)` with seeds 0x8631/0xEFCD, stored little-endian at `end-4`.

| class / method | image | boundaries |
|---|---|---|
| EDC15P_checksum.tdi41_checksum_search | 512 KB | 0x14000 0x4C000 0x50000 0x50B80 0x5C000 0x60000 0x60B80 0x6C000 0x70000 0x70B80 0x7C000 |
| EDC15VM_checksum.tdi41_checksum_search_512kb | 512 KB | identical to EDC15P (11 checksums) |
| EDC15VM_checksum.tdi41_checksum_search_256kb | 256 KB | 5 values (see IL; table not written out here) |
| EDC15VM_checksum.tdi41_checksum_search_1024kb | 1 MB | 0x4000 0x4B80 0x10000 0x14000 0x14B80 0x20000 0x24000 0x24B80 0x30000 0x34000 0x34B80 0x40000 0x44000 0x44B80 0x50000 0x54000 0x54B80 0x60000 0x64000 0x64B80 0x70000 0x74000 0x74B80 0x94000 0xCC000 0xD0000 0xD0B80 0xDC000 0xE0000 0xE0B80 0xEC000 0xF0000 0xF0B80 0xFC000 |
| EDC15P_checksum.tdi41v2_checksum_search | 512 KB | 0x14000 0x58B80 0x70000 0x7C000 (regions from 0x10000/0x58000/0x64000/0x70B80) |

## Coverage in this suite

- 512 KB EDC15P (E094/E441): V4.1 11 checksums - implemented and validated.
- 512 KB EDC15VM: same table as EDC15P, so a 512 KB VM image gets the same handling.
- 512 KB EDC15P V2 (E124): canonical four blocks plus the V2 codeblock checksum
  (0x58B80) when present - implemented and confirmed: `out/CC_3map.bin` (five
  checksums) passes Reference suite. 0x70000 is erased on CC and is skipped.
- 256 KB / 1 MB VM and MSA15: tables not integrated (suite is 512 KB only).

## EDC16 (03G906021AB / 1037382417, 2 MB)

LSuite auto-detected DEV067 and corrected two checksums at `0x1BFFFC` and `0x1FDFFC`
(blocks ending `0x1C0000` / `0x1FE000`). Algorithm not reversed; the site list is
known for this SW only. Use LSuite for EDC16/17.

## EDC16 formula (solved)

```
descriptor = 8 bytes before marker FA DE CA FE CA FE AF FE = BE start, end(incl)
ck = start + ((end - start) & ~3)
S  = sum over [start, ck) of bswap32(LE u32)
stored (LE u32 at ck) = bswap32(-(S + 0x2FE01B00))
```

Implemented as `MM.e16Regions/e16Verify/e16Reseal` and CLI `edc16`.

## EEPROM structure (EDC15P_EEPROM, 512-byte dump)

| field | offset |
|---|---|
| key / coding (14 chars) | 305 and copy 355 |
| VIN (17 chars) | 320 and copy 370 |
| coding word (16-bit LE) | 352 |
| immobiliser byte (0x60 off / 0x73 on) | 432 and copy 478 |
| mileage (31-bit LE value, bit 7 of byte 450 is a flag, /100 km) | 447..450 (read-only in refsuite UI) |

The suite's EEPROM tab implements VIN, key, coding and the immo toggle from this,
with mileage shown read-only.
