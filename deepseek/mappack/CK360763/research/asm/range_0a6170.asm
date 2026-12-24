0A6170  F2 F5 AE 13           mov r5,0x13ae
0A6174  A9 85                 movb RL4,[r5]
0A6176  47 F8 64 00           cmpb RL4,#0x64
0A617A  2D 0D                 jmpr cc_EQ,0x0a6196
0A617C  47 F8 73 00           cmpb RL4,#0x73
0A6180  2D 0F                 jmpr cc_EQ,0x0a61a0
0A6182  47 F8 85 00           cmpb RL4,#0x85
0A6186  2D 13                 jmpr cc_EQ,0x0a61ae
0A6188  47 F8 AD 00           cmpb RL4,#0xad
0A618C  2D 19                 jmpr cc_EQ,0x0a61c0
0A618E  47 F8 99 00           cmpb RL4,#0x99
0A6192  2D 1F                 jmpr cc_EQ,0x0a61d2
0A6194  0D 26                 jmpr cc_UC,0x0a61e2
0A6196  F7 8E C0 C3           movb 0xc3c0,0xff1c
0A619A  F7 8E FC C2           movb 0xc2fc,0xff1c
0A619E  0D 21                 jmpr cc_UC,0x0a61e2
0A61A0  E1 F8                 movb RL4,0xf
0A61A2  F7 F8 C0 C3           movb 0xc3c0,RL4
0A61A6  E1 FA                 movb RL5,0xf
0A61A8  F7 FA FC C2           movb 0xc2fc,RL5
0A61AC  0D 1A                 jmpr cc_UC,0x0a61e2
0A61AE  E7 F8 33 00           movb RL4,#0x33
0A61B2  F7 F8 C0 C3           movb 0xc3c0,RL4
0A61B6  E7 FA 33 00           movb RL5,#0x33
0A61BA  F7 FA FC C2           movb 0xc2fc,RL5
0A61BE  0D 11                 jmpr cc_UC,0x0a61e2
0A61C0  E7 F8 73 00           movb RL4,#0x73
0A61C4  F7 F8 C0 C3           movb 0xc3c0,RL4
0A61C8  E7 FA 73 00           movb RL5,#0x73
0A61CC  F7 FA FC C2           movb 0xc2fc,RL5
0A61D0  0D 08                 jmpr cc_UC,0x0a61e2
0A61D2  E7 F8 53 00           movb RL4,#0x53
0A61D6  F7 F8 C0 C3           movb 0xc3c0,RL4
0A61DA  E7 FA 53 00           movb RL5,#0x53
0A61DE  F7 FA FC C2           movb 0xc2fc,RL5
0A61E2  D2 F4 C0 C3           movbs r4,0xc3c0
0A61E6  66 F4 7F FF           and r4,#0xff7f
0A61EA  46 F4 60 00           cmp r4,#0x60
0A61EE  EA 30 6A 62           jmpa cc_NE,0x0a626a
0A61F2  6E 88                 bclr 0xff10,0x6
0A61F4  06 08 20 00           add 0xfe10,#0x20
0A61F8  CC 00                 nop
0A61FA  4A 0B F0 10           bmov r0,0x0,0xfd16,0x1
0A61FE  4A 88 F0 62           bmov r0,0x2,0xff10,0x6
0A6202  E6 F3 AA 00           mov r3,#0xaa
0A6206  E6 F2 FD 16           mov r2,#0x16fd
0A620A  F2 F1 46 15           mov r1,0x1546
0A620E  DA 09 12 6A           calls 0x096a12
0A6212  4A F0 88 06           bmov 0xff10,0x6,r0,0x0
0A6216  26 08 20 00           sub 0xfe10,#0x20
0A621A  4A 88 0B 61           bmov 0xfd16,0x1,0xff10,0x6
0A621E  6E 88                 bclr 0xff10,0x6
0A6220  06 08 20 00           add 0xfe10,#0x20
0A6224  CC 00                 nop
0A6226  4A 0B F0 00           bmov r0,0x0,0xfd16,0x0
0A622A  4A 88 F0 62           bmov r0,0x2,0xff10,0x6
0A622E  E6 F3 A8 00           mov r3,#0xa8
0A6232  E6 F2 FE 16           mov r2,#0x16fe
0A6236  F2 F1 44 15           mov r1,0x1544
0A623A  DA 09 12 6A           calls 0x096a12
0A623E  4A F0 88 06           bmov 0xff10,0x6,r0,0x0
0A6242  26 08 20 00           sub 0xfe10,#0x20
0A6246  4A 88 0B 60           bmov 0xfd16,0x0,0xff10,0x6
0A624A  F7 8E C1 C3           movb 0xc3c1,0xff1c
0A624E  F7 8E 05 C3           movb 0xc305,0xff1c
0A6252  E6 F4 10 D9           mov r4,#0xd910
0A6256  A8 54                 mov r5,[r4]
0A6258  78 52                 or r5,#0x2
0A625A  E6 F4 10 D9           mov r4,#0xd910
0A625E  B8 54                 mov [r4],r5
0A6260  E1 38                 movb RL4,0x3
0A6262  F7 F8 08 CF           movb 0xcf08,RL4
0A6266  EA 00 5A 63           jmpa cc_UC,0x0a635a
0A626A  F3 F8 C0 C3           movb RL4,0xc3c0
0A626E  C0 84                 movbz r4,RL4
0A6270  46 F4 F3 00           cmp r4,#0xf3
0A6274  EA 30 32 63           jmpa cc_NE,0x0a6332
0A6278  DA 0A 2C 60           calls 0x0a602c
0A627C  48 40                 cmp r4,#0x0
0A627E  EA 20 32 63           jmpa cc_EQ,0x0a6332
0A6282  F7 8E C1 C3           movb 0xc3c1,0xff1c
0A6286  F7 8E 05 C3           movb 0xc305,0xff1c
0A628A  E1 18                 movb RL4,0x1
0A628C  F7 F8 BF CE           movb 0xcebf,RL4
0A6290  F7 8E C3 C3           movb 0xc3c3,0xff1c
0A6294  F7 8E 00 C3           movb 0xc300,0xff1c
0A6298  6E 88                 bclr 0xff10,0x6
0A629A  06 08 20 00           add 0xfe10,#0x20
0A629E  CC 00                 nop
0A62A0  4A 0B F0 20           bmov r0,0x0,0xfd16,0x2
0A62A4  4A 88 F0 62           bmov r0,0x2,0xff10,0x6
0A62A8  E6 F3 AC 00           mov r3,#0xac
0A62AC  E6 F2 FB 16           mov r2,#0x16fb
0A62B0  F2 F1 48 15           mov r1,0x1548
0A62B4  DA 09 12 6A           calls 0x096a12
0A62B8  4A F0 88 06           bmov 0xff10,0x6,r0,0x0
0A62BC  26 08 20 00           sub 0xfe10,#0x20
0A62C0  4A 88 0B 62           bmov 0xfd16,0x2,0xff10,0x6
0A62C4  E0 1C                 mov r12,0x1
0A62C6  DA 0A DC 5F           calls 0x0a5fdc
0A62CA  6E 88                 bclr 0xff10,0x6
0A62CC  06 08 20 00           add 0xfe10,#0x20
0A62D0  CC 00                 nop
0A62D2  4A 0B F0 10           bmov r0,0x0,0xfd16,0x1
0A62D6  4A 88 F0 62           bmov r0,0x2,0xff10,0x6
0A62DA  E6 F3 AA 00           mov r3,#0xaa
0A62DE  E6 F2 FD 16           mov r2,#0x16fd
0A62E2  F2 F1 46 15           mov r1,0x1546
0A62E6  DA 09 12 6A           calls 0x096a12
0A62EA  4A F0 88 06           bmov 0xff10,0x6,r0,0x0
0A62EE  26 08 20 00           sub 0xfe10,#0x20
0A62F2  4A 88 0B 61           bmov 0xfd16,0x1,0xff10,0x6
0A62F6  6E 88                 bclr 0xff10,0x6
0A62F8  06 08 20 00           add 0xfe10,#0x20
0A62FC  CC 00                 nop
0A62FE  4A 0B F0 00           bmov r0,0x0,0xfd16,0x0
0A6302  4A 88 F0 62           bmov r0,0x2,0xff10,0x6
0A6306  E6 F3 A8 00           mov r3,#0xa8
0A630A  E6 F2 FE 16           mov r2,#0x16fe
0A630E  F2 F1 44 15           mov r1,0x1544
0A6312  DA 09 12 6A           calls 0x096a12
0A6316  4A F0 88 06           bmov 0xff10,0x6,r0,0x0
0A631A  26 08 20 00           sub 0xfe10,#0x20
0A631E  4A 88 0B 60           bmov 0xfd16,0x0,0xff10,0x6
0A6322  E6 F4 10 D9           mov r4,#0xd910
0A6326  A8 54                 mov r5,[r4]
0A6328  78 54                 or r5,#0x4
0A632A  E6 F4 10 D9           mov r4,#0xd910
0A632E  B8 54                 mov [r4],r5
0A6330  0D 14                 jmpr cc_UC,0x0a635a
0A6332  D2 F4 C0 C3           movbs r4,0xc3c0
0A6336  66 F4 7F FF           and r4,#0xff7f
0A633A  F1 C8                 movb RL6,RL4
0A633C  2D 03                 jmpr cc_EQ,0x0a6344
0A633E  47 FC 0F 00           cmpb RL6,#0xf
0A6342  3D 04                 jmpr cc_NE,0x0a634c
0A6344  E1 18                 movb RL4,0x1
0A6346  F7 F8 08 CF           movb 0xcf08,RL4
0A634A  0D 02                 jmpr cc_UC,0x0a6350
0A634C  F7 8E 08 CF           movb 0xcf08,0xff1c
0A6350  E0 0C                 mov r12,0x0
0A6352  DA 0A DC 5F           calls 0x0a5fdc
0A6356  DA 0A A8 63           calls 0x0a63a8
0A635A  F3 F8 62 F9           movb RL4,0xf962
0A635E  F7 F8 56 F9           movb 0xf956,RL4
0A6362  F3 FA 62 F9           movb RL5,0xf962
0A6366  2D 09                 jmpr cc_EQ,0x0a637a
0A6368  E6 F4 10 D9           mov r4,#0xd910
0A636C  A8 54                 mov r5,[r4]
0A636E  76 F5 08 00           or r5,#0x8
0A6372  E6 F4 10 D9           mov r4,#0xd910
0A6376  B8 54                 mov [r4],r5
0A6378  0D 08                 jmpr cc_UC,0x0a638a
0A637A  E6 F4 10 D9           mov r4,#0xd910
0A637E  A8 54                 mov r5,[r4]
0A6380  66 F5 F7 FF           and r5,#0xfff7
0A6384  E6 F4 10 D9           mov r4,#0xd910
0A6388  B8 54                 mov [r4],r5
0A638A  F7 8E C7 C3           movb 0xc3c7,0xff1c
0A638E  F7 8E 08 C3           movb 0xc308,0xff1c
0A6392  0D 04                 jmpr cc_UC,0x0a639c
0A6394  F7 8E C1 C3           movb 0xc3c1,0xff1c
0A6398  F7 8E 05 C3           movb 0xc305,0xff1c
0A639C  E6 F4 C4 F1           mov r4,#0xf1c4
0A63A0  B8 94                 mov [r4],r9
0A63A2  98 60                 mov r6,[r0+]
0A63A4  98 90                 mov r9,[r0+]
0A63A6  DB 00                 rets
