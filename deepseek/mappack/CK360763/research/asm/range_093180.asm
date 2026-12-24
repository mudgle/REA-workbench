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
