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

