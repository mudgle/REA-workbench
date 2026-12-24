091300  AA F0 03 E0           jbc r0,0xe,0x09130a
091304  40 12                 cmp r1,r2
091306  2D F8                 jmpr cc_EQ,0x0912f8
091308  0D 05                 jmpr cc_UC,0x091314
09130A  06 02 01 00           add 0xfe04,#0x1
09130E  A7 58 A7 A7           srvwdt
091312  0D F8                 jmpr cc_UC,0x091304
091314  FC 02                 pop 0xfe04
091316  46 F3 00 20           cmp r3,#0x2000
09131A  8D 42                 jmpr cc_C,0x0913a0
09131C  C6 02 04 00           scxt 0xfe04,#0x4
091320  E6 F2 00 80           mov r2,#0x8000
091324  C6 00 4C 00           scxt 0xfe00,#0x4c
091328  E0 01                 mov r1,0x0
09132A  46 F3 00 40           cmp r3,#0x4000
09132E  8D 0B                 jmpr cc_C,0x091346
091330  46 F3 00 80           cmp r3,#0x8000
091334  8D 03                 jmpr cc_C,0x09133c
091336  E6 F0 40 00           mov r0,#0x40
09133A  0D 09                 jmpr cc_UC,0x09134e
09133C  E6 F0 20 00           mov r0,#0x20
091340  E6 F3 00 40           mov r3,#0x4000
091344  0D 04                 jmpr cc_UC,0x09134e
091346  E6 F0 10 00           mov r0,#0x10
09134A  E6 F3 00 20           mov r3,#0x2000
09134E  E0 05                 mov r5,0x0
091350  A8 41                 mov r4,[r1]
091352  C0 86                 movbz r6,RL4
091354  00 56                 add r5,r6
091356  C0 96                 movbz r6,RH4
091358  00 56                 add r5,r6
09135A  E8 21                 mov [r2],[r1+]
09135C  08 22                 add r2,#0x2
09135E  28 31                 sub r3,#0x1
091360  8A 88 0F 30           jb 0xff10,0x3,0x091382
091364  AA F2 03 E0           jbc r2,0xe,0x09136e
091368  AA F1 08 E0           jbc r1,0xe,0x09137c
09136C  0D F1                 jmpr cc_UC,0x091350
09136E  06 02 01 00           add 0xfe04,#0x1
091372  A7 58 A7 A7           srvwdt
091376  AA F1 01 E0           jbc r1,0xe,0x09137c
09137A  0D EA                 jmpr cc_UC,0x091350
09137C  06 00 01 00           add 0xfe00,#0x1
091380  0D E7                 jmpr cc_UC,0x091350
091382  FC 00                 pop 0xfe00
091384  FC 02                 pop 0xfe04
091386  F6 F0 18 C0           mov 0xc018,r0
09138A  F2 F0 18 C0           mov r0,0xc018
09138E  F6 F0 06 C0           mov 0xc006,r0
091392  F6 F5 1A C0           mov 0xc01a,r5
091396  F2 F0 1A C0           mov r0,0xc01a
09139A  F6 F0 08 C0           mov 0xc008,r0
09139E  0D 0C                 jmpr cc_UC,0x0913b8
0913A0  F6 8E 18 C0           mov 0xc018,0xff1c
0913A4  F2 F0 18 C0           mov r0,0xc018
0913A8  F6 F0 06 C0           mov 0xc006,r0
0913AC  F6 8E 1A C0           mov 0xc01a,0xff1c
0913B0  F2 F0 1A C0           mov r0,0xc01a
0913B4  F6 F0 08 C0           mov 0xc008,r0
0913B8  0D 3D                 jmpr cc_UC,0x091434
091434  E6 F1 31 86           mov r1,#0x8631
091438  E6 F6 CD EF           mov r6,#0xefcd
09143C  E6 F3 00 C0           mov r3,#0xc000
091440  CA 00 26 2A           calla cc_UC,0x092a26
091444  C6 F0 00 C0           scxt r0,#0xc000
091448  4A F3 88 E1           bmov 0xff10,0x1,r3,0xe
09144C  16 02 00 00           addc 0xfe04,#0x0
091450  EE F3                 bclr r3,0xe
091452  DA 00 84 15           calls 0x001584
091456  46 02 32 00           cmp 0xfe04,#0x32
09145A  8D F8                 jmpr cc_C,0x09144c
09145C  E6 02 24 00           mov 0xfe04,#0x24
091460  C6 00 20 00           scxt 0xfe00,#0x20
091464  C6 01 21 00           scxt 0xfe02,#0x21
091468  E0 03                 mov r3,0x0
09146A  E6 F0 00 80           mov r0,#0x8000
09146E  56 F1 31 86           xor r1,#0x8631
091472  06 F6 33 10           add r6,#0x1033
091476  DA 00 84 15           calls 0x001584
09147A  26 F1 CF 79           sub r1,#0x79cf
09147E  26 F6 33 10           sub r6,#0x1033
091482  FC 01                 pop 0xfe02
091484  FC 00                 pop 0xfe00
091486  C6 00 22 00           scxt 0xfe00,#0x22
09148A  C6 01 23 00           scxt 0xfe02,#0x23
09148E  E6 F3 00 00           mov r3,#0x0
091492  E6 F0 FE 7F           mov r0,#0x7ffe
091496  56 F1 65 D5           xor r1,#0xd565
09149A  06 F6 8A 30           add r6,#0x308a
09149E  DA 00 84 15           calls 0x001584
0914A2  26 F1 00 BF           sub r1,#0xbf00
0914A6  26 F6 83 45           sub r6,#0x4583
0914AA  FC 01                 pop 0xfe02
0914AC  FC 00                 pop 0xfe00
0914AE  C6 00 3C 00           scxt 0xfe00,#0x3c
0914B2  E0 03                 mov r3,0x0
0914B4  E6 F0 80 0B           mov r0,#0xb80
0914B8  DA 00 84 15           calls 0x001584
0914BC  FC 00                 pop 0xfe00
0914BE  E0 03                 mov r3,0x0
0914C0  E6 F0 80 0B           mov r0,#0xb80
0914C4  DA 00 84 15           calls 0x001584
0914C8  26 F1 31 86           sub r1,#0x8631
0914CC  36 F6 CD EF           subc r6,#0xefcd
0914D0  2D 13                 jmpr cc_EQ,0x0914f8
0914D2  C0 22                 movbz r2,RL1
0914D4  E7 F2 1F 00           movb RL1,#0x1f
0914D8  E7 F5 18 00           movb RH2,#0x18
0914DC  63 F5 08 F1           andb RH2,0xf108
0914E0  EC F3                 push r3
0914E2  EC F4                 push r4
0914E4  E0 16                 mov r6,0x1
0914E6  DA 00 1E 2A           calls 0x002a1e
0914EA  FC F4                 pop r4
0914EC  FC F3                 pop r3
0914EE  BE 88                 bclr 0xff10,0xb
0914F0  E6 07 28 00           mov 0xfe0e,#0x28
0914F4  FA 00 D6 02           jmps 0x0002d6
0914F8  F2 F1 00 FE           mov r1,0xfe00
0914FC  F6 F1 0C F9           mov 0xf90c,r1
091500  08 12                 add r1,#0x2
091502  F6 F1 04 FE           mov 0xfe04,r1
091506  E6 F1 31 86           mov r1,#0x8631
09150A  E6 F6 CD EF           mov r6,#0xefcd
09150E  E6 F0 FE BF           mov r0,#0xbffe
091512  DA 00 84 15           calls 0x001584
091516  26 02 03 00           sub 0xfe04,#0x3
09151A  E6 F3 00 80           mov r3,#0x8000
09151E  E6 F0 FE BF           mov r0,#0xbffe
091522  DA 00 84 15           calls 0x001584
091526  06 02 03 00           add 0xfe04,#0x3
09152A  D7 50 3C 00           extp 0x3c, #0x2
09152E  F2 F0 76 0B           mov r0,0xb76
091532  42 F0 78 0B           cmp r0,0xb78
091536  36 F0 3D D3           subc r0,#0xd33d
09153A  2D 06                 jmpr cc_EQ,0x091548
09153C  E1 00                 movb RL0,0x0
09153E  F7 F0 ED CA           movb 0xcaed,RL0
091542  E7 F7 1F 00           movb RH3,#0x1f
091546  0D 09                 jmpr cc_UC,0x09155a
091548  E7 F0 D1 00           movb RL0,#0xd1
09154C  F7 F0 ED CA           movb 0xcaed,RL0
091550  47 F8 D1 00           cmpb RL4,#0xd1
091554  2D 2A                 jmpr cc_EQ,0x0915aa
091556  E7 F7 2A 00           movb RH3,#0x2a
09155A  26 F1 31 86           sub r1,#0x8631
09155E  36 F6 CD EF           subc r6,#0xefcd
091562  2D 23                 jmpr cc_EQ,0x0915aa
091564  C0 22                 movbz r2,RL1
091566  E7 F2 1F 00           movb RL1,#0x1f
09156A  E7 F5 18 00           movb RH2,#0x18
09156E  63 F5 08 F1           andb RH2,0xf108
091572  EC F3                 push r3
091574  EC F4                 push r4
091576  E0 16                 mov r6,0x1
091578  DA 00 1E 2A           calls 0x002a1e
09157C  FC F4                 pop r4
09157E  FC F3                 pop r3
091580  8F 89                 bset 0xff12,0x8
091582  47 F7 1F 00           cmpb RH3,#0x1f
091586  3D 05                 jmpr cc_NE,0x091592
091588  BE 88                 bclr 0xff10,0xb
09158A  E6 07 28 00           mov 0xfe0e,#0x28
09158E  FA 00 D6 02           jmps 0x0002d6
091592  9A F4 0A F0           jnb r4,0xf,0x0915aa
091596  E6 F1 2A 00           mov r1,#0x2a
09159A  E0 02                 mov r2,0x0
09159C  DA 09 FC 18           calls 0x0918fc
0915A0  BE 88                 bclr 0xff10,0xb
0915A2  E6 07 29 00           mov 0xfe0e,#0x29
0915A6  FA 00 D6 02           jmps 0x0002d6
0915AA  FC F0                 pop r0
0915AC  7D 05                 jmpr cc_NN,0x0915b8
0915AE  E6 F1 20 00           mov r1,#0x20
0915B2  C0 A2                 movbz r2,RL5
0915B4  F1 3B                 movb RH1,RH5
0915B6  0D 5A                 jmpr cc_UC,0x09166c
0915B8  0D 52                 jmpr cc_UC,0x09165e
