; ===== function FUN_0909a2 @ 0909a2 =====
0909A2  F2 F2 96 17           mov r2,0x1796
0909A6  D4 02 0A 00           mov r0,[r2+#0xa]
0909AA  F6 F0 B6 DF           mov 0xdfb6,r0
0909AE  D4 02 0E 00           mov r0,[r2+#0xe]
0909B2  F6 F0 B4 DF           mov 0xdfb4,r0
0909B6  D4 02 08 00           mov r0,[r2+#0x8]
0909BA  F6 F0 B2 DF           mov 0xdfb2,r0
0909BE  D4 02 0C 00           mov r0,[r2+#0xc]
0909C2  F6 F0 B0 DF           mov 0xdfb0,r0
0909C6  F4 02 05 00           movb RL0,[r2+#0x5]
0909CA  F7 F0 C4 DF           movb 0xdfc4,RL0
0909CE  F4 02 03 00           movb RL0,[r2+#0x3]
0909D2  F7 F0 CA DF           movb 0xdfca,RL0
0909D6  F3 F0 C0 DF           movb RL0,0xdfc0
0909DA  4A F0 88 46           bmov 0xff10,0x6,r0,0x4
0909DE  E1 00                 movb RL0,0x0
0909E0  4A 88 F0 64           bmov r0,0x4,0xff10,0x6
0909E4  F7 F0 C0 DF           movb 0xdfc0,RL0
0909E8  E1 10                 movb RL0,0x1
0909EA  4A 88 F0 64           bmov r0,0x4,0xff10,0x6
0909EE  F7 F0 C0 DF           movb 0xdfc0,RL0
0909F2  F4 02 54 00           movb RL0,[r2+#0x54]
0909F6  F7 F0 C6 DF           movb 0xdfc6,RL0
0909FA  F7 8E B7 C3           movb 0xc3b7,0xff1c
0909FE  D2 F0 B7 C3           movbs r0,0xc3b7
090A02  F7 F0 A3 C5           movb 0xc5a3,RL0
090A06  F7 8E B6 C3           movb 0xc3b6,0xff1c
090A0A  D2 F0 B6 C3           movbs r0,0xc3b6
090A0E  F7 F0 9E C5           movb 0xc59e,RL0
090A12  E6 F0 7F 00           mov r0,#0x7f
090A16  F6 8F B0 C3           mov 0xc3b0,0xff1e
090A1A  F6 F0 B2 C3           mov 0xc3b2,r0
090A1E  BE 88                 bclr 0xff10,0xb
090A20  E6 F1 B0 C3           mov r1,#0xc3b0
090A24  E6 F0 6E C5           mov r0,#0xc56e
090A28  E8 01                 mov [r0],[r1+]
090A2A  08 02                 add r0,#0x2
090A2C  C8 01                 mov [r0],[r1]
090A2E  BF 88                 bset 0xff10,0xb
090A30  E0 00                 mov r0,0x0
090A32  F6 F0 62 F9           mov 0xf962,r0
090A36  F6 F0 2E D9           mov 0xd92e,r0
090A3A  F2 F0 62 F9           mov r0,0xf962
090A3E  F6 F0 80 F9           mov 0xf980,r0
090A42  E1 10                 movb RL0,0x1
090A44  F7 F0 BC C3           movb 0xc3bc,RL0
090A48  D2 F0 BC C3           movbs r0,0xc3bc
090A4C  F7 F0 A0 C5           movb 0xc5a0,RL0
090A50  E1 40                 movb RL0,0x4
090A52  F7 F0 B9 C3           movb 0xc3b9,RL0
090A56  D2 F0 B9 C3           movbs r0,0xc3b9
090A5A  F7 F0 AC C5           movb 0xc5ac,RL0
090A5E  F4 02 01 00           movb RL0,[r2+#0x1]
090A62  F7 F0 BA C3           movb 0xc3ba,RL0
090A66  23 F0 1E FF           subb RL0,0xff1e
090A6A  F7 F0 BD C3           movb 0xc3bd,RL0
090A6E  D2 F0 BD C3           movbs r0,0xc3bd
090A72  F7 F0 A1 C5           movb 0xc5a1,RL0
090A76  D2 F0 BA C3           movbs r0,0xc3ba
090A7A  F7 F0 AA C5           movb 0xc5aa,RL0
090A7E  F7 8E BB C3           movb 0xc3bb,0xff1c
090A82  D2 F0 BB C3           movbs r0,0xc3bb
090A86  F7 F0 9D C5           movb 0xc59d,RL0
090A8A  D1 80                 extr #0x1
090A8C  7E B4                 bclr 0xf168,0x7
090A8E  CC 00                 nop
090A90  CB 00                 ret

