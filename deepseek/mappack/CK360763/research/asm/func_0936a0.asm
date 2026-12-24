; ===== function task82_main @ 0936a0 =====
0936A0  C6 4B 70 00           scxt 0xfe96,#0x70
0936A4  F6 4B E0 DB           mov 0xdbe0,0xfe96
0936A8  4A 88 88 B6           bmov 0xff10,0x6,0xff10,0xb
0936AC  BE 88                 bclr 0xff10,0xb
0936AE  CC 00                 nop
0936B0  F2 F1 D4 DF           mov r1,0xdfd4
0936B4  F2 F0 D4 DF           mov r0,0xdfd4
0936B8  41 13                 cmpb RH0,RH1
0936BA  2D 02                 jmpr cc_EQ,0x0936c0
0936BC  F2 F0 D4 DF           mov r0,0xdfd4
0936C0  4A 88 88 6B           bmov 0xff10,0xb,0xff10,0x6
0936C4  CC 00                 nop
0936C6  F7 F0 2A F9           movb 0xf92a,RL0
0936CA  F7 F1 2B F9           movb 0xf92b,RH0
0936CE  2E F0                 bclr r0,0x2
0936D0  C6 88 00 60           scxt 0xff10,#0x6000
0936D4  CC 00                 nop
0936D6  F2 07 68 F6           mov 0xfe0e,0xf668
0936DA  22 07 48 FE           sub 0xfe0e,0xfe48
0936DE  9A B4 02 70           jnb 0xff68,0x7,0x0936e6
0936E2  F2 07 68 F6           mov 0xfe0e,0xf668
0936E6  BF 88                 bset 0xff10,0xb
0936E8  EC 07                 push 0xfe0e
0936EA  4A 18 F0 D0           bmov r0,0x0,0xfd30,0xd
0936EE  E6 F3 4C 01           mov r3,#0x14c
0936F2  F2 F1 B0 17           mov r1,0x17b0
0936F6  E6 F2 DF 31           mov r2,#0x31df
0936FA  DA 09 12 6A           calls 0x096a12
0936FE  4A F0 18 0D           bmov 0xfd30,0xd,r0,0x0
093702  BE 88                 bclr 0xff10,0xb
093704  FC 06                 pop 0xfe0c
093706  06 06 FF 7F           add 0xfe0c,#0x7fff
09370A  DA 00 6E 06           calls 0x00066e
09370E  F3 F0 31 FD           movb RL0,0xfd31
093712  3A 88 F0 31           bmovn r0,0x1,0xff10,0x3
093716  69 02                 andb RL0,#0x2
093718  EA 30 12 3D           jmpa cc_NE,0x093d12
09371C  D2 F0 44 C3           movbs r0,0xc344
093720  F7 F0 E2 C5           movb 0xc5e2,RL0
093724  F2 F0 24 C0           mov r0,0xc024
093728  F6 F0 D4 C5           mov 0xc5d4,r0
09372C  D2 F0 AA C5           movbs r0,0xc5aa
093730  F7 F0 CB C5           movb 0xc5cb,RL0
093734  F2 F0 80 F9           mov r0,0xf980
093738  F6 F0 8E F9           mov 0xf98e,r0
09373C  F2 F0 48 F9           mov r0,0xf948
093740  F6 F0 90 F9           mov 0xf990,r0
093744  F2 F0 36 C5           mov r0,0xc536
093748  F6 F0 D2 C5           mov 0xc5d2,r0
09374C  D2 F0 A1 C5           movbs r0,0xc5a1
093750  F7 F0 E1 C5           movb 0xc5e1,RL0
093754  F2 F0 6A C1           mov r0,0xc16a
093758  F6 F0 D6 C5           mov 0xc5d6,r0
09375C  F2 F0 7E C0           mov r0,0xc07e
093760  F6 F0 D8 C5           mov 0xc5d8,r0
093764  F2 F0 C0 DF           mov r0,0xdfc0
093768  66 F0 00 01           and r0,#0x100
09376C  EA 30 5E 3C           jmpa cc_NE,0x093c5e
093770  F7 8E 2E F9           movb 0xf92e,0xff1c
093774  C2 F0 CB C5           movbz r0,0xc5cb
093778  5C 10                 shl r0,0x1
09377A  F2 F1 96 17           mov r1,0x1796
09377E  00 01                 add r0,r1
093780  D4 00 1C 00           mov r0,[r0+#0x1c]
093784  F4 61 19 00           movb RL3,[r1+#0x19]
093788  01 16                 addb RH0,RL3
09378A  F4 61 03 00           movb RL3,[r1+#0x3]
09378E  41 16                 cmpb RH0,RL3
093790  8D 01                 jmpr cc_C,0x093794
093792  21 16                 subb RH0,RL3
093794  F3 F0 2B F9           movb RL0,0xf92b
093798  21 01                 subb RL0,RH0
09379A  43 F0 2D F9           cmpb RL0,0xf92d
09379E  CD 01                 jmpr cc_SLT,0x0937a2
0937A0  21 06                 subb RL0,RL3
0937A2  F7 F0 2C F9           movb 0xf92c,RL0
0937A6  F7 F0 72 EC           movb 0xec72,RL0
0937AA  F3 F0 E2 C5           movb RL0,0xc5e2
0937AE  49 00                 cmpb RL0,#0x0
0937B0  EA 30 98 3B           jmpa cc_NE,0x093b98
0937B4  F3 F0 D4 C5           movb RL0,0xc5d4
0937B8  49 00                 cmpb RL0,#0x0
0937BA  EA 20 98 3B           jmpa cc_EQ,0x093b98
0937BE  F2 F0 8E F9           mov r0,0xf98e
0937C2  48 01                 cmp r0,#0x1
0937C4  EA 20 C8 38           jmpa cc_EQ,0x0938c8
0937C8  F3 F0 2C F9           movb RL0,0xf92c
0937CC  F2 F4 1C FF           mov r4,0xff1c
0937D0  F2 F1 96 17           mov r1,0x1796
0937D4  F4 61 36 00           movb RL3,[r1+#0x36]
0937D8  41 06                 cmpb RL0,RL3
0937DA  CD 13                 jmpr cc_SLT,0x093802
0937DC  F4 71 37 00           movb RH3,[r1+#0x37]
0937E0  41 07                 cmpb RL0,RH3
0937E2  AD 0F                 jmpr cc_SGT,0x093802
0937E4  42 F4 1C FF           cmp r4,0xff1c
0937E8  3D 04                 jmpr cc_NE,0x0937f2
0937EA  E1 00                 movb RL0,0x0
0937EC  F7 F0 DC C5           movb 0xc5dc,RL0
0937F0  0D 03                 jmpr cc_UC,0x0937f8
0937F2  E1 70                 movb RL0,0x7
0937F4  F7 F0 DC C5           movb 0xc5dc,RL0
0937F8  F4 61 1A 00           movb RL3,[r1+#0x1a]
0937FC  F7 F6 DD C5           movb 0xc5dd,RL3
093800  0D 5B                 jmpr cc_UC,0x0938b8
093802  F4 61 2E 00           movb RL3,[r1+#0x2e]
093806  41 06                 cmpb RL0,RL3
093808  CD 07                 jmpr cc_SLT,0x093818
09380A  F4 71 2F 00           movb RH3,[r1+#0x2f]
09380E  41 07                 cmpb RL0,RH3
093810  AD 03                 jmpr cc_SGT,0x093818
093812  F4 61 2D 00           movb RL3,[r1+#0x2d]
093816  0D 15                 jmpr cc_UC,0x093842
093818  F4 61 31 00           movb RL3,[r1+#0x31]
09381C  41 06                 cmpb RL0,RL3
09381E  CD 07                 jmpr cc_SLT,0x09382e
093820  F4 71 32 00           movb RH3,[r1+#0x32]
093824  41 07                 cmpb RL0,RH3
093826  AD 03                 jmpr cc_SGT,0x09382e
093828  F4 61 30 00           movb RL3,[r1+#0x30]
09382C  0D 0A                 jmpr cc_UC,0x093842
09382E  F4 61 34 00           movb RL3,[r1+#0x34]
093832  41 06                 cmpb RL0,RL3
093834  CD 15                 jmpr cc_SLT,0x093860
093836  F4 71 35 00           movb RH3,[r1+#0x35]
09383A  41 07                 cmpb RL0,RH3
09383C  AD 11                 jmpr cc_SGT,0x093860
09383E  F4 61 33 00           movb RL3,[r1+#0x33]
093842  F7 F6 DD C5           movb 0xc5dd,RL3
093846  42 F4 1C FF           cmp r4,0xff1c
09384A  3D 05                 jmpr cc_NE,0x093856
09384C  E7 F0 80 00           movb RL0,#0x80
093850  F7 F0 DC C5           movb 0xc5dc,RL0
093854  0D 31                 jmpr cc_UC,0x0938b8
093856  E7 F0 87 00           movb RL0,#0x87
09385A  F7 F0 DC C5           movb 0xc5dc,RL0
09385E  0D 2C                 jmpr cc_UC,0x0938b8
093860  F4 41 01 00           movb RL2,[r1+#0x1]
093864  8A F2 1E 00           jb r2,0x0,0x0938a4
093868  42 F4 1C FF           cmp r4,0xff1c
09386C  3D 1B                 jmpr cc_NE,0x0938a4
09386E  F2 F4 1E FF           mov r4,0xff1e
093872  F2 F2 1C FF           mov r2,0xff1c
093876  F4 41 00 00           movb RL2,[r1+#0x0]
09387A  7C 12                 shr r2,0x1
09387C  F2 F5 00 10           mov r5,0x1000
093880  F4 C5 01 00           movb RL6,[r5+#0x1]
093884  49 C5                 cmpb RL6,#0x5
093886  3D 08                 jmpr cc_NE,0x093898
093888  F2 F5 1E 16           mov r5,0x161e
09388C  F4 C5 02 00           movb RL6,[r5+#0x2]
093890  49 C1                 cmpb RL6,#0x1
093892  3D 02                 jmpr cc_NE,0x093898
093894  01 04                 addb RL0,RL2
093896  0D 01                 jmpr cc_UC,0x09389a
093898  21 04                 subb RL0,RL2
09389A  F7 F0 2C F9           movb 0xf92c,RL0
09389E  F7 F0 72 EC           movb 0xec72,RL0
0938A2  0D 98                 jmpr cc_UC,0x0937d4
0938A4  F4 01 01 00           movb RL0,[r1+#0x1]
0938A8  23 F0 1E FF           subb RL0,0xff1e
0938AC  F7 F0 DD C5           movb 0xc5dd,RL0
0938B0  E7 F0 FF 00           movb RL0,#0xff
0938B4  F7 F0 DC C5           movb 0xc5dc,RL0
0938B8  D2 F0 DC C5           movbs r0,0xc5dc
0938BC  F7 F0 9B C5           movb 0xc59b,RL0
0938C0  D2 F0 DD C5           movbs r0,0xc5dd
0938C4  F7 F0 9C C5           movb 0xc59c,RL0
0938C8  F3 F0 28 F9           movb RL0,0xf928
0938CC  49 00                 cmpb RL0,#0x0
0938CE  2D 05                 jmpr cc_EQ,0x0938da
0938D0  F2 F0 8E F9           mov r0,0xf98e
0938D4  48 01                 cmp r0,#0x1
0938D6  EA 20 06 3B           jmpa cc_EQ,0x093b06
0938DA  F2 F1 96 17           mov r1,0x1796
0938DE  D2 F0 9F C5           movbs r0,0xc59f
0938E2  F7 F0 DF C5           movb 0xc5df,RL0
0938E6  D2 F0 A0 C5           movbs r0,0xc5a0
0938EA  F7 F0 E0 C5           movb 0xc5e0,RL0
0938EE  24 8F 34 F9           sub 0xf934,0xff1e
0938F2  F2 F0 8E F9           mov r0,0xf98e
0938F6  48 01                 cmp r0,#0x1
0938F8  3D 3A                 jmpr cc_NE,0x09396e
0938FA  3E 2E                 bclr 0xfd5c,0x3
0938FC  F3 F0 2C F9           movb RL0,0xf92c
093900  F0 21                 mov r2,r1
093902  F4 61 36 00           movb RL3,[r1+#0x36]
093906  41 06                 cmpb RL0,RL3
093908  CD 08                 jmpr cc_SLT,0x09391a
09390A  F4 71 37 00           movb RH3,[r1+#0x37]
09390E  41 07                 cmpb RL0,RH3
093910  AD 04                 jmpr cc_SGT,0x09391a
093912  E1 10                 movb RL0,0x1
093914  F7 F0 D2 FC           movb 0xfcd2,RL0
093918  0D 2A                 jmpr cc_UC,0x09396e
09391A  F4 61 2D 00           movb RL3,[r1+#0x2d]
09391E  43 F6 CB C5           cmpb RL3,0xc5cb
093922  3D 03                 jmpr cc_NE,0x09392a
093924  06 F2 2D 00           add r2,#0x2d
093928  0D 13                 jmpr cc_UC,0x093950
09392A  F4 61 30 00           movb RL3,[r1+#0x30]
09392E  43 F6 CB C5           cmpb RL3,0xc5cb
093932  3D 03                 jmpr cc_NE,0x09393a
093934  06 F2 30 00           add r2,#0x30
093938  0D 0B                 jmpr cc_UC,0x093950
09393A  F4 61 33 00           movb RL3,[r1+#0x33]
09393E  43 F6 CB C5           cmpb RL3,0xc5cb
093942  3D 03                 jmpr cc_NE,0x09394a
093944  06 F2 33 00           add r2,#0x33
093948  0D 03                 jmpr cc_UC,0x093950
09394A  24 8F 30 F9           sub 0xf930,0xff1e
09394E  3F 2E                 bset 0xfd5c,0x3
093950  8A 2E 0D 30           jb 0xfd5c,0x3,0x09396e
093954  F4 62 01 00           movb RL3,[r2+#0x1]
093958  41 06                 cmpb RL0,RL3
09395A  CD 07                 jmpr cc_SLT,0x09396a
09395C  F4 72 02 00           movb RH3,[r2+#0x2]
093960  41 07                 cmpb RL0,RH3
093962  AD 03                 jmpr cc_SGT,0x09396a
093964  25 8F D3 FC           subb 0xfcd3,0xff1e
093968  0D 02                 jmpr cc_UC,0x09396e
09396A  24 8F 30 F9           sub 0xf930,0xff1e
09396E  F2 F0 8E F9           mov r0,0xf98e
093972  42 F0 32 F9           cmp r0,0xf932
093976  2D 16                 jmpr cc_EQ,0x0939a4
093978  F6 F0 32 F9           mov 0xf932,r0
09397C  E1 10                 movb RL0,0x1
09397E  F7 F0 E0 C5           movb 0xc5e0,RL0
093982  F7 8E D3 FC           movb 0xfcd3,0xff1c
093986  E1 00                 movb RL0,0x0
093988  F7 F0 D2 FC           movb 0xfcd2,RL0
09398C  F7 F0 28 F9           movb 0xf928,RL0
093990  F6 8E 34 F9           mov 0xf934,0xff1c
093994  F6 8E 30 F9           mov 0xf930,0xff1c
093998  F4 01 01 00           movb RL0,[r1+#0x1]
09399C  23 F0 1E FF           subb RL0,0xff1e
0939A0  F7 F0 E1 C5           movb 0xc5e1,RL0
0939A4  F3 F0 E0 C5           movb RL0,0xc5e0
0939A8  49 00                 cmpb RL0,#0x0
0939AA  2D 14                 jmpr cc_EQ,0x0939d4
0939AC  F3 F0 DF C5           movb RL0,0xc5df
0939B0  49 00                 cmpb RL0,#0x0
0939B2  2D 10                 jmpr cc_EQ,0x0939d4
0939B4  E1 00                 movb RL0,0x0
0939B6  F7 F0 D2 FC           movb 0xfcd2,RL0
0939BA  F7 F0 28 F9           movb 0xf928,RL0
0939BE  F7 F0 DF C5           movb 0xc5df,RL0
0939C2  E1 00                 movb RL0,0x0
0939C4  F7 F0 E0 C5           movb 0xc5e0,RL0
0939C8  F7 8E D3 FC           movb 0xfcd3,0xff1c
0939CC  F6 8E 30 F9           mov 0xf930,0xff1c
0939D0  F6 8E 34 F9           mov 0xf934,0xff1c
0939D4  F2 F0 34 F9           mov r0,0xf934
0939D8  F6 F0 68 EC           mov 0xec68,r0
0939DC  F3 F0 D2 FC           movb RL0,0xfcd2
0939E0  F7 F0 6E EC           movb 0xec6e,RL0
0939E4  F3 F0 D3 FC           movb RL0,0xfcd3
0939E8  F7 F0 6A EC           movb 0xec6a,RL0
0939EC  F2 F0 30 F9           mov r0,0xf930
0939F0  F6 F0 64 EC           mov 0xec64,r0
0939F4  F3 F0 E0 C5           movb RL0,0xc5e0
0939F8  49 00                 cmpb RL0,#0x0
0939FA  2D 02                 jmpr cc_EQ,0x093a00
0939FC  EA 00 FE 3A           jmpa cc_UC,0x093afe
093A00  F3 F0 DF C5           movb RL0,0xc5df
093A04  49 00                 cmpb RL0,#0x0
093A06  EA 20 FE 3A           jmpa cc_EQ,0x093afe
093A0A  25 8F D4 FC           subb 0xfcd4,0xff1e
093A0E  F3 F0 D4 FC           movb RL0,0xfcd4
093A12  F7 F0 6C EC           movb 0xec6c,RL0
093A16  F2 F0 8E F9           mov r0,0xf98e
093A1A  48 01                 cmp r0,#0x1
093A1C  3D 2E                 jmpr cc_NE,0x093a7a
093A1E  F3 F0 D3 FC           movb RL0,0xfcd3
093A22  49 02                 cmpb RL0,#0x2
093A24  8D 14                 jmpr cc_C,0x093a4e
093A26  F3 F0 D2 FC           movb RL0,0xfcd2
093A2A  49 00                 cmpb RL0,#0x0
093A2C  2D 10                 jmpr cc_EQ,0x093a4e
093A2E  D4 01 3E 00           mov r0,[r1+#0x3e]
093A32  42 F0 30 F9           cmp r0,0xf930
093A36  8D 0B                 jmpr cc_C,0x093a4e
093A38  E1 10                 movb RL0,0x1
093A3A  F7 F0 28 F9           movb 0xf928,RL0
093A3E  F7 8E DE C5           movb 0xc5de,0xff1c
093A42  F7 8E D4 FC           movb 0xfcd4,0xff1c
093A46  E1 10                 movb RL0,0x1
093A48  F7 F0 E0 C5           movb 0xc5e0,RL0
093A4C  0D 0B                 jmpr cc_UC,0x093a64
093A4E  E1 00                 movb RL0,0x0
093A50  F7 F0 28 F9           movb 0xf928,RL0
093A54  F7 8F DE C5           movb 0xc5de,0xff1e
093A58  F4 01 01 00           movb RL0,[r1+#0x1]
093A5C  23 F0 1E FF           subb RL0,0xff1e
093A60  F7 F0 E1 C5           movb 0xc5e1,RL0
093A64  D2 F0 DE C5           movbs r0,0xc5de
093A68  F7 F0 A2 C5           movb 0xc5a2,RL0
093A6C  F7 8E D3 FC           movb 0xfcd3,0xff1c
093A70  F6 8E 30 F9           mov 0xf930,0xff1c
093A74  E1 00                 movb RL0,0x0
093A76  F7 F0 D2 FC           movb 0xfcd2,RL0
093A7A  F2 F0 30 F9           mov r0,0xf930
093A7E  F6 F0 64 EC           mov 0xec64,r0
093A82  F3 F0 28 F9           movb RL0,0xf928
093A86  F7 F0 70 EC           movb 0xec70,RL0
093A8A  F3 F0 D3 FC           movb RL0,0xfcd3
093A8E  F7 F0 6A EC           movb 0xec6a,RL0
093A92  F3 F0 D2 FC           movb RL0,0xfcd2
093A96  F7 F0 6E EC           movb 0xec6e,RL0
093A9A  F4 01 02 00           movb RL0,[r1+#0x2]
093A9E  43 F0 D4 FC           cmpb RL0,0xfcd4
093AA2  ED 27                 jmpr cc_UGT,0x093af2
093AA4  F3 F1 1C FF           movb RH0,0xff1c
093AA8  F4 01 16 00           movb RL0,[r1+#0x16]
093AAC  42 F0 34 F9           cmp r0,0xf934
093AB0  ED 13                 jmpr cc_UGT,0x093ad8
093AB2  F4 01 12 00           movb RL0,[r1+#0x12]
093AB6  42 F0 34 F9           cmp r0,0xf934
093ABA  8D 0E                 jmpr cc_C,0x093ad8
093ABC  2F F0                 bset r0,0x2
093ABE  4A 18 F0 F0           bmov r0,0x0,0xfd30,0xf
093AC2  E6 F3 50 01           mov r3,#0x150
093AC6  F2 F1 B4 17           mov r1,0x17b4
093ACA  E6 F2 7F 31           mov r2,#0x317f
093ACE  DA 09 12 6A           calls 0x096a12
093AD2  4A F0 18 0F           bmov 0xfd30,0xf,r0,0x0
093AD6  0D 0D                 jmpr cc_UC,0x093af2
093AD8  2F F0                 bset r0,0x2
093ADA  4A 18 F0 E0           bmov r0,0x0,0xfd30,0xe
093ADE  E6 F3 4E 01           mov r3,#0x14e
093AE2  F2 F1 B2 17           mov r1,0x17b2
093AE6  E6 F2 BF 31           mov r2,#0x31bf
093AEA  DA 09 12 6A           calls 0x096a12
093AEE  4A F0 18 0E           bmov 0xfd30,0xe,r0,0x0
093AF2  F6 8E 34 F9           mov 0xf934,0xff1c
093AF6  F2 F0 34 F9           mov r0,0xf934
093AFA  F6 F0 68 EC           mov 0xec68,r0
093AFE  D2 F0 E0 C5           movbs r0,0xc5e0
093B02  F7 F0 A0 C5           movb 0xc5a0,RL0
093B06  E1 00                 movb RL0,0x0
093B08  F7 F0 DF C5           movb 0xc5df,RL0
093B0C  D2 F0 DF C5           movbs r0,0xc5df
093B10  F7 F0 9F C5           movb 0xc59f,RL0
093B14  F2 F0 90 F9           mov r0,0xf990
093B18  42 F0 1C FF           cmp r0,0xff1c
093B1C  3D 27                 jmpr cc_NE,0x093b6c
093B1E  F2 F1 96 17           mov r1,0x1796
093B22  D4 01 38 00           mov r0,[r1+#0x38]
093B26  42 F0 D2 C5           cmp r0,0xc5d2
093B2A  ED 20                 jmpr cc_UGT,0x093b6c
093B2C  2F F0                 bset r0,0x2
093B2E  C6 88 00 60           scxt 0xff10,#0x6000
093B32  CC 00                 nop
093B34  F2 07 68 F6           mov 0xfe0e,0xf668
093B38  22 07 48 FE           sub 0xfe0e,0xfe48
093B3C  9A B4 02 70           jnb 0xff68,0x7,0x093b44
093B40  F2 07 68 F6           mov 0xfe0e,0xf668
093B44  BF 88                 bset 0xff10,0xb
093B46  EC 07                 push 0xfe0e
093B48  4A 00 F0 E0           bmov r0,0x0,0xfd00,0xe
093B4C  E0 63                 mov r3,0x6
093B4E  F2 F1 78 14           mov r1,0x1478
093B52  E6 F2 BF 01           mov r2,#0x1bf
093B56  DA 09 12 6A           calls 0x096a12
093B5A  4A F0 00 0E           bmov 0xfd00,0xe,r0,0x0
093B5E  BE 88                 bclr 0xff10,0xb
093B60  FC 06                 pop 0xfe0c
093B62  06 06 FF 7F           add 0xfe0c,#0x7fff
093B66  DA 00 6E 06           calls 0x00066e
093B6A  0D 2B                 jmpr cc_UC,0x093bc2
093B6C  C6 88 00 60           scxt 0xff10,#0x6000
093B70  CC 00                 nop
093B72  F2 07 68 F6           mov 0xfe0e,0xf668
093B76  22 07 48 FE           sub 0xfe0e,0xfe48
093B7A  9A B4 02 70           jnb 0xff68,0x7,0x093b82
093B7E  F2 07 68 F6           mov 0xfe0e,0xf668
093B82  BF 88                 bset 0xff10,0xb
093B84  EC 07                 push 0xfe0e
093B86  F6 8E 5C E1           mov 0xe15c,0xff1c
093B8A  BE 88                 bclr 0xff10,0xb
093B8C  FC 06                 pop 0xfe0c
093B8E  06 06 FF 7F           add 0xfe0c,#0x7fff
093B92  DA 00 6E 06           calls 0x00066e
093B96  0D 15                 jmpr cc_UC,0x093bc2
093B98  C6 88 00 60           scxt 0xff10,#0x6000
093B9C  CC 00                 nop
093B9E  F2 07 68 F6           mov 0xfe0e,0xf668
093BA2  22 07 48 FE           sub 0xfe0e,0xfe48
093BA6  9A B4 02 70           jnb 0xff68,0x7,0x093bae
093BAA  F2 07 68 F6           mov 0xfe0e,0xf668
093BAE  BF 88                 bset 0xff10,0xb
093BB0  EC 07                 push 0xfe0e
093BB2  F6 8E 5C E1           mov 0xe15c,0xff1c
093BB6  BE 88                 bclr 0xff10,0xb
093BB8  FC 06                 pop 0xfe0c
093BBA  06 06 FF 7F           add 0xfe0c,#0x7fff
093BBE  DA 00 6E 06           calls 0x00066e
093BC2  F2 F1 96 17           mov r1,0x1796
093BC6  F3 F0 2C F9           movb RL0,0xf92c
093BCA  F4 51 36 00           movb RH2,[r1+#0x36]
093BCE  41 05                 cmpb RL0,RH2
093BD0  CD 39                 jmpr cc_SLT,0x093c44
093BD2  F4 71 37 00           movb RH3,[r1+#0x37]
093BD6  41 07                 cmpb RL0,RH3
093BD8  AD 35                 jmpr cc_SGT,0x093c44
093BDA  F3 F1 CB C5           movb RH0,0xc5cb
093BDE  43 F1 E1 C5           cmpb RH0,0xc5e1
093BE2  2D 04                 jmpr cc_EQ,0x093bec
093BE4  D1 80                 extr #0x1
093BE6  6F C6                 bset 0xf18c,0x6
093BE8  F7 F1 E1 C5           movb 0xc5e1,RH0
093BEC  F3 F4 1C FF           movb RL2,0xff1c
093BF0  09 71                 addb RH3,#0x1
093BF2  21 75                 subb RH3,RH2
093BF4  F3 F6 1C FF           movb RL3,0xff1c
093BF8  F1 10                 movb RH0,RL0
093BFA  F3 F0 2A F9           movb RL0,0xf92a
093BFE  7C 13                 shr r3,0x1
093C00  00 23                 add r2,r3
093C02  20 02                 sub r0,r2
093C04  F6 F0 2C D9           mov 0xd92c,r0
093C08  F6 F0 20 F9           mov 0xf920,r0
093C0C  F2 F2 90 F9           mov r2,0xf990
093C10  D4 31 7E 00           mov r3,[r1+#0x7e]
093C14  40 23                 cmp r2,r3
093C16  9D 15                 jmpr cc_NC,0x093c42
093C18  D4 31 7C 00           mov r3,[r1+#0x7c]
093C1C  40 23                 cmp r2,r3
093C1E  FD 11                 jmpr cc_ULE,0x093c42
093C20  F2 F2 D6 C5           mov r2,0xc5d6
093C24  D4 31 76 00           mov r3,[r1+#0x76]
093C28  40 23                 cmp r2,r3
093C2A  BD 0B                 jmpr cc_SLE,0x093c42
093C2C  F2 F2 D8 C5           mov r2,0xc5d8
093C30  D4 31 78 00           mov r3,[r1+#0x78]
093C34  40 23                 cmp r2,r3
093C36  FD 05                 jmpr cc_ULE,0x093c42
093C38  D4 31 7A 00           mov r3,[r1+#0x7a]
093C3C  40 23                 cmp r2,r3
093C3E  9D 01                 jmpr cc_NC,0x093c42
093C40  4F 2E                 bset 0xfd5c,0x4
093C42  0D 62                 jmpr cc_UC,0x093d08
093C44  F4 51 31 00           movb RH2,[r1+#0x31]
093C48  41 05                 cmpb RL0,RH2
093C4A  CD 5E                 jmpr cc_SLT,0x093d08
093C4C  F4 71 32 00           movb RH3,[r1+#0x32]
093C50  41 07                 cmpb RL0,RH3
093C52  AD 5A                 jmpr cc_SGT,0x093d08
093C54  F3 F1 CB C5           movb RH0,0xc5cb
093C58  F7 F1 E1 C5           movb 0xc5e1,RH0
093C5C  0D 55                 jmpr cc_UC,0x093d08
093C5E  F3 F0 E2 C5           movb RL0,0xc5e2
093C62  49 00                 cmpb RL0,#0x0
093C64  3D 2B                 jmpr cc_NE,0x093cbc
093C66  F3 F0 D4 C5           movb RL0,0xc5d4
093C6A  49 00                 cmpb RL0,#0x0
093C6C  2D 27                 jmpr cc_EQ,0x093cbc
093C6E  F2 F1 96 17           mov r1,0x1796
093C72  D4 01 38 00           mov r0,[r1+#0x38]
093C76  42 F0 D2 C5           cmp r0,0xc5d2
093C7A  ED 20                 jmpr cc_UGT,0x093cbc
093C7C  2F F0                 bset r0,0x2
093C7E  C6 88 00 60           scxt 0xff10,#0x6000
093C82  CC 00                 nop
093C84  F2 07 68 F6           mov 0xfe0e,0xf668
093C88  22 07 48 FE           sub 0xfe0e,0xfe48
093C8C  9A B4 02 70           jnb 0xff68,0x7,0x093c94
093C90  F2 07 68 F6           mov 0xfe0e,0xf668
093C94  BF 88                 bset 0xff10,0xb
093C96  EC 07                 push 0xfe0e
093C98  4A 00 F0 E0           bmov r0,0x0,0xfd00,0xe
093C9C  E0 63                 mov r3,0x6
093C9E  F2 F1 78 14           mov r1,0x1478
093CA2  E6 F2 BF 01           mov r2,#0x1bf
093CA6  DA 09 12 6A           calls 0x096a12
093CAA  4A F0 00 0E           bmov 0xfd00,0xe,r0,0x0
093CAE  BE 88                 bclr 0xff10,0xb
093CB0  FC 06                 pop 0xfe0c
093CB2  06 06 FF 7F           add 0xfe0c,#0x7fff
093CB6  DA 00 6E 06           calls 0x00066e
093CBA  0D 15                 jmpr cc_UC,0x093ce6
093CBC  C6 88 00 60           scxt 0xff10,#0x6000
093CC0  CC 00                 nop
093CC2  F2 07 68 F6           mov 0xfe0e,0xf668
093CC6  22 07 48 FE           sub 0xfe0e,0xfe48
093CCA  9A B4 02 70           jnb 0xff68,0x7,0x093cd2
093CCE  F2 07 68 F6           mov 0xfe0e,0xf668
093CD2  BF 88                 bset 0xff10,0xb
093CD4  EC 07                 push 0xfe0e
093CD6  F6 8E 5C E1           mov 0xe15c,0xff1c
093CDA  BE 88                 bclr 0xff10,0xb
093CDC  FC 06                 pop 0xfe0c
093CDE  06 06 FF 7F           add 0xfe0c,#0x7fff
093CE2  DA 00 6E 06           calls 0x00066e
093CE6  F2 F1 96 17           mov r1,0x1796
093CEA  F4 01 52 00           movb RL0,[r1+#0x52]
093CEE  43 F0 2E F9           cmpb RL0,0xf92e
093CF2  8D 0A                 jmpr cc_C,0x093d08
093CF4  D1 80                 extr #0x1
093CF6  6F C6                 bset 0xf18c,0x6
093CF8  25 8F 2E F9           subb 0xf92e,0xff1e
093CFC  F4 01 01 00           movb RL0,[r1+#0x1]
093D00  23 F0 1E FF           subb RL0,0xff1e
093D04  F7 F0 E1 C5           movb 0xc5e1,RL0
093D08  D2 F0 E1 C5           movbs r0,0xc5e1
093D0C  F7 F0 A1 C5           movb 0xc5a1,RL0
093D10  0D 15                 jmpr cc_UC,0x093d3c
093D12  C6 88 00 60           scxt 0xff10,#0x6000
093D16  CC 00                 nop
093D18  F2 07 68 F6           mov 0xfe0e,0xf668
093D1C  22 07 48 FE           sub 0xfe0e,0xfe48
093D20  9A B4 02 70           jnb 0xff68,0x7,0x093d28
093D24  F2 07 68 F6           mov 0xfe0e,0xf668
093D28  BF 88                 bset 0xff10,0xb
093D2A  EC 07                 push 0xfe0e
093D2C  F6 8E 5C E1           mov 0xe15c,0xff1c
093D30  BE 88                 bclr 0xff10,0xb
093D32  FC 06                 pop 0xfe0c
093D34  06 06 FF 7F           add 0xfe0c,#0x7fff
093D38  DA 00 6E 06           calls 0x00066e
093D3C  F2 F0 7C FE           mov r0,0xfe7c
093D40  F0 60                 mov r6,r0
093D42  F2 F2 1C FF           mov r2,0xff1c
093D46  4A 88 88 B6           bmov 0xff10,0x6,0xff10,0xb
093D4A  BE 88                 bclr 0xff10,0xb
093D4C  CC 00                 nop
093D4E  DA 09 D6 08           calls 0x0908d6
093D52  4A 88 88 6B           bmov 0xff10,0xb,0xff10,0x6
093D56  F2 F2 1C FF           mov r2,0xff1c
093D5A  4A 2E F2 20           bmov r2,0x0,0xfd5c,0x2
093D5E  EA 30 B4 3E           jmpa cc_NE,0x093eb4
093D62  22 F0 22 F9           sub r0,0xf922
093D66  32 F1 1C FF           subc r1,0xff1c
093D6A  F2 F2 24 F9           mov r2,0xf924
093D6E  F2 F3 26 F9           mov r3,0xf926
093D72  00 20                 add r2,r0
093D74  10 31                 addc r3,r1
093D76  7D 04                 jmpr cc_NN,0x093d80
093D78  E6 F3 FF 7F           mov r3,#0x7fff
093D7C  F2 F2 1E FF           mov r2,0xff1e
093D80  F6 F3 26 F9           mov 0xf926,r3
093D84  F6 F2 24 F9           mov 0xf924,r2
093D88  8A 2E 14 50           jb 0xfd5c,0x5,0x093db4
093D8C  F2 F2 CC FC           mov r2,0xfccc
093D90  F2 F3 CE FC           mov r3,0xfcce
093D94  00 20                 add r2,r0
093D96  10 31                 addc r3,r1
093D98  F6 F2 CC FC           mov 0xfccc,r2
093D9C  F6 F3 CE FC           mov 0xfcce,r3
093DA0  3D 04                 jmpr cc_NE,0x093daa
093DA2  7C 12                 shr r2,0x1
093DA4  F6 F2 C8 FC           mov 0xfcc8,r2
093DA8  0D 05                 jmpr cc_UC,0x093db4
093DAA  5F 2E                 bset 0xfd5c,0x5
093DAC  F2 F1 D0 FC           mov r1,0xfcd0
093DB0  F6 F1 C8 FC           mov 0xfcc8,r1
093DB4  F2 F2 1C FF           mov r2,0xff1c
093DB8  4A 2E F2 40           bmov r2,0x0,0xfd5c,0x4
093DBC  2D 7B                 jmpr cc_EQ,0x093eb4
093DBE  F2 F2 20 F9           mov r2,0xf920
093DC2  F2 F3 CA FC           mov r3,0xfcca
093DC6  00 23                 add r2,r3
093DC8  BC 12                 ashr r2,0x1
093DCA  F2 F0 C8 FC           mov r0,0xfcc8
093DCE  F2 F3 98 17           mov r3,0x1798
093DD2  F2 F4 C0 FC           mov r4,0xfcc0
093DD6  F2 F5 C2 FC           mov r5,0xfcc2
093DDA  DA 00 AA 2F           calls 0x002faa
093DDE  F6 F5 1C F9           mov 0xf91c,r5
093DE2  F2 F0 C8 FC           mov r0,0xfcc8
093DE6  F2 F2 20 F9           mov r2,0xf920
093DEA  F2 F3 98 17           mov r3,0x1798
093DEE  DA 00 AA 2F           calls 0x002faa
093DF2  F6 F4 C0 FC           mov 0xfcc0,r4
093DF6  F6 F5 C2 FC           mov 0xfcc2,r5
093DFA  F6 F5 78 EB           mov 0xeb78,r5
093DFE  F6 F5 1E F9           mov 0xf91e,r5
093E02  F2 F0 20 F9           mov r0,0xf920
093E06  F6 F0 CA FC           mov 0xfcca,r0
093E0A  F2 F1 96 17           mov r1,0x1796
093E0E  F2 F0 D6 C5           mov r0,0xc5d6
093E12  D4 21 72 00           mov r2,[r1+#0x72]
093E16  20 02                 sub r0,r2
093E18  F6 F0 B0 EC           mov 0xecb0,r0
093E1C  D4 21 74 00           mov r2,[r1+#0x74]
093E20  0B 02                 mul r0,r2
093E22  F3 F8 0F FE           movb RL4,0xfe0f
093E26  F3 F9 0C FE           movb RH4,0xfe0c
093E2A  F2 F1 0C FE           mov r1,0xfe0c
093E2E  E6 F3 10 00           mov r3,#0x10
093E32  40 13                 cmp r1,r3
093E34  BD 03                 jmpr cc_SLE,0x093e3c
093E36  E6 F4 FF 10           mov r4,#0x10ff
093E3A  0D 06                 jmpr cc_UC,0x093e48
093E3C  E6 F3 EF FF           mov r3,#0xffef
093E40  40 13                 cmp r1,r3
093E42  DD 02                 jmpr cc_SGE,0x093e48
093E44  E6 F4 00 EF           mov r4,#0xef00
093E48  F6 F4 AE EC           mov 0xecae,r4
093E4C  F2 F5 1C F9           mov r5,0xf91c
093E50  00 54                 add r5,r4
093E52  F6 F5 1C F9           mov 0xf91c,r5
093E56  F2 F5 1E F9           mov r5,0xf91e
093E5A  00 54                 add r5,r4
093E5C  F6 F5 84 D9           mov 0xd984,r5
093E60  F6 F5 1E F9           mov 0xf91e,r5
093E64  F2 F0 C8 FC           mov r0,0xfcc8
093E68  F2 F2 1C F9           mov r2,0xf91c
093E6C  F2 F3 9A 17           mov r3,0x179a
093E70  F2 F4 C4 FC           mov r4,0xfcc4
093E74  F2 F5 C6 FC           mov r5,0xfcc6
093E78  DA 00 AA 2F           calls 0x002faa
093E7C  F2 F0 C8 FC           mov r0,0xfcc8
093E80  F2 F2 1E F9           mov r2,0xf91e
093E84  F2 F3 9A 17           mov r3,0x179a
093E88  DA 00 AA 2F           calls 0x002faa
093E8C  F6 F4 C4 FC           mov 0xfcc4,r4
093E90  F6 F5 C6 FC           mov 0xfcc6,r5
093E94  F6 F5 DA C5           mov 0xc5da,r5
093E98  F6 8E CC FC           mov 0xfccc,0xff1c
093E9C  F6 8E CE FC           mov 0xfcce,0xff1c
093EA0  F2 F0 C8 FC           mov r0,0xfcc8
093EA4  F6 F0 D0 FC           mov 0xfcd0,r0
093EA8  4E 2E                 bclr 0xfd5c,0x4
093EAA  5E 2E                 bclr 0xfd5c,0x5
093EAC  F2 F0 DA C5           mov r0,0xc5da
093EB0  F6 F0 7C C5           mov 0xc57c,r0
093EB4  F6 F6 22 F9           mov 0xf922,r6
093EB8  F6 8E CC C5           mov 0xc5cc,0xff1c
093EBC  F2 F0 CC C5           mov r0,0xc5cc
093EC0  F6 F0 3C C5           mov 0xc53c,r0
093EC4  8A 2E 24 20           jb 0xfd5c,0x2,0x093f10
093EC8  25 8F 29 F9           subb 0xf929,0xff1e
093ECC  F2 F1 96 17           mov r1,0x1796
093ED0  F4 01 3C 00           movb RL0,[r1+#0x3c]
093ED4  43 F0 29 F9           cmpb RL0,0xf929
093ED8  ED 1B                 jmpr cc_UGT,0x093f10
093EDA  F2 F0 24 F9           mov r0,0xf924
093EDE  F2 F1 26 F9           mov r1,0xf926
093EE2  F6 F0 CE C5           mov 0xc5ce,r0
093EE6  F6 F0 74 EC           mov 0xec74,r0
093EEA  F6 F1 D0 C5           mov 0xc5d0,r1
093EEE  F6 F1 76 EC           mov 0xec76,r1
093EF2  BE 88                 bclr 0xff10,0xb
093EF4  E6 F1 CE C5           mov r1,#0xc5ce
093EF8  E6 F0 38 C5           mov r0,#0xc538
093EFC  E8 01                 mov [r0],[r1+]
093EFE  08 02                 add r0,#0x2
093F00  C8 01                 mov [r0],[r1]
093F02  BF 88                 bset 0xff10,0xb
093F04  F6 8E 24 F9           mov 0xf924,0xff1c
093F08  F6 8E 26 F9           mov 0xf926,0xff1c
093F0C  F7 8E 29 F9           movb 0xf929,0xff1c
093F10  2E 2E                 bclr 0xfd5c,0x2
093F12  F3 F0 29 F9           movb RL0,0xf929
093F16  F7 F0 66 EC           movb 0xec66,RL0
093F1A  FC 4B                 pop 0xfe96
093F1C  F6 4B E0 DB           mov 0xdbe0,0xfe96
093F20  BE 88                 bclr 0xff10,0xb
093F22  FA 00 F8 07           jmps 0x0007f8

