; ===== function FUN_090222 @ 090222 =====
090222  3A 29 E0 29           bmovn 0xffc0,0x9,0xfd52,0x2
090226  9F E1                 bset 0xffc2,0x9
090228  2F 29                 bset 0xfd52,0x2
09022A  7D 04                 jmpr cc_NN,0x090234
09022C  8E E1                 bclr 0xffc2,0x8
09022E  DA 09 0A 2A           calls 0x092a0a
090232  9F E0                 bset 0xffc0,0x9
090234  DA 09 0A 2A           calls 0x092a0a
090238  3A E0 F2 8F           bmovn r2,0xf,0xffc0,0x8
09023C  8E E0                 bclr 0xffc0,0x8
09023E  8F E1                 bset 0xffc2,0x8
090240  DA 09 0A 2A           calls 0x092a0a
090244  DB 00                 rets

