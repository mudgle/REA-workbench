; ===== function FUN_092a26 @ 092a26 =====
092A26  F6 F1 D4 CA           mov 0xcad4,r1
092A2A  F6 F6 D2 CA           mov 0xcad2,r6
092A2E  F6 F3 D0 CA           mov 0xcad0,r3
092A32  F6 02 D6 CA           mov 0xcad6,0xfe04
092A36  E7 F0 FD FF           movb RL0,#0xfd
092A3A  F7 F0 C0 CA           movb 0xcac0,RL0
092A3E  0D 19                 jmpr cc_UC,0x092a72
092A40  F2 F0 AE FE           mov r0,0xfeae
092A44  F2 F1 AE FF           mov r1,0xffae
092A48  27 F1 1E 00           subb RH0,#0x1e
092A4C  F1 31                 movb RH1,RH0
092A4E  F6 F1 AE FF           mov 0xffae,r1
092A52  A7 58 A7 A7           srvwdt
092A56  F2 F1 D4 CA           mov r1,0xcad4
092A5A  F2 F6 D2 CA           mov r6,0xcad2
092A5E  F2 F3 D0 CA           mov r3,0xcad0
092A62  F2 02 D6 CA           mov 0xfe04,0xcad6
092A66  F6 8E AE CA           mov 0xcaae,0xff1c
092A6A  5E 79                 bclr 0xfdf2,0x5
092A6C  6E 79                 bclr 0xfdf2,0x6
092A6E  8E 79                 bclr 0xfdf2,0x8
092A70  3E 79                 bclr 0xfdf2,0x3
092A72  9E 79                 bclr 0xfdf2,0x9
092A74  E6 07 08 00           mov 0xfe0e,#0x8
092A78  DA 09 02 02           calls 0x090202
092A7C  E0 02                 mov r2,0x0
092A7E  E6 F5 00 02           mov r5,#0x200
092A82  E6 06 00 C8           mov 0xfe0c,#0xc800
092A86  DA 09 F2 02           calls 0x0902f2
092A8A  4A F2 79 F3           bmov 0xfdf2,0x3,r2,0xf
092A8E  7D 0B                 jmpr cc_NN,0x092aa6
092A90  E1 10                 movb RL0,0x1
092A92  05 F0 C0 CA           addb 0xcac0,RL0
092A96  6D D4                 jmpr cc_N,0x092a40
092A98  E6 F4 00 C8           mov r4,#0xc800
092A9C  84 04 1C FF           mov [r4],0xff1c
092AA0  96 F4 FE C9           cmpi2 r4,#0xc9fe
092AA4  8D FB                 jmpr cc_C,0x092a9c
092AA6  F3 F0 FF C9           movb RL0,0xc9ff
092AAA  47 F0 FF 00           cmpb RL0,#0xff
092AAE  3D 17                 jmpr cc_NE,0x092ade
092AB0  E1 0A                 movb RL5,0x0
092AB2  E6 F2 FF 01           mov r2,#0x1ff
092AB6  DA 09 BE 02           calls 0x0902be
092ABA  E6 F2 D0 07           mov r2,#0x7d0
092ABE  DA 09 0A 2A           calls 0x092a0a
092AC2  28 21                 sub r2,#0x1
092AC4  3D FC                 jmpr cc_NE,0x092abe
092AC6  E1 10                 movb RL0,0x1
092AC8  05 F0 C0 CA           addb 0xcac0,RL0
092ACC  6D B9                 jmpr cc_N,0x092a40
092ACE  3F 79                 bset 0xfdf2,0x3
092AD0  E6 F4 00 C8           mov r4,#0xc800
092AD4  84 04 1C FF           mov [r4],0xff1c
092AD8  96 F4 FE C9           cmpi2 r4,#0xc9fe
092ADC  8D FB                 jmpr cc_C,0x092ad4
092ADE  8A 79 11 70           jb 0xfdf2,0x7,0x092b04
092AE2  7F 79                 bset 0xfdf2,0x7
092AE4  F3 FA 3D C8           movb RL5,0xc83d
092AE8  09 A1                 addb RL5,#0x1
092AEA  2D 0C                 jmpr cc_EQ,0x092b04
092AEC  F7 FA 3D C8           movb 0xc83d,RL5
092AF0  E6 F2 3D 00           mov r2,#0x3d
092AF4  DA 09 BE 02           calls 0x0902be
092AF8  E6 F2 D0 07           mov r2,#0x7d0
092AFC  DA 09 0A 2A           calls 0x092a0a
092B00  28 21                 sub r2,#0x1
092B02  3D FC                 jmpr cc_NE,0x092afc
092B04  F3 FA 3D C8           movb RL5,0xc83d
092B08  F7 FA C4 CA           movb 0xcac4,RL5
092B0C  F6 02 CE CA           mov 0xcace,0xfe04
092B10  E6 F0 FF FF           mov r0,#0xffff
092B14  E6 F2 A8 CA           mov r2,#0xcaa8
092B18  88 02                 mov [-r2],r0
092B1A  46 F2 92 CA           cmp r2,#0xca92
092B1E  ED FC                 jmpr cc_UGT,0x092b18
092B20  E6 F0 34 00           mov r0,#0x34
092B24  F6 F0 00 FE           mov 0xfe00,r0
092B28  08 01                 add r0,#0x1
092B2A  F6 F0 02 FE           mov 0xfe02,r0
092B2E  08 01                 add r0,#0x1
092B30  F6 F0 04 FE           mov 0xfe04,r0
092B34  08 02                 add r0,#0x2
092B36  E6 F4 F9 67           mov r4,#0x67f9
092B3A  22 F4 00 00           sub r4,0x0
092B3E  2D 03                 jmpr cc_EQ,0x092b46
092B40  E6 F4 1E FF           mov r4,#0xff1e
092B44  0D 07                 jmpr cc_UC,0x092b54
092B46  E0 04                 mov r4,0x0
092B48  02 F4 02 10           add r4,0x1002
092B4C  9A F4 02 00           jnb r4,0x0,0x092b54
092B50  E6 F4 1E FF           mov r4,#0xff1e
092B54  D8 24                 mov [r2+],[r4]
092B56  46 F0 3C 00           cmp r0,#0x3c
092B5A  FD E4                 jmpr cc_ULE,0x092b24
092B5C  A8 04                 mov r0,[r4]
092B5E  EA 20 F8 2C           jmpa cc_EQ,0x092cf8
092B62  F2 F2 1C FF           mov r2,0xff1c
092B66  F2 F0 60 C8           mov r0,0xc860
092B6A  01 01                 addb RL0,RH0
092B6C  06 F0 67 00           add r0,#0x67
092B70  57 F0 DA 00           xorb RL0,#0xda
092B74  43 F0 67 C8           cmpb RL0,0xc867
092B78  4A 88 F2 30           bmov r2,0x0,0xff10,0x3
092B7C  F2 F0 40 C8           mov r0,0xc840
092B80  01 01                 addb RL0,RH0
092B82  06 F0 4E 00           add r0,#0x4e
092B86  57 F0 DA 00           xorb RL0,#0xda
092B8A  43 F0 4E C8           cmpb RL0,0xc84e
092B8E  4A 88 F2 31           bmov r2,0x1,0xff10,0x3
092B92  F2 F0 50 C8           mov r0,0xc850
092B96  01 01                 addb RL0,RH0
092B98  06 F0 5C 00           add r0,#0x5c
092B9C  57 F0 DA 00           xorb RL0,#0xda
092BA0  43 F0 5C C8           cmpb RL0,0xc85c
092BA4  4A 88 F2 32           bmov r2,0x2,0xff10,0x3
092BA8  48 27                 cmp r2,#0x7
092BAA  4A 88 F2 33           bmov r2,0x3,0xff10,0x3
092BAE  F2 F0 40 C8           mov r0,0xc840
092BB2  42 F0 50 C8           cmp r0,0xc850
092BB6  4A 88 F2 36           bmov r2,0x6,0xff10,0x3
092BBA  F2 F0 60 C8           mov r0,0xc860
092BBE  42 F0 40 C8           cmp r0,0xc840
092BC2  4A 88 F2 34           bmov r2,0x4,0xff10,0x3
092BC6  42 F0 50 C8           cmp r0,0xc850
092BCA  4A 88 F2 35           bmov r2,0x5,0xff10,0x3
092BCE  46 F2 7F 00           cmp r2,#0x7f
092BD2  2D 39                 jmpr cc_EQ,0x092c46
092BD4  9A F2 0D 30           jnb r2,0x3,0x092bf2
092BD8  F0 42                 mov r4,r2
092BDA  66 F4 70 00           and r4,#0x70
092BDE  2D 31                 jmpr cc_EQ,0x092c42
092BE0  7F F2                 bset r2,0x7
092BE2  F2 F0 60 C8           mov r0,0xc860
092BE6  66 F4 30 00           and r4,#0x30
092BEA  2D 2D                 jmpr cc_EQ,0x092c46
092BEC  F2 F0 40 C8           mov r0,0xc840
092BF0  0D 2A                 jmpr cc_UC,0x092c46
092BF2  7F F2                 bset r2,0x7
092BF4  F0 42                 mov r4,r2
092BF6  66 F4 13 00           and r4,#0x13
092BFA  46 F4 13 00           cmp r4,#0x13
092BFE  2D 23                 jmpr cc_EQ,0x092c46
092C00  F0 42                 mov r4,r2
092C02  66 F4 25 00           and r4,#0x25
092C06  46 F4 25 00           cmp r4,#0x25
092C0A  2D 1D                 jmpr cc_EQ,0x092c46
092C0C  F0 42                 mov r4,r2
092C0E  F2 F0 40 C8           mov r0,0xc840
092C12  66 F4 46 00           and r4,#0x46
092C16  46 F4 46 00           cmp r4,#0x46
092C1A  2D 15                 jmpr cc_EQ,0x092c46
092C1C  7E F2                 bclr r2,0x7
092C1E  4A F2 F4 00           bmov r4,0x0,r2,0x0
092C22  7A F2 F4 10           bxor r4,0x0,r2,0x1
092C26  7A F2 F4 20           bxor r4,0x0,r2,0x2
092C2A  9A F4 0A 00           jnb r4,0x0,0x092c42
092C2E  8A F2 0A 10           jb r2,0x1,0x092c46
092C32  F2 F0 60 C8           mov r0,0xc860
092C36  8A F2 06 00           jb r2,0x0,0x092c46
092C3A  F2 F0 50 C8           mov r0,0xc850
092C3E  8A F2 02 20           jb r2,0x2,0x092c46
092C42  F2 F0 1E FF           mov r0,0xff1e
092C46  F6 F2 08 EB           mov 0xeb08,r2
092C4A  9A F2 23 70           jnb r2,0x7,0x092c94
092C4E  F0 42                 mov r4,r2
092C50  66 F4 70 00           and r4,#0x70
092C54  3A F2 F4 02           bmovn r4,0x2,r2,0x0
092C58  3A F2 F4 11           bmovn r4,0x1,r2,0x1
092C5C  3A F2 F4 20           bmovn r4,0x0,r2,0x2
092C60  F0 24                 mov r2,r4
092C62  7C 42                 shr r2,0x4
092C64  70 42                 or r4,r2
092C66  F7 F8 AF CA           movb 0xcaaf,RL4
092C6A  E6 F2 67 C8           mov r2,#0xc867
092C6E  8A F4 06 20           jb r4,0x2,0x092c7e
092C72  E6 F2 4E C8           mov r2,#0xc84e
092C76  8A F4 02 10           jb r4,0x1,0x092c7e
092C7A  E6 F2 5C C8           mov r2,#0xc85c
092C7E  F0 42                 mov r4,r2
092C80  26 F4 00 C8           sub r4,#0xc800
092C84  F0 20                 mov r2,r0
092C86  01 01                 addb RL0,RH0
092C88  00 04                 add r0,r4
092C8A  57 F0 DA 00           xorb RL0,#0xda
092C8E  F7 F0 C1 CA           movb 0xcac1,RL0
092C92  F0 02                 mov r0,r2
092C94  F2 F2 32 C8           mov r2,0xc832
092C98  46 F2 D0 D0           cmp r2,#0xd0d0
092C9C  3D 04                 jmpr cc_NE,0x092ca6
092C9E  F2 F2 08 14           mov r2,0x1408
092CA2  D4 02 00 00           mov r0,[r2+#0x0]
092CA6  F6 F0 0A EB           mov 0xeb0a,r0
092CAA  42 F0 1E FF           cmp r0,0xff1e
092CAE  4A 88 79 35           bmov 0xfdf2,0x5,0xff10,0x3
092CB2  6D 19                 jmpr cc_N,0x092ce6
092CB4  E6 F2 92 CA           mov r2,#0xca92
092CB8  48 0E                 cmp r0,[r2+]
092CBA  2D 06                 jmpr cc_EQ,0x092cc8
092CBC  46 F2 A8 CA           cmp r2,#0xcaa8
092CC0  8D FB                 jmpr cc_C,0x092cb8
092CC2  E6 F2 98 CA           mov r2,#0xca98
092CC6  5F 79                 bset 0xfdf2,0x5
092CC8  26 F2 94 CA           sub r2,#0xca94
092CCC  F0 02                 mov r0,r2
092CCE  7C 02                 shr r2,0x0
092CD0  00 02                 add r0,r2
092CD2  06 F0 34 00           add r0,#0x34
092CD6  F6 F0 00 FE           mov 0xfe00,r0
092CDA  08 01                 add r0,#0x1
092CDC  F6 F0 02 FE           mov 0xfe02,r0
092CE0  08 01                 add r0,#0x1
092CE2  F6 F0 04 FE           mov 0xfe04,r0
092CE6  9A 79 05 50           jnb 0xfdf2,0x5,0x092cf4
092CEA  E1 20                 movb RL0,0x2
092CEC  05 F0 C0 CA           addb 0xcac0,RL0
092CF0  EA 60 40 2A           jmpa cc_N,0x092a40
092CF4  9A 79 01 30           jnb 0xfdf2,0x3,0x092cfa
092CF8  0D 16                 jmpr cc_UC,0x092d26
092CFA  E6 F2 3C C8           mov r2,#0xc83c
092CFE  A9 02                 movb RL0,[r2]
092D00  F7 F0 0E EB           movb 0xeb0e,RL0
092D04  67 F0 0F 00           andb RL0,#0xf
092D08  F1 A0                 movb RL5,RL0
092D0A  5C 40                 shl r0,0x4
092D0C  21 0A                 subb RL0,RL5
092D0E  E7 F1 D0 00           movb RH0,#0xd0
092D12  21 10                 subb RH0,RL0
092D14  A9 02                 movb RL0,[r2]
092D16  41 10                 cmpb RH0,RL0
092D18  2D 17                 jmpr cc_EQ,0x092d48
092D1A  9F 79                 bset 0xfdf2,0x9
092D1C  E1 20                 movb RL0,0x2
092D1E  05 F0 C0 CA           addb 0xcac0,RL0
092D22  EA 60 40 2A           jmpa cc_N,0x092a40
092D26  E6 F2 3C C8           mov r2,#0xc83c
092D2A  E0 04                 mov r4,0x0
092D2C  02 F4 02 10           add r4,0x1002
092D30  06 F4 09 00           add r4,#0x9
092D34  F2 F0 1C FF           mov r0,0xff1c
092D38  A9 14                 movb RH0,[r4]
092D3A  2D 01                 jmpr cc_EQ,0x092d3e
092D3C  79 01                 orb RL0,#0x1
092D3E  08 44                 add r4,#0x4
092D40  A9 14                 movb RH0,[r4]
092D42  2D 01                 jmpr cc_EQ,0x092d46
092D44  79 02                 orb RL0,#0x2
092D46  B9 02                 movb [r2],RL0
092D48  F2 F2 1C FF           mov r2,0xff1c
092D4C  F2 F4 04 10           mov r4,0x1004
092D50  F2 F0 44 C8           mov r0,0xc844
092D54  01 01                 addb RL0,RH0
092D56  06 F0 5D 00           add r0,#0x5d
092D5A  57 F0 DA 00           xorb RL0,#0xda
092D5E  43 F0 5D C8           cmpb RL0,0xc85d
092D62  4A 88 F2 30           bmov r2,0x0,0xff10,0x3
092D66  3D 05                 jmpr cc_NE,0x092d72
092D68  8F 79                 bset 0xfdf2,0x8
092D6A  D4 04 04 00           mov r0,[r4+#0x4]
092D6E  F6 F0 44 C8           mov 0xc844,r0
092D72  F2 F0 46 C8           mov r0,0xc846
092D76  01 01                 addb RL0,RH0
092D78  06 F0 5E 00           add r0,#0x5e
092D7C  57 F0 DA 00           xorb RL0,#0xda
092D80  43 F0 5E C8           cmpb RL0,0xc85e
092D84  4A 88 F2 31           bmov r2,0x1,0xff10,0x3
092D88  3D 07                 jmpr cc_NE,0x092d98
092D8A  8F 79                 bset 0xfdf2,0x8
092D8C  D4 04 06 00           mov r0,[r4+#0x6]
092D90  26 F0 10 27           sub r0,#0x2710
092D94  F6 F0 46 C8           mov 0xc846,r0
092D98  F2 F0 48 C8           mov r0,0xc848
092D9C  01 01                 addb RL0,RH0
092D9E  06 F0 5F 00           add r0,#0x5f
092DA2  57 F0 DA 00           xorb RL0,#0xda
092DA6  43 F0 5F C8           cmpb RL0,0xc85f
092DAA  4A 88 F2 32           bmov r2,0x2,0xff10,0x3
092DAE  3D 05                 jmpr cc_NE,0x092dba
092DB0  8F 79                 bset 0xfdf2,0x8
092DB2  D4 04 08 00           mov r0,[r4+#0x8]
092DB6  F6 F0 48 C8           mov 0xc848,r0
092DBA  F2 F0 4A C8           mov r0,0xc84a
092DBE  01 01                 addb RL0,RH0
092DC0  06 F0 64 00           add r0,#0x64
092DC4  57 F0 DA 00           xorb RL0,#0xda
092DC8  43 F0 64 C8           cmpb RL0,0xc864
092DCC  4A 88 F2 33           bmov r2,0x3,0xff10,0x3
092DD0  3D 05                 jmpr cc_NE,0x092ddc
092DD2  8F 79                 bset 0xfdf2,0x8
092DD4  D4 04 0A 00           mov r0,[r4+#0xa]
092DD8  F6 F0 4A C8           mov 0xc84a,r0
092DDC  F2 F0 4C C8           mov r0,0xc84c
092DE0  01 01                 addb RL0,RH0
092DE2  06 F0 65 00           add r0,#0x65
092DE6  57 F0 DA 00           xorb RL0,#0xda
092DEA  43 F0 65 C8           cmpb RL0,0xc865
092DEE  4A 88 F2 34           bmov r2,0x4,0xff10,0x3
092DF2  3D 05                 jmpr cc_NE,0x092dfe
092DF4  8F 79                 bset 0xfdf2,0x8
092DF6  D4 04 0C 00           mov r0,[r4+#0xc]
092DFA  F6 F0 4C C8           mov 0xc84c,r0
092DFE  F2 F0 C8 C8           mov r0,0xc8c8
092E02  01 01                 addb RL0,RH0
092E04  06 F0 C7 00           add r0,#0xc7
092E08  57 F0 DA 00           xorb RL0,#0xda
092E0C  43 F0 C7 C8           cmpb RL0,0xc8c7
092E10  4A 88 F2 35           bmov r2,0x5,0xff10,0x3
092E14  3D 05                 jmpr cc_NE,0x092e20
092E16  8F 79                 bset 0xfdf2,0x8
092E18  D4 04 10 00           mov r0,[r4+#0x10]
092E1C  F6 F0 C8 C8           mov 0xc8c8,r0
092E20  F2 F0 62 C8           mov r0,0xc862
092E24  01 01                 addb RL0,RH0
092E26  06 F0 66 00           add r0,#0x66
092E2A  57 F0 DA 00           xorb RL0,#0xda
092E2E  43 F0 66 C8           cmpb RL0,0xc866
092E32  4A 88 F2 36           bmov r2,0x6,0xff10,0x3
092E36  3D 05                 jmpr cc_NE,0x092e42
092E38  8F 79                 bset 0xfdf2,0x8
092E3A  D4 04 0E 00           mov r0,[r4+#0xe]
092E3E  F6 F0 62 C8           mov 0xc862,r0
092E42  C2 F0 68 C8           movbz r0,0xc868
092E46  06 F0 69 00           add r0,#0x69
092E4A  57 F0 DA 00           xorb RL0,#0xda
092E4E  43 F0 69 C8           cmpb RL0,0xc869
092E52  4A 88 F2 37           bmov r2,0x7,0xff10,0x3
092E56  3D 05                 jmpr cc_NE,0x092e62
092E58  8F 79                 bset 0xfdf2,0x8
092E5A  F4 04 12 00           movb RL0,[r4+#0x12]
092E5E  F7 F0 68 C8           movb 0xc868,RL0
092E62  F6 F2 0C EB           mov 0xeb0c,r2
092E66  9A 79 05 80           jnb 0xfdf2,0x8,0x092e74
092E6A  E1 20                 movb RL0,0x2
092E6C  05 F0 C0 CA           addb 0xcac0,RL0
092E70  EA 60 40 2A           jmpa cc_N,0x092a40
092E74  4A 79 F0 3F           bmov r0,0xf,0xfdf2,0x3
092E78  E6 F4 D0 D0           mov r4,#0xd0d0
092E7C  42 F4 32 C8           cmp r4,0xc832
092E80  3A 88 F4 3F           bmovn r4,0xf,0xff10,0x3
092E84  F3 F8 4F C8           movb RL4,0xc84f
092E88  F2 02 CE CA           mov 0xfe04,0xcace
092E8C  CB 00                 ret

