0918FC  C6 F4 30 00           scxt r4,#0x30
091900  F6 F4 3E D3           mov 0xd33e,r4
091904  F2 F4 1C FF           mov r4,0xff1c
091908  DA 09 60 19           calls 0x091960
09190C  9A F4 24 20           jnb r4,0x2,0x091958
091910  C6 00 22 00           scxt 0xfe00,#0x22
091914  C6 01 23 00           scxt 0xfe02,#0x23
091918  EC F1                 push r1
09191A  C6 F3 00 00           scxt r3,#0x0
09191E  C6 F0 FE 7F           scxt r0,#0x7ffe
091922  EC F6                 push r6
091924  D4 13 00 00           mov r1,[r3+#0x0]
091928  D4 63 02 00           mov r6,[r3+#0x2]
09192C  DA 00 84 15           calls 0x001584
091930  26 F1 31 45           sub r1,#0x4531
091934  36 F6 50 35           subc r6,#0x3550
091938  3D 09                 jmpr cc_NE,0x09194c
09193A  FC F6                 pop r6
09193C  FC F0                 pop r0
09193E  FC F3                 pop r3
091940  FC F1                 pop r1
091942  FC 01                 pop 0xfe02
091944  FC 00                 pop 0xfe00
091946  FC F4                 pop r4
091948  FA 08 20 80           jmps 0x088020
09194C  FC F6                 pop r6
09194E  FC F0                 pop r0
091950  FC F3                 pop r3
091952  FC F1                 pop r1
091954  FC 01                 pop 0xfe02
091956  FC 00                 pop 0xfe00
091958  FC F4                 pop r4
09195A  F6 8E 3E D3           mov 0xd33e,0xff1c
09195E  DB 00                 rets
091960  EC F0                 push r0
091962  EC F1                 push r1
091964  C6 00 22 00           scxt 0xfe00,#0x22
091968  2E F4                 bclr r4,0x2
09196A  E6 F1 00 00           mov r1,#0x0
09196E  99 11                 movb RH0,[r1+]
091970  99 01                 movb RL0,[r1+]
091972  CC 00                 nop
091974  46 F0 53 54           cmp r0,#0x5453
091978  3D 1F                 jmpr cc_NE,0x0919b8
09197A  99 11                 movb RH0,[r1+]
09197C  99 01                 movb RL0,[r1+]
09197E  CC 00                 nop
091980  46 F0 20 57           cmp r0,#0x5720
091984  3D 19                 jmpr cc_NE,0x0919b8
091986  99 01                 movb RL0,[r1+]
091988  47 F0 56 00           cmpb RL0,#0x56
09198C  3D 15                 jmpr cc_NE,0x0919b8
09198E  E6 00 23 00           mov 0xfe00,#0x23
091992  E6 F1 E0 3F           mov r1,#0x3fe0
091996  99 11                 movb RH0,[r1+]
091998  99 01                 movb RL0,[r1+]
09199A  CC 00                 nop
09199C  46 F0 53 54           cmp r0,#0x5453
0919A0  3D 0B                 jmpr cc_NE,0x0919b8
0919A2  99 11                 movb RH0,[r1+]
0919A4  99 01                 movb RL0,[r1+]
0919A6  CC 00                 nop
0919A8  46 F0 20 57           cmp r0,#0x5720
0919AC  3D 05                 jmpr cc_NE,0x0919b8
0919AE  99 01                 movb RL0,[r1+]
0919B0  47 F0 56 00           cmpb RL0,#0x56
0919B4  3D 01                 jmpr cc_NE,0x0919b8
0919B6  2F F4                 bset r4,0x2
0919B8  FC 00                 pop 0xfe00
0919BA  FC F1                 pop r1
0919BC  FC F0                 pop r0
0919BE  DB 00                 rets
