; ===== function FUN_090d6c @ 090d6c =====
090D6C  E0 10                 mov r0,0x1
090D6E  F6 F0 AA F0           mov 0xf0aa,r0
090D72  E6 0F C1 00           mov 0xfe1e,#0xc1
090D76  E6 8D 9F 04           mov 0xff1a,#0x49f
090D7A  C6 00 3C 00           scxt 0xfe00,#0x3c
090D7E  C6 01 3D 00           scxt 0xfe02,#0x3d
090D82  C6 02 3E 00           scxt 0xfe04,#0x3e
090D86  F2 F0 1C 16           mov r0,0x161c
090D8A  0E F0                 bclr r0,0x0
090D8C  E6 F1 58 8F           mov r1,#0x8f58
090D90  62 F1 C0 FF           and r1,0xffc0
090D94  D4 20 0A 00           mov r2,[r0+#0xa]
090D98  66 F2 A0 30           and r2,#0x30a0
090D9C  78 20                 or r2,#0x0
090D9E  70 12                 or r1,r2
090DA0  F6 F1 C0 FF           mov 0xffc0,r1
090DA4  0A E1 A7 A7           bfldl 0xffc2,0xa7,0xa7
090DA8  1A E1 70 70           bfldh 0xffc2,0x70,#0x70
090DAC  E6 F1 FE 7D           mov r1,#0x7dfe
090DB0  62 F1 C4 FF           and r1,0xffc4
090DB4  D4 20 0C 00           mov r2,[r0+#0xc]
090DB8  66 F2 00 02           and r2,#0x200
090DBC  76 F2 00 80           or r2,#0x8000
090DC0  70 12                 or r1,r2
090DC2  F6 F1 C4 FF           mov 0xffc4,r1
090DC6  0A E3 01 01           bfldl 0xffc6,0x1,0x1
090DCA  1A E3 82 82           bfldh 0xffc6,0x82,#0x82
090DCE  E6 F1 50 00           mov r1,#0x50
090DD2  62 F1 D0 FF           and r1,0xffd0
090DD6  F4 40 0E 00           movb RL2,[r0+#0xe]
090DDA  66 F2 8F 00           and r2,#0x8f
090DDE  78 20                 or r2,#0x0
090DE0  70 12                 or r1,r2
090DE2  F6 F1 D0 FF           mov 0xffd0,r1
090DE6  0A E9 AF AF           bfldl 0xffd2,0xaf,0xaf
090DEA  E6 F1 F8 00           mov r1,#0xf8
090DEE  62 F1 D4 FF           and r1,0xffd4
090DF2  F4 40 0F 00           movb RL2,[r0+#0xf]
090DF6  68 27                 and r2,#0x7
090DF8  78 20                 or r2,#0x0
090DFA  70 12                 or r1,r2
090DFC  F6 F1 D4 FF           mov 0xffd4,r1
090E00  0A EB 07 07           bfldl 0xffd6,0x7,0x7
090E04  FC 02                 pop 0xfe04
090E06  FC 01                 pop 0xfe02
090E08  FC 00                 pop 0xfe00
090E0A  F2 F0 72 DF           mov r0,0xdf72
090E0E  78 00                 or r0,#0x0
090E10  66 F0 DF F8           and r0,#0xf8df
090E14  F6 F0 72 DF           mov 0xdf72,r0
090E18  E6 F0 20 07           mov r0,#0x720
090E1C  F6 F0 78 DF           mov 0xdf78,r0
090E20  F2 F0 74 DF           mov r0,0xdf74
090E24  76 F0 38 00           or r0,#0x38
090E28  66 F0 FF FF           and r0,#0xffff
090E2C  F6 F0 74 DF           mov 0xdf74,r0
090E30  E6 F0 38 00           mov r0,#0x38
090E34  F6 F0 76 DF           mov 0xdf76,r0
090E38  F3 F0 7B DF           movb RL0,0xdf7b
090E3C  77 F0 0F 00           orb RL0,#0xf
090E40  67 F0 7F 00           andb RL0,#0x7f
090E44  F7 F0 7B DF           movb 0xdf7b,RL0
090E48  E7 F0 8F 00           movb RL0,#0x8f
090E4C  F7 F0 52 DF           movb 0xdf52,RL0
090E50  DB 00                 rets

