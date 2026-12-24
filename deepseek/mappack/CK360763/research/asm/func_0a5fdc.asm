; ===== function FUN_0a5fdc @ 0a5fdc =====
0A5FDC  42 F0 72 FB           cmp r0,0xfb72
0A5FE0  9D 05                 jmpr cc_NC,0x0a5fec
0A5FE2  BE 88                 bclr 0xff10,0xb
0A5FE4  E6 07 25 00           mov 0xfe0e,#0x25
0A5FE8  FA 00 D6 02           jmps 0x0002d6
0A5FEC  F2 F4 00 10           mov r4,0x1000
0A5FF0  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A5FF4  69 A2                 andb RL5,#0x2
0A5FF6  3D 19                 jmpr cc_NE,0x0a602a
0A5FF8  48 C0                 cmp r12,#0x0
0A5FFA  3D 0A                 jmpr cc_NE,0x0a6010
0A5FFC  F7 8E 3C D3           movb 0xd33c,0xff1c
0A6000  E6 F5 10 D9           mov r5,#0xd910
0A6004  A8 25                 mov r2,[r5]
0A6006  66 F2 FF BF           and r2,#0xbfff
0A600A  E6 F3 10 D9           mov r3,#0xd910
0A600E  B8 23                 mov [r3],r2
0A6010  48 C1                 cmp r12,#0x1
0A6012  3D 0B                 jmpr cc_NE,0x0a602a
0A6014  E1 18                 movb RL4,0x1
0A6016  F7 F8 3C D3           movb 0xd33c,RL4
0A601A  E6 F4 10 D9           mov r4,#0xd910
0A601E  A8 54                 mov r5,[r4]
0A6020  76 F5 00 40           or r5,#0x4000
0A6024  E6 F4 10 D9           mov r4,#0xd910
0A6028  B8 54                 mov [r4],r5
0A602A  DB 00                 rets

