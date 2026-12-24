092A0A  4A F3 88 E1           bmov 0xff10,0x1,r3,0xe
092A0E  16 02 00 00           addc 0xfe04,#0x0
092A12  66 F3 F8 BF           and r3,#0xbff8
092A16  F2 F0 0E FE           mov r0,0xfe0e
092A1A  00 03                 add r0,r3
092A1C  CC 00                 nop
092A1E  CC 00                 nop
092A20  DA 00 84 15           calls 0x001584
092A24  DB 00                 rets
