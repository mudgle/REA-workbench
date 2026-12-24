; ===== function task63_main @ 0a5d4e =====
0A5D4E  F2 F0 40 00           mov r0,0x40
0A5D52  26 F0 10 00           sub r0,#0x10
0A5D56  84 00 72 FB           mov [r0],0xfb72
0A5D5A  F6 F0 72 FB           mov 0xfb72,r0
0A5D5E  F2 F0 40 00           mov r0,0x40
0A5D62  42 F0 72 FB           cmp r0,0xfb72
0A5D66  9D 05                 jmpr cc_NC,0x0a5d72
0A5D68  BE 88                 bclr 0xff10,0xb
0A5D6A  E6 07 25 00           mov 0xfe0e,#0x25
0A5D6E  FA 00 D6 02           jmps 0x0002d6
0A5D72  C6 4B 43 00           scxt 0xfe96,#0x43
0A5D76  F6 4B E0 DB           mov 0xdbe0,0xfe96
0A5D7A  F2 F4 00 10           mov r4,0x1000
0A5D7E  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A5D82  67 FA 40 00           andb RL5,#0x40
0A5D86  EA 30 C2 5F           jmpa cc_NE,0x0a5fc2
0A5D8A  F3 F8 58 F9           movb RL4,0xf958
0A5D8E  F7 F8 64 F9           movb 0xf964,RL4
0A5D92  F3 FA 57 F9           movb RL5,0xf957
0A5D96  F7 FA 66 F9           movb 0xf966,RL5
0A5D9A  49 A7                 cmpb RL5,#0x7
0A5D9C  EA 20 BC 5E           jmpa cc_EQ,0x0a5ebc
0A5DA0  F3 F6 FC C2           movb RL3,0xc2fc
0A5DA4  F7 F6 B2 C3           movb 0xc3b2,RL3
0A5DA8  E6 F4 10 D9           mov r4,#0xd910
0A5DAC  A8 54                 mov r5,[r4]
0A5DAE  66 F5 FF FB           and r5,#0xfbff
0A5DB2  E6 F4 10 D9           mov r4,#0xd910
0A5DB6  B8 54                 mov [r4],r5
0A5DB8  F2 F4 00 10           mov r4,0x1000
0A5DBC  F4 A4 18 00           movb RL5,[r4+#0x18]
0A5DC0  69 A1                 andb RL5,#0x1
0A5DC2  EA 30 BC 5E           jmpa cc_NE,0x0a5ebc
0A5DC6  F2 F5 AE 13           mov r5,0x13ae
0A5DCA  A9 85                 movb RL4,[r5]
0A5DCC  47 F8 69 00           cmpb RL4,#0x69
0A5DD0  EA 20 BC 5E           jmpa cc_EQ,0x0a5ebc
0A5DD4  F3 F8 B2 C3           movb RL4,0xc3b2
0A5DD8  47 F8 60 00           cmpb RL4,#0x60
0A5DDC  2D 6F                 jmpr cc_EQ,0x0a5ebc
0A5DDE  F2 F4 00 10           mov r4,0x1000
0A5DE2  F4 A4 1A 00           movb RL5,[r4+#0x1a]
0A5DE6  69 A1                 andb RL5,#0x1
0A5DE8  2D 69                 jmpr cc_EQ,0x0a5ebc
0A5DEA  F2 F5 48 F9           mov r5,0xf948
0A5DEE  F6 F5 62 F9           mov 0xf962,r5
0A5DF2  F3 F8 BF CE           movb RL4,0xcebf
0A5DF6  49 84                 cmpb RL4,#0x4
0A5DF8  ED 5E                 jmpr cc_UGT,0x0a5eb6
0A5DFA  C0 84                 movbz r4,RL4
0A5DFC  5C 14                 shl r4,0x1
0A5DFE  06 F4 2A 09           add r4,#0x92a
0A5E02  A8 44                 mov r4,r4
0A5E04  9C 04                 jmpi cc_UC,r4
0A5E06  F2 F4 62 F9           mov r4,0xf962
0A5E0A  3D 58                 jmpr cc_NE,0x0a5ebc
0A5E0C  F2 F5 3E F9           mov r5,0xf93e
0A5E10  F6 F5 8E CE           mov 0xce8e,r5
0A5E14  E1 28                 movb RL4,0x2
0A5E16  F7 F8 BF CE           movb 0xcebf,RL4
0A5E1A  0D 50                 jmpr cc_UC,0x0a5ebc
0A5E1C  F2 F4 62 F9           mov r4,0xf962
0A5E20  2D 04                 jmpr cc_EQ,0x0a5e2a
0A5E22  E1 18                 movb RL4,0x1
0A5E24  F7 F8 BF CE           movb 0xcebf,RL4
0A5E28  0D 49                 jmpr cc_UC,0x0a5ebc
0A5E2A  F2 F4 8E CE           mov r4,0xce8e
0A5E2E  42 F4 3E F9           cmp r4,0xf93e
0A5E32  9D 06                 jmpr cc_NC,0x0a5e40
0A5E34  F2 F4 8E CE           mov r4,0xce8e
0A5E38  22 F4 3E F9           sub r4,0xf93e
0A5E3C  28 41                 sub r4,#0x1
0A5E3E  0D 04                 jmpr cc_UC,0x0a5e48
0A5E40  F2 F4 8E CE           mov r4,0xce8e
0A5E44  22 F4 3E F9           sub r4,0xf93e
0A5E48  F2 F5 8A 13           mov r5,0x138a
0A5E4C  D4 25 08 00           mov r2,[r5+#0x8]
0A5E50  40 42                 cmp r4,r2
0A5E52  8D 34                 jmpr cc_C,0x0a5ebc
0A5E54  F3 F8 FC C2           movb RL4,0xc2fc
0A5E58  F7 F8 B2 C3           movb 0xc3b2,RL4
0A5E5C  67 F8 7F 00           andb RL4,#0x7f
0A5E60  F7 F8 B2 C3           movb 0xc3b2,RL4
0A5E64  F7 F8 FC C2           movb 0xc2fc,RL4
0A5E68  E6 F4 10 D9           mov r4,#0xd910
0A5E6C  A8 24                 mov r2,[r4]
0A5E6E  66 F2 00 40           and r2,#0x4000
0A5E72  E6 F4 10 D9           mov r4,#0xd910
0A5E76  B8 24                 mov [r4],r2
0A5E78  E1 38                 movb RL4,0x3
0A5E7A  F7 F8 BF CE           movb 0xcebf,RL4
0A5E7E  0D 1E                 jmpr cc_UC,0x0a5ebc
0A5E80  F2 F4 8A 13           mov r4,0x138a
0A5E84  D4 54 10 00           mov r5,[r4+#0x10]
0A5E88  42 F5 62 F9           cmp r5,0xf962
0A5E8C  ED 17                 jmpr cc_UGT,0x0a5ebc
0A5E8E  DA 0A 52 53           calls 0x0a5352
0A5E92  E1 78                 movb RL4,0x7
0A5E94  F7 F8 66 F9           movb 0xf966,RL4
0A5E98  E1 7A                 movb RL5,0x7
0A5E9A  F7 FA 57 F9           movb 0xf957,RL5
0A5E9E  E1 46                 movb RL3,0x4
0A5EA0  F7 F6 BF CE           movb 0xcebf,RL3
0A5EA4  E6 F4 10 D9           mov r4,#0xd910
0A5EA8  A8 54                 mov r5,[r4]
0A5EAA  76 F5 00 80           or r5,#0x8000
0A5EAE  E6 F4 10 D9           mov r4,#0xd910
0A5EB2  B8 54                 mov [r4],r5
0A5EB4  0D 03                 jmpr cc_UC,0x0a5ebc
0A5EB6  E1 18                 movb RL4,0x1
0A5EB8  F7 F8 BF CE           movb 0xcebf,RL4
0A5EBC  F3 F8 66 F9           movb RL4,0xf966
0A5EC0  49 87                 cmpb RL4,#0x7
0A5EC2  3D 53                 jmpr cc_NE,0x0a5f6a
0A5EC4  F3 FA FB DC           movb RL5,0xdcfb
0A5EC8  49 A3                 cmpb RL5,#0x3
0A5ECA  2D 4F                 jmpr cc_EQ,0x0a5f6a
0A5ECC  E6 F4 10 D9           mov r4,#0xd910
0A5ED0  A8 54                 mov r5,[r4]
0A5ED2  76 F5 00 04           or r5,#0x400
0A5ED6  E6 F4 10 D9           mov r4,#0xd910
0A5EDA  B8 54                 mov [r4],r5
0A5EDC  DA 0A DC 59           calls 0x0a59dc
0A5EE0  C2 F4 FB DC           movbz r4,0xdcfb
0A5EE4  5C 24                 shl r4,0x2
0A5EE6  D2 F5 64 F9           movbs r5,0xf964
0A5EEA  00 54                 add r5,r4
0A5EEC  F4 85 1A 09           movb RL4,[r5+#0x91a]
0A5EF0  2D 03                 jmpr cc_EQ,0x0a5ef8
0A5EF2  49 85                 cmpb RL4,#0x5
0A5EF4  2D 05                 jmpr cc_EQ,0x0a5f00
0A5EF6  0D 2F                 jmpr cc_UC,0x0a5f56
0A5EF8  E0 04                 mov r4,0x0
0A5EFA  F6 F4 16 DC           mov 0xdc16,r4
0A5EFE  0D 2B                 jmpr cc_UC,0x0a5f56
0A5F00  E1 18                 movb RL4,0x1
0A5F02  F7 F8 FB DC           movb 0xdcfb,RL4
0A5F06  F2 F4 54 F9           mov r4,0xf954
0A5F0A  F6 F4 60 F9           mov 0xf960,r4
0A5F0E  DA 0A 28 5C           calls 0x0a5c28
0A5F12  F2 F4 B0 DC           mov r4,0xdcb0
0A5F16  2D 08                 jmpr cc_EQ,0x0a5f28
0A5F18  F2 F5 22 DC           mov r5,0xdc22
0A5F1C  F4 85 02 00           movb RL4,[r5+#0x2]
0A5F20  C0 8C                 movbz r12,RL4
0A5F22  DA 0A 80 5C           calls 0x0a5c80
0A5F26  0D 15                 jmpr cc_UC,0x0a5f52
0A5F28  E1 A8                 movb RL4,0xa
0A5F2A  F2 F5 10 DC           mov r5,0xdc10
0A5F2E  E4 85 02 00           movb [r5+#0x2],RL4
0A5F32  E1 48                 movb RL4,0x4
0A5F34  F2 F5 10 DC           mov r5,0xdc10
0A5F38  B9 85                 movb [r5],RL4
0A5F3A  F2 F4 22 DC           mov r4,0xdc22
0A5F3E  F4 A4 01 00           movb RL5,[r4+#0x1]
0A5F42  29 A1                 subb RL5,#0x1
0A5F44  F2 F2 10 DC           mov r2,0xdc10
0A5F48  E4 A2 03 00           movb [r2+#0x3],RL5
0A5F4C  E0 14                 mov r4,0x1
0A5F4E  F6 F4 B2 DC           mov 0xdcb2,r4
0A5F52  DA 0A F6 5C           calls 0x0a5cf6
0A5F56  C2 F4 FB DC           movbz r4,0xdcfb
0A5F5A  5C 24                 shl r4,0x2
0A5F5C  D2 F5 64 F9           movbs r5,0xf964
0A5F60  00 54                 add r5,r4
0A5F62  F4 85 22 09           movb RL4,[r5+#0x922]
0A5F66  F7 F8 FB DC           movb 0xdcfb,RL4
0A5F6A  F3 F8 56 F9           movb RL4,0xf956
0A5F6E  F7 F8 67 F9           movb 0xf967,RL4
0A5F72  49 80                 cmpb RL4,#0x0
0A5F74  2D 09                 jmpr cc_EQ,0x0a5f88
0A5F76  E6 F4 10 D9           mov r4,#0xd910
0A5F7A  A8 54                 mov r5,[r4]
0A5F7C  76 F5 08 00           or r5,#0x8
0A5F80  E6 F4 10 D9           mov r4,#0xd910
0A5F84  B8 54                 mov [r4],r5
0A5F86  0D 08                 jmpr cc_UC,0x0a5f98
0A5F88  E6 F4 10 D9           mov r4,#0xd910
0A5F8C  A8 54                 mov r5,[r4]
0A5F8E  66 F5 F7 FF           and r5,#0xfff7
0A5F92  E6 F4 10 D9           mov r4,#0xd910
0A5F96  B8 54                 mov [r4],r5
0A5F98  DA 0A 2C 60           calls 0x0a602c
0A5F9C  48 40                 cmp r4,#0x0
0A5F9E  2D 09                 jmpr cc_EQ,0x0a5fb2
0A5FA0  E6 F4 10 D9           mov r4,#0xd910
0A5FA4  A8 54                 mov r5,[r4]
0A5FA6  76 F5 00 20           or r5,#0x2000
0A5FAA  E6 F4 10 D9           mov r4,#0xd910
0A5FAE  B8 54                 mov [r4],r5
0A5FB0  0D 08                 jmpr cc_UC,0x0a5fc2
0A5FB2  E6 F4 10 D9           mov r4,#0xd910
0A5FB6  A8 54                 mov r5,[r4]
0A5FB8  66 F5 FF DF           and r5,#0xdfff
0A5FBC  E6 F4 10 D9           mov r4,#0xd910
0A5FC0  B8 54                 mov [r4],r5
0A5FC2  FC 4B                 pop 0xfe96
0A5FC4  F6 4B E0 DB           mov 0xdbe0,0xfe96
0A5FC8  F2 F0 40 00           mov r0,0x40
0A5FCC  26 F0 10 00           sub r0,#0x10
0A5FD0  94 00 72 FB           mov 0xfb72,[r0]
0A5FD4  BE 88                 bclr 0xff10,0xb
0A5FD6  FA 00 30 08           jmps 0x000830

