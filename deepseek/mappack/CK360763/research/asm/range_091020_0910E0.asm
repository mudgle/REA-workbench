091022  F6 F2 F2 DF           mov 0xdff2,r2
091026  48 22                 cmp r2,#0x2
091028  3D 06                 jmpr cc_NE,0x091036
09102A  E6 F6 82 07           mov r6,#0x782
09102E  F6 F6 F2 DF           mov 0xdff2,r6
091032  DA 00 1E 2A           calls 0x002a1e
091036  F2 F4 1C FF           mov r4,0xff1c
09103A  F7 F8 C0 DF           movb 0xdfc0,RL4
09103E  E6 F2 16 00           mov r2,#0x16
091042  F2 F3 1C FF           mov r3,0xff1c
091046  C6 00 24 00           scxt 0xfe00,#0x24
09104A  E6 F4 D0 00           mov r4,#0xd0
09104E  E6 F5 C0 FD           mov r5,#0xfdc0
091052  DA 09 E6 00           calls 0x0900e6
091056  DA 00 C0 FD           calls 0x00fdc0
09105A  FC 00                 pop 0xfe00
09105C  0D 02                 jmpr cc_UC,0x091062
091062  E6 8D 9F 04           mov 0xff1a,#0x49f
091066  E6 02 24 00           mov 0xfe04,#0x24
09106A  E0 03                 mov r3,0x0
09106C  E6 F0 00 80           mov r0,#0x8000
091070  E0 01                 mov r1,0x0
091072  E0 06                 mov r6,0x0
091074  DA 00 84 15           calls 0x001584
091078  22 F1 0C 80           sub r1,0x800c
09107C  32 F6 0E 80           subc r6,0x800e
091080  2D 2F                 jmpr cc_EQ,0x0910e0
091082  C0 22                 movbz r2,RL1
091084  E1 12                 movb RL1,0x1
091086  E6 F0 07 FD           mov r0,#0xfd07
09108A  E0 03                 mov r3,0x0
09108C  F2 F4 10 FE           mov r4,0xfe10
091090  C0 05                 movbz r5,RL0
091092  28 51                 sub r5,#0x1
091094  00 54                 add r5,r4
091096  B9 75                 movb [r5],RH3
091098  99 74                 movb RH3,[r4+]
09109A  7E B6                 bclr 0xff6c,0x7
09109C  F7 F7 B0 FE           movb 0xfeb0,RH3
0910A0  A9 05                 movb RL0,[r5]
0910A2  51 07                 xorb RL0,RH3
0910A4  B9 05                 movb [r5],RL0
0910A6  9A B6 FE 70           jnb 0xff6c,0x7,0x0910a6
0910AA  40 45                 cmp r4,r5
0910AC  FD F5                 jmpr cc_ULE,0x091098
0910AE  A7 58 A7 A7           srvwdt
0910B2  BE 88                 bclr 0xff10,0xb
0910B4  8E 89                 bclr 0xff12,0x8
0910B6  E6 F0 2E 00           mov r0,#0x2e
0910BA  F6 F0 F0 DF           mov 0xdff0,r0
0910BE  F3 EB 1C FF           movb 0xffd6,0xff1c
0910C2  F3 E9 1C FF           movb 0xffd2,0xff1c
0910C6  F3 E7 1C FF           movb 0xffce,0xff1c
0910CA  F2 E3 1C FF           mov 0xffc6,0xff1c
0910CE  F2 E1 1C FF           mov 0xffc2,0xff1c
0910D2  F2 8A 1C FF           mov 0xff14,0xff1c
0910D6  F2 8B 1C FF           mov 0xff16,0xff1c
0910DA  F2 8C 1C FF           mov 0xff18,0xff1c
0910DE  0D E7                 jmpr cc_UC,0x0910ae
