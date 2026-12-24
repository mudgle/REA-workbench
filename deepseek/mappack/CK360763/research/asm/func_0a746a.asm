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

