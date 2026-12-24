# CK 360763 — checksum, verify and signature findings

This note replaces the earlier "CK_VERIFY_SIG at 0x91550 is the flash checksum"
interpretation. Detailed evidence is in `../security/security_login.md` sections
5–7 and `../research/codeblocks_codings.md` sections 5–6.

## Flash checksum gate

- CPU `0x914D0` (file `0x114D0`) is the flash checksum gate. The boot combines
  rolling-hash results and subtracts the seed pair `0x8631`/`0xEFCD`; the branch
  at `0x914D0` passes when the result is zero, i.e. the accumulated hash equals
  `0xEFCD8631`.
- The rolling-hash routine is the mask-ROM function at CPU `0x1584`; the original
  mask ROM is not in the 512 KiB image (only simulator-patched ROM is available).
- The boot calls the hash at multiple sites for different DPP windows and for the
  boot area; a separate boot-block hash at `0x9105C–0x91080` expects
  `0x800E800C`. The exact per-call region mapping is not fully decoded; see the
  codeblocks report.

## CPU 0x91550 is an EEPROM signature check

The suite's `CK_VERIFY_SIG` (`47 F8 D1 00` at file `0x11550`) corresponds to the
code around `0x91550`. The instruction `cmpb RL4,#0xD1` compares the return byte
of `FUN_092a26`, i.e. the external EEPROM image byte at offset **0x4F**
(`0xC84F`), with `0xD1`. It is **not** a flash checksum comparison. `task00_init`
checks the same byte at CPU `0x91540`. The actual flash checksum gate is at
`0x914D0`.

The `0x9152A` trailer guard reads words at `0xF0B76`/`0xF0B78` (both `0xC3C3` in
this image) and subtracts `0xD33D`; the equality branch is not taken. Its intended
meaning is unresolved.

## Application-block signature/hash

At CPU `0x918FC` the app verify/launch calls `FUN_091960`, which checks the
`TSW V` signatures at file `0x8000`/`0xFFE0`, hashes the app range, and compares
the result before jumping to the app vector/app entry. This is separate from the
VAGSuite image checksum blocks (which begin at file `0x10000`).

## VAGSuite 11-end table and CK results

VAGSuite's documented 512 KiB EDC15P layout uses 11 block ends:

`0x14000, 0x4C000, 0x50000, 0x50B80, 0x5C000, 0x60000, 0x60B80, 0x6C000,
0x70000, 0x70B80, 0x7C000`

Trailer layout: tag word `0xE094` at `end-6`, stored 32-bit checksum at `end-4`.
The suite's simple cumulative rolling-hash model was recomputed on CK:

| End | Stored tag | Stored value (low16:high16) | Suite hash (low16:high16) | Result |
|---:|---:|---|---|---|
| `0x14000` | `0xE094` | `0xC336:0x781E` | `0xC336:0x781E` | match |
| `0x4C000` | `0xE094` | `0xCD55:0x7F11` | `0xCD55:0x7F11` | match |
| `0x50000` | `0xE094` | `0x5923:0xC026` | `0x5923:0xC026` | match |
| `0x50B80` | `0xE094` | `0xBCB9:0x9206` | `0xBCB9:0x9206` | match |
| `0x5C000` | `0xE094` | `0xD4EF:0x91E2` | `0xD4EF:0x91E2` | match |
| `0x60000` | `0xC3C3` | `0xC3C3C3C3` | — | erased (codeblock 1) |
| `0x60B80` | `0xC3C3` | `0xC3C3C3C3` | — | erased (codeblock 1) |
| `0x6C000` | `0xC3C3` | `0xC3C3C3C3` | — | erased (codeblock 1) |
| `0x70000` | `0xE094` | `0x5923:0xC026` | `0x2A91:0xC48E` | mismatch; the stored value is the copy of the `0x50000` block value |
| `0x70B80` | `0xE094` | `0xBCB9:0x9206` | `0x2E61:0x426D` | mismatch; the stored value is the copy of the `0x50B80` block value |
| `0x7C000` | `0xE094` | `0xFD0D:0x5BEE` | `0xAA70:0x855B` | mismatch |

Verified interpretation:

- The cumulative model reproduces the stored values exactly at the five primary
  ends `0x14000–0x5C000`.
- The whole codeblock 1 window `0x5C000–0x6BFFF` is erased, including the
  `0x60000`/`0x60B80`/`0x6C000` trailers.
- The `0x70000`/`0x70B80` trailers contain copies of the `0x50000`/`0x50B80`
  values, not cumulative hashes of the file up to `0x70000`/`0x70B80`.
- The `0x7C000` trailer is not the simple cumulative hash either; whether a skip
  rule or a separate boot-block scheme applies is unresolved.
- The codeblock 2 and 3 bodies are near-identical; the boot may accept/revalidate
  them through a scheme not captured by the simple cumulative table. The exact
  boot decomposition is unresolved.

The codeblock layout and near-identical bodies are documented in
`bank_layout.md`; the 0x7C000 region is a boot-block code/data region, not a map
tail.

## Sources

- `../docs/CHECKSUM_TABLES.md` — VAGSuite-derived tables and external-EEPROM
  layout.
- `../security/security_login.md` — verified CK checksum/signature results and
  EEPROM signature check.
- `../research/codeblocks_codings.md` — checksum boundaries, tags, boot calls
  and codeblock evidence.
