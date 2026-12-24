; ===== function FUN_0a5c28 @ 0a5c28 =====
0A5C28  42 F0 72 FB           cmp r0,0xfb72
0A5C2C  9D 05                 jmpr cc_NC,0x0a5c38
0A5C2E  BE 88                 bclr 0xff10,0xb
0A5C30  E6 07 25 00           mov 0xfe0e,#0x25
0A5C34  FA 00 D6 02           jmps 0x0002d6
0A5C38  E0 14                 mov r4,0x1
0A5C3A  F6 F4 B0 DC           mov 0xdcb0,r4
0A5C3E  F2 F5 22 DC           mov r5,0xdc22
0A5C42  A9 85                 movb RL4,[r5]
0A5C44  C0 84                 movbz r4,RL4
0A5C46  F6 F4 74 DC           mov 0xdc74,r4
0A5C4A  02 F5 74 DC           add r5,0xdc74
0A5C4E  F6 F5 16 DC           mov 0xdc16,r5
0A5C52  E0 12                 mov r2,0x1
0A5C54  2D 11                 jmpr cc_EQ,0x0a5c78
0A5C56  F2 F4 74 DC           mov r4,0xdc74
0A5C5A  48 43                 cmp r4,#0x3
0A5C5C  8D 0D                 jmpr cc_C,0x0a5c78
0A5C5E  F2 F2 60 F9           mov r2,0xf960
0A5C62  F2 F4 16 DC           mov r4,0xdc16
0A5C66  40 42                 cmp r4,r2
0A5C68  3D 07                 jmpr cc_NE,0x0a5c78
0A5C6A  F2 F4 16 DC           mov r4,0xdc16
0A5C6E  A9 A4                 movb RL5,[r4]
0A5C70  49 A3                 cmpb RL5,#0x3
0A5C72  3D 02                 jmpr cc_NE,0x0a5c78
0A5C74  E0 14                 mov r4,0x1
0A5C76  0D 01                 jmpr cc_UC,0x0a5c7a
0A5C78  E0 04                 mov r4,0x0
0A5C7A  F6 F4 B0 DC           mov 0xdcb0,r4
0A5C7E  DB 00                 rets

