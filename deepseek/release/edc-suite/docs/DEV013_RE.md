# DEV013 (EDC15P/V/VM 4.1, KESS) - static RE notes

PE32, not packed (UPX reports "not packed"). Exports `_DefDLLProc@12`.

Block discovery (`FUN_100013d0`) scans the buffer in 0x80 steps for a 16-bit tag at
`end-6`, skips `0xC3C3` / `0xFFFF` / `0`, probes tags at 0x40..8-byte offsets around a
candidate, and then calls

```
FUN_10001250(start, end-4, 0x8631, 0xEFCD, 0x8631, 0xDF9B, 0xDAAD)
```

i.e. the same rolling hash seeds as our engine (0x8631/0xEFCD) plus the two finaliser
constants 0xDF9B / 0xDAAD (V41 / V2). There is a special case for a block starting at
0x70F80 / ending 0x7BFFC -> 0x71000.

This confirms the tag-driven EDC15 layout used by the suite; no change was needed.
