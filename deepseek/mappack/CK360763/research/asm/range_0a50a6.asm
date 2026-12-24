0A50A6  F2 F0 40 00           mov r0,0x40
0A50AA  26 F0 10 00           sub r0,#0x10
0A50AE  84 00 72 FB           mov [r0],0xfb72
0A50B2  F6 F0 72 FB           mov 0xfb72,r0
0A50B6  F2 F0 40 00           mov r0,0x40
0A50BA  88 90                 mov [-r0],r9
0A50BC  42 F0 72 FB           cmp r0,0xfb72
0A50C0  9D 05                 jmpr cc_NC,0x0a50cc
0A50C2  BE 88                 bclr 0xff10,0xb
0A50C4  E6 07 25 00           mov 0xfe0e,#0x25
0A50C8  FA 00 D6 02           jmps 0x0002d6
0A50CC  F2 02 00 FE           mov 0xfe04,0xfe00
0A50D0  06 02 02 00           add 0xfe04,#0x2
0A50D4  9A 88 02 60           jnb 0xff10,0x6,0x0a50dc
0A50D8  EA 00 E4 50           jmpa cc_UC,0x0a50e4
0A50DC  E6 D7 00 E0           mov 0xffae,#0xe000
0A50E0  A7 58 A7 A7           srvwdt
0A50E4  E6 D7 00 F0           mov 0xffae,#0xf000
0A50E8  A7 58 A7 A7           srvwdt
0A50EC  E6 F4 C4 F1           mov r4,#0xf1c4
0A50F0  A8 94                 mov r9,[r4]
0A50F2  E6 F4 FD FF           mov r4,#0xfffd
0A50F6  60 49                 and r4,r9
0A50F8  E6 F5 C4 F1           mov r5,#0xf1c4
0A50FC  B8 45                 mov [r5],r4
0A50FE  FE E1                 bclr 0xffc2,0xf
0A5100  F3 F8 57 F9           movb RL4,0xf957
0A5104  F7 F8 66 F9           movb 0xf966,RL4
0A5108  F2 F4 00 10           mov r4,0x1000
0A510C  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A5110  67 FA 40 00           andb RL5,#0x40
0A5114  EA 30 34 53           jmpa cc_NE,0x0a5334
0A5118  DA 0A 2C 60           calls 0x0a602c
0A511C  48 40                 cmp r4,#0x0
0A511E  2D 09                 jmpr cc_EQ,0x0a5132
0A5120  E6 F4 10 D9           mov r4,#0xd910
0A5124  A8 54                 mov r5,[r4]
0A5126  76 F5 00 20           or r5,#0x2000
0A512A  E6 F4 10 D9           mov r4,#0xd910
0A512E  B8 54                 mov [r4],r5
0A5130  0D 08                 jmpr cc_UC,0x0a5142
0A5132  E6 F4 10 D9           mov r4,#0xd910
0A5136  A8 54                 mov r5,[r4]
0A5138  66 F5 FF DF           and r5,#0xdfff
0A513C  E6 F4 10 D9           mov r4,#0xd910
0A5140  B8 54                 mov [r4],r5
0A5142  E1 18                 movb RL4,0x1
0A5144  F7 F8 67 F9           movb 0xf967,RL4
0A5148  F7 8E BF CE           movb 0xcebf,0xff1c
0A514C  F3 FA 66 F9           movb RL5,0xf966
0A5150  49 A7                 cmpb RL5,#0x7
0A5152  EA 30 02 53           jmpa cc_NE,0x0a5302
0A5156  F3 F6 FF DC           movb RL3,0xdcff
0A515A  3D 17                 jmpr cc_NE,0x0a518a
0A515C  F2 F4 AE 13           mov r4,0x13ae
0A5160  A9 44                 movb RL2,[r4]
0A5162  47 F4 69 00           cmpb RL2,#0x69
0A5166  2D 11                 jmpr cc_EQ,0x0a518a
0A5168  E1 58                 movb RL4,0x5
0A516A  F7 F8 66 F9           movb 0xf966,RL4
0A516E  E1 5A                 movb RL5,0x5
0A5170  F7 FA 57 F9           movb 0xf957,RL5
0A5174  F7 8E 67 F9           movb 0xf967,0xff1c
0A5178  E6 F4 10 D9           mov r4,#0xd910
0A517C  A8 54                 mov r5,[r4]
0A517E  78 51                 or r5,#0x1
0A5180  E6 F4 10 D9           mov r4,#0xd910
0A5184  B8 54                 mov [r4],r5
0A5186  EA 00 02 53           jmpa cc_UC,0x0a5302
0A518A  F3 F8 FC C2           movb RL4,0xc2fc
0A518E  F7 F8 B2 C3           movb 0xc3b2,RL4
0A5192  47 F8 60 00           cmpb RL4,#0x60
0A5196  2D 11                 jmpr cc_EQ,0x0a51ba
0A5198  D0 84                 movbs r4,RL4
0A519A  66 F4 80 00           and r4,#0x80
0A519E  2D 06                 jmpr cc_EQ,0x0a51ac
0A51A0  F2 F4 00 10           mov r4,0x1000
0A51A4  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A51A8  69 A1                 andb RL5,#0x1
0A51AA  3D 07                 jmpr cc_NE,0x0a51ba
0A51AC  F2 F4 AE 13           mov r4,0x13ae
0A51B0  A9 A4                 movb RL5,[r4]
0A51B2  47 FA 69 00           cmpb RL5,#0x69
0A51B6  EA 30 12 52           jmpa cc_NE,0x0a5212
0A51BA  6E 88                 bclr 0xff10,0x6
0A51BC  06 08 20 00           add 0xfe10,#0x20
0A51C0  CC 00                 nop
0A51C2  4A 0B F0 10           bmov r0,0x0,0xfd16,0x1
0A51C6  4A 88 F0 62           bmov r0,0x2,0xff10,0x6
0A51CA  E6 F3 AA 00           mov r3,#0xaa
0A51CE  E6 F2 FD 16           mov r2,#0x16fd
0A51D2  F2 F1 46 15           mov r1,0x1546
0A51D6  DA 09 12 6A           calls 0x096a12
0A51DA  4A F0 88 06           bmov 0xff10,0x6,r0,0x0
0A51DE  26 08 20 00           sub 0xfe10,#0x20
0A51E2  4A 88 0B 61           bmov 0xfd16,0x1,0xff10,0x6
0A51E6  6E 88                 bclr 0xff10,0x6
0A51E8  06 08 20 00           add 0xfe10,#0x20
0A51EC  CC 00                 nop
0A51EE  4A 0B F0 00           bmov r0,0x0,0xfd16,0x0
0A51F2  4A 88 F0 62           bmov r0,0x2,0xff10,0x6
0A51F6  E6 F3 A8 00           mov r3,#0xa8
0A51FA  E6 F2 FE 16           mov r2,#0x16fe
0A51FE  F2 F1 44 15           mov r1,0x1544
0A5202  DA 09 12 6A           calls 0x096a12
0A5206  4A F0 88 06           bmov 0xff10,0x6,r0,0x0
0A520A  26 08 20 00           sub 0xfe10,#0x20
0A520E  4A 88 0B 60           bmov 0xfd16,0x0,0xff10,0x6
0A5212  F2 F4 AE 13           mov r4,0x13ae
0A5216  A9 A4                 movb RL5,[r4]
0A5218  47 FA 69 00           cmpb RL5,#0x69
0A521C  3D 17                 jmpr cc_NE,0x0a524c
0A521E  E1 58                 movb RL4,0x5
0A5220  F7 F8 66 F9           movb 0xf966,RL4
0A5224  E1 5A                 movb RL5,0x5
0A5226  F7 FA 57 F9           movb 0xf957,RL5
0A522A  E6 F4 10 D9           mov r4,#0xd910
0A522E  A8 54                 mov r5,[r4]
0A5230  78 52                 or r5,#0x2
0A5232  E6 F4 10 D9           mov r4,#0xd910
0A5236  B8 54                 mov [r4],r5
0A5238  E7 F8 60 00           movb RL4,#0x60
0A523C  F7 F8 B2 C3           movb 0xc3b2,RL4
0A5240  E7 FA 60 00           movb RL5,#0x60
0A5244  F7 FA FC C2           movb 0xc2fc,RL5
0A5248  EA 00 02 53           jmpa cc_UC,0x0a5302
0A524C  D2 F4 B2 C3           movbs r4,0xc3b2
0A5250  66 F4 7F FF           and r4,#0xff7f
0A5254  46 F4 60 00           cmp r4,#0x60
0A5258  3D 0F                 jmpr cc_NE,0x0a5278
0A525A  E1 58                 movb RL4,0x5
0A525C  F7 F8 66 F9           movb 0xf966,RL4
0A5260  E1 5A                 movb RL5,0x5
0A5262  F7 FA 57 F9           movb 0xf957,RL5
0A5266  E6 F4 10 D9           mov r4,#0xd910
0A526A  A8 54                 mov r5,[r4]
0A526C  78 52                 or r5,#0x2
0A526E  E6 F4 10 D9           mov r4,#0xd910
0A5272  B8 54                 mov [r4],r5
0A5274  EA 00 02 53           jmpa cc_UC,0x0a5302
0A5278  D2 F4 B2 C3           movbs r4,0xc3b2
0A527C  66 F4 80 00           and r4,#0x80
0A5280  EA 20 F8 52           jmpa cc_EQ,0x0a52f8
0A5284  F2 F4 00 10           mov r4,0x1000
0A5288  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A528C  69 A1                 andb RL5,#0x1
0A528E  EA 20 F8 52           jmpa cc_EQ,0x0a52f8
0A5292  DA 0A 2C 60           calls 0x0a602c
0A5296  48 40                 cmp r4,#0x0
0A5298  EA 20 F8 52           jmpa cc_EQ,0x0a52f8
0A529C  E1 58                 movb RL4,0x5
0A529E  F7 F8 66 F9           movb 0xf966,RL4
