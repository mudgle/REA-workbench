; ===== function FUN_0900e6 @ 0900e6 =====
0900E6  F2 F1 1C FF           mov r1,0xff1c
0900EA  A8 34                 mov r3,[r4]
0900EC  B8 35                 mov [r5],r3
0900EE  08 12                 add r1,#0x2
0900F0  08 42                 add r4,#0x2
0900F2  08 52                 add r5,#0x2
0900F4  40 12                 cmp r1,r2
0900F6  8D F9                 jmpr cc_C,0x0900ea
0900F8  DB 00                 rets


; ===== function FUN_090102 @ 090102 =====
090102  D6 F7 0E 00           scxt r7,0xe
090106  F2 F3 0C 00           mov r3,0xc
09010A  F0 03                 mov r0,r3
09010C  DC 57                 extp r7, #0x2
09010E  98 53                 mov r5,[r3+]
090110  48 1B                 cmp r1,[r3]
090112  8D 2E                 jmpr cc_C,0x090170
090114  F0 25                 mov r2,r5
090116  5C 15                 shl r5,0x1
090118  00 05                 add r0,r5
09011A  F0 40                 mov r4,r0
09011C  DC 47                 extp r7, #0x1
09011E  48 1C                 cmp r1,[r0+]
090120  ED 27                 jmpr cc_UGT,0x090170
090122  2B 62                 prior r6,r2
090124  56 F6 0F 00           xor r6,#0xf
090128  E0 12                 mov r2,0x1
09012A  4C 26                 shl r2,r6
09012C  F0 62                 mov r6,r2
09012E  28 21                 sub r2,#0x1
090130  5C 12                 shl r2,0x1
090132  00 23                 add r2,r3
090134  DC 47                 extp r7, #0x1
090136  48 1A                 cmp r1,[r2]
090138  2D 0D                 jmpr cc_EQ,0x090154
09013A  8D 05                 jmpr cc_C,0x090146
09013C  00 26                 add r2,r6
09013E  40 42                 cmp r4,r2
090140  9D 03                 jmpr cc_NC,0x090148
090142  F0 24                 mov r2,r4
090144  0D 01                 jmpr cc_UC,0x090148
090146  20 26                 sub r2,r6
090148  1E F6                 bclr r6,0x1
09014A  7C 16                 shr r6,0x1
09014C  3D F3                 jmpr cc_NE,0x090134
09014E  DC 47                 extp r7, #0x1
090150  48 1A                 cmp r1,[r2]
090152  3D 0E                 jmpr cc_NE,0x090170
090154  20 23                 sub r2,r3
090156  00 02                 add r0,r2
090158  7C 12                 shr r2,0x1
09015A  F0 42                 mov r4,r2
09015C  DC 67                 extp r7, #0x3
09015E  A8 30                 mov r3,[r0]
090160  00 05                 add r0,r5
090162  A8 20                 mov r2,[r0]
090164  00 05                 add r0,r5
090166  DC 47                 extp r7, #0x1
090168  A8 50                 mov r5,[r0]
09016A  A8 05                 mov r0,[r5]
09016C  FC F7                 pop r7
09016E  DB 00                 rets
090170  E6 F4 FF FF           mov r4,#0xffff
090174  FC F7                 pop r7
090176  DB 00                 rets


; ===== function FUN_090222 @ 090222 =====
090222  3A 29 E0 29           bmovn 0xffc0,0x9,0xfd52,0x2
090226  9F E1                 bset 0xffc2,0x9
090228  2F 29                 bset 0xfd52,0x2
09022A  7D 04                 jmpr cc_NN,0x090234
09022C  8E E1                 bclr 0xffc2,0x8
09022E  DA 09 0A 2A           calls 0x092a0a
090232  9F E0                 bset 0xffc0,0x9
090234  DA 09 0A 2A           calls 0x092a0a
090238  3A E0 F2 8F           bmovn r2,0xf,0xffc0,0x8
09023C  8E E0                 bclr 0xffc0,0x8
09023E  8F E1                 bset 0xffc2,0x8
090240  DA 09 0A 2A           calls 0x092a0a
090244  DB 00                 rets


; ===== function FUN_0902be @ 0902be =====
0902BE  DA 09 22 02           calls 0x090222
0902C2  8A F2 15 F0           jb r2,0xf,0x0902f0
0902C6  C0 54                 movbz r4,RH2
0902C8  5C 94                 shl r4,0x9
0902CA  76 F4 80 AC           or r4,#0xac80
0902CE  DA 09 64 02           calls 0x090264
0902D2  4D 0E                 jmpr cc_V,0x0902f0
0902D4  E7 F8 80 00           movb RL4,#0x80
0902D8  F1 94                 movb RH4,RL2
0902DA  DA 09 64 02           calls 0x090264
0902DE  4D 08                 jmpr cc_V,0x0902f0
0902E0  E7 F8 80 00           movb RL4,#0x80
0902E4  F1 9A                 movb RH4,RL5
0902E6  DA 09 64 02           calls 0x090264
0902EA  4D 02                 jmpr cc_V,0x0902f0
0902EC  DA 09 46 02           calls 0x090246
0902F0  DB 00                 rets


; ===== function FUN_090934 @ 090934 =====
090934  F6 8E AE C3           mov 0xc3ae,0xff1c
090938  F2 F0 AE C3           mov r0,0xc3ae
09093C  F6 F0 36 C5           mov 0xc536,r0
090940  F6 8E A8 C3           mov 0xc3a8,0xff1c
090944  F2 F0 A8 C3           mov r0,0xc3a8
090948  F6 F0 3C C5           mov 0xc53c,r0
09094C  F6 8F AA C3           mov 0xc3aa,0xff1e
090950  E6 F0 FF 7F           mov r0,#0x7fff
090954  F6 F0 AC C3           mov 0xc3ac,r0
090958  BE 88                 bclr 0xff10,0xb
09095A  E6 F1 AA C3           mov r1,#0xc3aa
09095E  E6 F0 38 C5           mov r0,#0xc538
090962  E8 01                 mov [r0],[r1+]
090964  08 02                 add r0,#0x2
090966  C8 01                 mov [r0],[r1]
090968  BF 88                 bset 0xff10,0xb
09096A  E7 F0 FF 00           movb RL0,#0xff
09096E  F7 F0 B8 C3           movb 0xc3b8,RL0
090972  D2 F0 B8 C3           movbs r0,0xc3b8
090976  F7 F0 9B C5           movb 0xc59b,RL0
09097A  E1 10                 movb RL0,0x1
09097C  F7 F0 BC C3           movb 0xc3bc,RL0
090980  D2 F0 BC C3           movbs r0,0xc3bc
090984  F7 F0 A0 C5           movb 0xc5a0,RL0
090988  F2 F1 96 17           mov r1,0x1796
09098C  F4 01 01 00           movb RL0,[r1+#0x1]
090990  23 F0 1E FF           subb RL0,0xff1e
090994  F7 F0 BD C3           movb 0xc3bd,RL0
090998  D2 F0 BD C3           movbs r0,0xc3bd
09099C  F7 F0 A1 C5           movb 0xc5a1,RL0
0909A0  CB 00                 ret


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


; ===== function FUN_090d6c @ 090d6c =====
090D6C  E0 10                 mov r0,0x1
090D6E  F6 F0 AA F0           mov 0xf0aa,r0
090D72  E6 0F C1 00           mov 0xfe1e,#0xc1
090D76  E6 8D 9F 04           mov 0xff1a,#0x49f
090D7A  C6 00 3C 00           scxt 0xfe00,#0x3c
090D7E  C6 01 3D 00           scxt 0xfe02,#0x3d
090D82  C6 02 3E 00           scxt 0xfe04,#0x3e
090D86  F2 F0 1C 16           mov r0,0x161c
090D8A  0E F0                 bclr r0,0x0
090D8C  E6 F1 58 8F           mov r1,#0x8f58
090D90  62 F1 C0 FF           and r1,0xffc0
090D94  D4 20 0A 00           mov r2,[r0+#0xa]
090D98  66 F2 A0 30           and r2,#0x30a0
090D9C  78 20                 or r2,#0x0
090D9E  70 12                 or r1,r2
090DA0  F6 F1 C0 FF           mov 0xffc0,r1
090DA4  0A E1 A7 A7           bfldl 0xffc2,0xa7,0xa7
090DA8  1A E1 70 70           bfldh 0xffc2,0x70,#0x70
090DAC  E6 F1 FE 7D           mov r1,#0x7dfe
090DB0  62 F1 C4 FF           and r1,0xffc4
090DB4  D4 20 0C 00           mov r2,[r0+#0xc]
090DB8  66 F2 00 02           and r2,#0x200
090DBC  76 F2 00 80           or r2,#0x8000
090DC0  70 12                 or r1,r2
090DC2  F6 F1 C4 FF           mov 0xffc4,r1
090DC6  0A E3 01 01           bfldl 0xffc6,0x1,0x1
090DCA  1A E3 82 82           bfldh 0xffc6,0x82,#0x82
090DCE  E6 F1 50 00           mov r1,#0x50
090DD2  62 F1 D0 FF           and r1,0xffd0
090DD6  F4 40 0E 00           movb RL2,[r0+#0xe]
090DDA  66 F2 8F 00           and r2,#0x8f
090DDE  78 20                 or r2,#0x0
090DE0  70 12                 or r1,r2
090DE2  F6 F1 D0 FF           mov 0xffd0,r1
090DE6  0A E9 AF AF           bfldl 0xffd2,0xaf,0xaf
090DEA  E6 F1 F8 00           mov r1,#0xf8
090DEE  62 F1 D4 FF           and r1,0xffd4
090DF2  F4 40 0F 00           movb RL2,[r0+#0xf]
090DF6  68 27                 and r2,#0x7
090DF8  78 20                 or r2,#0x0
090DFA  70 12                 or r1,r2
090DFC  F6 F1 D4 FF           mov 0xffd4,r1
090E00  0A EB 07 07           bfldl 0xffd6,0x7,0x7
090E04  FC 02                 pop 0xfe04
090E06  FC 01                 pop 0xfe02
090E08  FC 00                 pop 0xfe00
090E0A  F2 F0 72 DF           mov r0,0xdf72
090E0E  78 00                 or r0,#0x0
090E10  66 F0 DF F8           and r0,#0xf8df
090E14  F6 F0 72 DF           mov 0xdf72,r0
090E18  E6 F0 20 07           mov r0,#0x720
090E1C  F6 F0 78 DF           mov 0xdf78,r0
090E20  F2 F0 74 DF           mov r0,0xdf74
090E24  76 F0 38 00           or r0,#0x38
090E28  66 F0 FF FF           and r0,#0xffff
090E2C  F6 F0 74 DF           mov 0xdf74,r0
090E30  E6 F0 38 00           mov r0,#0x38
090E34  F6 F0 76 DF           mov 0xdf76,r0
090E38  F3 F0 7B DF           movb RL0,0xdf7b
090E3C  77 F0 0F 00           orb RL0,#0xf
090E40  67 F0 7F 00           andb RL0,#0x7f
090E44  F7 F0 7B DF           movb 0xdf7b,RL0
090E48  E7 F0 8F 00           movb RL0,#0x8f
090E4C  F7 F0 52 DF           movb 0xdf52,RL0
090E50  DB 00                 rets


; ===== function FUN_092a26 @ 092a26 =====
092A26  F6 F1 D4 CA           mov 0xcad4,r1
092A2A  F6 F6 D2 CA           mov 0xcad2,r6
092A2E  F6 F3 D0 CA           mov 0xcad0,r3
092A32  F6 02 D6 CA           mov 0xcad6,0xfe04
092A36  E7 F0 FD FF           movb RL0,#0xfd
092A3A  F7 F0 C0 CA           movb 0xcac0,RL0
092A3E  0D 19                 jmpr cc_UC,0x092a72
092A40  F2 F0 AE FE           mov r0,0xfeae
092A44  F2 F1 AE FF           mov r1,0xffae
092A48  27 F1 1E 00           subb RH0,#0x1e
092A4C  F1 31                 movb RH1,RH0
092A4E  F6 F1 AE FF           mov 0xffae,r1
092A52  A7 58 A7 A7           srvwdt
092A56  F2 F1 D4 CA           mov r1,0xcad4
092A5A  F2 F6 D2 CA           mov r6,0xcad2
092A5E  F2 F3 D0 CA           mov r3,0xcad0
092A62  F2 02 D6 CA           mov 0xfe04,0xcad6
092A66  F6 8E AE CA           mov 0xcaae,0xff1c
092A6A  5E 79                 bclr 0xfdf2,0x5
092A6C  6E 79                 bclr 0xfdf2,0x6
092A6E  8E 79                 bclr 0xfdf2,0x8
092A70  3E 79                 bclr 0xfdf2,0x3
092A72  9E 79                 bclr 0xfdf2,0x9
092A74  E6 07 08 00           mov 0xfe0e,#0x8
092A78  DA 09 02 02           calls 0x090202
092A7C  E0 02                 mov r2,0x0
092A7E  E6 F5 00 02           mov r5,#0x200
092A82  E6 06 00 C8           mov 0xfe0c,#0xc800
092A86  DA 09 F2 02           calls 0x0902f2
092A8A  4A F2 79 F3           bmov 0xfdf2,0x3,r2,0xf
092A8E  7D 0B                 jmpr cc_NN,0x092aa6
092A90  E1 10                 movb RL0,0x1
092A92  05 F0 C0 CA           addb 0xcac0,RL0
092A96  6D D4                 jmpr cc_N,0x092a40
092A98  E6 F4 00 C8           mov r4,#0xc800
092A9C  84 04 1C FF           mov [r4],0xff1c
092AA0  96 F4 FE C9           cmpi2 r4,#0xc9fe
092AA4  8D FB                 jmpr cc_C,0x092a9c
092AA6  F3 F0 FF C9           movb RL0,0xc9ff
092AAA  47 F0 FF 00           cmpb RL0,#0xff
092AAE  3D 17                 jmpr cc_NE,0x092ade
092AB0  E1 0A                 movb RL5,0x0
092AB2  E6 F2 FF 01           mov r2,#0x1ff
092AB6  DA 09 BE 02           calls 0x0902be
092ABA  E6 F2 D0 07           mov r2,#0x7d0
092ABE  DA 09 0A 2A           calls 0x092a0a
092AC2  28 21                 sub r2,#0x1
092AC4  3D FC                 jmpr cc_NE,0x092abe
092AC6  E1 10                 movb RL0,0x1
092AC8  05 F0 C0 CA           addb 0xcac0,RL0
092ACC  6D B9                 jmpr cc_N,0x092a40
092ACE  3F 79                 bset 0xfdf2,0x3
092AD0  E6 F4 00 C8           mov r4,#0xc800
092AD4  84 04 1C FF           mov [r4],0xff1c
092AD8  96 F4 FE C9           cmpi2 r4,#0xc9fe
092ADC  8D FB                 jmpr cc_C,0x092ad4
092ADE  8A 79 11 70           jb 0xfdf2,0x7,0x092b04
092AE2  7F 79                 bset 0xfdf2,0x7
092AE4  F3 FA 3D C8           movb RL5,0xc83d
092AE8  09 A1                 addb RL5,#0x1
092AEA  2D 0C                 jmpr cc_EQ,0x092b04
092AEC  F7 FA 3D C8           movb 0xc83d,RL5
092AF0  E6 F2 3D 00           mov r2,#0x3d
092AF4  DA 09 BE 02           calls 0x0902be
092AF8  E6 F2 D0 07           mov r2,#0x7d0
092AFC  DA 09 0A 2A           calls 0x092a0a
092B00  28 21                 sub r2,#0x1
092B02  3D FC                 jmpr cc_NE,0x092afc
092B04  F3 FA 3D C8           movb RL5,0xc83d
092B08  F7 FA C4 CA           movb 0xcac4,RL5
092B0C  F6 02 CE CA           mov 0xcace,0xfe04
092B10  E6 F0 FF FF           mov r0,#0xffff
092B14  E6 F2 A8 CA           mov r2,#0xcaa8
092B18  88 02                 mov [-r2],r0
092B1A  46 F2 92 CA           cmp r2,#0xca92
092B1E  ED FC                 jmpr cc_UGT,0x092b18
092B20  E6 F0 34 00           mov r0,#0x34
092B24  F6 F0 00 FE           mov 0xfe00,r0
092B28  08 01                 add r0,#0x1
092B2A  F6 F0 02 FE           mov 0xfe02,r0
092B2E  08 01                 add r0,#0x1
092B30  F6 F0 04 FE           mov 0xfe04,r0
092B34  08 02                 add r0,#0x2
092B36  E6 F4 F9 67           mov r4,#0x67f9
092B3A  22 F4 00 00           sub r4,0x0
092B3E  2D 03                 jmpr cc_EQ,0x092b46
092B40  E6 F4 1E FF           mov r4,#0xff1e
092B44  0D 07                 jmpr cc_UC,0x092b54
092B46  E0 04                 mov r4,0x0
092B48  02 F4 02 10           add r4,0x1002
092B4C  9A F4 02 00           jnb r4,0x0,0x092b54
092B50  E6 F4 1E FF           mov r4,#0xff1e
092B54  D8 24                 mov [r2+],[r4]
092B56  46 F0 3C 00           cmp r0,#0x3c
092B5A  FD E4                 jmpr cc_ULE,0x092b24
092B5C  A8 04                 mov r0,[r4]
092B5E  EA 20 F8 2C           jmpa cc_EQ,0x092cf8
092B62  F2 F2 1C FF           mov r2,0xff1c
092B66  F2 F0 60 C8           mov r0,0xc860
092B6A  01 01                 addb RL0,RH0
092B6C  06 F0 67 00           add r0,#0x67
092B70  57 F0 DA 00           xorb RL0,#0xda
092B74  43 F0 67 C8           cmpb RL0,0xc867
092B78  4A 88 F2 30           bmov r2,0x0,0xff10,0x3
092B7C  F2 F0 40 C8           mov r0,0xc840
092B80  01 01                 addb RL0,RH0
092B82  06 F0 4E 00           add r0,#0x4e
092B86  57 F0 DA 00           xorb RL0,#0xda
092B8A  43 F0 4E C8           cmpb RL0,0xc84e
092B8E  4A 88 F2 31           bmov r2,0x1,0xff10,0x3
092B92  F2 F0 50 C8           mov r0,0xc850
092B96  01 01                 addb RL0,RH0
092B98  06 F0 5C 00           add r0,#0x5c
092B9C  57 F0 DA 00           xorb RL0,#0xda
092BA0  43 F0 5C C8           cmpb RL0,0xc85c
092BA4  4A 88 F2 32           bmov r2,0x2,0xff10,0x3
092BA8  48 27                 cmp r2,#0x7
092BAA  4A 88 F2 33           bmov r2,0x3,0xff10,0x3
092BAE  F2 F0 40 C8           mov r0,0xc840
092BB2  42 F0 50 C8           cmp r0,0xc850
092BB6  4A 88 F2 36           bmov r2,0x6,0xff10,0x3
092BBA  F2 F0 60 C8           mov r0,0xc860
092BBE  42 F0 40 C8           cmp r0,0xc840
092BC2  4A 88 F2 34           bmov r2,0x4,0xff10,0x3
092BC6  42 F0 50 C8           cmp r0,0xc850
092BCA  4A 88 F2 35           bmov r2,0x5,0xff10,0x3
092BCE  46 F2 7F 00           cmp r2,#0x7f
092BD2  2D 39                 jmpr cc_EQ,0x092c46
092BD4  9A F2 0D 30           jnb r2,0x3,0x092bf2
092BD8  F0 42                 mov r4,r2
092BDA  66 F4 70 00           and r4,#0x70
092BDE  2D 31                 jmpr cc_EQ,0x092c42
092BE0  7F F2                 bset r2,0x7
092BE2  F2 F0 60 C8           mov r0,0xc860
092BE6  66 F4 30 00           and r4,#0x30
092BEA  2D 2D                 jmpr cc_EQ,0x092c46
092BEC  F2 F0 40 C8           mov r0,0xc840
092BF0  0D 2A                 jmpr cc_UC,0x092c46
092BF2  7F F2                 bset r2,0x7
092BF4  F0 42                 mov r4,r2
092BF6  66 F4 13 00           and r4,#0x13
092BFA  46 F4 13 00           cmp r4,#0x13
092BFE  2D 23                 jmpr cc_EQ,0x092c46
092C00  F0 42                 mov r4,r2
092C02  66 F4 25 00           and r4,#0x25
092C06  46 F4 25 00           cmp r4,#0x25
092C0A  2D 1D                 jmpr cc_EQ,0x092c46
092C0C  F0 42                 mov r4,r2
092C0E  F2 F0 40 C8           mov r0,0xc840
092C12  66 F4 46 00           and r4,#0x46
092C16  46 F4 46 00           cmp r4,#0x46
092C1A  2D 15                 jmpr cc_EQ,0x092c46
092C1C  7E F2                 bclr r2,0x7
092C1E  4A F2 F4 00           bmov r4,0x0,r2,0x0
092C22  7A F2 F4 10           bxor r4,0x0,r2,0x1
092C26  7A F2 F4 20           bxor r4,0x0,r2,0x2
092C2A  9A F4 0A 00           jnb r4,0x0,0x092c42
092C2E  8A F2 0A 10           jb r2,0x1,0x092c46
092C32  F2 F0 60 C8           mov r0,0xc860
092C36  8A F2 06 00           jb r2,0x0,0x092c46
092C3A  F2 F0 50 C8           mov r0,0xc850
092C3E  8A F2 02 20           jb r2,0x2,0x092c46
092C42  F2 F0 1E FF           mov r0,0xff1e
092C46  F6 F2 08 EB           mov 0xeb08,r2
092C4A  9A F2 23 70           jnb r2,0x7,0x092c94
092C4E  F0 42                 mov r4,r2
092C50  66 F4 70 00           and r4,#0x70
092C54  3A F2 F4 02           bmovn r4,0x2,r2,0x0
092C58  3A F2 F4 11           bmovn r4,0x1,r2,0x1
092C5C  3A F2 F4 20           bmovn r4,0x0,r2,0x2
092C60  F0 24                 mov r2,r4
092C62  7C 42                 shr r2,0x4
092C64  70 42                 or r4,r2
092C66  F7 F8 AF CA           movb 0xcaaf,RL4
092C6A  E6 F2 67 C8           mov r2,#0xc867
092C6E  8A F4 06 20           jb r4,0x2,0x092c7e
092C72  E6 F2 4E C8           mov r2,#0xc84e
092C76  8A F4 02 10           jb r4,0x1,0x092c7e
092C7A  E6 F2 5C C8           mov r2,#0xc85c
092C7E  F0 42                 mov r4,r2
092C80  26 F4 00 C8           sub r4,#0xc800
092C84  F0 20                 mov r2,r0
092C86  01 01                 addb RL0,RH0
092C88  00 04                 add r0,r4
092C8A  57 F0 DA 00           xorb RL0,#0xda
092C8E  F7 F0 C1 CA           movb 0xcac1,RL0
092C92  F0 02                 mov r0,r2
092C94  F2 F2 32 C8           mov r2,0xc832
092C98  46 F2 D0 D0           cmp r2,#0xd0d0
092C9C  3D 04                 jmpr cc_NE,0x092ca6
092C9E  F2 F2 08 14           mov r2,0x1408
092CA2  D4 02 00 00           mov r0,[r2+#0x0]
092CA6  F6 F0 0A EB           mov 0xeb0a,r0
092CAA  42 F0 1E FF           cmp r0,0xff1e
092CAE  4A 88 79 35           bmov 0xfdf2,0x5,0xff10,0x3
092CB2  6D 19                 jmpr cc_N,0x092ce6
092CB4  E6 F2 92 CA           mov r2,#0xca92
092CB8  48 0E                 cmp r0,[r2+]
092CBA  2D 06                 jmpr cc_EQ,0x092cc8
092CBC  46 F2 A8 CA           cmp r2,#0xcaa8
092CC0  8D FB                 jmpr cc_C,0x092cb8
092CC2  E6 F2 98 CA           mov r2,#0xca98
092CC6  5F 79                 bset 0xfdf2,0x5
092CC8  26 F2 94 CA           sub r2,#0xca94
092CCC  F0 02                 mov r0,r2
092CCE  7C 02                 shr r2,0x0
092CD0  00 02                 add r0,r2
092CD2  06 F0 34 00           add r0,#0x34
092CD6  F6 F0 00 FE           mov 0xfe00,r0
092CDA  08 01                 add r0,#0x1
092CDC  F6 F0 02 FE           mov 0xfe02,r0
092CE0  08 01                 add r0,#0x1
092CE2  F6 F0 04 FE           mov 0xfe04,r0
092CE6  9A 79 05 50           jnb 0xfdf2,0x5,0x092cf4
092CEA  E1 20                 movb RL0,0x2
092CEC  05 F0 C0 CA           addb 0xcac0,RL0
092CF0  EA 60 40 2A           jmpa cc_N,0x092a40
092CF4  9A 79 01 30           jnb 0xfdf2,0x3,0x092cfa
092CF8  0D 16                 jmpr cc_UC,0x092d26
092CFA  E6 F2 3C C8           mov r2,#0xc83c
092CFE  A9 02                 movb RL0,[r2]
092D00  F7 F0 0E EB           movb 0xeb0e,RL0
092D04  67 F0 0F 00           andb RL0,#0xf
092D08  F1 A0                 movb RL5,RL0
092D0A  5C 40                 shl r0,0x4
092D0C  21 0A                 subb RL0,RL5
092D0E  E7 F1 D0 00           movb RH0,#0xd0
092D12  21 10                 subb RH0,RL0
092D14  A9 02                 movb RL0,[r2]
092D16  41 10                 cmpb RH0,RL0
092D18  2D 17                 jmpr cc_EQ,0x092d48
092D1A  9F 79                 bset 0xfdf2,0x9
092D1C  E1 20                 movb RL0,0x2
092D1E  05 F0 C0 CA           addb 0xcac0,RL0
092D22  EA 60 40 2A           jmpa cc_N,0x092a40
092D26  E6 F2 3C C8           mov r2,#0xc83c
092D2A  E0 04                 mov r4,0x0
092D2C  02 F4 02 10           add r4,0x1002
092D30  06 F4 09 00           add r4,#0x9
092D34  F2 F0 1C FF           mov r0,0xff1c
092D38  A9 14                 movb RH0,[r4]
092D3A  2D 01                 jmpr cc_EQ,0x092d3e
092D3C  79 01                 orb RL0,#0x1
092D3E  08 44                 add r4,#0x4
092D40  A9 14                 movb RH0,[r4]
092D42  2D 01                 jmpr cc_EQ,0x092d46
092D44  79 02                 orb RL0,#0x2
092D46  B9 02                 movb [r2],RL0
092D48  F2 F2 1C FF           mov r2,0xff1c
092D4C  F2 F4 04 10           mov r4,0x1004
092D50  F2 F0 44 C8           mov r0,0xc844
092D54  01 01                 addb RL0,RH0
092D56  06 F0 5D 00           add r0,#0x5d
092D5A  57 F0 DA 00           xorb RL0,#0xda
092D5E  43 F0 5D C8           cmpb RL0,0xc85d
092D62  4A 88 F2 30           bmov r2,0x0,0xff10,0x3
092D66  3D 05                 jmpr cc_NE,0x092d72
092D68  8F 79                 bset 0xfdf2,0x8
092D6A  D4 04 04 00           mov r0,[r4+#0x4]
092D6E  F6 F0 44 C8           mov 0xc844,r0
092D72  F2 F0 46 C8           mov r0,0xc846
092D76  01 01                 addb RL0,RH0
092D78  06 F0 5E 00           add r0,#0x5e
092D7C  57 F0 DA 00           xorb RL0,#0xda
092D80  43 F0 5E C8           cmpb RL0,0xc85e
092D84  4A 88 F2 31           bmov r2,0x1,0xff10,0x3
092D88  3D 07                 jmpr cc_NE,0x092d98
092D8A  8F 79                 bset 0xfdf2,0x8
092D8C  D4 04 06 00           mov r0,[r4+#0x6]
092D90  26 F0 10 27           sub r0,#0x2710
092D94  F6 F0 46 C8           mov 0xc846,r0
092D98  F2 F0 48 C8           mov r0,0xc848
092D9C  01 01                 addb RL0,RH0
092D9E  06 F0 5F 00           add r0,#0x5f
092DA2  57 F0 DA 00           xorb RL0,#0xda
092DA6  43 F0 5F C8           cmpb RL0,0xc85f
092DAA  4A 88 F2 32           bmov r2,0x2,0xff10,0x3
092DAE  3D 05                 jmpr cc_NE,0x092dba
092DB0  8F 79                 bset 0xfdf2,0x8
092DB2  D4 04 08 00           mov r0,[r4+#0x8]
092DB6  F6 F0 48 C8           mov 0xc848,r0
092DBA  F2 F0 4A C8           mov r0,0xc84a
092DBE  01 01                 addb RL0,RH0
092DC0  06 F0 64 00           add r0,#0x64
092DC4  57 F0 DA 00           xorb RL0,#0xda
092DC8  43 F0 64 C8           cmpb RL0,0xc864
092DCC  4A 88 F2 33           bmov r2,0x3,0xff10,0x3
092DD0  3D 05                 jmpr cc_NE,0x092ddc
092DD2  8F 79                 bset 0xfdf2,0x8
092DD4  D4 04 0A 00           mov r0,[r4+#0xa]
092DD8  F6 F0 4A C8           mov 0xc84a,r0
092DDC  F2 F0 4C C8           mov r0,0xc84c
092DE0  01 01                 addb RL0,RH0
092DE2  06 F0 65 00           add r0,#0x65
092DE6  57 F0 DA 00           xorb RL0,#0xda
092DEA  43 F0 65 C8           cmpb RL0,0xc865
092DEE  4A 88 F2 34           bmov r2,0x4,0xff10,0x3
092DF2  3D 05                 jmpr cc_NE,0x092dfe
092DF4  8F 79                 bset 0xfdf2,0x8
092DF6  D4 04 0C 00           mov r0,[r4+#0xc]
092DFA  F6 F0 4C C8           mov 0xc84c,r0
092DFE  F2 F0 C8 C8           mov r0,0xc8c8
092E02  01 01                 addb RL0,RH0
092E04  06 F0 C7 00           add r0,#0xc7
092E08  57 F0 DA 00           xorb RL0,#0xda
092E0C  43 F0 C7 C8           cmpb RL0,0xc8c7
092E10  4A 88 F2 35           bmov r2,0x5,0xff10,0x3
092E14  3D 05                 jmpr cc_NE,0x092e20
092E16  8F 79                 bset 0xfdf2,0x8
092E18  D4 04 10 00           mov r0,[r4+#0x10]
092E1C  F6 F0 C8 C8           mov 0xc8c8,r0
092E20  F2 F0 62 C8           mov r0,0xc862
092E24  01 01                 addb RL0,RH0
092E26  06 F0 66 00           add r0,#0x66
092E2A  57 F0 DA 00           xorb RL0,#0xda
092E2E  43 F0 66 C8           cmpb RL0,0xc866
092E32  4A 88 F2 36           bmov r2,0x6,0xff10,0x3
092E36  3D 05                 jmpr cc_NE,0x092e42
092E38  8F 79                 bset 0xfdf2,0x8
092E3A  D4 04 0E 00           mov r0,[r4+#0xe]
092E3E  F6 F0 62 C8           mov 0xc862,r0
092E42  C2 F0 68 C8           movbz r0,0xc868
092E46  06 F0 69 00           add r0,#0x69
092E4A  57 F0 DA 00           xorb RL0,#0xda
092E4E  43 F0 69 C8           cmpb RL0,0xc869
092E52  4A 88 F2 37           bmov r2,0x7,0xff10,0x3
092E56  3D 05                 jmpr cc_NE,0x092e62
092E58  8F 79                 bset 0xfdf2,0x8
092E5A  F4 04 12 00           movb RL0,[r4+#0x12]
092E5E  F7 F0 68 C8           movb 0xc868,RL0
092E62  F6 F2 0C EB           mov 0xeb0c,r2
092E66  9A 79 05 80           jnb 0xfdf2,0x8,0x092e74
092E6A  E1 20                 movb RL0,0x2
092E6C  05 F0 C0 CA           addb 0xcac0,RL0
092E70  EA 60 40 2A           jmpa cc_N,0x092a40
092E74  4A 79 F0 3F           bmov r0,0xf,0xfdf2,0x3
092E78  E6 F4 D0 D0           mov r4,#0xd0d0
092E7C  42 F4 32 C8           cmp r4,0xc832
092E80  3A 88 F4 3F           bmovn r4,0xf,0xff10,0x3
092E84  F3 F8 4F C8           movb RL4,0xc84f
092E88  F2 02 CE CA           mov 0xfe04,0xcace
092E8C  CB 00                 ret


; ===== function task00_init @ 092e8e =====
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
093020  F4 01 02 00           movb RL0,[r1+#0x2]
093024  F7 F0 9C C3           movb 0xc39c,RL0
093028  D2 F0 9C C3           movbs r0,0xc39c
09302C  F7 F0 11 C0           movb 0xc011,RL0
093030  F4 01 04 00           movb RL0,[r1+#0x4]
093034  F7 F0 9E C3           movb 0xc39e,RL0
093038  D2 F0 9E C3           movbs r0,0xc39e
09303C  F7 F0 35 C3           movb 0xc335,RL0
093040  F4 01 05 00           movb RL0,[r1+#0x5]
093044  F7 F0 9B C3           movb 0xc39b,RL0
093048  D2 F0 9B C3           movbs r0,0xc39b
09304C  F7 F0 34 C3           movb 0xc334,RL0
093050  F4 01 08 00           movb RL0,[r1+#0x8]
093054  F7 F0 99 C3           movb 0xc399,RL0
093058  D2 F0 99 C3           movbs r0,0xc399
09305C  F7 F0 37 C3           movb 0xc337,RL0
093060  F4 01 03 00           movb RL0,[r1+#0x3]
093064  F7 F0 97 C3           movb 0xc397,RL0
093068  D2 F0 97 C3           movbs r0,0xc397
09306C  F7 F0 38 C3           movb 0xc338,RL0
093070  F4 01 07 00           movb RL0,[r1+#0x7]
093074  F7 F0 98 C3           movb 0xc398,RL0
093078  D2 F0 98 C3           movbs r0,0xc398
09307C  F7 F0 39 C3           movb 0xc339,RL0
093080  F4 01 12 00           movb RL0,[r1+#0x12]
093084  F7 F0 A2 C3           movb 0xc3a2,RL0
093088  D2 F0 A2 C3           movbs r0,0xc3a2
09308C  F7 F0 3A C3           movb 0xc33a,RL0
093090  D2 F0 40 C3           movbs r0,0xc340
093094  F7 F0 A4 C3           movb 0xc3a4,RL0
093098  F4 01 06 00           movb RL0,[r1+#0x6]
09309C  F7 F0 A4 C3           movb 0xc3a4,RL0
0930A0  D2 F0 A4 C3           movbs r0,0xc3a4
0930A4  F7 F0 40 C3           movb 0xc340,RL0
0930A8  F4 01 0A 00           movb RL0,[r1+#0xa]
0930AC  F7 F0 9F C3           movb 0xc39f,RL0
0930B0  D2 F0 9F C3           movbs r0,0xc39f
0930B4  F7 F0 3D C3           movb 0xc33d,RL0
0930B8  F4 01 0B 00           movb RL0,[r1+#0xb]
0930BC  F7 F0 A0 C3           movb 0xc3a0,RL0
0930C0  D2 F0 A0 C3           movbs r0,0xc3a0
0930C4  F7 F0 3C C3           movb 0xc33c,RL0
0930C8  F4 01 0C 00           movb RL0,[r1+#0xc]
0930CC  F7 F0 A1 C3           movb 0xc3a1,RL0
0930D0  D2 F0 A1 C3           movbs r0,0xc3a1
0930D4  F7 F0 42 C3           movb 0xc342,RL0
0930D8  F2 F0 44 C8           mov r0,0xc844
0930DC  F6 F0 6E C3           mov 0xc36e,r0
0930E0  F2 F0 6E C3           mov r0,0xc36e
0930E4  F6 F0 BA C1           mov 0xc1ba,r0
0930E8  F2 F0 46 C8           mov r0,0xc846
0930EC  06 F0 10 27           add r0,#0x2710
0930F0  F6 F0 68 C3           mov 0xc368,r0
0930F4  F2 F0 68 C3           mov r0,0xc368
0930F8  F6 F0 BE C1           mov 0xc1be,r0
0930FC  F2 F0 48 C8           mov r0,0xc848
093100  F6 F0 6A C3           mov 0xc36a,r0
093104  F2 F0 6A C3           mov r0,0xc36a
093108  F6 F0 C0 C1           mov 0xc1c0,r0
09310C  F2 F0 4A C8           mov r0,0xc84a
093110  F6 F0 6C C3           mov 0xc36c,r0
093114  F2 F0 6C C3           mov r0,0xc36c
093118  F6 F0 C2 C1           mov 0xc1c2,r0
09311C  F2 F0 4C C8           mov r0,0xc84c
093120  F6 F0 66 C3           mov 0xc366,r0
093124  F2 F0 66 C3           mov r0,0xc366
093128  F6 F0 BC C1           mov 0xc1bc,r0
09312C  F2 F0 62 C8           mov r0,0xc862
093130  F6 F0 70 C3           mov 0xc370,r0
093134  F2 F0 70 C3           mov r0,0xc370
093138  F6 F0 D4 C1           mov 0xc1d4,r0
09313C  C2 F0 68 C8           movbz r0,0xc868
093140  E6 F1 64 00           mov r1,#0x64
093144  1B 01                 mulu r0,r1
093146  F2 F0 0E FE           mov r0,0xfe0e
09314A  F6 F0 74 C3           mov 0xc374,r0
09314E  F2 F0 74 C3           mov r0,0xc374
093152  F6 F0 E0 C0           mov 0xc0e0,r0
093156  F2 F0 6A C8           mov r0,0xc86a
09315A  F6 F0 E2 CA           mov 0xcae2,r0
09315E  F2 F0 6C C8           mov r0,0xc86c
093162  F6 F0 E4 CA           mov 0xcae4,r0
093166  E6 F1 E2 CA           mov r1,#0xcae2
09316A  E0 42                 mov r2,0x4
09316C  E6 F4 6E C8           mov r4,#0xc86e
093170  DA 09 B8 00           calls 0x0900b8
093174  43 F8 6E C8           cmpb RL4,0xc86e
093178  2D 11                 jmpr cc_EQ,0x09319c
09317A  2F F0                 bset r0,0x2
09317C  4A 05 F0 B0           bmov r0,0x0,0xfd0a,0xb
093180  E6 F3 48 00           mov r3,#0x48
093184  F2 F1 CE 14           mov r1,0x14ce
093188  E6 F2 F7 0B           mov r2,#0xbf7
09318C  DA 09 12 6A           calls 0x096a12
093190  4A F0 05 0B           bmov 0xfd0a,0xb,r0,0x0
093194  F6 8E E2 CA           mov 0xcae2,0xff1c
093198  F6 8E E4 CA           mov 0xcae4,0xff1c
09319C  F2 F0 E2 CA           mov r0,0xcae2
0931A0  F6 F0 90 C3           mov 0xc390,r0
0931A4  F2 F0 90 C3           mov r0,0xc390
0931A8  F6 F0 58 C2           mov 0xc258,r0
0931AC  F2 F0 E4 CA           mov r0,0xcae4
0931B0  F6 F0 92 C3           mov 0xc392,r0
0931B4  F2 F0 92 C3           mov r0,0xc392
0931B8  F6 F0 5A C2           mov 0xc25a,r0
0931BC  E1 32                 movb RL1,0x3
0931BE  F2 F0 92 C3           mov r0,0xc392
0931C2  68 04                 and r0,#0x4
0931C4  3D 09                 jmpr cc_NE,0x0931d8
0931C6  E1 42                 movb RL1,0x4
0931C8  F2 F0 92 C3           mov r0,0xc392
0931CC  68 02                 and r0,#0x2
0931CE  3D 04                 jmpr cc_NE,0x0931d8
0931D0  F2 F0 00 10           mov r0,0x1000
0931D4  F4 20 06 00           movb RL1,[r0+#0x6]
0931D8  F7 F2 A7 C3           movb 0xc3a7,RL1
0931DC  D2 F0 A7 C3           movbs r0,0xc3a7
0931E0  F7 F0 50 C3           movb 0xc350,RL0
0931E4  C2 F1 9B C9           movbz r1,0xc99b
0931E8  68 17                 and r1,#0x7
0931EA  F0 31                 mov r3,r1
0931EC  81 10                 neg r1
0931EE  F4 21 9A C9           movb RL1,[r1+#0xc99a]
0931F2  E6 F0 00 CA           mov r0,#0xca00
0931F6  E6 F2 2E 00           mov r2,#0x2e
0931FA  68 11                 and r1,#0x1
0931FC  2D 01                 jmpr cc_EQ,0x093200
0931FE  F0 12                 mov r1,r2
093200  06 F1 9C C9           add r1,#0xc99c
093204  DA 00 12 2D           calls 0x002d12
093208  68 33                 and r3,#0x3
09320A  06 F3 00 CA           add r3,#0xca00
09320E  E6 F2 14 C0           mov r2,#0xc014
093212  D9 23                 movb [r2+],[r3]
093214  08 31                 add r3,#0x1
093216  D9 23                 movb [r2+],[r3]
093218  08 31                 add r3,#0x1
09321A  D9 23                 movb [r2+],[r3]
09321C  A4 02 1C FF           movb [r2],0xff1c
093220  E6 F1 14 C0           mov r1,#0xc014
093224  E6 F0 E8 C0           mov r0,#0xc0e8
093228  E8 01                 mov [r0],[r1+]
09322A  08 02                 add r0,#0x2
09322C  C8 01                 mov [r0],[r1]
09322E  F2 F0 C8 C8           mov r0,0xc8c8
093232  F6 F0 B4 C5           mov 0xc5b4,r0
093236  F2 F0 B4 C5           mov r0,0xc5b4
09323A  F6 F0 D6 C1           mov 0xc1d6,r0
09323E  E6 F3 2A CA           mov r3,#0xca2a
093242  A9 63                 movb RL3,[r3]
093244  F1 76                 movb RH3,RL3
093246  67 F6 0F 00           andb RL3,#0xf
09324A  F7 F6 B6 C5           movb 0xc5b6,RL3
09324E  7C 43                 shr r3,0x4
093250  F7 F7 BC C5           movb 0xc5bc,RH3
093254  F2 F0 B6 C5           mov r0,0xc5b6
093258  F6 F0 2A C5           mov 0xc52a,r0
09325C  D2 F0 BC C5           movbs r0,0xc5bc
093260  F7 F0 97 C5           movb 0xc597,RL0
093264  E6 F3 06 CA           mov r3,#0xca06
093268  94 03 54 C3           mov 0xc354,[r3]
09326C  F2 F0 54 C3           mov r0,0xc354
093270  F6 F0 DC C1           mov 0xc1dc,r0
093274  E6 F3 14 CA           mov r3,#0xca14
093278  B4 03 94 C3           movb 0xc394,[r3]
09327C  F2 F1 AE 13           mov r1,0x13ae
093280  F4 01 00 00           movb RL0,[r1+#0x0]
093284  47 F0 69 00           cmpb RL0,#0x69
093288  2D 3A                 jmpr cc_EQ,0x0932fe
09328A  F2 F1 00 10           mov r1,0x1000
09328E  F4 01 1A 00           movb RL0,[r1+#0x1a]
093292  67 F0 40 00           andb RL0,#0x40
093296  2D 33                 jmpr cc_EQ,0x0932fe
093298  F3 F0 94 C3           movb RL0,0xc394
09329C  67 F0 7F 00           andb RL0,#0x7f
0932A0  47 F0 73 00           cmpb RL0,#0x73
0932A4  2D 03                 jmpr cc_EQ,0x0932ac
0932A6  47 F0 33 00           cmpb RL0,#0x33
0932AA  3D 29                 jmpr cc_NE,0x0932fe
0932AC  E6 FA 2E C9           mov r10,#0xc92e
0932B0  E0 2B                 mov r11,0x2
0932B2  E6 FC 55 00           mov r12,#0x55
0932B6  CA 00 48 36           calla cc_UC,0x093648
0932BA  48 A0                 cmp r10,#0x0
0932BC  2D 1C                 jmpr cc_EQ,0x0932f6
0932BE  E6 FA 31 C9           mov r10,#0xc931
0932C2  E0 EB                 mov r11,0xe
0932C4  E6 FC BA 00           mov r12,#0xba
0932C8  CA 00 48 36           calla cc_UC,0x093648
0932CC  48 A0                 cmp r10,#0x0
0932CE  2D 13                 jmpr cc_EQ,0x0932f6
0932D0  E6 FA 40 C9           mov r10,#0xc940
0932D4  E6 FB 11 00           mov r11,#0x11
0932D8  E6 FC AE 00           mov r12,#0xae
0932DC  CA 00 48 36           calla cc_UC,0x093648
0932E0  48 A0                 cmp r10,#0x0
0932E2  2D 09                 jmpr cc_EQ,0x0932f6
0932E4  E6 FA 52 C9           mov r10,#0xc952
0932E8  E0 3B                 mov r11,0x3
0932EA  E6 FC A5 00           mov r12,#0xa5
0932EE  CA 00 48 36           calla cc_UC,0x093648
0932F2  48 A0                 cmp r10,#0x0
0932F4  3D 04                 jmpr cc_NE,0x0932fe
0932F6  E6 F0 53 00           mov r0,#0x53
0932FA  F7 F0 94 C3           movb 0xc394,RL0
0932FE  D2 F0 94 C3           movbs r0,0xc394
093302  F7 F0 FC C2           movb 0xc2fc,RL0
093306  E6 F3 0E CA           mov r3,#0xca0e
09330A  94 03 52 C3           mov 0xc352,[r3]
09330E  F2 F0 52 C3           mov r0,0xc352
093312  F6 F0 3E C1           mov 0xc13e,r0
093316  E6 F3 12 CA           mov r3,#0xca12
09331A  94 03 5A C3           mov 0xc35a,[r3]
09331E  F2 F0 5A C3           mov r0,0xc35a
093322  F6 F0 DE C1           mov 0xc1de,r0
093326  E6 F3 10 CA           mov r3,#0xca10
09332A  94 03 72 C3           mov 0xc372,[r3]
09332E  F2 F0 72 C3           mov r0,0xc372
093332  F6 F0 CC C1           mov 0xc1cc,r0
093336  E6 F3 15 CA           mov r3,#0xca15
09333A  B4 03 9A C3           movb 0xc39a,[r3]
09333E  D2 F0 9A C3           movbs r0,0xc39a
093342  F7 F0 41 C3           movb 0xc341,RL0
093346  E6 F3 16 CA           mov r3,#0xca16
09334A  94 03 78 C3           mov 0xc378,[r3]
09334E  F2 F0 78 C3           mov r0,0xc378
093352  F6 F0 8E C1           mov 0xc18e,r0
093356  E6 F3 18 CA           mov r3,#0xca18
09335A  94 03 7A C3           mov 0xc37a,[r3]
09335E  08 32                 add r3,#0x2
093360  B4 03 7C C3           movb 0xc37c,[r3]
093364  E6 F1 7A C3           mov r1,#0xc37a
093368  E6 F0 90 C1           mov r0,#0xc190
09336C  E8 01                 mov [r0],[r1+]
09336E  08 02                 add r0,#0x2
093370  C8 01                 mov [r0],[r1]
093372  E6 F3 1C CA           mov r3,#0xca1c
093376  94 03 76 C3           mov 0xc376,[r3]
09337A  F2 F0 76 C3           mov r0,0xc376
09337E  F6 F0 8C C1           mov 0xc18c,r0
093382  E6 F3 1B CA           mov r3,#0xca1b
093386  B4 03 A3 C3           movb 0xc3a3,[r3]
09338A  D2 F0 A3 C3           movbs r0,0xc3a3
09338E  F7 F0 12 C3           movb 0xc312,RL0
093392  E6 F3 1E CA           mov r3,#0xca1e
093396  94 03 7E C3           mov 0xc37e,[r3]
09339A  F2 F0 7E C3           mov r0,0xc37e
09339E  F6 F0 3A C0           mov 0xc03a,r0
0933A2  E6 F3 20 CA           mov r3,#0xca20
0933A6  94 03 80 C3           mov 0xc380,[r3]
0933AA  F2 F0 80 C3           mov r0,0xc380
0933AE  F6 F0 E6 C1           mov 0xc1e6,r0
0933B2  E6 F3 22 CA           mov r3,#0xca22
0933B6  A9 63                 movb RL3,[r3]
0933B8  C5 F6 82 C3           movbz 0xc382,RL3
0933BC  F2 F0 82 C3           mov r0,0xc382
0933C0  F6 F0 E8 C1           mov 0xc1e8,r0
0933C4  E6 F3 23 CA           mov r3,#0xca23
0933C8  B4 03 18 C0           movb 0xc018,[r3]
0933CC  08 31                 add r3,#0x1
0933CE  B4 03 19 C0           movb 0xc019,[r3]
0933D2  08 31                 add r3,#0x1
0933D4  B4 03 1A C0           movb 0xc01a,[r3]
0933D8  08 31                 add r3,#0x1
0933DA  B4 03 1B C0           movb 0xc01b,[r3]
0933DE  E6 F1 18 C0           mov r1,#0xc018
0933E2  E6 F0 C8 C1           mov r0,#0xc1c8
0933E6  E8 01                 mov [r0],[r1+]
0933E8  08 02                 add r0,#0x2
0933EA  C8 01                 mov [r0],[r1]
0933EC  E6 F3 08 CA           mov r3,#0xca08
0933F0  94 03 5C C3           mov 0xc35c,[r3]
0933F4  08 32                 add r3,#0x2
0933F6  94 03 5E C3           mov 0xc35e,[r3]
0933FA  E6 F1 5C C3           mov r1,#0xc35c
0933FE  E6 F0 54 C2           mov r0,#0xc254
093402  E8 01                 mov [r0],[r1+]
093404  08 02                 add r0,#0x2
093406  C8 01                 mov [r0],[r1]
093408  E1 16                 movb RL3,0x1
09340A  F7 F6 95 C3           movb 0xc395,RL3
09340E  D2 F0 95 C3           movbs r0,0xc395
093412  F7 F0 3F C3           movb 0xc33f,RL0
093416  E0 00                 mov r0,0x0
093418  F6 F0 62 C3           mov 0xc362,r0
09341C  E6 F0 38 CA           mov r0,#0xca38
093420  F0 30                 mov r3,r0
093422  F6 F0 60 C3           mov 0xc360,r0
093426  E6 F1 CA C8           mov r1,#0xc8ca
09342A  E6 F2 5A 00           mov r2,#0x5a
09342E  DA 00 12 2D           calls 0x002d12
093432  A9 43                 movb RL2,[r3]
093434  C0 41                 movbz r1,RL2
093436  B1 40                 cplb RL2
093438  67 F4 0F 00           andb RL2,#0xf
09343C  7C 41                 shr r1,0x4
09343E  B9 23                 movb [r3],RL1
093440  51 42                 xorb RL2,RL1
093442  2D 02                 jmpr cc_EQ,0x093448
093444  A4 03 1E FF           movb [r3],0xff1e
093448  F2 F0 60 C3           mov r0,0xc360
09344C  F6 F0 CE C1           mov 0xc1ce,r0
093450  F2 F0 62 C3           mov r0,0xc362
093454  F6 F0 D0 C1           mov 0xc1d0,r0
093458  4A 79 F0 32           bmov r0,0x2,0xfdf2,0x3
09345C  4A 05 F0 40           bmov r0,0x0,0xfd0a,0x4
093460  E6 F3 40 00           mov r3,#0x40
093464  F2 F1 C4 14           mov r1,0x14c4
093468  E6 F2 EF 0A           mov r2,#0xaef
09346C  DA 09 12 6A           calls 0x096a12
093470  4A F0 05 04           bmov 0xfd0a,0x4,r0,0x0
093474  4A 79 F0 52           bmov r0,0x2,0xfdf2,0x5
093478  4A 05 F0 A0           bmov r0,0x0,0xfd0a,0xa
09347C  E6 F3 46 00           mov r3,#0x46
093480  F2 F1 CC 14           mov r1,0x14cc
093484  E6 F2 FB 0B           mov r2,#0xbfb
093488  DA 09 12 6A           calls 0x096a12
09348C  4A F0 05 0A           bmov 0xfd0a,0xa,r0,0x0
093490  2E F0                 bclr r0,0x2
093492  4A 05 F0 10           bmov r0,0x0,0xfd0a,0x1
093496  E6 F3 42 00           mov r3,#0x42
09349A  F2 F1 C6 14           mov r1,0x14c6
09349E  E6 F2 FD 0A           mov r2,#0xafd
0934A2  DA 09 12 6A           calls 0x096a12
0934A6  4A F0 05 01           bmov 0xfd0a,0x1,r0,0x0
0934AA  4A 79 F0 92           bmov r0,0x2,0xfdf2,0x9
0934AE  4A 05 F0 B0           bmov r0,0x0,0xfd0a,0xb
0934B2  E6 F3 48 00           mov r3,#0x48
0934B6  F2 F1 CE 14           mov r1,0x14ce
0934BA  E6 F2 F7 0B           mov r2,#0xbf7
0934BE  DA 09 12 6A           calls 0x096a12
0934C2  4A F0 05 0B           bmov 0xfd0a,0xb,r0,0x0
0934C6  5E 79                 bclr 0xfdf2,0x5
0934C8  6E 79                 bclr 0xfdf2,0x6
0934CA  7E 79                 bclr 0xfdf2,0x7
0934CC  8F 79                 bset 0xfdf2,0x8
0934CE  E6 F0 00 C8           mov r0,#0xc800
0934D2  F6 F0 56 C3           mov 0xc356,r0
0934D6  F2 F0 56 C3           mov r0,0xc356
0934DA  F6 F0 DA C1           mov 0xc1da,r0
0934DE  E6 F0 92 CA           mov r0,#0xca92
0934E2  F6 F0 84 C3           mov 0xc384,r0
0934E6  F2 F0 84 C3           mov r0,0xc384
0934EA  F6 F0 D8 C1           mov 0xc1d8,r0
0934EE  F3 F0 C4 CA           movb RL0,0xcac4
0934F2  F7 F0 A5 C3           movb 0xc3a5,RL0
0934F6  D2 F0 A5 C3           movbs r0,0xc3a5
0934FA  F7 F0 00 C3           movb 0xc300,RL0
0934FE  C2 F0 90 C9           movbz r0,0xc990
093502  F7 F0 E0 CA           movb 0xcae0,RL0
093506  67 F0 0F 00           andb RL0,#0xf
09350A  C0 01                 movbz r1,RL0
09350C  2D 0A                 jmpr cc_EQ,0x093522
09350E  E0 A1                 mov r1,0xa
093510  29 01                 subb RL0,#0x1
093512  2D 02                 jmpr cc_EQ,0x093518
093514  00 11                 add r1,r1
093516  0D FC                 jmpr cc_UC,0x093510
093518  46 F1 FF 00           cmp r1,#0xff
09351C  FD 02                 jmpr cc_ULE,0x093522
09351E  C2 F1 1E FF           movbz r1,0xff1e
093522  F6 F1 8E C3           mov 0xc38e,r1
093526  F7 F2 E1 CA           movb 0xcae1,RL1
09352A  F2 F0 8E C3           mov r0,0xc38e
09352E  F6 F0 4A C1           mov 0xc14a,r0
093532  F7 8E 13 C0           movb 0xc013,0xff1c
093536  F2 07 70 F6           mov 0xfe0e,0xf670
09353A  46 07 00 00           cmp 0xfe0e,#0x0
09353E  3D 0B                 jmpr cc_NE,0x093556
093540  F3 F0 4F C8           movb RL0,0xc84f
093544  47 F0 D1 00           cmpb RL0,#0xd1
093548  3D 06                 jmpr cc_NE,0x093556
09354A  E6 F0 17 00           mov r0,#0x17
09354E  02 F0 02 10           add r0,0x1002
093552  B4 00 13 C0           movb 0xc013,[r0]
093556  D2 F0 13 C0           movbs r0,0xc013
09355A  F7 F0 0A C3           movb 0xc30a,RL0
09355E  9E 79                 bclr 0xfdf2,0x9
093560  E6 F0 B6 CA           mov r0,#0xcab6
093564  E6 F1 F8 C9           mov r1,#0xc9f8
093568  E0 72                 mov r2,0x7
09356A  DA 00 12 2D           calls 0x002d12
09356E  E6 F1 92 C8           mov r1,#0xc892
093572  F0 01                 mov r0,r1
093574  E6 F2 15 00           mov r2,#0x15
093578  DA 08 A8 7F           calls 0x087fa8
09357C  E6 F2 15 00           mov r2,#0x15
093580  5C 12                 shl r2,0x1
093582  00 02                 add r0,r2
093584  A8 20                 mov r2,[r0]
093586  40 24                 cmp r2,r4
093588  3D 03                 jmpr cc_NE,0x093590
09358A  F7 8E BE C5           movb 0xc5be,0xff1c
09358E  0D 02                 jmpr cc_UC,0x093594
093590  F7 8F BE C5           movb 0xc5be,0xff1e
093594  D2 F0 BE C5           movbs r0,0xc5be
093598  F7 F0 B1 C5           movb 0xc5b1,RL0
09359C  F7 8E BF C5           movb 0xc5bf,0xff1c
0935A0  D2 F0 BF C5           movbs r0,0xc5bf
0935A4  F7 F0 B2 C5           movb 0xc5b2,RL0
0935A8  F7 8E C0 C5           movb 0xc5c0,0xff1c
0935AC  D2 F0 C0 C5           movbs r0,0xc5c0
0935B0  F7 F0 B3 C5           movb 0xc5b3,RL0
0935B4  E6 F0 BE C8           mov r0,#0xc8be
0935B8  94 00 BA C5           mov 0xc5ba,[r0]
0935BC  F2 F0 BA C5           mov r0,0xc5ba
0935C0  F6 F0 7C C5           mov 0xc57c,r0
0935C4  E6 D7 00 FC           mov 0xffae,#0xfc00
0935C8  A7 58 A7 A7           srvwdt
0935CC  F2 F0 00 FE           mov r0,0xfe00
0935D0  08 02                 add r0,#0x2
0935D2  F6 F0 04 FE           mov 0xfe04,r0
0935D6  E6 F0 92 C8           mov r0,#0xc892
0935DA  F6 F0 B8 C5           mov 0xc5b8,r0
0935DE  F2 F0 B8 C5           mov r0,0xc5b8
0935E2  F6 F0 84 C5           mov 0xc584,r0
0935E6  DB 00                 rets


; ===== function task82_main @ 0936a0 =====
0936A0  C6 4B 70 00           scxt 0xfe96,#0x70
0936A4  F6 4B E0 DB           mov 0xdbe0,0xfe96
0936A8  4A 88 88 B6           bmov 0xff10,0x6,0xff10,0xb
0936AC  BE 88                 bclr 0xff10,0xb
0936AE  CC 00                 nop
0936B0  F2 F1 D4 DF           mov r1,0xdfd4
0936B4  F2 F0 D4 DF           mov r0,0xdfd4
0936B8  41 13                 cmpb RH0,RH1
0936BA  2D 02                 jmpr cc_EQ,0x0936c0
0936BC  F2 F0 D4 DF           mov r0,0xdfd4
0936C0  4A 88 88 6B           bmov 0xff10,0xb,0xff10,0x6
0936C4  CC 00                 nop
0936C6  F7 F0 2A F9           movb 0xf92a,RL0
0936CA  F7 F1 2B F9           movb 0xf92b,RH0
0936CE  2E F0                 bclr r0,0x2
0936D0  C6 88 00 60           scxt 0xff10,#0x6000
0936D4  CC 00                 nop
0936D6  F2 07 68 F6           mov 0xfe0e,0xf668
0936DA  22 07 48 FE           sub 0xfe0e,0xfe48
0936DE  9A B4 02 70           jnb 0xff68,0x7,0x0936e6
0936E2  F2 07 68 F6           mov 0xfe0e,0xf668
0936E6  BF 88                 bset 0xff10,0xb
0936E8  EC 07                 push 0xfe0e
0936EA  4A 18 F0 D0           bmov r0,0x0,0xfd30,0xd
0936EE  E6 F3 4C 01           mov r3,#0x14c
0936F2  F2 F1 B0 17           mov r1,0x17b0
0936F6  E6 F2 DF 31           mov r2,#0x31df
0936FA  DA 09 12 6A           calls 0x096a12
0936FE  4A F0 18 0D           bmov 0xfd30,0xd,r0,0x0
093702  BE 88                 bclr 0xff10,0xb
093704  FC 06                 pop 0xfe0c
093706  06 06 FF 7F           add 0xfe0c,#0x7fff
09370A  DA 00 6E 06           calls 0x00066e
09370E  F3 F0 31 FD           movb RL0,0xfd31
093712  3A 88 F0 31           bmovn r0,0x1,0xff10,0x3
093716  69 02                 andb RL0,#0x2
093718  EA 30 12 3D           jmpa cc_NE,0x093d12
09371C  D2 F0 44 C3           movbs r0,0xc344
093720  F7 F0 E2 C5           movb 0xc5e2,RL0
093724  F2 F0 24 C0           mov r0,0xc024
093728  F6 F0 D4 C5           mov 0xc5d4,r0
09372C  D2 F0 AA C5           movbs r0,0xc5aa
093730  F7 F0 CB C5           movb 0xc5cb,RL0
093734  F2 F0 80 F9           mov r0,0xf980
093738  F6 F0 8E F9           mov 0xf98e,r0
09373C  F2 F0 48 F9           mov r0,0xf948
093740  F6 F0 90 F9           mov 0xf990,r0
093744  F2 F0 36 C5           mov r0,0xc536
093748  F6 F0 D2 C5           mov 0xc5d2,r0
09374C  D2 F0 A1 C5           movbs r0,0xc5a1
093750  F7 F0 E1 C5           movb 0xc5e1,RL0
093754  F2 F0 6A C1           mov r0,0xc16a
093758  F6 F0 D6 C5           mov 0xc5d6,r0
09375C  F2 F0 7E C0           mov r0,0xc07e
093760  F6 F0 D8 C5           mov 0xc5d8,r0
093764  F2 F0 C0 DF           mov r0,0xdfc0
093768  66 F0 00 01           and r0,#0x100
09376C  EA 30 5E 3C           jmpa cc_NE,0x093c5e
093770  F7 8E 2E F9           movb 0xf92e,0xff1c
093774  C2 F0 CB C5           movbz r0,0xc5cb
093778  5C 10                 shl r0,0x1
09377A  F2 F1 96 17           mov r1,0x1796
09377E  00 01                 add r0,r1
093780  D4 00 1C 00           mov r0,[r0+#0x1c]
093784  F4 61 19 00           movb RL3,[r1+#0x19]
093788  01 16                 addb RH0,RL3
09378A  F4 61 03 00           movb RL3,[r1+#0x3]
09378E  41 16                 cmpb RH0,RL3
093790  8D 01                 jmpr cc_C,0x093794
093792  21 16                 subb RH0,RL3
093794  F3 F0 2B F9           movb RL0,0xf92b
093798  21 01                 subb RL0,RH0
09379A  43 F0 2D F9           cmpb RL0,0xf92d
09379E  CD 01                 jmpr cc_SLT,0x0937a2
0937A0  21 06                 subb RL0,RL3
0937A2  F7 F0 2C F9           movb 0xf92c,RL0
0937A6  F7 F0 72 EC           movb 0xec72,RL0
0937AA  F3 F0 E2 C5           movb RL0,0xc5e2
0937AE  49 00                 cmpb RL0,#0x0
0937B0  EA 30 98 3B           jmpa cc_NE,0x093b98
0937B4  F3 F0 D4 C5           movb RL0,0xc5d4
0937B8  49 00                 cmpb RL0,#0x0
0937BA  EA 20 98 3B           jmpa cc_EQ,0x093b98
0937BE  F2 F0 8E F9           mov r0,0xf98e
0937C2  48 01                 cmp r0,#0x1
0937C4  EA 20 C8 38           jmpa cc_EQ,0x0938c8
0937C8  F3 F0 2C F9           movb RL0,0xf92c
0937CC  F2 F4 1C FF           mov r4,0xff1c
0937D0  F2 F1 96 17           mov r1,0x1796
0937D4  F4 61 36 00           movb RL3,[r1+#0x36]
0937D8  41 06                 cmpb RL0,RL3
0937DA  CD 13                 jmpr cc_SLT,0x093802
0937DC  F4 71 37 00           movb RH3,[r1+#0x37]
0937E0  41 07                 cmpb RL0,RH3
0937E2  AD 0F                 jmpr cc_SGT,0x093802
0937E4  42 F4 1C FF           cmp r4,0xff1c
0937E8  3D 04                 jmpr cc_NE,0x0937f2
0937EA  E1 00                 movb RL0,0x0
0937EC  F7 F0 DC C5           movb 0xc5dc,RL0
0937F0  0D 03                 jmpr cc_UC,0x0937f8
0937F2  E1 70                 movb RL0,0x7
0937F4  F7 F0 DC C5           movb 0xc5dc,RL0
0937F8  F4 61 1A 00           movb RL3,[r1+#0x1a]
0937FC  F7 F6 DD C5           movb 0xc5dd,RL3
093800  0D 5B                 jmpr cc_UC,0x0938b8
093802  F4 61 2E 00           movb RL3,[r1+#0x2e]
093806  41 06                 cmpb RL0,RL3
093808  CD 07                 jmpr cc_SLT,0x093818
09380A  F4 71 2F 00           movb RH3,[r1+#0x2f]
09380E  41 07                 cmpb RL0,RH3
093810  AD 03                 jmpr cc_SGT,0x093818
093812  F4 61 2D 00           movb RL3,[r1+#0x2d]
093816  0D 15                 jmpr cc_UC,0x093842
093818  F4 61 31 00           movb RL3,[r1+#0x31]
09381C  41 06                 cmpb RL0,RL3
09381E  CD 07                 jmpr cc_SLT,0x09382e
093820  F4 71 32 00           movb RH3,[r1+#0x32]
093824  41 07                 cmpb RL0,RH3
093826  AD 03                 jmpr cc_SGT,0x09382e
093828  F4 61 30 00           movb RL3,[r1+#0x30]
09382C  0D 0A                 jmpr cc_UC,0x093842
09382E  F4 61 34 00           movb RL3,[r1+#0x34]
093832  41 06                 cmpb RL0,RL3
093834  CD 15                 jmpr cc_SLT,0x093860
093836  F4 71 35 00           movb RH3,[r1+#0x35]
09383A  41 07                 cmpb RL0,RH3
09383C  AD 11                 jmpr cc_SGT,0x093860
09383E  F4 61 33 00           movb RL3,[r1+#0x33]
093842  F7 F6 DD C5           movb 0xc5dd,RL3
093846  42 F4 1C FF           cmp r4,0xff1c
09384A  3D 05                 jmpr cc_NE,0x093856
09384C  E7 F0 80 00           movb RL0,#0x80
093850  F7 F0 DC C5           movb 0xc5dc,RL0
093854  0D 31                 jmpr cc_UC,0x0938b8
093856  E7 F0 87 00           movb RL0,#0x87
09385A  F7 F0 DC C5           movb 0xc5dc,RL0
09385E  0D 2C                 jmpr cc_UC,0x0938b8
093860  F4 41 01 00           movb RL2,[r1+#0x1]
093864  8A F2 1E 00           jb r2,0x0,0x0938a4
093868  42 F4 1C FF           cmp r4,0xff1c
09386C  3D 1B                 jmpr cc_NE,0x0938a4
09386E  F2 F4 1E FF           mov r4,0xff1e
093872  F2 F2 1C FF           mov r2,0xff1c
093876  F4 41 00 00           movb RL2,[r1+#0x0]
09387A  7C 12                 shr r2,0x1
09387C  F2 F5 00 10           mov r5,0x1000
093880  F4 C5 01 00           movb RL6,[r5+#0x1]
093884  49 C5                 cmpb RL6,#0x5
093886  3D 08                 jmpr cc_NE,0x093898
093888  F2 F5 1E 16           mov r5,0x161e
09388C  F4 C5 02 00           movb RL6,[r5+#0x2]
093890  49 C1                 cmpb RL6,#0x1
093892  3D 02                 jmpr cc_NE,0x093898
093894  01 04                 addb RL0,RL2
093896  0D 01                 jmpr cc_UC,0x09389a
093898  21 04                 subb RL0,RL2
09389A  F7 F0 2C F9           movb 0xf92c,RL0
09389E  F7 F0 72 EC           movb 0xec72,RL0
0938A2  0D 98                 jmpr cc_UC,0x0937d4
0938A4  F4 01 01 00           movb RL0,[r1+#0x1]
0938A8  23 F0 1E FF           subb RL0,0xff1e
0938AC  F7 F0 DD C5           movb 0xc5dd,RL0
0938B0  E7 F0 FF 00           movb RL0,#0xff
0938B4  F7 F0 DC C5           movb 0xc5dc,RL0
0938B8  D2 F0 DC C5           movbs r0,0xc5dc
0938BC  F7 F0 9B C5           movb 0xc59b,RL0
0938C0  D2 F0 DD C5           movbs r0,0xc5dd
0938C4  F7 F0 9C C5           movb 0xc59c,RL0
0938C8  F3 F0 28 F9           movb RL0,0xf928
0938CC  49 00                 cmpb RL0,#0x0
0938CE  2D 05                 jmpr cc_EQ,0x0938da
0938D0  F2 F0 8E F9           mov r0,0xf98e
0938D4  48 01                 cmp r0,#0x1
0938D6  EA 20 06 3B           jmpa cc_EQ,0x093b06
0938DA  F2 F1 96 17           mov r1,0x1796
0938DE  D2 F0 9F C5           movbs r0,0xc59f
0938E2  F7 F0 DF C5           movb 0xc5df,RL0
0938E6  D2 F0 A0 C5           movbs r0,0xc5a0
0938EA  F7 F0 E0 C5           movb 0xc5e0,RL0
0938EE  24 8F 34 F9           sub 0xf934,0xff1e
0938F2  F2 F0 8E F9           mov r0,0xf98e
0938F6  48 01                 cmp r0,#0x1
0938F8  3D 3A                 jmpr cc_NE,0x09396e
0938FA  3E 2E                 bclr 0xfd5c,0x3
0938FC  F3 F0 2C F9           movb RL0,0xf92c
093900  F0 21                 mov r2,r1
093902  F4 61 36 00           movb RL3,[r1+#0x36]
093906  41 06                 cmpb RL0,RL3
093908  CD 08                 jmpr cc_SLT,0x09391a
09390A  F4 71 37 00           movb RH3,[r1+#0x37]
09390E  41 07                 cmpb RL0,RH3
093910  AD 04                 jmpr cc_SGT,0x09391a
093912  E1 10                 movb RL0,0x1
093914  F7 F0 D2 FC           movb 0xfcd2,RL0
093918  0D 2A                 jmpr cc_UC,0x09396e
09391A  F4 61 2D 00           movb RL3,[r1+#0x2d]
09391E  43 F6 CB C5           cmpb RL3,0xc5cb
093922  3D 03                 jmpr cc_NE,0x09392a
093924  06 F2 2D 00           add r2,#0x2d
093928  0D 13                 jmpr cc_UC,0x093950
09392A  F4 61 30 00           movb RL3,[r1+#0x30]
09392E  43 F6 CB C5           cmpb RL3,0xc5cb
093932  3D 03                 jmpr cc_NE,0x09393a
093934  06 F2 30 00           add r2,#0x30
093938  0D 0B                 jmpr cc_UC,0x093950
09393A  F4 61 33 00           movb RL3,[r1+#0x33]
09393E  43 F6 CB C5           cmpb RL3,0xc5cb
093942  3D 03                 jmpr cc_NE,0x09394a
093944  06 F2 33 00           add r2,#0x33
093948  0D 03                 jmpr cc_UC,0x093950
09394A  24 8F 30 F9           sub 0xf930,0xff1e
09394E  3F 2E                 bset 0xfd5c,0x3
093950  8A 2E 0D 30           jb 0xfd5c,0x3,0x09396e
093954  F4 62 01 00           movb RL3,[r2+#0x1]
093958  41 06                 cmpb RL0,RL3
09395A  CD 07                 jmpr cc_SLT,0x09396a
09395C  F4 72 02 00           movb RH3,[r2+#0x2]
093960  41 07                 cmpb RL0,RH3
093962  AD 03                 jmpr cc_SGT,0x09396a
093964  25 8F D3 FC           subb 0xfcd3,0xff1e
093968  0D 02                 jmpr cc_UC,0x09396e
09396A  24 8F 30 F9           sub 0xf930,0xff1e
09396E  F2 F0 8E F9           mov r0,0xf98e
093972  42 F0 32 F9           cmp r0,0xf932
093976  2D 16                 jmpr cc_EQ,0x0939a4
093978  F6 F0 32 F9           mov 0xf932,r0
09397C  E1 10                 movb RL0,0x1
09397E  F7 F0 E0 C5           movb 0xc5e0,RL0
093982  F7 8E D3 FC           movb 0xfcd3,0xff1c
093986  E1 00                 movb RL0,0x0
093988  F7 F0 D2 FC           movb 0xfcd2,RL0
09398C  F7 F0 28 F9           movb 0xf928,RL0
093990  F6 8E 34 F9           mov 0xf934,0xff1c
093994  F6 8E 30 F9           mov 0xf930,0xff1c
093998  F4 01 01 00           movb RL0,[r1+#0x1]
09399C  23 F0 1E FF           subb RL0,0xff1e
0939A0  F7 F0 E1 C5           movb 0xc5e1,RL0
0939A4  F3 F0 E0 C5           movb RL0,0xc5e0
0939A8  49 00                 cmpb RL0,#0x0
0939AA  2D 14                 jmpr cc_EQ,0x0939d4
0939AC  F3 F0 DF C5           movb RL0,0xc5df
0939B0  49 00                 cmpb RL0,#0x0
0939B2  2D 10                 jmpr cc_EQ,0x0939d4
0939B4  E1 00                 movb RL0,0x0
0939B6  F7 F0 D2 FC           movb 0xfcd2,RL0
0939BA  F7 F0 28 F9           movb 0xf928,RL0
0939BE  F7 F0 DF C5           movb 0xc5df,RL0
0939C2  E1 00                 movb RL0,0x0
0939C4  F7 F0 E0 C5           movb 0xc5e0,RL0
0939C8  F7 8E D3 FC           movb 0xfcd3,0xff1c
0939CC  F6 8E 30 F9           mov 0xf930,0xff1c
0939D0  F6 8E 34 F9           mov 0xf934,0xff1c
0939D4  F2 F0 34 F9           mov r0,0xf934
0939D8  F6 F0 68 EC           mov 0xec68,r0
0939DC  F3 F0 D2 FC           movb RL0,0xfcd2
0939E0  F7 F0 6E EC           movb 0xec6e,RL0
0939E4  F3 F0 D3 FC           movb RL0,0xfcd3
0939E8  F7 F0 6A EC           movb 0xec6a,RL0
0939EC  F2 F0 30 F9           mov r0,0xf930
0939F0  F6 F0 64 EC           mov 0xec64,r0
0939F4  F3 F0 E0 C5           movb RL0,0xc5e0
0939F8  49 00                 cmpb RL0,#0x0
0939FA  2D 02                 jmpr cc_EQ,0x093a00
0939FC  EA 00 FE 3A           jmpa cc_UC,0x093afe
093A00  F3 F0 DF C5           movb RL0,0xc5df
093A04  49 00                 cmpb RL0,#0x0
093A06  EA 20 FE 3A           jmpa cc_EQ,0x093afe
093A0A  25 8F D4 FC           subb 0xfcd4,0xff1e
093A0E  F3 F0 D4 FC           movb RL0,0xfcd4
093A12  F7 F0 6C EC           movb 0xec6c,RL0
093A16  F2 F0 8E F9           mov r0,0xf98e
093A1A  48 01                 cmp r0,#0x1
093A1C  3D 2E                 jmpr cc_NE,0x093a7a
093A1E  F3 F0 D3 FC           movb RL0,0xfcd3
093A22  49 02                 cmpb RL0,#0x2
093A24  8D 14                 jmpr cc_C,0x093a4e
093A26  F3 F0 D2 FC           movb RL0,0xfcd2
093A2A  49 00                 cmpb RL0,#0x0
093A2C  2D 10                 jmpr cc_EQ,0x093a4e
093A2E  D4 01 3E 00           mov r0,[r1+#0x3e]
093A32  42 F0 30 F9           cmp r0,0xf930
093A36  8D 0B                 jmpr cc_C,0x093a4e
093A38  E1 10                 movb RL0,0x1
093A3A  F7 F0 28 F9           movb 0xf928,RL0
093A3E  F7 8E DE C5           movb 0xc5de,0xff1c
093A42  F7 8E D4 FC           movb 0xfcd4,0xff1c
093A46  E1 10                 movb RL0,0x1
093A48  F7 F0 E0 C5           movb 0xc5e0,RL0
093A4C  0D 0B                 jmpr cc_UC,0x093a64
093A4E  E1 00                 movb RL0,0x0
093A50  F7 F0 28 F9           movb 0xf928,RL0
093A54  F7 8F DE C5           movb 0xc5de,0xff1e
093A58  F4 01 01 00           movb RL0,[r1+#0x1]
093A5C  23 F0 1E FF           subb RL0,0xff1e
093A60  F7 F0 E1 C5           movb 0xc5e1,RL0
093A64  D2 F0 DE C5           movbs r0,0xc5de
093A68  F7 F0 A2 C5           movb 0xc5a2,RL0
093A6C  F7 8E D3 FC           movb 0xfcd3,0xff1c
093A70  F6 8E 30 F9           mov 0xf930,0xff1c
093A74  E1 00                 movb RL0,0x0
093A76  F7 F0 D2 FC           movb 0xfcd2,RL0
093A7A  F2 F0 30 F9           mov r0,0xf930
093A7E  F6 F0 64 EC           mov 0xec64,r0
093A82  F3 F0 28 F9           movb RL0,0xf928
093A86  F7 F0 70 EC           movb 0xec70,RL0
093A8A  F3 F0 D3 FC           movb RL0,0xfcd3
093A8E  F7 F0 6A EC           movb 0xec6a,RL0
093A92  F3 F0 D2 FC           movb RL0,0xfcd2
093A96  F7 F0 6E EC           movb 0xec6e,RL0
093A9A  F4 01 02 00           movb RL0,[r1+#0x2]
093A9E  43 F0 D4 FC           cmpb RL0,0xfcd4
093AA2  ED 27                 jmpr cc_UGT,0x093af2
093AA4  F3 F1 1C FF           movb RH0,0xff1c
093AA8  F4 01 16 00           movb RL0,[r1+#0x16]
093AAC  42 F0 34 F9           cmp r0,0xf934
093AB0  ED 13                 jmpr cc_UGT,0x093ad8
093AB2  F4 01 12 00           movb RL0,[r1+#0x12]
093AB6  42 F0 34 F9           cmp r0,0xf934
093ABA  8D 0E                 jmpr cc_C,0x093ad8
093ABC  2F F0                 bset r0,0x2
093ABE  4A 18 F0 F0           bmov r0,0x0,0xfd30,0xf
093AC2  E6 F3 50 01           mov r3,#0x150
093AC6  F2 F1 B4 17           mov r1,0x17b4
093ACA  E6 F2 7F 31           mov r2,#0x317f
093ACE  DA 09 12 6A           calls 0x096a12
093AD2  4A F0 18 0F           bmov 0xfd30,0xf,r0,0x0
093AD6  0D 0D                 jmpr cc_UC,0x093af2
093AD8  2F F0                 bset r0,0x2
093ADA  4A 18 F0 E0           bmov r0,0x0,0xfd30,0xe
093ADE  E6 F3 4E 01           mov r3,#0x14e
093AE2  F2 F1 B2 17           mov r1,0x17b2
093AE6  E6 F2 BF 31           mov r2,#0x31bf
093AEA  DA 09 12 6A           calls 0x096a12
093AEE  4A F0 18 0E           bmov 0xfd30,0xe,r0,0x0
093AF2  F6 8E 34 F9           mov 0xf934,0xff1c
093AF6  F2 F0 34 F9           mov r0,0xf934
093AFA  F6 F0 68 EC           mov 0xec68,r0
093AFE  D2 F0 E0 C5           movbs r0,0xc5e0
093B02  F7 F0 A0 C5           movb 0xc5a0,RL0
093B06  E1 00                 movb RL0,0x0
093B08  F7 F0 DF C5           movb 0xc5df,RL0
093B0C  D2 F0 DF C5           movbs r0,0xc5df
093B10  F7 F0 9F C5           movb 0xc59f,RL0
093B14  F2 F0 90 F9           mov r0,0xf990
093B18  42 F0 1C FF           cmp r0,0xff1c
093B1C  3D 27                 jmpr cc_NE,0x093b6c
093B1E  F2 F1 96 17           mov r1,0x1796
093B22  D4 01 38 00           mov r0,[r1+#0x38]
093B26  42 F0 D2 C5           cmp r0,0xc5d2
093B2A  ED 20                 jmpr cc_UGT,0x093b6c
093B2C  2F F0                 bset r0,0x2
093B2E  C6 88 00 60           scxt 0xff10,#0x6000
093B32  CC 00                 nop
093B34  F2 07 68 F6           mov 0xfe0e,0xf668
093B38  22 07 48 FE           sub 0xfe0e,0xfe48
093B3C  9A B4 02 70           jnb 0xff68,0x7,0x093b44
093B40  F2 07 68 F6           mov 0xfe0e,0xf668
093B44  BF 88                 bset 0xff10,0xb
093B46  EC 07                 push 0xfe0e
093B48  4A 00 F0 E0           bmov r0,0x0,0xfd00,0xe
093B4C  E0 63                 mov r3,0x6
093B4E  F2 F1 78 14           mov r1,0x1478
093B52  E6 F2 BF 01           mov r2,#0x1bf
093B56  DA 09 12 6A           calls 0x096a12
093B5A  4A F0 00 0E           bmov 0xfd00,0xe,r0,0x0
093B5E  BE 88                 bclr 0xff10,0xb
093B60  FC 06                 pop 0xfe0c
093B62  06 06 FF 7F           add 0xfe0c,#0x7fff
093B66  DA 00 6E 06           calls 0x00066e
093B6A  0D 2B                 jmpr cc_UC,0x093bc2
093B6C  C6 88 00 60           scxt 0xff10,#0x6000
093B70  CC 00                 nop
093B72  F2 07 68 F6           mov 0xfe0e,0xf668
093B76  22 07 48 FE           sub 0xfe0e,0xfe48
093B7A  9A B4 02 70           jnb 0xff68,0x7,0x093b82
093B7E  F2 07 68 F6           mov 0xfe0e,0xf668
093B82  BF 88                 bset 0xff10,0xb
093B84  EC 07                 push 0xfe0e
093B86  F6 8E 5C E1           mov 0xe15c,0xff1c
093B8A  BE 88                 bclr 0xff10,0xb
093B8C  FC 06                 pop 0xfe0c
093B8E  06 06 FF 7F           add 0xfe0c,#0x7fff
093B92  DA 00 6E 06           calls 0x00066e
093B96  0D 15                 jmpr cc_UC,0x093bc2
093B98  C6 88 00 60           scxt 0xff10,#0x6000
093B9C  CC 00                 nop
093B9E  F2 07 68 F6           mov 0xfe0e,0xf668
093BA2  22 07 48 FE           sub 0xfe0e,0xfe48
093BA6  9A B4 02 70           jnb 0xff68,0x7,0x093bae
093BAA  F2 07 68 F6           mov 0xfe0e,0xf668
093BAE  BF 88                 bset 0xff10,0xb
093BB0  EC 07                 push 0xfe0e
093BB2  F6 8E 5C E1           mov 0xe15c,0xff1c
093BB6  BE 88                 bclr 0xff10,0xb
093BB8  FC 06                 pop 0xfe0c
093BBA  06 06 FF 7F           add 0xfe0c,#0x7fff
093BBE  DA 00 6E 06           calls 0x00066e
093BC2  F2 F1 96 17           mov r1,0x1796
093BC6  F3 F0 2C F9           movb RL0,0xf92c
093BCA  F4 51 36 00           movb RH2,[r1+#0x36]
093BCE  41 05                 cmpb RL0,RH2
093BD0  CD 39                 jmpr cc_SLT,0x093c44
093BD2  F4 71 37 00           movb RH3,[r1+#0x37]
093BD6  41 07                 cmpb RL0,RH3
093BD8  AD 35                 jmpr cc_SGT,0x093c44
093BDA  F3 F1 CB C5           movb RH0,0xc5cb
093BDE  43 F1 E1 C5           cmpb RH0,0xc5e1
093BE2  2D 04                 jmpr cc_EQ,0x093bec
093BE4  D1 80                 extr #0x1
093BE6  6F C6                 bset 0xf18c,0x6
093BE8  F7 F1 E1 C5           movb 0xc5e1,RH0
093BEC  F3 F4 1C FF           movb RL2,0xff1c
093BF0  09 71                 addb RH3,#0x1
093BF2  21 75                 subb RH3,RH2
093BF4  F3 F6 1C FF           movb RL3,0xff1c
093BF8  F1 10                 movb RH0,RL0
093BFA  F3 F0 2A F9           movb RL0,0xf92a
093BFE  7C 13                 shr r3,0x1
093C00  00 23                 add r2,r3
093C02  20 02                 sub r0,r2
093C04  F6 F0 2C D9           mov 0xd92c,r0
093C08  F6 F0 20 F9           mov 0xf920,r0
093C0C  F2 F2 90 F9           mov r2,0xf990
093C10  D4 31 7E 00           mov r3,[r1+#0x7e]
093C14  40 23                 cmp r2,r3
093C16  9D 15                 jmpr cc_NC,0x093c42
093C18  D4 31 7C 00           mov r3,[r1+#0x7c]
093C1C  40 23                 cmp r2,r3
093C1E  FD 11                 jmpr cc_ULE,0x093c42
093C20  F2 F2 D6 C5           mov r2,0xc5d6
093C24  D4 31 76 00           mov r3,[r1+#0x76]
093C28  40 23                 cmp r2,r3
093C2A  BD 0B                 jmpr cc_SLE,0x093c42
093C2C  F2 F2 D8 C5           mov r2,0xc5d8
093C30  D4 31 78 00           mov r3,[r1+#0x78]
093C34  40 23                 cmp r2,r3
093C36  FD 05                 jmpr cc_ULE,0x093c42
093C38  D4 31 7A 00           mov r3,[r1+#0x7a]
093C3C  40 23                 cmp r2,r3
093C3E  9D 01                 jmpr cc_NC,0x093c42
093C40  4F 2E                 bset 0xfd5c,0x4
093C42  0D 62                 jmpr cc_UC,0x093d08
093C44  F4 51 31 00           movb RH2,[r1+#0x31]
093C48  41 05                 cmpb RL0,RH2
093C4A  CD 5E                 jmpr cc_SLT,0x093d08
093C4C  F4 71 32 00           movb RH3,[r1+#0x32]
093C50  41 07                 cmpb RL0,RH3
093C52  AD 5A                 jmpr cc_SGT,0x093d08
093C54  F3 F1 CB C5           movb RH0,0xc5cb
093C58  F7 F1 E1 C5           movb 0xc5e1,RH0
093C5C  0D 55                 jmpr cc_UC,0x093d08
093C5E  F3 F0 E2 C5           movb RL0,0xc5e2
093C62  49 00                 cmpb RL0,#0x0
093C64  3D 2B                 jmpr cc_NE,0x093cbc
093C66  F3 F0 D4 C5           movb RL0,0xc5d4
093C6A  49 00                 cmpb RL0,#0x0
093C6C  2D 27                 jmpr cc_EQ,0x093cbc
093C6E  F2 F1 96 17           mov r1,0x1796
093C72  D4 01 38 00           mov r0,[r1+#0x38]
093C76  42 F0 D2 C5           cmp r0,0xc5d2
093C7A  ED 20                 jmpr cc_UGT,0x093cbc
093C7C  2F F0                 bset r0,0x2
093C7E  C6 88 00 60           scxt 0xff10,#0x6000
093C82  CC 00                 nop
093C84  F2 07 68 F6           mov 0xfe0e,0xf668
093C88  22 07 48 FE           sub 0xfe0e,0xfe48
093C8C  9A B4 02 70           jnb 0xff68,0x7,0x093c94
093C90  F2 07 68 F6           mov 0xfe0e,0xf668
093C94  BF 88                 bset 0xff10,0xb
093C96  EC 07                 push 0xfe0e
093C98  4A 00 F0 E0           bmov r0,0x0,0xfd00,0xe
093C9C  E0 63                 mov r3,0x6
093C9E  F2 F1 78 14           mov r1,0x1478
093CA2  E6 F2 BF 01           mov r2,#0x1bf
093CA6  DA 09 12 6A           calls 0x096a12
093CAA  4A F0 00 0E           bmov 0xfd00,0xe,r0,0x0
093CAE  BE 88                 bclr 0xff10,0xb
093CB0  FC 06                 pop 0xfe0c
093CB2  06 06 FF 7F           add 0xfe0c,#0x7fff
093CB6  DA 00 6E 06           calls 0x00066e
093CBA  0D 15                 jmpr cc_UC,0x093ce6
093CBC  C6 88 00 60           scxt 0xff10,#0x6000
093CC0  CC 00                 nop
093CC2  F2 07 68 F6           mov 0xfe0e,0xf668
093CC6  22 07 48 FE           sub 0xfe0e,0xfe48
093CCA  9A B4 02 70           jnb 0xff68,0x7,0x093cd2
093CCE  F2 07 68 F6           mov 0xfe0e,0xf668
093CD2  BF 88                 bset 0xff10,0xb
093CD4  EC 07                 push 0xfe0e
093CD6  F6 8E 5C E1           mov 0xe15c,0xff1c
093CDA  BE 88                 bclr 0xff10,0xb
093CDC  FC 06                 pop 0xfe0c
093CDE  06 06 FF 7F           add 0xfe0c,#0x7fff
093CE2  DA 00 6E 06           calls 0x00066e
093CE6  F2 F1 96 17           mov r1,0x1796
093CEA  F4 01 52 00           movb RL0,[r1+#0x52]
093CEE  43 F0 2E F9           cmpb RL0,0xf92e
093CF2  8D 0A                 jmpr cc_C,0x093d08
093CF4  D1 80                 extr #0x1
093CF6  6F C6                 bset 0xf18c,0x6
093CF8  25 8F 2E F9           subb 0xf92e,0xff1e
093CFC  F4 01 01 00           movb RL0,[r1+#0x1]
093D00  23 F0 1E FF           subb RL0,0xff1e
093D04  F7 F0 E1 C5           movb 0xc5e1,RL0
093D08  D2 F0 E1 C5           movbs r0,0xc5e1
093D0C  F7 F0 A1 C5           movb 0xc5a1,RL0
093D10  0D 15                 jmpr cc_UC,0x093d3c
093D12  C6 88 00 60           scxt 0xff10,#0x6000
093D16  CC 00                 nop
093D18  F2 07 68 F6           mov 0xfe0e,0xf668
093D1C  22 07 48 FE           sub 0xfe0e,0xfe48
093D20  9A B4 02 70           jnb 0xff68,0x7,0x093d28
093D24  F2 07 68 F6           mov 0xfe0e,0xf668
093D28  BF 88                 bset 0xff10,0xb
093D2A  EC 07                 push 0xfe0e
093D2C  F6 8E 5C E1           mov 0xe15c,0xff1c
093D30  BE 88                 bclr 0xff10,0xb
093D32  FC 06                 pop 0xfe0c
093D34  06 06 FF 7F           add 0xfe0c,#0x7fff
093D38  DA 00 6E 06           calls 0x00066e
093D3C  F2 F0 7C FE           mov r0,0xfe7c
093D40  F0 60                 mov r6,r0
093D42  F2 F2 1C FF           mov r2,0xff1c
093D46  4A 88 88 B6           bmov 0xff10,0x6,0xff10,0xb
093D4A  BE 88                 bclr 0xff10,0xb
093D4C  CC 00                 nop
093D4E  DA 09 D6 08           calls 0x0908d6
093D52  4A 88 88 6B           bmov 0xff10,0xb,0xff10,0x6
093D56  F2 F2 1C FF           mov r2,0xff1c
093D5A  4A 2E F2 20           bmov r2,0x0,0xfd5c,0x2
093D5E  EA 30 B4 3E           jmpa cc_NE,0x093eb4
093D62  22 F0 22 F9           sub r0,0xf922
093D66  32 F1 1C FF           subc r1,0xff1c
093D6A  F2 F2 24 F9           mov r2,0xf924
093D6E  F2 F3 26 F9           mov r3,0xf926
093D72  00 20                 add r2,r0
093D74  10 31                 addc r3,r1
093D76  7D 04                 jmpr cc_NN,0x093d80
093D78  E6 F3 FF 7F           mov r3,#0x7fff
093D7C  F2 F2 1E FF           mov r2,0xff1e
093D80  F6 F3 26 F9           mov 0xf926,r3
093D84  F6 F2 24 F9           mov 0xf924,r2
093D88  8A 2E 14 50           jb 0xfd5c,0x5,0x093db4
093D8C  F2 F2 CC FC           mov r2,0xfccc
093D90  F2 F3 CE FC           mov r3,0xfcce
093D94  00 20                 add r2,r0
093D96  10 31                 addc r3,r1
093D98  F6 F2 CC FC           mov 0xfccc,r2
093D9C  F6 F3 CE FC           mov 0xfcce,r3
093DA0  3D 04                 jmpr cc_NE,0x093daa
093DA2  7C 12                 shr r2,0x1
093DA4  F6 F2 C8 FC           mov 0xfcc8,r2
093DA8  0D 05                 jmpr cc_UC,0x093db4
093DAA  5F 2E                 bset 0xfd5c,0x5
093DAC  F2 F1 D0 FC           mov r1,0xfcd0
093DB0  F6 F1 C8 FC           mov 0xfcc8,r1
093DB4  F2 F2 1C FF           mov r2,0xff1c
093DB8  4A 2E F2 40           bmov r2,0x0,0xfd5c,0x4
093DBC  2D 7B                 jmpr cc_EQ,0x093eb4
093DBE  F2 F2 20 F9           mov r2,0xf920
093DC2  F2 F3 CA FC           mov r3,0xfcca
093DC6  00 23                 add r2,r3
093DC8  BC 12                 ashr r2,0x1
093DCA  F2 F0 C8 FC           mov r0,0xfcc8
093DCE  F2 F3 98 17           mov r3,0x1798
093DD2  F2 F4 C0 FC           mov r4,0xfcc0
093DD6  F2 F5 C2 FC           mov r5,0xfcc2
093DDA  DA 00 AA 2F           calls 0x002faa
093DDE  F6 F5 1C F9           mov 0xf91c,r5
093DE2  F2 F0 C8 FC           mov r0,0xfcc8
093DE6  F2 F2 20 F9           mov r2,0xf920
093DEA  F2 F3 98 17           mov r3,0x1798
093DEE  DA 00 AA 2F           calls 0x002faa
093DF2  F6 F4 C0 FC           mov 0xfcc0,r4
093DF6  F6 F5 C2 FC           mov 0xfcc2,r5
093DFA  F6 F5 78 EB           mov 0xeb78,r5
093DFE  F6 F5 1E F9           mov 0xf91e,r5
093E02  F2 F0 20 F9           mov r0,0xf920
093E06  F6 F0 CA FC           mov 0xfcca,r0
093E0A  F2 F1 96 17           mov r1,0x1796
093E0E  F2 F0 D6 C5           mov r0,0xc5d6
093E12  D4 21 72 00           mov r2,[r1+#0x72]
093E16  20 02                 sub r0,r2
093E18  F6 F0 B0 EC           mov 0xecb0,r0
093E1C  D4 21 74 00           mov r2,[r1+#0x74]
093E20  0B 02                 mul r0,r2
093E22  F3 F8 0F FE           movb RL4,0xfe0f
093E26  F3 F9 0C FE           movb RH4,0xfe0c
093E2A  F2 F1 0C FE           mov r1,0xfe0c
093E2E  E6 F3 10 00           mov r3,#0x10
093E32  40 13                 cmp r1,r3
093E34  BD 03                 jmpr cc_SLE,0x093e3c
093E36  E6 F4 FF 10           mov r4,#0x10ff
093E3A  0D 06                 jmpr cc_UC,0x093e48
093E3C  E6 F3 EF FF           mov r3,#0xffef
093E40  40 13                 cmp r1,r3
093E42  DD 02                 jmpr cc_SGE,0x093e48
093E44  E6 F4 00 EF           mov r4,#0xef00
093E48  F6 F4 AE EC           mov 0xecae,r4
093E4C  F2 F5 1C F9           mov r5,0xf91c
093E50  00 54                 add r5,r4
093E52  F6 F5 1C F9           mov 0xf91c,r5
093E56  F2 F5 1E F9           mov r5,0xf91e
093E5A  00 54                 add r5,r4
093E5C  F6 F5 84 D9           mov 0xd984,r5
093E60  F6 F5 1E F9           mov 0xf91e,r5
093E64  F2 F0 C8 FC           mov r0,0xfcc8
093E68  F2 F2 1C F9           mov r2,0xf91c
093E6C  F2 F3 9A 17           mov r3,0x179a
093E70  F2 F4 C4 FC           mov r4,0xfcc4
093E74  F2 F5 C6 FC           mov r5,0xfcc6
093E78  DA 00 AA 2F           calls 0x002faa
093E7C  F2 F0 C8 FC           mov r0,0xfcc8
093E80  F2 F2 1E F9           mov r2,0xf91e
093E84  F2 F3 9A 17           mov r3,0x179a
093E88  DA 00 AA 2F           calls 0x002faa
093E8C  F6 F4 C4 FC           mov 0xfcc4,r4
093E90  F6 F5 C6 FC           mov 0xfcc6,r5
093E94  F6 F5 DA C5           mov 0xc5da,r5
093E98  F6 8E CC FC           mov 0xfccc,0xff1c
093E9C  F6 8E CE FC           mov 0xfcce,0xff1c
093EA0  F2 F0 C8 FC           mov r0,0xfcc8
093EA4  F6 F0 D0 FC           mov 0xfcd0,r0
093EA8  4E 2E                 bclr 0xfd5c,0x4
093EAA  5E 2E                 bclr 0xfd5c,0x5
093EAC  F2 F0 DA C5           mov r0,0xc5da
093EB0  F6 F0 7C C5           mov 0xc57c,r0
093EB4  F6 F6 22 F9           mov 0xf922,r6
093EB8  F6 8E CC C5           mov 0xc5cc,0xff1c
093EBC  F2 F0 CC C5           mov r0,0xc5cc
093EC0  F6 F0 3C C5           mov 0xc53c,r0
093EC4  8A 2E 24 20           jb 0xfd5c,0x2,0x093f10
093EC8  25 8F 29 F9           subb 0xf929,0xff1e
093ECC  F2 F1 96 17           mov r1,0x1796
093ED0  F4 01 3C 00           movb RL0,[r1+#0x3c]
093ED4  43 F0 29 F9           cmpb RL0,0xf929
093ED8  ED 1B                 jmpr cc_UGT,0x093f10
093EDA  F2 F0 24 F9           mov r0,0xf924
093EDE  F2 F1 26 F9           mov r1,0xf926
093EE2  F6 F0 CE C5           mov 0xc5ce,r0
093EE6  F6 F0 74 EC           mov 0xec74,r0
093EEA  F6 F1 D0 C5           mov 0xc5d0,r1
093EEE  F6 F1 76 EC           mov 0xec76,r1
093EF2  BE 88                 bclr 0xff10,0xb
093EF4  E6 F1 CE C5           mov r1,#0xc5ce
093EF8  E6 F0 38 C5           mov r0,#0xc538
093EFC  E8 01                 mov [r0],[r1+]
093EFE  08 02                 add r0,#0x2
093F00  C8 01                 mov [r0],[r1]
093F02  BF 88                 bset 0xff10,0xb
093F04  F6 8E 24 F9           mov 0xf924,0xff1c
093F08  F6 8E 26 F9           mov 0xf926,0xff1c
093F0C  F7 8E 29 F9           movb 0xf929,0xff1c
093F10  2E 2E                 bclr 0xfd5c,0x2
093F12  F3 F0 29 F9           movb RL0,0xf929
093F16  F7 F0 66 EC           movb 0xec66,RL0
093F1A  FC 4B                 pop 0xfe96
093F1C  F6 4B E0 DB           mov 0xdbe0,0xfe96
093F20  BE 88                 bclr 0xff10,0xb
093F22  FA 00 F8 07           jmps 0x0007f8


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


; ===== function task63_main @ 0a5d4e =====
0A5D4E  F2 F0 40 00           mov r0,0x40
0A5D52  26 F0 10 00           sub r0,#0x10
0A5D56  84 00 72 FB           mov [r0],0xfb72
0A5D5A  F6 F0 72 FB           mov 0xfb72,r0
0A5D5E  F2 F0 40 00           mov r0,0x40
0A5D62  42 F0 72 FB           cmp r0,0xfb72
0A5D66  9D 05                 jmpr cc_NC,0x0a5d72
0A5D68  BE 88                 bclr 0xff10,0xb
0A5D6A  E6 07 25 00           mov 0xfe0e,#0x25
0A5D6E  FA 00 D6 02           jmps 0x0002d6
0A5D72  C6 4B 43 00           scxt 0xfe96,#0x43
0A5D76  F6 4B E0 DB           mov 0xdbe0,0xfe96
0A5D7A  F2 F4 00 10           mov r4,0x1000
0A5D7E  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A5D82  67 FA 40 00           andb RL5,#0x40
0A5D86  EA 30 C2 5F           jmpa cc_NE,0x0a5fc2
0A5D8A  F3 F8 58 F9           movb RL4,0xf958
0A5D8E  F7 F8 64 F9           movb 0xf964,RL4
0A5D92  F3 FA 57 F9           movb RL5,0xf957
0A5D96  F7 FA 66 F9           movb 0xf966,RL5
0A5D9A  49 A7                 cmpb RL5,#0x7
0A5D9C  EA 20 BC 5E           jmpa cc_EQ,0x0a5ebc
0A5DA0  F3 F6 FC C2           movb RL3,0xc2fc
0A5DA4  F7 F6 B2 C3           movb 0xc3b2,RL3
0A5DA8  E6 F4 10 D9           mov r4,#0xd910
0A5DAC  A8 54                 mov r5,[r4]
0A5DAE  66 F5 FF FB           and r5,#0xfbff
0A5DB2  E6 F4 10 D9           mov r4,#0xd910
0A5DB6  B8 54                 mov [r4],r5
0A5DB8  F2 F4 00 10           mov r4,0x1000
0A5DBC  F4 A4 18 00           movb RL5,[r4+#0x18]
0A5DC0  69 A1                 andb RL5,#0x1
0A5DC2  EA 30 BC 5E           jmpa cc_NE,0x0a5ebc
0A5DC6  F2 F5 AE 13           mov r5,0x13ae
0A5DCA  A9 85                 movb RL4,[r5]
0A5DCC  47 F8 69 00           cmpb RL4,#0x69
0A5DD0  EA 20 BC 5E           jmpa cc_EQ,0x0a5ebc
0A5DD4  F3 F8 B2 C3           movb RL4,0xc3b2
0A5DD8  47 F8 60 00           cmpb RL4,#0x60
0A5DDC  2D 6F                 jmpr cc_EQ,0x0a5ebc
0A5DDE  F2 F4 00 10           mov r4,0x1000
0A5DE2  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A5DE6  69 A1                 andb RL5,#0x1
0A5DE8  2D 69                 jmpr cc_EQ,0x0a5ebc
0A5DEA  F2 F5 48 F9           mov r5,0xf948
0A5DEE  F6 F5 62 F9           mov 0xf962,r5
0A5DF2  F3 F8 BF CE           movb RL4,0xcebf
0A5DF6  49 84                 cmpb RL4,#0x4
0A5DF8  ED 5E                 jmpr cc_UGT,0x0a5eb6
0A5DFA  C0 84                 movbz r4,RL4
0A5DFC  5C 14                 shl r4,0x1
0A5DFE  06 F4 2A 09           add r4,#0x92a
0A5E02  A8 44                 mov r4,r4
0A5E04  9C 04                 jmpi cc_UC,r4
0A5E06  F2 F4 62 F9           mov r4,0xf962
0A5E0A  3D 58                 jmpr cc_NE,0x0a5ebc
0A5E0C  F2 F5 3E F9           mov r5,0xf93e
0A5E10  F6 F5 8E CE           mov 0xce8e,r5
0A5E14  E1 28                 movb RL4,0x2
0A5E16  F7 F8 BF CE           movb 0xcebf,RL4
0A5E1A  0D 50                 jmpr cc_UC,0x0a5ebc
0A5E1C  F2 F4 62 F9           mov r4,0xf962
0A5E20  2D 04                 jmpr cc_EQ,0x0a5e2a
0A5E22  E1 18                 movb RL4,0x1
0A5E24  F7 F8 BF CE           movb 0xcebf,RL4
0A5E28  0D 49                 jmpr cc_UC,0x0a5ebc
0A5E2A  F2 F4 8E CE           mov r4,0xce8e
0A5E2E  42 F4 3E F9           cmp r4,0xf93e
0A5E32  9D 06                 jmpr cc_NC,0x0a5e40
0A5E34  F2 F4 8E CE           mov r4,0xce8e
0A5E38  22 F4 3E F9           sub r4,0xf93e
0A5E3C  28 41                 sub r4,#0x1
0A5E3E  0D 04                 jmpr cc_UC,0x0a5e48
0A5E40  F2 F4 8E CE           mov r4,0xce8e
0A5E44  22 F4 3E F9           sub r4,0xf93e
0A5E48  F2 F5 8A 13           mov r5,0x138a
0A5E4C  D4 25 08 00           mov r2,[r5+#0x8]
0A5E50  40 42                 cmp r4,r2
0A5E52  8D 34                 jmpr cc_C,0x0a5ebc
0A5E54  F3 F8 FC C2           movb RL4,0xc2fc
0A5E58  F7 F8 B2 C3           movb 0xc3b2,RL4
0A5E5C  67 F8 7F 00           andb RL4,#0x7f
0A5E60  F7 F8 B2 C3           movb 0xc3b2,RL4
0A5E64  F7 F8 FC C2           movb 0xc2fc,RL4
0A5E68  E6 F4 10 D9           mov r4,#0xd910
0A5E6C  A8 24                 mov r2,[r4]
0A5E6E  66 F2 00 40           and r2,#0x4000
0A5E72  E6 F4 10 D9           mov r4,#0xd910
0A5E76  B8 24                 mov [r4],r2
0A5E78  E1 38                 movb RL4,0x3
0A5E7A  F7 F8 BF CE           movb 0xcebf,RL4
0A5E7E  0D 1E                 jmpr cc_UC,0x0a5ebc
0A5E80  F2 F4 8A 13           mov r4,0x138a
0A5E84  D4 54 10 00           mov r5,[r4+#0x10]
0A5E88  42 F5 62 F9           cmp r5,0xf962
0A5E8C  ED 17                 jmpr cc_UGT,0x0a5ebc
0A5E8E  DA 0A 52 53           calls 0x0a5352
0A5E92  E1 78                 movb RL4,0x7
0A5E94  F7 F8 66 F9           movb 0xf966,RL4
0A5E98  E1 7A                 movb RL5,0x7
0A5E9A  F7 FA 57 F9           movb 0xf957,RL5
0A5E9E  E1 46                 movb RL3,0x4
0A5EA0  F7 F6 BF CE           movb 0xcebf,RL3
0A5EA4  E6 F4 10 D9           mov r4,#0xd910
0A5EA8  A8 54                 mov r5,[r4]
0A5EAA  76 F5 00 80           or r5,#0x8000
0A5EAE  E6 F4 10 D9           mov r4,#0xd910
0A5EB2  B8 54                 mov [r4],r5
0A5EB4  0D 03                 jmpr cc_UC,0x0a5ebc
0A5EB6  E1 18                 movb RL4,0x1
0A5EB8  F7 F8 BF CE           movb 0xcebf,RL4
0A5EBC  F3 F8 66 F9           movb RL4,0xf966
0A5EC0  49 87                 cmpb RL4,#0x7
0A5EC2  3D 53                 jmpr cc_NE,0x0a5f6a
0A5EC4  F3 FA FB DC           movb RL5,0xdcfb
0A5EC8  49 A3                 cmpb RL5,#0x3
0A5ECA  2D 4F                 jmpr cc_EQ,0x0a5f6a
0A5ECC  E6 F4 10 D9           mov r4,#0xd910
0A5ED0  A8 54                 mov r5,[r4]
0A5ED2  76 F5 00 04           or r5,#0x400
0A5ED6  E6 F4 10 D9           mov r4,#0xd910
0A5EDA  B8 54                 mov [r4],r5
0A5EDC  DA 0A DC 59           calls 0x0a59dc
0A5EE0  C2 F4 FB DC           movbz r4,0xdcfb
0A5EE4  5C 24                 shl r4,0x2
0A5EE6  D2 F5 64 F9           movbs r5,0xf964
0A5EEA  00 54                 add r5,r4
0A5EEC  F4 85 1A 09           movb RL4,[r5+#0x91a]
0A5EF0  2D 03                 jmpr cc_EQ,0x0a5ef8
0A5EF2  49 85                 cmpb RL4,#0x5
0A5EF4  2D 05                 jmpr cc_EQ,0x0a5f00
0A5EF6  0D 2F                 jmpr cc_UC,0x0a5f56
0A5EF8  E0 04                 mov r4,0x0
0A5EFA  F6 F4 16 DC           mov 0xdc16,r4
0A5EFE  0D 2B                 jmpr cc_UC,0x0a5f56
0A5F00  E1 18                 movb RL4,0x1
0A5F02  F7 F8 FB DC           movb 0xdcfb,RL4
0A5F06  F2 F4 54 F9           mov r4,0xf954
0A5F0A  F6 F4 60 F9           mov 0xf960,r4
0A5F0E  DA 0A 28 5C           calls 0x0a5c28
0A5F12  F2 F4 B0 DC           mov r4,0xdcb0
0A5F16  2D 08                 jmpr cc_EQ,0x0a5f28
0A5F18  F2 F5 22 DC           mov r5,0xdc22
0A5F1C  F4 85 02 00           movb RL4,[r5+#0x2]
0A5F20  C0 8C                 movbz r12,RL4
0A5F22  DA 0A 80 5C           calls 0x0a5c80
0A5F26  0D 15                 jmpr cc_UC,0x0a5f52
0A5F28  E1 A8                 movb RL4,0xa
0A5F2A  F2 F5 10 DC           mov r5,0xdc10
0A5F2E  E4 85 02 00           movb [r5+#0x2],RL4
0A5F32  E1 48                 movb RL4,0x4
0A5F34  F2 F5 10 DC           mov r5,0xdc10
0A5F38  B9 85                 movb [r5],RL4
0A5F3A  F2 F4 22 DC           mov r4,0xdc22
0A5F3E  F4 A4 01 00           movb RL5,[r4+#0x1]
0A5F42  29 A1                 subb RL5,#0x1
0A5F44  F2 F2 10 DC           mov r2,0xdc10
0A5F48  E4 A2 03 00           movb [r2+#0x3],RL5
0A5F4C  E0 14                 mov r4,0x1
0A5F4E  F6 F4 B2 DC           mov 0xdcb2,r4
0A5F52  DA 0A F6 5C           calls 0x0a5cf6
0A5F56  C2 F4 FB DC           movbz r4,0xdcfb
0A5F5A  5C 24                 shl r4,0x2
0A5F5C  D2 F5 64 F9           movbs r5,0xf964
0A5F60  00 54                 add r5,r4
0A5F62  F4 85 22 09           movb RL4,[r5+#0x922]
0A5F66  F7 F8 FB DC           movb 0xdcfb,RL4
0A5F6A  F3 F8 56 F9           movb RL4,0xf956
0A5F6E  F7 F8 67 F9           movb 0xf967,RL4
0A5F72  49 80                 cmpb RL4,#0x0
0A5F74  2D 09                 jmpr cc_EQ,0x0a5f88
0A5F76  E6 F4 10 D9           mov r4,#0xd910
0A5F7A  A8 54                 mov r5,[r4]
0A5F7C  76 F5 08 00           or r5,#0x8
0A5F80  E6 F4 10 D9           mov r4,#0xd910
0A5F84  B8 54                 mov [r4],r5
0A5F86  0D 08                 jmpr cc_UC,0x0a5f98
0A5F88  E6 F4 10 D9           mov r4,#0xd910
0A5F8C  A8 54                 mov r5,[r4]
0A5F8E  66 F5 F7 FF           and r5,#0xfff7
0A5F92  E6 F4 10 D9           mov r4,#0xd910
0A5F96  B8 54                 mov [r4],r5
0A5F98  DA 0A 2C 60           calls 0x0a602c
0A5F9C  48 40                 cmp r4,#0x0
0A5F9E  2D 09                 jmpr cc_EQ,0x0a5fb2
0A5FA0  E6 F4 10 D9           mov r4,#0xd910
0A5FA4  A8 54                 mov r5,[r4]
0A5FA6  76 F5 00 20           or r5,#0x2000
0A5FAA  E6 F4 10 D9           mov r4,#0xd910
0A5FAE  B8 54                 mov [r4],r5
0A5FB0  0D 08                 jmpr cc_UC,0x0a5fc2
0A5FB2  E6 F4 10 D9           mov r4,#0xd910
0A5FB6  A8 54                 mov r5,[r4]
0A5FB8  66 F5 FF DF           and r5,#0xdfff
0A5FBC  E6 F4 10 D9           mov r4,#0xd910
0A5FC0  B8 54                 mov [r4],r5
0A5FC2  FC 4B                 pop 0xfe96
0A5FC4  F6 4B E0 DB           mov 0xdbe0,0xfe96
0A5FC8  F2 F0 40 00           mov r0,0x40
0A5FCC  26 F0 10 00           sub r0,#0x10
0A5FD0  94 00 72 FB           mov 0xfb72,[r0]
0A5FD4  BE 88                 bclr 0xff10,0xb
0A5FD6  FA 00 30 08           jmps 0x000830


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


; ===== function FUN_0a703a @ 0a703a =====
0A703A  88 90                 mov [-r0],r9
0A703C  42 F0 72 FB           cmp r0,0xfb72
0A7040  9D 05                 jmpr cc_NC,0x0a704c
0A7042  BE 88                 bclr 0xff10,0xb
0A7044  E6 07 25 00           mov 0xfe0e,#0x25
0A7048  FA 00 D6 02           jmps 0x0002d6
0A704C  F2 F4 48 F9           mov r4,0xf948
0A7050  F6 F4 60 F9           mov 0xf960,r4
0A7054  BE 88                 bclr 0xff10,0xb
0A7056  E6 F1 54 C1           mov r1,#0xc154
0A705A  E6 F2 B4 C3           mov r2,#0xc3b4
0A705E  E8 21                 mov [r2],[r1+]
0A7060  08 22                 add r2,#0x2
0A7062  C8 21                 mov [r2],[r1]
0A7064  BF 88                 bset 0xff10,0xb
0A7066  F2 F4 4E C1           mov r4,0xc14e
0A706A  F6 F4 B8 C3           mov 0xc3b8,r4
0A706E  F2 F5 50 C1           mov r5,0xc150
0A7072  F6 F5 BE C3           mov 0xc3be,r5
0A7076  E6 F9 B4 C3           mov r9,#0xc3b4
0A707A  A9 89                 movb RL4,[r9]
0A707C  C0 84                 movbz r4,RL4
0A707E  66 F4 20 00           and r4,#0x20
0A7082  3D 11                 jmpr cc_NE,0x0a70a6
0A7084  F2 F4 B4 C3           mov r4,0xc3b4
0A7088  72 F4 B6 C3           or r4,0xc3b6
0A708C  3D 03                 jmpr cc_NE,0x0a7094
0A708E  F3 F8 C5 CE           movb RL4,0xcec5
0A7092  3D 09                 jmpr cc_NE,0x0a70a6
0A7094  A9 89                 movb RL4,[r9]
0A7096  C0 84                 movbz r4,RL4
0A7098  66 F4 40 00           and r4,#0x40
0A709C  2D 2E                 jmpr cc_EQ,0x0a70fa
0A709E  F3 F8 C5 CE           movb RL4,0xcec5
0A70A2  49 87                 cmpb RL4,#0x7
0A70A4  2D 2A                 jmpr cc_EQ,0x0a70fa
0A70A6  F3 F8 08 CF           movb RL4,0xcf08
0A70AA  49 82                 cmpb RL4,#0x2
0A70AC  2D 26                 jmpr cc_EQ,0x0a70fa
0A70AE  F3 FA C5 CE           movb RL5,0xcec5
0A70B2  47 FA 09 00           cmpb RL5,#0x9
0A70B6  2D 21                 jmpr cc_EQ,0x0a70fa
0A70B8  A9 69                 movb RL3,[r9]
0A70BA  C0 64                 movbz r4,RL3
0A70BC  66 F4 20 00           and r4,#0x20
0A70C0  2D 08                 jmpr cc_EQ,0x0a70d2
0A70C2  E6 F4 00 41           mov r4,#0x4100
0A70C6  F6 F4 BE C3           mov 0xc3be,r4
0A70CA  E1 98                 movb RL4,0x9
0A70CC  F7 F8 C5 CE           movb 0xcec5,RL4
0A70D0  0D 0E                 jmpr cc_UC,0x0a70ee
0A70D2  F3 F8 C5 CE           movb RL4,0xcec5
0A70D6  49 85                 cmpb RL4,#0x5
0A70D8  3D 07                 jmpr cc_NE,0x0a70e8
0A70DA  E1 2A                 movb RL5,0x2
0A70DC  F7 FA 08 CF           movb 0xcf08,RL5
0A70E0  E1 A6                 movb RL3,0xa
0A70E2  F7 F6 C5 CE           movb 0xcec5,RL3
0A70E6  0D 03                 jmpr cc_UC,0x0a70ee
0A70E8  E1 98                 movb RL4,0x9
0A70EA  F7 F8 C5 CE           movb 0xcec5,RL4
0A70EE  F6 8E B4 C3           mov 0xc3b4,0xff1c
0A70F2  F6 8E B6 C3           mov 0xc3b6,0xff1c
0A70F6  EA 00 40 74           jmpa cc_UC,0x0a7440
0A70FA  F3 F8 C5 CE           movb RL4,0xcec5
0A70FE  47 F8 0B 00           cmpb RL4,#0xb
0A7102  EA E0 34 74           jmpa cc_UGT,0x0a7434
0A7106  C0 84                 movbz r4,RL4
0A7108  5C 14                 shl r4,0x1
0A710A  06 F4 82 09           add r4,#0x982
0A710E  A8 44                 mov r4,r4
0A7110  9C 04                 jmpi cc_UC,r4
0A7112  F2 F4 60 F9           mov r4,0xf960
0A7116  3D 5D                 jmpr cc_NE,0x0a71d2
0A7118  F3 F8 BE CE           movb RL4,0xcebe
0A711C  49 84                 cmpb RL4,#0x4
0A711E  2D 03                 jmpr cc_EQ,0x0a7126
0A7120  F3 FA C1 C3           movb RL5,0xc3c1
0A7124  3D 56                 jmpr cc_NE,0x0a71d2
0A7126  F3 F8 08 CF           movb RL4,0xcf08
0A712A  49 81                 cmpb RL4,#0x1
0A712C  2D 05                 jmpr cc_EQ,0x0a7138
0A712E  F2 F4 B8 C3           mov r4,0xc3b8
0A7132  42 F4 1E FF           cmp r4,0xff1e
0A7136  2D 47                 jmpr cc_EQ,0x0a71c6
0A7138  F2 F4 B8 C3           mov r4,0xc3b8
0A713C  42 F4 1E FF           cmp r4,0xff1e
0A7140  2D 0E                 jmpr cc_EQ,0x0a715e
0A7142  F7 8E 62 F9           movb 0xf962,0xff1c
0A7146  F7 8E 56 F9           movb 0xf956,0xff1c
0A714A  F7 8E C1 C3           movb 0xc3c1,0xff1c
0A714E  F7 8E 05 C3           movb 0xc305,0xff1c
0A7152  F7 8E 08 CF           movb 0xcf08,0xff1c
0A7156  E1 18                 movb RL4,0x1
0A7158  F7 F8 09 CF           movb 0xcf09,RL4
0A715C  0D 02                 jmpr cc_UC,0x0a7162
0A715E  F7 8E 09 CF           movb 0xcf09,0xff1c
0A7162  F2 F4 0A 14           mov r4,0x140a
0A7166  F6 F4 D0 CE           mov 0xced0,r4
0A716A  E0 45                 mov r5,0x4
0A716C  F6 F5 C8 CE           mov 0xcec8,r5
0A7170  E6 F2 D2 CE           mov r2,#0xced2
0A7174  F6 F2 CA CE           mov 0xceca,r2
0A7178  E1 88                 movb RL4,0x8
0A717A  F7 F8 D2 CE           movb 0xced2,RL4
0A717E  F3 FA B8 C3           movb RL5,0xc3b8
0A7182  F7 FA D3 CE           movb 0xced3,RL5
0A7186  F2 F4 B8 C3           mov r4,0xc3b8
0A718A  7C 84                 shr r4,0x8
0A718C  F7 F8 D4 CE           movb 0xced4,RL4
0A7190  F2 F4 AE 13           mov r4,0x13ae
0A7194  F4 64 06 00           movb RL3,[r4+#0x6]
0A7198  D0 65                 movbs r5,RL3
0A719A  5C 45                 shl r5,0x4
0A719C  F7 FA D5 CE           movb 0xced5,RL5
0A71A0  E6 F5 31 00           mov r5,#0x31
0A71A4  F6 F5 CC CE           mov 0xcecc,r5
0A71A8  E6 F3 D7 CE           mov r3,#0xced7
0A71AC  F6 F3 CE CE           mov 0xcece,r3
0A71B0  E1 28                 movb RL4,0x2
0A71B2  F7 F8 C5 CE           movb 0xcec5,RL4
0A71B6  E1 FA                 movb RL5,0xf
0A71B8  B9 A9                 movb [r9],RL5
0A71BA  E6 F4 C8 CE           mov r4,#0xcec8
0A71BE  C4 49 02 00           mov [r9+#0x2],r4
0A71C2  F6 8E BE C3           mov 0xc3be,0xff1c
0A71C6  E6 F4 00 80           mov r4,#0x8000
0A71CA  74 F4 BE C3           or 0xc3be,r4
0A71CE  EA 00 40 74           jmpa cc_UC,0x0a7440
0A71D2  E6 F4 00 41           mov r4,#0x4100
0A71D6  F6 F4 BE C3           mov 0xc3be,r4
0A71DA  EA 00 40 74           jmpa cc_UC,0x0a7440
0A71DE  A9 89                 movb RL4,[r9]
0A71E0  C0 84                 movbz r4,RL4
0A71E2  66 F4 10 00           and r4,#0x10
0A71E6  EA 20 40 74           jmpa cc_EQ,0x0a7440
0A71EA  F2 F4 CE CE           mov r4,0xcece
0A71EE  A9 A4                 movb RL5,[r4]
0A71F0  47 FA 7F 00           cmpb RL5,#0x7f
0A71F4  2D 05                 jmpr cc_EQ,0x0a7200
0A71F6  47 FA 80 00           cmpb RL5,#0x80
0A71FA  2D 3F                 jmpr cc_EQ,0x0a727a
0A71FC  EA 00 FE 72           jmpa cc_UC,0x0a72fe
0A7200  F2 F4 CC CE           mov r4,0xcecc
0A7204  48 45                 cmp r4,#0x5
0A7206  2D 0A                 jmpr cc_EQ,0x0a721c
0A7208  48 44                 cmp r4,#0x4
0A720A  3D 2D                 jmpr cc_NE,0x0a7266
0A720C  F2 F5 CE CE           mov r5,0xcece
0A7210  F4 85 02 00           movb RL4,[r5+#0x2]
0A7214  C0 84                 movbz r4,RL4
0A7216  46 F4 22 00           cmp r4,#0x22
0A721A  2D 25                 jmpr cc_EQ,0x0a7266
0A721C  A9 89                 movb RL4,[r9]
0A721E  77 F8 40 00           orb RL4,#0x40
0A7222  B9 89                 movb [r9],RL4
0A7224  E1 78                 movb RL4,0x7
0A7226  F7 F8 C5 CE           movb 0xcec5,RL4
0A722A  F3 FA 09 CF           movb RL5,0xcf09
0A722E  2D 11                 jmpr cc_EQ,0x0a7252
0A7230  F2 F4 CE CE           mov r4,0xcece
0A7234  F4 64 03 00           movb RL3,[r4+#0x3]
0A7238  C0 65                 movbz r5,RL3
0A723A  F4 64 02 00           movb RL3,[r4+#0x2]
0A723E  C0 62                 movbz r2,RL3
0A7240  5C 82                 shl r2,0x8
0A7242  00 25                 add r2,r5
0A7244  F6 F2 BE C3           mov 0xc3be,r2
0A7248  F4 A4 04 00           movb RL5,[r4+#0x4]
0A724C  F7 FA C6 C3           movb 0xc3c6,RL5
0A7250  0D 04                 jmpr cc_UC,0x0a725a
0A7252  F6 8E BE C3           mov 0xc3be,0xff1c
0A7256  F7 8E C6 C3           movb 0xc3c6,0xff1c
0A725A  F3 F8 C6 C3           movb RL4,0xc3c6
0A725E  F7 F8 07 C3           movb 0xc307,RL4
0A7262  EA 00 40 74           jmpa cc_UC,0x0a7440
0A7266  E6 F4 31 00           mov r4,#0x31
0A726A  F6 F4 CC CE           mov 0xcecc,r4
0A726E  A9 89                 movb RL4,[r9]
0A7270  77 F8 84 00           orb RL4,#0x84
0A7274  B9 89                 movb [r9],RL4
0A7276  EA 00 40 74           jmpa cc_UC,0x0a7440
0A727A  F2 F4 CC CE           mov r4,0xcecc
0A727E  46 F4 31 00           cmp r4,#0x31
0A7282  3D 0E                 jmpr cc_NE,0x0a72a0
0A7284  F2 FC CE CE           mov r12,0xcece
0A7288  DA 0A FE 6B           calls 0x0a6bfe
0A728C  49 80                 cmpb RL4,#0x0
0A728E  3D 28                 jmpr cc_NE,0x0a72e0
0A7290  F2 F4 00 10           mov r4,0x1000
0A7294  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A7298  C0 A5                 movbz r5,RL5
0A729A  66 F5 80 00           and r5,#0x80
0A729E  3D 20                 jmpr cc_NE,0x0a72e0
0A72A0  E1 18                 movb RL4,0x1
0A72A2  F7 F8 C7 C3           movb 0xc3c7,RL4
0A72A6  F2 F4 B8 C3           mov r4,0xc3b8
0A72AA  42 F4 1E FF           cmp r4,0xff1e
0A72AE  2D 09                 jmpr cc_EQ,0x0a72c2
0A72B0  E6 F5 31 00           mov r5,#0x31
0A72B4  F6 F5 CC CE           mov 0xcecc,r5
0A72B8  A9 89                 movb RL4,[r9]
0A72BA  77 F8 84 00           orb RL4,#0x84
0A72BE  B9 89                 movb [r9],RL4
0A72C0  0D 09                 jmpr cc_UC,0x0a72d4
0A72C2  F7 8E C7 C3           movb 0xc3c7,0xff1c
0A72C6  A9 89                 movb RL4,[r9]
0A72C8  77 F8 40 00           orb RL4,#0x40
0A72CC  B9 89                 movb [r9],RL4
0A72CE  E1 78                 movb RL4,0x7
0A72D0  F7 F8 C5 CE           movb 0xcec5,RL4
0A72D4  F3 F8 C7 C3           movb RL4,0xc3c7
0A72D8  F7 F8 08 C3           movb 0xc308,RL4
0A72DC  EA 00 40 74           jmpa cc_UC,0x0a7440
0A72E0  E6 07 D7 CE           mov 0xfe0e,#0xced7
0A72E4  F6 07 BC C3           mov 0xc3bc,0xfe0e
0A72E8  F2 F4 BC C3           mov r4,0xc3bc
0A72EC  F6 F4 4C C1           mov 0xc14c,r4
0A72F0  F6 8E BE C3           mov 0xc3be,0xff1c
0A72F4  E1 48                 movb RL4,0x4
0A72F6  F7 F8 C5 CE           movb 0xcec5,RL4
0A72FA  EA 00 40 74           jmpa cc_UC,0x0a7440
0A72FE  F2 F4 B8 C3           mov r4,0xc3b8
0A7302  42 F4 1E FF           cmp r4,0xff1e
0A7306  2D 0A                 jmpr cc_EQ,0x0a731c
0A7308  E6 F5 31 00           mov r5,#0x31
0A730C  F6 F5 CC CE           mov 0xcecc,r5
0A7310  A9 89                 movb RL4,[r9]
0A7312  77 F8 84 00           orb RL4,#0x84
0A7316  B9 89                 movb [r9],RL4
0A7318  EA 00 40 74           jmpa cc_UC,0x0a7440
0A731C  A9 89                 movb RL4,[r9]
0A731E  77 F8 40 00           orb RL4,#0x40
0A7322  B9 89                 movb [r9],RL4
0A7324  E1 78                 movb RL4,0x7
0A7326  F7 F8 C5 CE           movb 0xcec5,RL4
0A732A  EA 00 40 74           jmpa cc_UC,0x0a7440
0A732E  F2 F4 4C C1           mov r4,0xc14c
0A7332  F6 F4 BC C3           mov 0xc3bc,r4
0A7336  42 F4 1C FF           cmp r4,0xff1c
0A733A  3D 18                 jmpr cc_NE,0x0a736c
0A733C  E0 35                 mov r5,0x3
0A733E  F6 F5 C8 CE           mov 0xcec8,r5
0A7342  E6 F2 D2 CE           mov r2,#0xced2
0A7346  F6 F2 CA CE           mov 0xceca,r2
0A734A  E1 98                 movb RL4,0x9
0A734C  F7 F8 D2 CE           movb 0xced2,RL4
0A7350  F7 8E D3 CE           movb 0xced3,0xff1c
0A7354  F7 8E D4 CE           movb 0xced4,0xff1c
0A7358  F6 8E CC CE           mov 0xcecc,0xff1c
0A735C  A9 A9                 movb RL5,[r9]
0A735E  77 FA 84 00           orb RL5,#0x84
0A7362  B9 A9                 movb [r9],RL5
0A7364  E1 58                 movb RL4,0x5
0A7366  F7 F8 C5 CE           movb 0xcec5,RL4
0A736A  0D 6A                 jmpr cc_UC,0x0a7440
0A736C  F2 F4 BC C3           mov r4,0xc3bc
0A7370  42 F4 1E FF           cmp r4,0xff1e
0A7374  3D 65                 jmpr cc_NE,0x0a7440
0A7376  A9 89                 movb RL4,[r9]
0A7378  77 F8 40 00           orb RL4,#0x40
0A737C  B9 89                 movb [r9],RL4
0A737E  E1 78                 movb RL4,0x7
0A7380  F7 F8 C5 CE           movb 0xcec5,RL4
0A7384  0D 5D                 jmpr cc_UC,0x0a7440
0A7386  F2 F4 B8 C3           mov r4,0xc3b8
0A738A  42 F4 1E FF           cmp r4,0xff1e
0A738E  2D 03                 jmpr cc_EQ,0x0a7396
0A7390  F3 F8 09 CF           movb RL4,0xcf09
0A7394  3D 55                 jmpr cc_NE,0x0a7440
0A7396  F7 8E C5 CE           movb 0xcec5,0xff1c
0A739A  0D 52                 jmpr cc_UC,0x0a7440
0A739C  DA 0A A8 63           calls 0x0a63a8
0A73A0  F2 FC 58 14           mov r12,0x1458
0A73A4  DA 0B D8 51           calls 0x0b51d8
0A73A8  E0 1C                 mov r12,0x1
0A73AA  DA 0A A6 66           calls 0x0a66a6
0A73AE  F2 F4 3E F9           mov r4,0xf93e
0A73B2  F6 F4 8C CE           mov 0xce8c,r4
0A73B6  E1 B8                 movb RL4,0xb
0A73B8  F7 F8 C5 CE           movb 0xcec5,RL4
0A73BC  0D 41                 jmpr cc_UC,0x0a7440
0A73BE  F2 F4 8C CE           mov r4,0xce8c
0A73C2  42 F4 3E F9           cmp r4,0xf93e
0A73C6  9D 06                 jmpr cc_NC,0x0a73d4
0A73C8  F2 F4 8C CE           mov r4,0xce8c
0A73CC  22 F4 3E F9           sub r4,0xf93e
0A73D0  28 41                 sub r4,#0x1
0A73D2  0D 04                 jmpr cc_UC,0x0a73dc
0A73D4  F2 F4 8C CE           mov r4,0xce8c
0A73D8  22 F4 3E F9           sub r4,0xf93e
0A73DC  46 F4 46 00           cmp r4,#0x46
0A73E0  8D 0D                 jmpr cc_C,0x0a73fc
0A73E2  F6 8E 8C CE           mov 0xce8c,0xff1c
0A73E6  E1 48                 movb RL4,0x4
0A73E8  F7 F8 08 CF           movb 0xcf08,RL4
0A73EC  E1 9A                 movb RL5,0x9
0A73EE  F7 FA C5 CE           movb 0xcec5,RL5
0A73F2  E6 F4 00 40           mov r4,#0x4000
0A73F6  F6 F4 BE C3           mov 0xc3be,r4
0A73FA  0D 22                 jmpr cc_UC,0x0a7440
0A73FC  DA 0A 7E 6A           calls 0x0a6a7e
0A7400  49 80                 cmpb RL4,#0x0
0A7402  3D 04                 jmpr cc_NE,0x0a740c
0A7404  E0 0C                 mov r12,0x0
0A7406  DA 0A A6 66           calls 0x0a66a6
0A740A  0D 1A                 jmpr cc_UC,0x0a7440
0A740C  F7 8E 08 CF           movb 0xcf08,0xff1c
0A7410  E1 98                 movb RL4,0x9
0A7412  F7 F8 C5 CE           movb 0xcec5,RL4
0A7416  E6 F4 00 45           mov r4,#0x4500
0A741A  F6 F4 BE C3           mov 0xc3be,r4
0A741E  F6 8E 8C CE           mov 0xce8c,0xff1c
0A7422  E7 F8 73 00           movb RL4,#0x73
0A7426  F7 F8 C0 C3           movb 0xc3c0,RL4
0A742A  E7 FA 73 00           movb RL5,#0x73
0A742E  F7 FA FC C2           movb 0xc2fc,RL5
0A7432  0D 06                 jmpr cc_UC,0x0a7440
0A7434  F6 8E B4 C3           mov 0xc3b4,0xff1c
0A7438  F6 8E B6 C3           mov 0xc3b6,0xff1c
0A743C  F7 8E C5 CE           movb 0xcec5,0xff1c
0A7440  BE 88                 bclr 0xff10,0xb
0A7442  E6 F1 B4 C3           mov r1,#0xc3b4
0A7446  E6 F2 54 C1           mov r2,#0xc154
0A744A  E8 21                 mov [r2],[r1+]
0A744C  08 22                 add r2,#0x2
0A744E  C8 21                 mov [r2],[r1]
0A7450  BF 88                 bset 0xff10,0xb
0A7452  F2 F4 BE C3           mov r4,0xc3be
0A7456  F6 F4 50 C1           mov 0xc150,r4
0A745A  F3 F8 C5 CE           movb RL4,0xcec5
0A745E  2D 02                 jmpr cc_EQ,0x0a7464
0A7460  E1 18                 movb RL4,0x1
0A7462  0D 01                 jmpr cc_UC,0x0a7466
0A7464  E1 08                 movb RL4,0x0
0A7466  98 90                 mov r9,[r0+]
0A7468  DB 00                 rets


; ===== function task62_main @ 0a746a =====
0A746A  F2 F0 40 00           mov r0,0x40
0A746E  26 F0 34 00           sub r0,#0x34
0A7472  84 00 72 FB           mov [r0],0xfb72
0A7476  F6 F0 72 FB           mov 0xfb72,r0
0A747A  F2 F0 40 00           mov r0,0x40
0A747E  42 F0 72 FB           cmp r0,0xfb72
0A7482  9D 05                 jmpr cc_NC,0x0a748e
0A7484  BE 88                 bclr 0xff10,0xb
0A7486  E6 07 25 00           mov 0xfe0e,#0x25
0A748A  FA 00 D6 02           jmps 0x0002d6
0A748E  C6 4B 44 00           scxt 0xfe96,#0x44
0A7492  F6 4B E0 DB           mov 0xdbe0,0xfe96
0A7496  F2 F4 00 10           mov r4,0x1000
0A749A  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A749E  C0 A5                 movbz r5,RL5
0A74A0  66 F5 40 00           and r5,#0x40
0A74A4  EA 20 AC 77           jmpa cc_EQ,0x0a77ac
0A74A8  F3 F8 05 C3           movb RL4,0xc305
0A74AC  F7 F8 C1 C3           movb 0xc3c1,RL4
0A74B0  F3 FA 44 C3           movb RL5,0xc344
0A74B4  F7 FA C4 C3           movb 0xc3c4,RL5
0A74B8  49 80                 cmpb RL4,#0x0
0A74BA  EA 30 D2 75           jmpa cc_NE,0x0a75d2
0A74BE  49 A0                 cmpb RL5,#0x0
0A74C0  EA 30 D2 75           jmpa cc_NE,0x0a75d2
0A74C4  F3 F6 FC C2           movb RL3,0xc2fc
0A74C8  F7 F6 C0 C3           movb 0xc3c0,RL3
0A74CC  E6 F4 10 D9           mov r4,#0xd910
0A74D0  A8 54                 mov r5,[r4]
0A74D2  66 F5 FF FB           and r5,#0xfbff
0A74D6  E6 F4 10 D9           mov r4,#0xd910
0A74DA  B8 54                 mov [r4],r5
0A74DC  F2 F4 00 10           mov r4,0x1000
0A74E0  F4 A4 18 00           movb RL5,[r4+#0x18]
0A74E4  69 A1                 andb RL5,#0x1
0A74E6  EA 30 D2 75           jmpa cc_NE,0x0a75d2
0A74EA  F2 F5 AE 13           mov r5,0x13ae
0A74EE  A9 85                 movb RL4,[r5]
0A74F0  47 F8 69 00           cmpb RL4,#0x69
0A74F4  2D 6E                 jmpr cc_EQ,0x0a75d2
0A74F6  F3 F8 C0 C3           movb RL4,0xc3c0
0A74FA  47 F8 60 00           cmpb RL4,#0x60
0A74FE  2D 69                 jmpr cc_EQ,0x0a75d2
0A7500  F2 F4 48 F9           mov r4,0xf948
0A7504  F6 F4 60 F9           mov 0xf960,r4
0A7508  F3 F8 BF CE           movb RL4,0xcebf
0A750C  49 84                 cmpb RL4,#0x4
0A750E  ED 5E                 jmpr cc_UGT,0x0a75cc
0A7510  C0 84                 movbz r4,RL4
0A7512  5C 14                 shl r4,0x1
0A7514  06 F4 9A 09           add r4,#0x99a
0A7518  A8 44                 mov r4,r4
0A751A  9C 04                 jmpi cc_UC,r4
0A751C  F2 F4 60 F9           mov r4,0xf960
0A7520  3D 58                 jmpr cc_NE,0x0a75d2
0A7522  F2 F5 3E F9           mov r5,0xf93e
0A7526  F6 F5 8E CE           mov 0xce8e,r5
0A752A  E1 28                 movb RL4,0x2
0A752C  F7 F8 BF CE           movb 0xcebf,RL4
0A7530  0D 50                 jmpr cc_UC,0x0a75d2
0A7532  F2 F4 60 F9           mov r4,0xf960
0A7536  2D 04                 jmpr cc_EQ,0x0a7540
0A7538  E1 18                 movb RL4,0x1
0A753A  F7 F8 BF CE           movb 0xcebf,RL4
0A753E  0D 49                 jmpr cc_UC,0x0a75d2
0A7540  F2 F4 8E CE           mov r4,0xce8e
0A7544  42 F4 3E F9           cmp r4,0xf93e
0A7548  9D 06                 jmpr cc_NC,0x0a7556
0A754A  F2 F4 8E CE           mov r4,0xce8e
0A754E  22 F4 3E F9           sub r4,0xf93e
0A7552  28 41                 sub r4,#0x1
0A7554  0D 04                 jmpr cc_UC,0x0a755e
0A7556  F2 F4 8E CE           mov r4,0xce8e
0A755A  22 F4 3E F9           sub r4,0xf93e
0A755E  F2 F5 8A 13           mov r5,0x138a
0A7562  D4 25 08 00           mov r2,[r5+#0x8]
0A7566  40 42                 cmp r4,r2
0A7568  8D 34                 jmpr cc_C,0x0a75d2
0A756A  F3 F8 FC C2           movb RL4,0xc2fc
0A756E  F7 F8 C0 C3           movb 0xc3c0,RL4
0A7572  67 F8 7F 00           andb RL4,#0x7f
0A7576  F7 F8 C0 C3           movb 0xc3c0,RL4
0A757A  F7 F8 FC C2           movb 0xc2fc,RL4
0A757E  E6 F4 10 D9           mov r4,#0xd910
0A7582  A8 24                 mov r2,[r4]
0A7584  66 F2 00 40           and r2,#0x4000
0A7588  E6 F4 10 D9           mov r4,#0xd910
0A758C  B8 24                 mov [r4],r2
0A758E  E1 38                 movb RL4,0x3
0A7590  F7 F8 BF CE           movb 0xcebf,RL4
0A7594  0D 1E                 jmpr cc_UC,0x0a75d2
0A7596  F2 F4 8A 13           mov r4,0x138a
0A759A  D4 54 10 00           mov r5,[r4+#0x10]
0A759E  42 F5 60 F9           cmp r5,0xf960
0A75A2  ED 17                 jmpr cc_UGT,0x0a75d2
0A75A4  DA 0A A8 63           calls 0x0a63a8
0A75A8  E1 18                 movb RL4,0x1
0A75AA  F7 F8 C1 C3           movb 0xc3c1,RL4
0A75AE  E1 1A                 movb RL5,0x1
0A75B0  F7 FA 05 C3           movb 0xc305,RL5
0A75B4  E1 46                 movb RL3,0x4
0A75B6  F7 F6 BF CE           movb 0xcebf,RL3
0A75BA  E6 F4 10 D9           mov r4,#0xd910
0A75BE  A8 54                 mov r5,[r4]
0A75C0  76 F5 00 80           or r5,#0x8000
0A75C4  E6 F4 10 D9           mov r4,#0xd910
0A75C8  B8 54                 mov [r4],r5
0A75CA  0D 03                 jmpr cc_UC,0x0a75d2
0A75CC  E1 18                 movb RL4,0x1
0A75CE  F7 F8 BF CE           movb 0xcebf,RL4
0A75D2  F3 F8 C1 C3           movb RL4,0xc3c1
0A75D6  EA 20 00 77           jmpa cc_EQ,0x0a7700
0A75DA  F3 FA 08 CF           movb RL5,0xcf08
0A75DE  49 A2                 cmpb RL5,#0x2
0A75E0  EA 20 00 77           jmpa cc_EQ,0x0a7700
0A75E4  E6 F4 10 D9           mov r4,#0xd910
0A75E8  A8 54                 mov r5,[r4]
0A75EA  76 F5 00 04           or r5,#0x400
0A75EE  E6 F4 10 D9           mov r4,#0xd910
0A75F2  B8 54                 mov [r4],r5
0A75F4  DA 0A D6 68           calls 0x0a68d6
0A75F8  F2 F4 9A C1           mov r4,0xc19a
0A75FC  F6 F4 AE C3           mov 0xc3ae,r4
0A7600  48 40                 cmp r4,#0x0
0A7602  2D 04                 jmpr cc_EQ,0x0a760c
0A7604  E1 18                 movb RL4,0x1
0A7606  F7 F8 C3 CE           movb 0xcec3,RL4
0A760A  0D 0D                 jmpr cc_UC,0x0a7626
0A760C  F3 F8 C3 CE           movb RL4,0xcec3
0A7610  2D 0A                 jmpr cc_EQ,0x0a7626
0A7612  F3 FA BE CE           movb RL5,0xcebe
0A7616  49 A4                 cmpb RL5,#0x4
0A7618  2D 06                 jmpr cc_EQ,0x0a7626
0A761A  F2 FC 58 14           mov r12,0x1458
0A761E  DA 0B D8 51           calls 0x0b51d8
0A7622  F7 8E C3 CE           movb 0xcec3,0xff1c
0A7626  F3 F8 BE CE           movb RL4,0xcebe
0A762A  49 81                 cmpb RL4,#0x1
0A762C  EA 20 A8 76           jmpa cc_EQ,0x0a76a8
0A7630  49 82                 cmpb RL4,#0x2
0A7632  2D 07                 jmpr cc_EQ,0x0a7642
0A7634  49 83                 cmpb RL4,#0x3
0A7636  2D 0F                 jmpr cc_EQ,0x0a7656
0A7638  49 85                 cmpb RL4,#0x5
0A763A  EA 20 96 76           jmpa cc_EQ,0x0a7696
0A763E  EA 00 D4 76           jmpa cc_UC,0x0a76d4
0A7642  DA 0A 7E 6A           calls 0x0a6a7e
0A7646  49 80                 cmpb RL4,#0x0
0A7648  EA 30 D4 76           jmpa cc_NE,0x0a76d4
0A764C  E0 0C                 mov r12,0x0
0A764E  DA 0A A6 66           calls 0x0a66a6
0A7652  EA 00 D4 76           jmpa cc_UC,0x0a76d4
0A7656  DA 0A 7E 6A           calls 0x0a6a7e
0A765A  49 80                 cmpb RL4,#0x0
0A765C  EA 30 D4 76           jmpa cc_NE,0x0a76d4
0A7660  6F 88                 bset 0xff10,0x6
0A7662  06 08 20 00           add 0xfe10,#0x20
0A7666  CC 00                 nop
0A7668  4A 0B F0 00           bmov r0,0x0,0xfd16,0x0
0A766C  4A 88 F0 62           bmov r0,0x2,0xff10,0x6
0A7670  E6 F3 A8 00           mov r3,#0xa8
0A7674  E6 F2 FE 16           mov r2,#0x16fe
0A7678  F2 F1 44 15           mov r1,0x1544
0A767C  DA 09 12 6A           calls 0x096a12
0A7680  4A F0 88 06           bmov 0xff10,0x6,r0,0x0
0A7684  26 08 20 00           sub 0xfe10,#0x20
0A7688  4A 88 0B 60           bmov 0xfd16,0x0,0xff10,0x6
0A768C  E1 48                 movb RL4,0x4
0A768E  F7 F8 BE CE           movb 0xcebe,RL4
0A7692  EA 00 D4 76           jmpa cc_UC,0x0a76d4
0A7696  DA 0A 7E 6A           calls 0x0a6a7e
0A769A  49 80                 cmpb RL4,#0x0
0A769C  EA 30 D4 76           jmpa cc_NE,0x0a76d4
0A76A0  DA 0A D8 67           calls 0x0a67d8
0A76A4  EA 00 D4 76           jmpa cc_UC,0x0a76d4
0A76A8  F6 8E B4 C3           mov 0xc3b4,0xff1c
0A76AC  F6 8E B6 C3           mov 0xc3b6,0xff1c
0A76B0  BE 88                 bclr 0xff10,0xb
0A76B2  E6 F1 B4 C3           mov r1,#0xc3b4
0A76B6  E6 F2 54 C1           mov r2,#0xc154
0A76BA  E8 21                 mov [r2],[r1+]
0A76BC  08 22                 add r2,#0x2
0A76BE  C8 21                 mov [r2],[r1]
0A76C0  BF 88                 bset 0xff10,0xb
0A76C2  F7 8E C5 CE           movb 0xcec5,0xff1c
0A76C6  F2 FC 58 14           mov r12,0x1458
0A76CA  DA 0B D8 51           calls 0x0b51d8
0A76CE  E0 1C                 mov r12,0x1
0A76D0  DA 0A A6 66           calls 0x0a66a6
0A76D4  F2 F4 8A 13           mov r4,0x138a
0A76D8  F4 A4 15 00           movb RL5,[r4+#0x15]
0A76DC  47 FA 27 00           cmpb RL5,#0x27
0A76E0  3D 0F                 jmpr cc_NE,0x0a7700
0A76E2  E6 F5 7E E9           mov r5,#0xe97e
0A76E6  84 05 BC CE           mov [r5],0xcebc
0A76EA  C2 F4 A2 CE           movbz r4,0xcea2
0A76EE  66 F4 10 00           and r4,#0x10
0A76F2  C2 F5 BE CE           movbz r5,0xcebe
0A76F6  5C 85                 shl r5,0x8
0A76F8  00 54                 add r5,r4
0A76FA  E6 F4 80 E9           mov r4,#0xe980
0A76FE  B8 54                 mov [r4],r5
0A7700  F3 F8 08 CF           movb RL4,0xcf08
0A7704  49 83                 cmpb RL4,#0x3
0A7706  2D 0C                 jmpr cc_EQ,0x0a7720
0A7708  F3 FA C4 C3           movb RL5,0xc3c4
0A770C  3D 09                 jmpr cc_NE,0x0a7720
0A770E  DA 0A 3A 70           calls 0x0a703a
0A7712  49 80                 cmpb RL4,#0x0
0A7714  EA 30 54 77           jmpa cc_NE,0x0a7754
0A7718  DA 0A BC 6C           calls 0x0a6cbc
0A771C  EA 00 54 77           jmpa cc_UC,0x0a7754
0A7720  F6 8E B4 C3           mov 0xc3b4,0xff1c
0A7724  F6 8E B6 C3           mov 0xc3b6,0xff1c
0A7728  F6 8E B0 C3           mov 0xc3b0,0xff1c
0A772C  F6 8E B2 C3           mov 0xc3b2,0xff1c
0A7730  BE 88                 bclr 0xff10,0xb
0A7732  E6 F1 B4 C3           mov r1,#0xc3b4
0A7736  E6 F2 54 C1           mov r2,#0xc154
0A773A  E8 21                 mov [r2],[r1+]
0A773C  08 22                 add r2,#0x2
0A773E  C8 21                 mov [r2],[r1]
0A7740  BF 88                 bset 0xff10,0xb
0A7742  BE 88                 bclr 0xff10,0xb
0A7744  E6 F1 B0 C3           mov r1,#0xc3b0
0A7748  E6 F2 58 C1           mov r2,#0xc158
0A774C  E8 21                 mov [r2],[r1+]
0A774E  08 22                 add r2,#0x2
0A7750  C8 21                 mov [r2],[r1]
0A7752  BF 88                 bset 0xff10,0xb
0A7754  F3 F8 56 F9           movb RL4,0xf956
0A7758  F7 F8 62 F9           movb 0xf962,RL4
0A775C  49 80                 cmpb RL4,#0x0
0A775E  2D 09                 jmpr cc_EQ,0x0a7772
0A7760  E6 F4 10 D9           mov r4,#0xd910
0A7764  A8 54                 mov r5,[r4]
0A7766  76 F5 08 00           or r5,#0x8
0A776A  E6 F4 10 D9           mov r4,#0xd910
0A776E  B8 54                 mov [r4],r5
0A7770  0D 08                 jmpr cc_UC,0x0a7782
0A7772  E6 F4 10 D9           mov r4,#0xd910
0A7776  A8 54                 mov r5,[r4]
0A7778  66 F5 F7 FF           and r5,#0xfff7
0A777C  E6 F4 10 D9           mov r4,#0xd910
0A7780  B8 54                 mov [r4],r5
0A7782  DA 0A 2C 60           calls 0x0a602c
0A7786  48 40                 cmp r4,#0x0
0A7788  2D 09                 jmpr cc_EQ,0x0a779c
0A778A  E6 F4 10 D9           mov r4,#0xd910
0A778E  A8 54                 mov r5,[r4]
0A7790  76 F5 00 20           or r5,#0x2000
0A7794  E6 F4 10 D9           mov r4,#0xd910
0A7798  B8 54                 mov [r4],r5
0A779A  0D 08                 jmpr cc_UC,0x0a77ac
0A779C  E6 F4 10 D9           mov r4,#0xd910
0A77A0  A8 54                 mov r5,[r4]
0A77A2  66 F5 FF DF           and r5,#0xdfff
0A77A6  E6 F4 10 D9           mov r4,#0xd910
0A77AA  B8 54                 mov [r4],r5
0A77AC  FC 4B                 pop 0xfe96
0A77AE  F6 4B E0 DB           mov 0xdbe0,0xfe96
0A77B2  F2 F0 40 00           mov r0,0x40
0A77B6  26 F0 34 00           sub r0,#0x34
0A77BA  94 00 72 FB           mov 0xfb72,[r0]
0A77BE  BE 88                 bclr 0xff10,0xb
0A77C0  FA 00 30 08           jmps 0x000830


