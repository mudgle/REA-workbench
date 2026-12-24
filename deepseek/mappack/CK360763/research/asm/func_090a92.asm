; ===== function task16_main @ 090a92 =====
090A92  C6 4B 23 00           scxt 0xfe96,#0x23
090A96  F6 4B E0 DB           mov 0xdbe0,0xfe96
090A9A  F2 F0 80 F9           mov r0,0xf980
090A9E  F6 F0 62 F9           mov 0xf962,r0
090AA2  F2 F0 48 F9           mov r0,0xf948
090AA6  F6 F0 60 F9           mov 0xf960,r0
090AAA  F2 F0 3C C5           mov r0,0xc53c
090AAE  F6 F0 A8 C3           mov 0xc3a8,r0
090AB2  D2 F0 9E C5           movbs r0,0xc59e
090AB6  F7 F0 B6 C3           movb 0xc3b6,RL0
090ABA  D2 F0 AC C5           movbs r0,0xc5ac
090ABE  F7 F0 B9 C3           movb 0xc3b9,RL0
090AC2  4A 18 F0 D1           bmov r0,0x1,0xfd30,0xd
090AC6  69 02                 andb RL0,#0x2
090AC8  2D 02                 jmpr cc_EQ,0x090ace
090ACA  CA 00 34 09           calla cc_UC,0x090934
090ACE  E1 40                 movb RL0,0x4
090AD0  43 F0 B9 C3           cmpb RL0,0xc3b9
090AD4  2D 0E                 jmpr cc_EQ,0x090af2
090AD6  4A 00 F0 E1           bmov r0,0x1,0xfd00,0xe
090ADA  69 02                 andb RL0,#0x2
090ADC  2D 0A                 jmpr cc_EQ,0x090af2
090ADE  CA 00 A2 09           calla cc_UC,0x0909a2
090AE2  F6 8E 2C EC           mov 0xec2c,0xff1c
090AE6  F6 8E 60 F9           mov 0xf960,0xff1c
090AEA  F2 F0 60 F9           mov r0,0xf960
090AEE  F6 F0 48 F9           mov 0xf948,r0
090AF2  F2 F1 94 17           mov r1,0x1794
090AF6  D4 01 04 00           mov r0,[r1+#0x4]
090AFA  42 F0 60 F9           cmp r0,0xf960
090AFE  AD 02                 jmpr cc_SGT,0x090b04
090B00  2F F0                 bset r0,0x2
090B02  0D 01                 jmpr cc_UC,0x090b06
090B04  2E F0                 bclr r0,0x2
090B06  4A 00 F0 90           bmov r0,0x0,0xfd00,0x9
090B0A  E0 83                 mov r3,0x8
090B0C  F2 F1 7A 14           mov r1,0x147a
090B10  E6 F2 FD 01           mov r2,#0x1fd
090B14  DA 09 12 6A           calls 0x096a12
090B18  4A F0 00 09           bmov 0xfd00,0x9,r0,0x0
090B1C  4A 88 88 B6           bmov 0xff10,0x6,0xff10,0xb
090B20  BE 88                 bclr 0xff10,0xb
090B22  CC 00                 nop
090B24  D1 80                 extr #0x1
090B26  9A BD 0A 70           jnb 0xf17a,0x7,0x090b3e
090B2A  D1 80                 extr #0x1
090B2C  7E BD                 bclr 0xf17a,0x7
090B2E  9A 29 02 30           jnb 0xfd52,0x3,0x090b36
090B32  24 8F E0 D2           sub 0xd2e0,0xff1e
090B36  9A 29 02 40           jnb 0xfd52,0x4,0x090b3e
090B3A  24 8F E2 D2           sub 0xd2e2,0xff1e
090B3E  3F 29                 bset 0xfd52,0x3
090B40  4F 29                 bset 0xfd52,0x4
090B42  4A 88 88 6B           bmov 0xff10,0xb,0xff10,0x6
090B46  CC 00                 nop
090B48  4A 88 88 B6           bmov 0xff10,0x6,0xff10,0xb
090B4C  BE 88                 bclr 0xff10,0xb
090B4E  CC 00                 nop
090B50  F2 F1 96 17           mov r1,0x1796
090B54  F2 F0 A8 C3           mov r0,0xc3a8
090B58  D4 21 3A 00           mov r2,[r1+#0x3a]
090B5C  40 02                 cmp r0,r2
090B5E  9D 03                 jmpr cc_NC,0x090b66
090B60  24 8F A8 C3           sub 0xc3a8,0xff1e
090B64  0D 02                 jmpr cc_UC,0x090b6a
090B66  CA 00 34 09           calla cc_UC,0x090934
090B6A  F2 F0 A8 C3           mov r0,0xc3a8
090B6E  F6 F0 3C C5           mov 0xc53c,r0
090B72  4A 88 88 6B           bmov 0xff10,0xb,0xff10,0x6
090B76  CC 00                 nop
090B78  4A 88 88 B6           bmov 0xff10,0x6,0xff10,0xb
090B7C  BE 88                 bclr 0xff10,0xb
090B7E  CC 00                 nop
090B80  F2 F1 96 17           mov r1,0x1796
090B84  F3 F0 B6 C3           movb RL0,0xc3b6
090B88  F4 41 17 00           movb RL2,[r1+#0x17]
090B8C  41 04                 cmpb RL0,RL2
090B8E  9D 03                 jmpr cc_NC,0x090b96
090B90  25 8F B6 C3           subb 0xc3b6,0xff1e
090B94  0D 0E                 jmpr cc_UC,0x090bb2
090B96  E1 44                 movb RL2,0x4
090B98  43 F4 B9 C3           cmpb RL2,0xc3b9
090B9C  2D 0A                 jmpr cc_EQ,0x090bb2
090B9E  CA 00 A2 09           calla cc_UC,0x0909a2
090BA2  F6 8E 2C EC           mov 0xec2c,0xff1c
090BA6  F6 8E 60 F9           mov 0xf960,0xff1c
090BAA  F2 F0 60 F9           mov r0,0xf960
090BAE  F6 F0 48 F9           mov 0xf948,r0
090BB2  D2 F0 B6 C3           movbs r0,0xc3b6
090BB6  F7 F0 9E C5           movb 0xc59e,RL0
090BBA  4A 88 88 6B           bmov 0xff10,0xb,0xff10,0x6
090BBE  F2 F0 36 C5           mov r0,0xc536
090BC2  F6 F0 AE C3           mov 0xc3ae,r0
090BC6  BE 88                 bclr 0xff10,0xb
090BC8  E6 F1 38 C5           mov r1,#0xc538
090BCC  E6 F0 AA C3           mov r0,#0xc3aa
090BD0  E8 01                 mov [r0],[r1+]
090BD2  08 02                 add r0,#0x2
090BD4  C8 01                 mov [r0],[r1]
090BD6  BF 88                 bset 0xff10,0xb
090BD8  F2 F2 94 17           mov r2,0x1794
090BDC  D4 42 04 00           mov r4,[r2+#0x4]
090BE0  F2 F2 92 17           mov r2,0x1792
090BE4  D4 12 0C 00           mov r1,[r2+#0xc]
090BE8  D4 02 0E 00           mov r0,[r2+#0xe]
090BEC  F2 F2 AA C3           mov r2,0xc3aa
090BF0  F2 F3 AC C3           mov r3,0xc3ac
090BF4  DA 09 AE 01           calls 0x0901ae
090BF8  F6 F0 AE C3           mov 0xc3ae,r0
090BFC  F2 F0 AE C3           mov r0,0xc3ae
090C00  F6 F0 36 C5           mov 0xc536,r0
090C04  F2 F0 62 F9           mov r0,0xf962
090C08  48 01                 cmp r0,#0x1
090C0A  2D 11                 jmpr cc_EQ,0x090c2e
090C0C  F2 F0 3E C5           mov r0,0xc53e
090C10  F6 F0 B4 C3           mov 0xc3b4,r0
090C14  F2 F1 96 17           mov r1,0x1796
090C18  D4 21 28 00           mov r2,[r1+#0x28]
090C1C  40 02                 cmp r0,r2
090C1E  CD 07                 jmpr cc_SLT,0x090c2e
090C20  D4 21 2A 00           mov r2,[r1+#0x2a]
090C24  40 02                 cmp r0,r2
090C26  AD 03                 jmpr cc_SGT,0x090c2e
090C28  F7 8F BB C3           movb 0xc3bb,0xff1e
090C2C  0D 02                 jmpr cc_UC,0x090c32
090C2E  F7 8E BB C3           movb 0xc3bb,0xff1c
090C32  D2 F0 BB C3           movbs r0,0xc3bb
090C36  F7 F0 9D C5           movb 0xc59d,RL0
090C3A  FC 4B                 pop 0xfe96
090C3C  F6 4B E0 DB           mov 0xdbe0,0xfe96
090C40  BE 88                 bclr 0xff10,0xb
090C42  FA 00 30 08           jmps 0x000830

