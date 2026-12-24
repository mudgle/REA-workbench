090082  EC F5                 push r5
090084  F2 F4 1E FF           mov r4,0xff1e
090088  99 A1                 movb RL5,[r1+]
09008A  49 AA                 cmpb RL5,[r2]
09008C  6A 88 F4 30           band r4,0x0,0xff10,0x3
090090  49 AB                 cmpb RL5,[r3]
090092  6A 88 F4 31           band r4,0x1,0xff10,0x3
090096  99 A2                 movb RL5,[r2+]
090098  49 AF                 cmpb RL5,[r3+]
09009A  6A 88 F4 32           band r4,0x2,0xff10,0x3
09009E  28 01                 sub r0,#0x1
0900A0  3D F3                 jmpr cc_NE,0x090088
0900A2  FC F5                 pop r5
0900A4  DB 00                 rets
0900A6  E0 04                 mov r4,0x0
0900A8  59 8D                 xorb RL4,[r1+]
0900AA  28 01                 sub r0,#0x1
0900AC  3D FD                 jmpr cc_NE,0x0900a8
0900AE  F1 98                 movb RH4,RL4
0900B0  59 89                 xorb RL4,[r1]
0900B2  21 84                 subb RL4,RL2
0900B4  51 94                 xorb RH4,RL2
0900B6  DB 00                 rets
0900B8  09 8D                 addb RL4,[r1+]
0900BA  02 F2 1E FF           add r2,0xff1e
0900BE  3D FC                 jmpr cc_NE,0x0900b8
0900C0  57 F8 DA 00           xorb RL4,#0xda
0900C4  DB 00                 rets
0900C6  06 F4 00 C8           add r4,#0xc800
0900CA  B8 41                 mov [r1],r4
0900CC  E0 04                 mov r4,0x0
0900CE  DB 00                 rets
0900E6  F2 F1 1C FF           mov r1,0xff1c
0900EA  A8 34                 mov r3,[r4]
0900EC  B8 35                 mov [r5],r3
0900EE  08 12                 add r1,#0x2
0900F0  08 42                 add r4,#0x2
0900F2  08 52                 add r5,#0x2
0900F4  40 12                 cmp r1,r2
0900F6  8D F9                 jmpr cc_C,0x0900ea
0900F8  DB 00                 rets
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
090178  D6 F5 0E 00           scxt r5,0xe
09017C  F2 F2 0C 00           mov r2,0xc
090180  DC 45                 extp r5, #0x1
090182  98 02                 mov r0,[r2+]
090184  40 10                 cmp r1,r0
090186  9D 0F                 jmpr cc_NC,0x0901a6
090188  5C 11                 shl r1,0x1
09018A  00 12                 add r1,r2
09018C  5C 10                 shl r0,0x1
09018E  DC 65                 extp r5, #0x3
090190  A8 41                 mov r4,[r1]
090192  00 10                 add r1,r0
090194  A8 31                 mov r3,[r1]
090196  00 10                 add r1,r0
090198  DC 65                 extp r5, #0x3
09019A  A8 21                 mov r2,[r1]
09019C  00 10                 add r1,r0
09019E  A8 01                 mov r0,[r1]
0901A0  A8 00                 mov r0,r0
0901A2  FC F5                 pop r5
0901A4  DB 00                 rets
0901A6  E6 F4 FF FF           mov r4,#0xffff
0901AA  FC F5                 pop r5
0901AC  DB 00                 rets
0901AE  F6 F0 0E FE           mov 0xfe0e,r0
0901B2  F6 F1 0C FE           mov 0xfe0c,r1
0901B6  42 F3 1C FF           cmp r3,0xff1c
0901BA  ED 07                 jmpr cc_UGT,0x0901ca
0901BC  7B 22                 divlu r2
0901BE  F2 F0 0E FE           mov r0,0xfe0e
0901C2  40 04                 cmp r0,r4
0901C4  8D 01                 jmpr cc_C,0x0901c8
0901C6  F0 04                 mov r0,r4
0901C8  0D 10                 jmpr cc_UC,0x0901ea
0901CA  F2 F1 1C FF           mov r1,0xff1c
0901CE  42 F3 1C FF           cmp r3,0xff1c
0901D2  2D 07                 jmpr cc_EQ,0x0901e2
0901D4  F0 03                 mov r0,r3
0901D6  7C 12                 shr r2,0x1
0901D8  7C 13                 shr r3,0x1
0901DA  5C F0                 shl r0,0xf
0901DC  70 20                 or r2,r0
0901DE  08 11                 add r1,#0x1
0901E0  0D F6                 jmpr cc_UC,0x0901ce
0901E2  7B 22                 divlu r2
0901E4  F2 F0 0E FE           mov r0,0xfe0e
0901E8  6C 01                 shr r0,r1
0901EA  DB 00                 rets
090202  9F E0                 bset 0xffc0,0x9
090204  9F E1                 bset 0xffc2,0x9
090206  8E E1                 bclr 0xffc2,0x8
090208  E6 F2 20 00           mov r2,#0x20
09020C  DA 09 0A 2A           calls 0x092a0a
090210  8A E0 06 80           jb 0xffc0,0x8,0x090220
090214  9E E0                 bclr 0xffc0,0x9
090216  DA 09 0A 2A           calls 0x092a0a
09021A  9F E0                 bset 0xffc0,0x9
09021C  28 21                 sub r2,#0x1
09021E  3D F6                 jmpr cc_NE,0x09020c
090220  DB 00                 rets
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
090246  9E E0                 bclr 0xffc0,0x9
090248  8F E1                 bset 0xffc2,0x8
09024A  DA 09 0A 2A           calls 0x092a0a
09024E  9F E0                 bset 0xffc0,0x9
090250  DA 09 0A 2A           calls 0x092a0a
090254  8E E1                 bclr 0xffc2,0x8
090256  DA 09 0A 2A           calls 0x092a0a
09025A  3A E0 29 82           bmovn 0xfd52,0x2,0xffc0,0x8
09025E  4A 88 F2 3F           bmov r2,0xf,0xff10,0x3
090262  DB 00                 rets
090264  9E E0                 bclr 0xffc0,0x9
090266  3A F4 E1 F8           bmovn 0xffc2,0x8,r4,0xf
09026A  DA 09 0A 2A           calls 0x092a0a
09026E  9F E0                 bset 0xffc0,0x9
090270  DA 09 0A 2A           calls 0x092a0a
090274  5C 14                 shl r4,0x1
090276  3D F6                 jmpr cc_NE,0x090264
090278  3A E0 29 82           bmovn 0xfd52,0x2,0xffc0,0x8
09027C  5A 88 F2 0F           bor r2,0xf,0xff10,0x0
090280  DB 00                 rets
090282  7F F4                 bset r4,0x7
090284  E1 09                 movb RH4,0x0
090286  9E E0                 bclr 0xffc0,0x9
090288  8E E1                 bclr 0xffc2,0x8
09028A  DA 09 0A 2A           calls 0x092a0a
09028E  9F E0                 bset 0xffc0,0x9
090290  DA 09 0A 2A           calls 0x092a0a
090294  4A E0 F4 8F           bmov r4,0xf,0xffc0,0x8
090298  9E E0                 bclr 0xffc0,0x9
09029A  1C 14                 rol r4,0x1
09029C  7D F6                 jmpr cc_NN,0x09028a
09029E  3A F4 E1 E8           bmovn 0xffc2,0x8,r4,0xe
0902A2  DA 09 0A 2A           calls 0x092a0a
0902A6  9F E0                 bset 0xffc0,0x9
0902A8  DA 09 0A 2A           calls 0x092a0a
0902AC  9A F4 06 E0           jnb r4,0xe,0x0902bc
0902B0  2F 29                 bset 0xfd52,0x2
0902B2  3A E0 F2 8F           bmovn r2,0xf,0xffc0,0x8
0902B6  7D 02                 jmpr cc_NN,0x0902bc
0902B8  DA 09 46 02           calls 0x090246
0902BC  DB 00                 rets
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
0902F2  48 51                 cmp r5,#0x1
0902F4  CD 2C                 jmpr cc_SLT,0x09034e
0902F6  DA 09 22 02           calls 0x090222
0902FA  8A F2 28 F0           jb r2,0xf,0x09034e
0902FE  C0 54                 movbz r4,RH2
090300  5C 94                 shl r4,0x9
090302  76 F4 80 AC           or r4,#0xac80
090306  EC F4                 push r4
090308  DA 09 64 02           calls 0x090264
09030C  4D 1F                 jmpr cc_V,0x09034c
09030E  E7 F8 80 00           movb RL4,#0x80
090312  F1 94                 movb RH4,RL2
090314  DA 09 64 02           calls 0x090264
090318  4D 19                 jmpr cc_V,0x09034c
09031A  DA 09 22 02           calls 0x090222
09031E  FC F4                 pop r4
090320  8A F2 15 F0           jb r2,0xf,0x09034e
090324  09 91                 addb RH4,#0x1
090326  DA 09 64 02           calls 0x090264
09032A  4D 11                 jmpr cc_V,0x09034e
09032C  F0 05                 mov r0,r5
09032E  28 02                 sub r0,#0x2
090330  F2 F5 0C FE           mov r5,0xfe0c
090334  04 F0 0C FE           add 0xfe0c,r0
090338  08 01                 add r0,#0x1
09033A  4A 88 F4 36           bmov r4,0x6,0xff10,0x3
09033E  DA 09 82 02           calls 0x090282
090342  B9 85                 movb [r5],RL4
090344  82 F5 0C FE           cmpi1 r5,0xfe0c
090348  FD F8                 jmpr cc_ULE,0x09033a
09034A  EC F4                 push r4
09034C  FC F4                 pop r4
09034E  DB 00                 rets
