; ===== function FUN_0a703a @ 0a703a =====
0A703A  88 90                 mov [-r0],r9
0A703C  42 F0 72 FB           cmp r0,0xfb72
0A7040  9D 05                 jmpr cc_NC,0x0a704c
0A7042  BE 88                 bclr 0xff10,0xb
0A7044  E6 07 25 00           mov 0xfe0e,#0x25
0A7048  FA 00 D6 02           jmps 0x0002d6
0A704C  F2 F4 48 F9           mov r4,0xf948
0A7050  F6 F4 60 F9           mov 0xf960,r4
0A7054  BE 88                 bclr 0xff10,0xb
0A7056  E6 F1 54 C1           mov r1,#0xc154
0A705A  E6 F2 B4 C3           mov r2,#0xc3b4
0A705E  E8 21                 mov [r2],[r1+]
0A7060  08 22                 add r2,#0x2
0A7062  C8 21                 mov [r2],[r1]
0A7064  BF 88                 bset 0xff10,0xb
0A7066  F2 F4 4E C1           mov r4,0xc14e
0A706A  F6 F4 B8 C3           mov 0xc3b8,r4
0A706E  F2 F5 50 C1           mov r5,0xc150
0A7072  F6 F5 BE C3           mov 0xc3be,r5
0A7076  E6 F9 B4 C3           mov r9,#0xc3b4
0A707A  A9 89                 movb RL4,[r9]
0A707C  C0 84                 movbz r4,RL4
0A707E  66 F4 20 00           and r4,#0x20
0A7082  3D 11                 jmpr cc_NE,0x0a70a6
0A7084  F2 F4 B4 C3           mov r4,0xc3b4
0A7088  72 F4 B6 C3           or r4,0xc3b6
0A708C  3D 03                 jmpr cc_NE,0x0a7094
0A708E  F3 F8 C5 CE           movb RL4,0xcec5
0A7092  3D 09                 jmpr cc_NE,0x0a70a6
0A7094  A9 89                 movb RL4,[r9]
0A7096  C0 84                 movbz r4,RL4
0A7098  66 F4 40 00           and r4,#0x40
0A709C  2D 2E                 jmpr cc_EQ,0x0a70fa
0A709E  F3 F8 C5 CE           movb RL4,0xcec5
0A70A2  49 87                 cmpb RL4,#0x7
0A70A4  2D 2A                 jmpr cc_EQ,0x0a70fa
0A70A6  F3 F8 08 CF           movb RL4,0xcf08
0A70AA  49 82                 cmpb RL4,#0x2
0A70AC  2D 26                 jmpr cc_EQ,0x0a70fa
0A70AE  F3 FA C5 CE           movb RL5,0xcec5
0A70B2  47 FA 09 00           cmpb RL5,#0x9
0A70B6  2D 21                 jmpr cc_EQ,0x0a70fa
0A70B8  A9 69                 movb RL3,[r9]
0A70BA  C0 64                 movbz r4,RL3
0A70BC  66 F4 20 00           and r4,#0x20
0A70C0  2D 08                 jmpr cc_EQ,0x0a70d2
0A70C2  E6 F4 00 41           mov r4,#0x4100
0A70C6  F6 F4 BE C3           mov 0xc3be,r4
0A70CA  E1 98                 movb RL4,0x9
0A70CC  F7 F8 C5 CE           movb 0xcec5,RL4
0A70D0  0D 0E                 jmpr cc_UC,0x0a70ee
0A70D2  F3 F8 C5 CE           movb RL4,0xcec5
0A70D6  49 85                 cmpb RL4,#0x5
0A70D8  3D 07                 jmpr cc_NE,0x0a70e8
0A70DA  E1 2A                 movb RL5,0x2
0A70DC  F7 FA 08 CF           movb 0xcf08,RL5
0A70E0  E1 A6                 movb RL3,0xa
0A70E2  F7 F6 C5 CE           movb 0xcec5,RL3
0A70E6  0D 03                 jmpr cc_UC,0x0a70ee
0A70E8  E1 98                 movb RL4,0x9
0A70EA  F7 F8 C5 CE           movb 0xcec5,RL4
0A70EE  F6 8E B4 C3           mov 0xc3b4,0xff1c
0A70F2  F6 8E B6 C3           mov 0xc3b6,0xff1c
0A70F6  EA 00 40 74           jmpa cc_UC,0x0a7440
0A70FA  F3 F8 C5 CE           movb RL4,0xcec5
0A70FE  47 F8 0B 00           cmpb RL4,#0xb
0A7102  EA E0 34 74           jmpa cc_UGT,0x0a7434
0A7106  C0 84                 movbz r4,RL4
0A7108  5C 14                 shl r4,0x1
0A710A  06 F4 82 09           add r4,#0x982
0A710E  A8 44                 mov r4,r4
0A7110  9C 04                 jmpi cc_UC,r4
0A7112  F2 F4 60 F9           mov r4,0xf960
0A7116  3D 5D                 jmpr cc_NE,0x0a71d2
0A7118  F3 F8 BE CE           movb RL4,0xcebe
0A711C  49 84                 cmpb RL4,#0x4
0A711E  2D 03                 jmpr cc_EQ,0x0a7126
0A7120  F3 FA C1 C3           movb RL5,0xc3c1
0A7124  3D 56                 jmpr cc_NE,0x0a71d2
0A7126  F3 F8 08 CF           movb RL4,0xcf08
0A712A  49 81                 cmpb RL4,#0x1
0A712C  2D 05                 jmpr cc_EQ,0x0a7138
0A712E  F2 F4 B8 C3           mov r4,0xc3b8
0A7132  42 F4 1E FF           cmp r4,0xff1e
0A7136  2D 47                 jmpr cc_EQ,0x0a71c6
0A7138  F2 F4 B8 C3           mov r4,0xc3b8
0A713C  42 F4 1E FF           cmp r4,0xff1e
0A7140  2D 0E                 jmpr cc_EQ,0x0a715e
0A7142  F7 8E 62 F9           movb 0xf962,0xff1c
0A7146  F7 8E 56 F9           movb 0xf956,0xff1c
0A714A  F7 8E C1 C3           movb 0xc3c1,0xff1c
0A714E  F7 8E 05 C3           movb 0xc305,0xff1c
0A7152  F7 8E 08 CF           movb 0xcf08,0xff1c
0A7156  E1 18                 movb RL4,0x1
0A7158  F7 F8 09 CF           movb 0xcf09,RL4
0A715C  0D 02                 jmpr cc_UC,0x0a7162
0A715E  F7 8E 09 CF           movb 0xcf09,0xff1c
0A7162  F2 F4 0A 14           mov r4,0x140a
0A7166  F6 F4 D0 CE           mov 0xced0,r4
0A716A  E0 45                 mov r5,0x4
0A716C  F6 F5 C8 CE           mov 0xcec8,r5
0A7170  E6 F2 D2 CE           mov r2,#0xced2
0A7174  F6 F2 CA CE           mov 0xceca,r2
0A7178  E1 88                 movb RL4,0x8
0A717A  F7 F8 D2 CE           movb 0xced2,RL4
0A717E  F3 FA B8 C3           movb RL5,0xc3b8
0A7182  F7 FA D3 CE           movb 0xced3,RL5
0A7186  F2 F4 B8 C3           mov r4,0xc3b8
0A718A  7C 84                 shr r4,0x8
0A718C  F7 F8 D4 CE           movb 0xced4,RL4
0A7190  F2 F4 AE 13           mov r4,0x13ae
0A7194  F4 64 06 00           movb RL3,[r4+#0x6]
0A7198  D0 65                 movbs r5,RL3
0A719A  5C 45                 shl r5,0x4
0A719C  F7 FA D5 CE           movb 0xced5,RL5
0A71A0  E6 F5 31 00           mov r5,#0x31
0A71A4  F6 F5 CC CE           mov 0xcecc,r5
0A71A8  E6 F3 D7 CE           mov r3,#0xced7
0A71AC  F6 F3 CE CE           mov 0xcece,r3
0A71B0  E1 28                 movb RL4,0x2
0A71B2  F7 F8 C5 CE           movb 0xcec5,RL4
0A71B6  E1 FA                 movb RL5,0xf
0A71B8  B9 A9                 movb [r9],RL5
0A71BA  E6 F4 C8 CE           mov r4,#0xcec8
0A71BE  C4 49 02 00           mov [r9+#0x2],r4
0A71C2  F6 8E BE C3           mov 0xc3be,0xff1c
0A71C6  E6 F4 00 80           mov r4,#0x8000
0A71CA  74 F4 BE C3           or 0xc3be,r4
0A71CE  EA 00 40 74           jmpa cc_UC,0x0a7440
0A71D2  E6 F4 00 41           mov r4,#0x4100
0A71D6  F6 F4 BE C3           mov 0xc3be,r4
0A71DA  EA 00 40 74           jmpa cc_UC,0x0a7440
0A71DE  A9 89                 movb RL4,[r9]
0A71E0  C0 84                 movbz r4,RL4
0A71E2  66 F4 10 00           and r4,#0x10
0A71E6  EA 20 40 74           jmpa cc_EQ,0x0a7440
0A71EA  F2 F4 CE CE           mov r4,0xcece
0A71EE  A9 A4                 movb RL5,[r4]
0A71F0  47 FA 7F 00           cmpb RL5,#0x7f
0A71F4  2D 05                 jmpr cc_EQ,0x0a7200
0A71F6  47 FA 80 00           cmpb RL5,#0x80
0A71FA  2D 3F                 jmpr cc_EQ,0x0a727a
0A71FC  EA 00 FE 72           jmpa cc_UC,0x0a72fe
0A7200  F2 F4 CC CE           mov r4,0xcecc
0A7204  48 45                 cmp r4,#0x5
0A7206  2D 0A                 jmpr cc_EQ,0x0a721c
0A7208  48 44                 cmp r4,#0x4
0A720A  3D 2D                 jmpr cc_NE,0x0a7266
0A720C  F2 F5 CE CE           mov r5,0xcece
0A7210  F4 85 02 00           movb RL4,[r5+#0x2]
0A7214  C0 84                 movbz r4,RL4
0A7216  46 F4 22 00           cmp r4,#0x22
0A721A  2D 25                 jmpr cc_EQ,0x0a7266
0A721C  A9 89                 movb RL4,[r9]
0A721E  77 F8 40 00           orb RL4,#0x40
0A7222  B9 89                 movb [r9],RL4
0A7224  E1 78                 movb RL4,0x7
0A7226  F7 F8 C5 CE           movb 0xcec5,RL4
0A722A  F3 FA 09 CF           movb RL5,0xcf09
0A722E  2D 11                 jmpr cc_EQ,0x0a7252
0A7230  F2 F4 CE CE           mov r4,0xcece
0A7234  F4 64 03 00           movb RL3,[r4+#0x3]
0A7238  C0 65                 movbz r5,RL3
0A723A  F4 64 02 00           movb RL3,[r4+#0x2]
0A723E  C0 62                 movbz r2,RL3
0A7240  5C 82                 shl r2,0x8
0A7242  00 25                 add r2,r5
0A7244  F6 F2 BE C3           mov 0xc3be,r2
0A7248  F4 A4 04 00           movb RL5,[r4+#0x4]
0A724C  F7 FA C6 C3           movb 0xc3c6,RL5
0A7250  0D 04                 jmpr cc_UC,0x0a725a
0A7252  F6 8E BE C3           mov 0xc3be,0xff1c
0A7256  F7 8E C6 C3           movb 0xc3c6,0xff1c
0A725A  F3 F8 C6 C3           movb RL4,0xc3c6
0A725E  F7 F8 07 C3           movb 0xc307,RL4
0A7262  EA 00 40 74           jmpa cc_UC,0x0a7440
0A7266  E6 F4 31 00           mov r4,#0x31
0A726A  F6 F4 CC CE           mov 0xcecc,r4
0A726E  A9 89                 movb RL4,[r9]
0A7270  77 F8 84 00           orb RL4,#0x84
0A7274  B9 89                 movb [r9],RL4
0A7276  EA 00 40 74           jmpa cc_UC,0x0a7440
0A727A  F2 F4 CC CE           mov r4,0xcecc
0A727E  46 F4 31 00           cmp r4,#0x31
0A7282  3D 0E                 jmpr cc_NE,0x0a72a0
0A7284  F2 FC CE CE           mov r12,0xcece
0A7288  DA 0A FE 6B           calls 0x0a6bfe
0A728C  49 80                 cmpb RL4,#0x0
0A728E  3D 28                 jmpr cc_NE,0x0a72e0
0A7290  F2 F4 00 10           mov r4,0x1000
0A7294  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A7298  C0 A5                 movbz r5,RL5
0A729A  66 F5 80 00           and r5,#0x80
0A729E  3D 20                 jmpr cc_NE,0x0a72e0
0A72A0  E1 18                 movb RL4,0x1
0A72A2  F7 F8 C7 C3           movb 0xc3c7,RL4
0A72A6  F2 F4 B8 C3           mov r4,0xc3b8
0A72AA  42 F4 1E FF           cmp r4,0xff1e
0A72AE  2D 09                 jmpr cc_EQ,0x0a72c2
0A72B0  E6 F5 31 00           mov r5,#0x31
0A72B4  F6 F5 CC CE           mov 0xcecc,r5
0A72B8  A9 89                 movb RL4,[r9]
0A72BA  77 F8 84 00           orb RL4,#0x84
0A72BE  B9 89                 movb [r9],RL4
0A72C0  0D 09                 jmpr cc_UC,0x0a72d4
0A72C2  F7 8E C7 C3           movb 0xc3c7,0xff1c
0A72C6  A9 89                 movb RL4,[r9]
0A72C8  77 F8 40 00           orb RL4,#0x40
0A72CC  B9 89                 movb [r9],RL4
0A72CE  E1 78                 movb RL4,0x7
0A72D0  F7 F8 C5 CE           movb 0xcec5,RL4
0A72D4  F3 F8 C7 C3           movb RL4,0xc3c7
0A72D8  F7 F8 08 C3           movb 0xc308,RL4
0A72DC  EA 00 40 74           jmpa cc_UC,0x0a7440
0A72E0  E6 07 D7 CE           mov 0xfe0e,#0xced7
0A72E4  F6 07 BC C3           mov 0xc3bc,0xfe0e
0A72E8  F2 F4 BC C3           mov r4,0xc3bc
0A72EC  F6 F4 4C C1           mov 0xc14c,r4
0A72F0  F6 8E BE C3           mov 0xc3be,0xff1c
0A72F4  E1 48                 movb RL4,0x4
0A72F6  F7 F8 C5 CE           movb 0xcec5,RL4
0A72FA  EA 00 40 74           jmpa cc_UC,0x0a7440
0A72FE  F2 F4 B8 C3           mov r4,0xc3b8
0A7302  42 F4 1E FF           cmp r4,0xff1e
0A7306  2D 0A                 jmpr cc_EQ,0x0a731c
0A7308  E6 F5 31 00           mov r5,#0x31
0A730C  F6 F5 CC CE           mov 0xcecc,r5
0A7310  A9 89                 movb RL4,[r9]
0A7312  77 F8 84 00           orb RL4,#0x84
0A7316  B9 89                 movb [r9],RL4
0A7318  EA 00 40 74           jmpa cc_UC,0x0a7440
0A731C  A9 89                 movb RL4,[r9]
0A731E  77 F8 40 00           orb RL4,#0x40
0A7322  B9 89                 movb [r9],RL4
0A7324  E1 78                 movb RL4,0x7
0A7326  F7 F8 C5 CE           movb 0xcec5,RL4
0A732A  EA 00 40 74           jmpa cc_UC,0x0a7440
0A732E  F2 F4 4C C1           mov r4,0xc14c
0A7332  F6 F4 BC C3           mov 0xc3bc,r4
0A7336  42 F4 1C FF           cmp r4,0xff1c
0A733A  3D 18                 jmpr cc_NE,0x0a736c
0A733C  E0 35                 mov r5,0x3
0A733E  F6 F5 C8 CE           mov 0xcec8,r5
0A7342  E6 F2 D2 CE           mov r2,#0xced2
0A7346  F6 F2 CA CE           mov 0xceca,r2
0A734A  E1 98                 movb RL4,0x9
0A734C  F7 F8 D2 CE           movb 0xced2,RL4
0A7350  F7 8E D3 CE           movb 0xced3,0xff1c
0A7354  F7 8E D4 CE           movb 0xced4,0xff1c
0A7358  F6 8E CC CE           mov 0xcecc,0xff1c
0A735C  A9 A9                 movb RL5,[r9]
0A735E  77 FA 84 00           orb RL5,#0x84
0A7362  B9 A9                 movb [r9],RL5
0A7364  E1 58                 movb RL4,0x5
0A7366  F7 F8 C5 CE           movb 0xcec5,RL4
0A736A  0D 6A                 jmpr cc_UC,0x0a7440
0A736C  F2 F4 BC C3           mov r4,0xc3bc
0A7370  42 F4 1E FF           cmp r4,0xff1e
0A7374  3D 65                 jmpr cc_NE,0x0a7440
0A7376  A9 89                 movb RL4,[r9]
0A7378  77 F8 40 00           orb RL4,#0x40
0A737C  B9 89                 movb [r9],RL4
0A737E  E1 78                 movb RL4,0x7
0A7380  F7 F8 C5 CE           movb 0xcec5,RL4
0A7384  0D 5D                 jmpr cc_UC,0x0a7440
0A7386  F2 F4 B8 C3           mov r4,0xc3b8
0A738A  42 F4 1E FF           cmp r4,0xff1e
0A738E  2D 03                 jmpr cc_EQ,0x0a7396
0A7390  F3 F8 09 CF           movb RL4,0xcf09
0A7394  3D 55                 jmpr cc_NE,0x0a7440
0A7396  F7 8E C5 CE           movb 0xcec5,0xff1c
0A739A  0D 52                 jmpr cc_UC,0x0a7440
0A739C  DA 0A A8 63           calls 0x0a63a8
0A73A0  F2 FC 58 14           mov r12,0x1458
0A73A4  DA 0B D8 51           calls 0x0b51d8
0A73A8  E0 1C                 mov r12,0x1
0A73AA  DA 0A A6 66           calls 0x0a66a6
0A73AE  F2 F4 3E F9           mov r4,0xf93e
0A73B2  F6 F4 8C CE           mov 0xce8c,r4
0A73B6  E1 B8                 movb RL4,0xb
0A73B8  F7 F8 C5 CE           movb 0xcec5,RL4
0A73BC  0D 41                 jmpr cc_UC,0x0a7440
0A73BE  F2 F4 8C CE           mov r4,0xce8c
0A73C2  42 F4 3E F9           cmp r4,0xf93e
0A73C6  9D 06                 jmpr cc_NC,0x0a73d4
0A73C8  F2 F4 8C CE           mov r4,0xce8c
0A73CC  22 F4 3E F9           sub r4,0xf93e
0A73D0  28 41                 sub r4,#0x1
0A73D2  0D 04                 jmpr cc_UC,0x0a73dc
0A73D4  F2 F4 8C CE           mov r4,0xce8c
0A73D8  22 F4 3E F9           sub r4,0xf93e
0A73DC  46 F4 46 00           cmp r4,#0x46
0A73E0  8D 0D                 jmpr cc_C,0x0a73fc
0A73E2  F6 8E 8C CE           mov 0xce8c,0xff1c
0A73E6  E1 48                 movb RL4,0x4
0A73E8  F7 F8 08 CF           movb 0xcf08,RL4
0A73EC  E1 9A                 movb RL5,0x9
0A73EE  F7 FA C5 CE           movb 0xcec5,RL5
0A73F2  E6 F4 00 40           mov r4,#0x4000
0A73F6  F6 F4 BE C3           mov 0xc3be,r4
0A73FA  0D 22                 jmpr cc_UC,0x0a7440
0A73FC  DA 0A 7E 6A           calls 0x0a6a7e
0A7400  49 80                 cmpb RL4,#0x0
0A7402  3D 04                 jmpr cc_NE,0x0a740c
0A7404  E0 0C                 mov r12,0x0
0A7406  DA 0A A6 66           calls 0x0a66a6
0A740A  0D 1A                 jmpr cc_UC,0x0a7440
0A740C  F7 8E 08 CF           movb 0xcf08,0xff1c
0A7410  E1 98                 movb RL4,0x9
0A7412  F7 F8 C5 CE           movb 0xcec5,RL4
0A7416  E6 F4 00 45           mov r4,#0x4500
0A741A  F6 F4 BE C3           mov 0xc3be,r4
0A741E  F6 8E 8C CE           mov 0xce8c,0xff1c
0A7422  E7 F8 73 00           movb RL4,#0x73
0A7426  F7 F8 C0 C3           movb 0xc3c0,RL4
0A742A  E7 FA 73 00           movb RL5,#0x73
0A742E  F7 FA FC C2           movb 0xc2fc,RL5
0A7432  0D 06                 jmpr cc_UC,0x0a7440
0A7434  F6 8E B4 C3           mov 0xc3b4,0xff1c
0A7438  F6 8E B6 C3           mov 0xc3b6,0xff1c
0A743C  F7 8E C5 CE           movb 0xcec5,0xff1c
0A7440  BE 88                 bclr 0xff10,0xb
0A7442  E6 F1 B4 C3           mov r1,#0xc3b4
0A7446  E6 F2 54 C1           mov r2,#0xc154
0A744A  E8 21                 mov [r2],[r1+]
0A744C  08 22                 add r2,#0x2
0A744E  C8 21                 mov [r2],[r1]
0A7450  BF 88                 bset 0xff10,0xb
0A7452  F2 F4 BE C3           mov r4,0xc3be
0A7456  F6 F4 50 C1           mov 0xc150,r4
0A745A  F3 F8 C5 CE           movb RL4,0xcec5
0A745E  2D 02                 jmpr cc_EQ,0x0a7464
0A7460  E1 18                 movb RL4,0x1
0A7462  0D 01                 jmpr cc_UC,0x0a7466
0A7464  E1 08                 movb RL4,0x0
0A7466  98 90                 mov r9,[r0+]
0A7468  DB 00                 rets

