; ===== function FUN_0902be @ 0902be =====
0902BE  DA 09 22 02           calls 0x090222
0902C2  8A F2 15 F0           jb r2,0xf,0x0902f0
0902C6  C0 54                 movbz r4,RH2
0902C8  5C 94                 shl r4,0x9
0902CA  76 F4 80 AC           or r4,#0xac80
0902CE  DA 09 64 02           calls 0x090264
0902D2  4D 0E                 jmpr cc_V,0x0902f0
0902D4  E7 F8 80 00           movb RL4,#0x80
0902D8  F1 94                 movb RH4,RL2
0902DA  DA 09 64 02           calls 0x090264
0902DE  4D 08                 jmpr cc_V,0x0902f0
0902E0  E7 F8 80 00           movb RL4,#0x80
0902E4  F1 9A                 movb RH4,RL5
0902E6  DA 09 64 02           calls 0x090264
0902EA  4D 02                 jmpr cc_V,0x0902f0
0902EC  DA 09 46 02           calls 0x090246
0902F0  DB 00                 rets

