087F88  06 F3 56 E1           add r3,#0xe156
087F8C  8A 7B 0A F0           jb 0xfdf6,0xf,0x087fa4
087F90  8A 7A 02 50           jb 0xfdf4,0x5,0x087f98
087F94  FA 00 3E 38           jmps 0x00383e
087F98  F4 C1 04 00           movb RL6,[r1+#0x4]
087F9C  9A F6 02 60           jnb r6,0x6,0x087fa4
087FA0  FA 00 46 38           jmps 0x003846
087FA4  FA 00 58 38           jmps 0x003858
087FA8  F2 F4 1C FF           mov r4,0xff1c
087FAC  08 49                 add r4,[r1]
087FAE  08 12                 add r1,#0x2
087FB0  02 F2 1E FF           add r2,0xff1e
087FB4  3D FB                 jmpr cc_NE,0x087fac
087FB6  DB 00                 rets
087FB8  E6 F1 60 0E           mov r1,#0xe60
087FBC  98 21                 mov r2,[r1+]
087FBE  9A F2 12 80           jnb r2,0x8,0x087fe6
087FC2  49 40                 cmpb RL2,#0x0
087FC4  2D 0B                 jmpr cc_EQ,0x087fdc
087FC6  47 F4 14 00           cmpb RL2,#0x14
087FCA  FD 02                 jmpr cc_ULE,0x087fd0
087FCC  E6 F2 14 00           mov r2,#0x14
087FD0  E6 F4 30 D9           mov r4,#0xd930
087FD4  98 31                 mov r3,[r1+]
087FD6  D9 43                 movb [r4+],[r3]
087FD8  29 41                 subb RL2,#0x1
087FDA  3D FC                 jmpr cc_NE,0x087fd4
087FDC  E0 72                 mov r2,0x7
087FDE  F6 F2 78 D9           mov 0xd978,r2
087FE2  F7 F4 BC D9           movb 0xd9bc,RL2
087FE6  DB 00                 rets
087FE8  FA 0A 84 F5           jmps 0x0af584
087FEC  FA 0A 1E F6           jmps 0x0af61e
088020  FA 08 4C 86           jmps 0x08864c
