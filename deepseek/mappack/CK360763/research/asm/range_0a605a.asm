0A605A  F2 F0 40 00           mov r0,0x40
0A605E  26 F0 34 00           sub r0,#0x34
0A6062  84 00 72 FB           mov [r0],0xfb72
0A6066  F6 F0 72 FB           mov 0xfb72,r0
0A606A  F2 F0 40 00           mov r0,0x40
0A606E  88 90                 mov [-r0],r9
0A6070  88 60                 mov [-r0],r6
0A6072  42 F0 72 FB           cmp r0,0xfb72
0A6076  9D 05                 jmpr cc_NC,0x0a6082
0A6078  BE 88                 bclr 0xff10,0xb
0A607A  E6 07 25 00           mov 0xfe0e,#0x25
0A607E  FA 00 D6 02           jmps 0x0002d6
0A6082  F2 02 00 FE           mov 0xfe04,0xfe00
0A6086  06 02 02 00           add 0xfe04,#0x2
0A608A  9A 88 02 60           jnb 0xff10,0x6,0x0a6092
0A608E  EA 00 9A 60           jmpa cc_UC,0x0a609a
0A6092  E6 D7 00 C1           mov 0xffae,#0xc100
0A6096  A7 58 A7 A7           srvwdt
0A609A  E6 D7 00 F0           mov 0xffae,#0xf000
0A609E  A7 58 A7 A7           srvwdt
0A60A2  E6 F4 C4 F1           mov r4,#0xf1c4
0A60A6  A8 94                 mov r9,[r4]
0A60A8  E6 F4 FD FF           mov r4,#0xfffd
0A60AC  60 49                 and r4,r9
0A60AE  E6 F5 C4 F1           mov r5,#0xf1c4
0A60B2  B8 45                 mov [r5],r4
0A60B4  FE E1                 bclr 0xffc2,0xf
0A60B6  F2 F4 00 10           mov r4,0x1000
0A60BA  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A60BE  C0 A5                 movbz r5,RL5
0A60C0  66 F5 40 00           and r5,#0x40
0A60C4  EA 20 94 63           jmpa cc_EQ,0x0a6394
0A60C8  DA 0A 2C 60           calls 0x0a602c
0A60CC  48 40                 cmp r4,#0x0
0A60CE  2D 09                 jmpr cc_EQ,0x0a60e2
0A60D0  E6 F4 10 D9           mov r4,#0xd910
0A60D4  A8 54                 mov r5,[r4]
0A60D6  76 F5 00 20           or r5,#0x2000
0A60DA  E6 F4 10 D9           mov r4,#0xd910
0A60DE  B8 54                 mov [r4],r5
0A60E0  0D 08                 jmpr cc_UC,0x0a60f2
0A60E2  E6 F4 10 D9           mov r4,#0xd910
0A60E6  A8 54                 mov r5,[r4]
0A60E8  66 F5 FF DF           and r5,#0xdfff
0A60EC  E6 F4 10 D9           mov r4,#0xd910
0A60F0  B8 54                 mov [r4],r5
0A60F2  E1 18                 movb RL4,0x1
0A60F4  F7 F8 62 F9           movb 0xf962,RL4
0A60F8  F7 8E BF CE           movb 0xcebf,0xff1c
0A60FC  E1 1A                 movb RL5,0x1
0A60FE  F7 FA C1 C3           movb 0xc3c1,RL5
0A6102  E1 16                 movb RL3,0x1
0A6104  F7 F6 05 C3           movb 0xc305,RL3
0A6108  F3 F4 FF DC           movb RL2,0xdcff
0A610C  3D 18                 jmpr cc_NE,0x0a613e
0A610E  F2 F4 AE 13           mov r4,0x13ae
0A6112  A9 24                 movb RL1,[r4]
0A6114  47 F2 69 00           cmpb RL1,#0x69
0A6118  2D 12                 jmpr cc_EQ,0x0a613e
0A611A  F7 8E C1 C3           movb 0xc3c1,0xff1c
0A611E  F7 8E 05 C3           movb 0xc305,0xff1c
0A6122  F7 8E 62 F9           movb 0xf962,0xff1c
0A6126  E6 F5 10 D9           mov r5,#0xd910
0A612A  A8 25                 mov r2,[r5]
0A612C  78 21                 or r2,#0x1
0A612E  E6 F3 10 D9           mov r3,#0xd910
0A6132  B8 23                 mov [r3],r2
0A6134  E1 38                 movb RL4,0x3
0A6136  F7 F8 08 CF           movb 0xcf08,RL4
0A613A  EA 00 5A 63           jmpa cc_UC,0x0a635a
0A613E  F3 F8 FC C2           movb RL4,0xc2fc
0A6142  F7 F8 C0 C3           movb 0xc3c0,RL4
0A6146  F2 F4 AE 13           mov r4,0x13ae
0A614A  A9 A4                 movb RL5,[r4]
0A614C  47 FA 69 00           cmpb RL5,#0x69
0A6150  3D 08                 jmpr cc_NE,0x0a6162
0A6152  E7 F8 60 00           movb RL4,#0x60
0A6156  F7 F8 C0 C3           movb 0xc3c0,RL4
0A615A  E7 FA 60 00           movb RL5,#0x60
0A615E  F7 FA FC C2           movb 0xc2fc,RL5
0A6162  F2 F4 8A 13           mov r4,0x138a
0A6166  F4 A4 15 00           movb RL5,[r4+#0x15]
0A616A  47 FA 27 00           cmpb RL5,#0x27
0A616E  3D 39                 jmpr cc_NE,0x0a61e2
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
