0A55FC  88 60                 mov [-r0],r6
0A55FE  42 F0 72 FB           cmp r0,0xfb72
0A5602  9D 05                 jmpr cc_NC,0x0a560e
0A5604  BE 88                 bclr 0xff10,0xb
0A5606  E6 07 25 00           mov 0xfe0e,#0x25
0A560A  FA 00 D6 02           jmps 0x0002d6
0A560E  E6 F4 10 D9           mov r4,#0xd910
0A5612  A8 54                 mov r5,[r4]
0A5614  76 F5 20 00           or r5,#0x20
0A5618  E6 F4 10 D9           mov r4,#0xd910
0A561C  B8 54                 mov [r4],r5
0A561E  F2 F6 14 DC           mov r6,0xdc14
0A5622  A9 86                 movb RL4,[r6]
0A5624  C0 8A                 movbz r10,RL4
0A5626  E0 0B                 mov r11,0x0
0A5628  F0 BA                 mov r11,r10
0A562A  5C 8B                 shl r11,0x8
0A562C  F2 FA 1C FF           mov r10,0xff1c
0A5630  F4 86 01 00           movb RL4,[r6+#0x1]
0A5634  C0 82                 movbz r2,RL4
0A5636  E0 03                 mov r3,0x0
0A5638  F0 32                 mov r3,r2
0A563A  F2 F2 1C FF           mov r2,0xff1c
0A563E  70 A2                 or r10,r2
0A5640  70 B3                 or r11,r3
0A5642  F4 86 02 00           movb RL4,[r6+#0x2]
0A5646  C0 82                 movbz r2,RL4
0A5648  E0 03                 mov r3,0x0
0A564A  F1 76                 movb RH3,RL3
0A564C  F1 65                 movb RL3,RH2
0A564E  5C 82                 shl r2,0x8
0A5650  70 A2                 or r10,r2
0A5652  70 B3                 or r11,r3
0A5654  F4 86 03 00           movb RL4,[r6+#0x3]
0A5658  C0 82                 movbz r2,RL4
0A565A  E0 03                 mov r3,0x0
0A565C  70 A2                 or r10,r2
0A565E  70 B3                 or r11,r3
0A5660  00 AA                 add r10,r10
0A5662  10 BB                 addc r11,r11
0A5664  F0 AB                 mov r10,r11
0A5666  BC FB                 ashr r11,0xf
0A5668  42 FA 84 CE           cmp r10,0xce84
0A566C  EA 30 7E 57           jmpa cc_NE,0x0a577e
0A5670  E6 F4 10 D9           mov r4,#0xd910
0A5674  A8 54                 mov r5,[r4]
0A5676  76 F5 40 00           or r5,#0x40
0A567A  E6 F4 10 D9           mov r4,#0xd910
0A567E  B8 54                 mov [r4],r5
0A5680  E1 98                 movb RL4,0x9
0A5682  F2 F5 10 DC           mov r5,0xdc10
0A5686  E4 85 02 00           movb [r5+#0x2],RL4
0A568A  E1 38                 movb RL4,0x3
0A568C  F2 F5 10 DC           mov r5,0xdc10
0A5690  B9 85                 movb [r5],RL4
0A5692  6E 88                 bclr 0xff10,0x6
0A5694  06 08 20 00           add 0xfe10,#0x20
0A5698  CC 00                 nop
0A569A  4A 0B F0 00           bmov r0,0x0,0xfd16,0x0
0A569E  4A 88 F0 62           bmov r0,0x2,0xff10,0x6
0A56A2  E6 F3 A8 00           mov r3,#0xa8
0A56A6  E6 F2 FE 16           mov r2,#0x16fe
0A56AA  F2 F1 44 15           mov r1,0x1544
0A56AE  DA 09 12 6A           calls 0x096a12
0A56B2  4A F0 88 06           bmov 0xff10,0x6,r0,0x0
0A56B6  26 08 20 00           sub 0xfe10,#0x20
0A56BA  4A 88 0B 60           bmov 0xfd16,0x0,0xff10,0x6
0A56BE  E1 18                 movb RL4,0x1
0A56C0  F7 F8 87 CE           movb 0xce87,RL4
0A56C4  E7 FA 73 00           movb RL5,#0x73
0A56C8  F7 FA B2 C3           movb 0xc3b2,RL5
0A56CC  F2 F4 00 10           mov r4,0x1000
0A56D0  F4 64 1A 00           movb RL3,[r4+#0x1a]
0A56D4  C0 65                 movbz r5,RL3
0A56D6  68 51                 and r5,#0x1
0A56D8  2D 04                 jmpr cc_EQ,0x0a56e2
0A56DA  E7 F8 F3 00           movb RL4,#0xf3
0A56DE  F7 F8 B2 C3           movb 0xc3b2,RL4
0A56E2  F7 8E B3 C3           movb 0xc3b3,0xff1c
0A56E6  F7 8E 3F C3           movb 0xc33f,0xff1c
0A56EA  F3 F8 B2 C3           movb RL4,0xc3b2
0A56EE  F7 F8 FC C2           movb 0xc2fc,RL4
0A56F2  F3 FA C0 CE           movb RL5,0xcec0
0A56F6  3D 09                 jmpr cc_NE,0x0a570a
0A56F8  F2 F4 7E CE           mov r4,0xce7e
0A56FC  F6 F4 AC C3           mov 0xc3ac,r4
0A5700  F6 F4 40 C1           mov 0xc140,r4
0A5704  E1 18                 movb RL4,0x1
0A5706  F7 F8 C0 CE           movb 0xcec0,RL4
0A570A  6E 88                 bclr 0xff10,0x6
0A570C  06 08 20 00           add 0xfe10,#0x20
0A5710  CC 00                 nop
0A5712  4A 0B F0 10           bmov r0,0x0,0xfd16,0x1
0A5716  4A 88 F0 62           bmov r0,0x2,0xff10,0x6
0A571A  E6 F3 AA 00           mov r3,#0xaa
0A571E  E6 F2 FD 16           mov r2,#0x16fd
