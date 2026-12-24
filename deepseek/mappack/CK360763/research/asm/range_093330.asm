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
0935E8  F2 F0 AE FF           mov r0,0xffae
0935EC  EC F0                 push r0
0935EE  F2 F0 AE FE           mov r0,0xfeae
0935F2  EC F0                 push r0
0935F4  E6 F0 01 F8           mov r0,#0xf801
0935F8  F6 F0 AE FF           mov 0xffae,r0
0935FC  A7 58 A7 A7           srvwdt
093600  48 90                 cmp r9,#0x0
093602  2D 16                 jmpr cc_EQ,0x093630
093604  A9 A7                 movb RL5,[r7]
093606  F0 28                 mov r2,r8
093608  E6 F0 00 C8           mov r0,#0xc800
09360C  00 02                 add r0,r2
09360E  B9 A0                 movb [r0],RL5
093610  DA 09 BE 02           calls 0x0902be
093614  9A F2 08 F0           jnb r2,0xf,0x093628
093618  F2 F0 AE FE           mov r0,0xfeae
09361C  66 F0 00 FF           and r0,#0xff00
093620  46 F0 00 FD           cmp r0,#0xfd00
093624  FD EB                 jmpr cc_ULE,0x0935fc
093626  0D 04                 jmpr cc_UC,0x093630
093628  28 91                 sub r9,#0x1
09362A  08 71                 add r7,#0x1
09362C  08 81                 add r8,#0x1
09362E  0D E6                 jmpr cc_UC,0x0935fc
093630  FC F0                 pop r0
093632  66 F0 00 FF           and r0,#0xff00
093636  78 01                 or r0,#0x1
093638  F6 F0 AE FF           mov 0xffae,r0
09363C  A7 58 A7 A7           srvwdt
