0A5472  42 F0 72 FB           cmp r0,0xfb72
0A5476  9D 05                 jmpr cc_NC,0x0a5482
0A5478  BE 88                 bclr 0xff10,0xb
0A547A  E6 07 25 00           mov 0xfe0e,#0x25
0A547E  FA 00 D6 02           jmps 0x0002d6
0A5482  A8 4C                 mov r4,[r12]
0A5484  7C 14                 shr r4,0x1
0A5486  A8 5C                 mov r5,[r12]
0A5488  7A F5 F5 20           bxor r5,0x0,r5,0x2
0A548C  7A F5 F5 53           bxor r5,0x3,r5,0x5
0A5490  7A F5 F5 30           bxor r5,0x0,r5,0x3
0A5494  A8 3C                 mov r3,[r12]
0A5496  3D 02                 jmpr cc_NE,0x0a549c
0A5498  E0 13                 mov r3,0x1
0A549A  0D 01                 jmpr cc_UC,0x0a549e
0A549C  E0 03                 mov r3,0x0
0A549E  5A F3 F5 00           bor r5,0x0,r3,0x0
0A54A2  4A F5 F4 0F           bmov r4,0xf,r5,0x0
0A54A6  B8 4C                 mov [r12],r4
0A54A8  DB 00                 rets
0A54AA  42 F0 72 FB           cmp r0,0xfb72
0A54AE  9D 05                 jmpr cc_NC,0x0a54ba
0A54B0  BE 88                 bclr 0xff10,0xb
0A54B2  E6 07 25 00           mov 0xfe0e,#0x25
0A54B6  FA 00 D6 02           jmps 0x0002d6
0A54BA  F3 F8 C1 CE           movb RL4,0xcec1
0A54BE  49 81                 cmpb RL4,#0x1
0A54C0  2D 05                 jmpr cc_EQ,0x0a54cc
0A54C2  49 82                 cmpb RL4,#0x2
0A54C4  2D 08                 jmpr cc_EQ,0x0a54d6
0A54C6  49 83                 cmpb RL4,#0x3
0A54C8  2D 0B                 jmpr cc_EQ,0x0a54e0
0A54CA  0D 0E                 jmpr cc_UC,0x0a54e8
0A54CC  F2 F4 78 CE           mov r4,0xce78
0A54D0  F6 F4 7E CE           mov 0xce7e,r4
0A54D4  0D 09                 jmpr cc_UC,0x0a54e8
0A54D6  F2 F4 7A CE           mov r4,0xce7a
0A54DA  F6 F4 7E CE           mov 0xce7e,r4
0A54DE  0D 04                 jmpr cc_UC,0x0a54e8
0A54E0  F2 F4 7C CE           mov r4,0xce7c
0A54E4  F6 F4 7E CE           mov 0xce7e,r4
0A54E8  F3 F8 C1 CE           movb RL4,0xcec1
0A54EC  49 83                 cmpb RL4,#0x3
0A54EE  9D 04                 jmpr cc_NC,0x0a54f8
0A54F0  09 81                 addb RL4,#0x1
0A54F2  F7 F8 C1 CE           movb 0xcec1,RL4
0A54F6  0D 03                 jmpr cc_UC,0x0a54fe
0A54F8  E1 18                 movb RL4,0x1
0A54FA  F7 F8 C1 CE           movb 0xcec1,RL4
0A54FE  E0 1C                 mov r12,0x1
0A5500  DA 0A 06 55           calls 0x0a5506
0A5504  DB 00                 rets
0A5506  42 F0 72 FB           cmp r0,0xfb72
0A550A  9D 05                 jmpr cc_NC,0x0a5516
0A550C  BE 88                 bclr 0xff10,0xb
0A550E  E6 07 25 00           mov 0xfe0e,#0x25
0A5512  FA 00 D6 02           jmps 0x0002d6
0A5516  F2 F4 3E C1           mov r4,0xc13e
0A551A  F6 F4 AA C3           mov 0xc3aa,r4
0A551E  F0 4C                 mov r4,r12
0A5520  49 81                 cmpb RL4,#0x1
0A5522  3D 32                 jmpr cc_NE,0x0a5588
0A5524  F2 F4 AA C3           mov r4,0xc3aa
0A5528  F0 54                 mov r5,r4
0A552A  BC F5                 ashr r5,0xf
0A552C  F0 54                 mov r5,r4
0A552E  F2 F4 1C FF           mov r4,0xff1c
0A5532  F2 FA 7E CE           mov r10,0xce7e
0A5536  E0 0B                 mov r11,0x0
0A5538  70 4A                 or r4,r10
0A553A  70 5B                 or r5,r11
0A553C  F6 F4 80 CE           mov 0xce80,r4
0A5540  F6 F5 82 CE           mov 0xce82,r5
0A5544  00 44                 add r4,r4
0A5546  10 55                 addc r5,r5
0A5548  88 40                 mov [-r0],r4
0A554A  88 50                 mov [-r0],r5
0A554C  F2 F4 AA C3           mov r4,0xc3aa
0A5550  66 F4 00 80           and r4,#0x8000
0A5554  2D 02                 jmpr cc_EQ,0x0a555a
0A5556  E0 14                 mov r4,0x1
0A5558  0D 01                 jmpr cc_UC,0x0a555c
0A555A  E0 04                 mov r4,0x0
0A555C  F0 54                 mov r5,r4
0A555E  BC F5                 ashr r5,0xf
0A5560  98 B0                 mov r11,[r0+]
0A5562  98 A0                 mov r10,[r0+]
0A5564  70 A4                 or r10,r4
0A5566  70 B5                 or r11,r5
0A5568  F6 FA 80 CE           mov 0xce80,r10
0A556C  F6 FB 82 CE           mov 0xce82,r11
0A5570  F2 F4 AE 13           mov r4,0x13ae
0A5574  D4 54 04 00           mov r5,[r4+#0x4]
0A5578  F2 F2 AA C3           mov r2,0xc3aa
0A557C  76 F2 42 A5           or r2,#0xa542
0A5580  50 25                 xor r2,r5
0A5582  91 20                 cpl r2
0A5584  F6 F2 84 CE           mov 0xce84,r2
0A5588  F2 F4 10 DC           mov r4,0xdc10
0A558C  F6 F4 12 DC           mov 0xdc12,r4
0A5590  E1 78                 movb RL4,0x7
0A5592  F2 F5 12 DC           mov r5,0xdc12
0A5596  24 8F 12 DC           sub 0xdc12,0xff1e
0A559A  B9 85                 movb [r5],RL4
0A559C  24 8F 12 DC           sub 0xdc12,0xff1e
0A55A0  E7 F8 D7 00           movb RL4,#0xd7
0A55A4  F2 F5 12 DC           mov r5,0xdc12
0A55A8  24 8F 12 DC           sub 0xdc12,0xff1e
0A55AC  B9 85                 movb [r5],RL4
0A55AE  F2 F4 80 CE           mov r4,0xce80
0A55B2  F2 F5 82 CE           mov r5,0xce82
0A55B6  F0 45                 mov r4,r5
0A55B8  BC F5                 ashr r5,0xf
0A55BA  7C 84                 shr r4,0x8
0A55BC  F2 F5 12 DC           mov r5,0xdc12
0A55C0  24 8F 12 DC           sub 0xdc12,0xff1e
0A55C4  B9 85                 movb [r5],RL4
0A55C6  F2 F4 80 CE           mov r4,0xce80
0A55CA  F2 F5 82 CE           mov r5,0xce82
0A55CE  F0 45                 mov r4,r5
0A55D0  BC F5                 ashr r5,0xf
0A55D2  F2 F5 12 DC           mov r5,0xdc12
0A55D6  24 8F 12 DC           sub 0xdc12,0xff1e
0A55DA  B9 85                 movb [r5],RL4
0A55DC  F2 F4 80 CE           mov r4,0xce80
0A55E0  7C 84                 shr r4,0x8
0A55E2  F2 F5 12 DC           mov r5,0xdc12
0A55E6  24 8F 12 DC           sub 0xdc12,0xff1e
0A55EA  B9 85                 movb [r5],RL4
0A55EC  F2 F4 80 CE           mov r4,0xce80
0A55F0  F2 F5 12 DC           mov r5,0xdc12
0A55F4  24 8F 12 DC           sub 0xdc12,0xff1e
0A55F8  B9 85                 movb [r5],RL4
0A55FA  DB 00                 rets
