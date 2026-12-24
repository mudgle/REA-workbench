092E8E  F2 02 00 FE           mov 0xfe04,0xfe00
092E92  06 02 02 00           add 0xfe04,#0x2
092E96  2A 8E 88 06           bcmp 0xff10,0x6,0xff1c,0x0
092E9A  EA 60 C4 35           jmpa cc_N,0x0935c4
092E9E  E6 D7 00 C1           mov 0xffae,#0xc100
092EA2  A7 58 A7 A7           srvwdt
092EA6  F2 F0 00 FE           mov r0,0xfe00
092EAA  08 02                 add r0,#0x2
092EAC  F6 F0 04 FE           mov 0xfe04,r0
092EB0  F2 F0 08 14           mov r0,0x1408
092EB4  D4 10 22 00           mov r1,[r0+#0x22]
092EB8  F2 F0 00 10           mov r0,0x1000
092EBC  D4 40 2A 00           mov r4,[r0+#0x2a]
092EC0  60 14                 and r1,r4
092EC2  F6 F1 E6 CA           mov 0xcae6,r1
092EC6  F6 F1 E2 CA           mov 0xcae2,r1
092ECA  F2 F0 08 14           mov r0,0x1408
092ECE  D4 10 24 00           mov r1,[r0+#0x24]
092ED2  F2 F0 00 10           mov r0,0x1000
092ED6  D4 40 2C 00           mov r4,[r0+#0x2c]
092EDA  60 14                 and r1,r4
092EDC  F6 F1 E8 CA           mov 0xcae8,r1
092EE0  F6 F1 E4 CA           mov 0xcae4,r1
092EE4  E6 F1 E2 CA           mov r1,#0xcae2
092EE8  E0 42                 mov r2,0x4
092EEA  E6 F4 6E C8           mov r4,#0xc86e
092EEE  DA 09 B8 00           calls 0x0900b8
092EF2  F7 F8 EA CA           movb 0xcaea,RL4
092EF6  F2 F0 32 C8           mov r0,0xc832
092EFA  46 F0 D0 D0           cmp r0,#0xd0d0
092EFE  3D 67                 jmpr cc_NE,0x092fce
092F00  F2 F0 AE FF           mov r0,0xffae
092F04  EC F0                 push r0
092F06  F2 F0 AE FE           mov r0,0xfeae
092F0A  EC F0                 push r0
092F0C  E6 F0 01 F8           mov r0,#0xf801
092F10  F6 F0 AE FF           mov 0xffae,r0
092F14  F6 02 D4 CA           mov 0xcad4,0xfe04
092F18  E0 04                 mov r4,0x0
092F1A  A7 58 A7 A7           srvwdt
092F1E  46 F4 F3 00           cmp r4,#0xf3
092F22  9D 48                 jmpr cc_NC,0x092fb4
092F24  8A F4 46 90           jb r4,0x9,0x092fb4
092F28  EC F4                 push r4
092F2A  5C 24                 shl r4,0x2
092F2C  06 F4 02 04           add r4,#0x402
092F30  D7 50 24 00           extp 0x24, #0x2
092F34  98 24                 mov r2,[r4+]
092F36  A8 54                 mov r5,[r4]
092F38  8A F5 21 D0           jb r5,0xd,0x092f7e
092F3C  8A F5 16 C0           jb r5,0xc,0x092f6c
092F40  F0 45                 mov r4,r5
092F42  66 F4 FF 01           and r4,#0x1ff
092F46  02 F4 08 14           add r4,0x1408
092F4A  8A F5 02 F0           jb r5,0xf,0x092f52
092F4E  A9 A4                 movb RL5,[r4]
092F50  0D 16                 jmpr cc_UC,0x092f7e
092F52  A9 04                 movb RL0,[r4]
092F54  F4 14 01 00           movb RH0,[r4+#0x1]
092F58  F0 42                 mov r4,r2
092F5A  9A F5 01 E0           jnb r5,0xe,0x092f60
092F5E  C0 00                 movbz r0,RL0
092F60  01 01                 addb RL0,RH0
092F62  00 04                 add r0,r4
092F64  57 F0 DA 00           xorb RL0,#0xda
092F68  F1 A0                 movb RL5,RL0
092F6A  0D 09                 jmpr cc_UC,0x092f7e
092F6C  F0 02                 mov r0,r2
092F6E  66 F2 FF 01           and r2,#0x1ff
092F72  66 F0 00 FC           and r0,#0xfc00
092F76  66 F5 FF 03           and r5,#0x3ff
092F7A  70 05                 or r0,r5
092F7C  A9 A0                 movb RL5,[r0]
092F7E  E6 F0 00 C8           mov r0,#0xc800
092F82  00 02                 add r0,r2
092F84  B9 A0                 movb [r0],RL5
092F86  E6 F3 00 80           mov r3,#0x8000
092F8A  E6 07 08 00           mov 0xfe0e,#0x8
092F8E  F2 02 D4 CA           mov 0xfe04,0xcad4
092F92  DA 09 BE 02           calls 0x0902be
092F96  4A F2 79 F3           bmov 0xfdf2,0x3,r2,0xf
092F9A  7D 09                 jmpr cc_NN,0x092fae
092F9C  FC F4                 pop r4
092F9E  F2 F0 AE FE           mov r0,0xfeae
092FA2  66 F0 00 FF           and r0,#0xff00
092FA6  46 F0 00 FD           cmp r0,#0xfd00
092FAA  FD B7                 jmpr cc_ULE,0x092f1a
092FAC  0D 03                 jmpr cc_UC,0x092fb4
092FAE  FC F4                 pop r4
092FB0  08 41                 add r4,#0x1
092FB2  0D B3                 jmpr cc_UC,0x092f1a
092FB4  F2 02 D4 CA           mov 0xfe04,0xcad4
092FB8  FC F0                 pop r0
092FBA  66 F0 00 FF           and r0,#0xff00
092FBE  78 01                 or r0,#0x1
092FC0  F6 F0 AE FF           mov 0xffae,r0
092FC4  A7 58 A7 A7           srvwdt
092FC8  FC F0                 pop r0
092FCA  F6 F0 AE FF           mov 0xffae,r0
092FCE  E6 F1 3C C8           mov r1,#0xc83c
092FD2  99 01                 movb RL0,[r1+]
092FD4  67 F0 0F 00           andb RL0,#0xf
092FD8  F7 F0 96 C3           movb 0xc396,RL0
092FDC  D2 F0 96 C3           movbs r0,0xc396
092FE0  F7 F0 3E C3           movb 0xc33e,RL0
092FE4  69 01                 andb RL0,#0x1
092FE6  3D 1A                 jmpr cc_NE,0x09301c
092FE8  E0 90                 mov r0,0x9
092FEA  02 F0 02 10           add r0,0x1002
092FEE  A9 00                 movb RL0,[r0]
092FF0  49 03                 cmpb RL0,#0x3
092FF2  3D 0E                 jmpr cc_NE,0x093010
092FF4  F2 F1 DA 11           mov r1,0x11da
092FF8  F4 21 01 00           movb RL1,[r1+#0x1]
092FFC  49 26                 cmpb RL1,#0x6
092FFE  2D 07                 jmpr cc_EQ,0x09300e
093000  47 F2 09 00           cmpb RL1,#0x9
093004  2D 04                 jmpr cc_EQ,0x09300e
093006  47 F2 0B 00           cmpb RL1,#0xb
09300A  2D 01                 jmpr cc_EQ,0x09300e
09300C  0D 01                 jmpr cc_UC,0x093010
09300E  E1 20                 movb RL0,0x2
093010  F7 F0 9D C3           movb 0xc39d,RL0
093014  D2 F0 9D C3           movbs r0,0xc39d
093018  F7 F0 3B C3           movb 0xc33b,RL0
09301C  F2 F1 02 10           mov r1,0x1002
