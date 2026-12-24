0A5722  F2 F1 46 15           mov r1,0x1546
0A5726  DA 09 12 6A           calls 0x096a12
0A572A  4A F0 88 06           bmov 0xff10,0x6,r0,0x0
0A572E  26 08 20 00           sub 0xfe10,#0x20
0A5732  4A 88 0B 61           bmov 0xfd16,0x1,0xff10,0x6
0A5736  F7 8E B4 C3           movb 0xc3b4,0xff1c
0A573A  F7 8E 00 C3           movb 0xc300,0xff1c
0A573E  6E 88                 bclr 0xff10,0x6
0A5740  06 08 20 00           add 0xfe10,#0x20
0A5744  CC 00                 nop
0A5746  4A 0B F0 20           bmov r0,0x0,0xfd16,0x2
0A574A  4A 88 F0 62           bmov r0,0x2,0xff10,0x6
0A574E  E6 F3 AC 00           mov r3,#0xac
0A5752  E6 F2 FB 16           mov r2,#0x16fb
0A5756  F2 F1 48 15           mov r1,0x1548
0A575A  DA 09 12 6A           calls 0x096a12
0A575E  4A F0 88 06           bmov 0xff10,0x6,r0,0x0
0A5762  26 08 20 00           sub 0xfe10,#0x20
0A5766  4A 88 0B 62           bmov 0xfd16,0x2,0xff10,0x6
0A576A  E1 18                 movb RL4,0x1
0A576C  F7 F8 67 F9           movb 0xf967,RL4
0A5770  E1 1A                 movb RL5,0x1
0A5772  F7 FA 56 F9           movb 0xf956,RL5
0A5776  E0 1C                 mov r12,0x1
0A5778  DA 0A DC 5F           calls 0x0a5fdc
0A577C  0D 25                 jmpr cc_UC,0x0a57c8
0A577E  F3 F8 C1 CE           movb RL4,0xcec1
0A5782  49 81                 cmpb RL4,#0x1
0A5784  2D 05                 jmpr cc_EQ,0x0a5790
0A5786  49 82                 cmpb RL4,#0x2
0A5788  2D 08                 jmpr cc_EQ,0x0a579a
0A578A  49 83                 cmpb RL4,#0x3
0A578C  2D 0B                 jmpr cc_EQ,0x0a57a4
0A578E  0D 0E                 jmpr cc_UC,0x0a57ac
0A5790  F2 F4 78 CE           mov r4,0xce78
0A5794  F6 F4 7E CE           mov 0xce7e,r4
0A5798  0D 09                 jmpr cc_UC,0x0a57ac
0A579A  F2 F4 7A CE           mov r4,0xce7a
0A579E  F6 F4 7E CE           mov 0xce7e,r4
0A57A2  0D 04                 jmpr cc_UC,0x0a57ac
0A57A4  F2 F4 7C CE           mov r4,0xce7c
0A57A8  F6 F4 7E CE           mov 0xce7e,r4
0A57AC  F3 F8 C1 CE           movb RL4,0xcec1
0A57B0  49 83                 cmpb RL4,#0x3
0A57B2  9D 04                 jmpr cc_NC,0x0a57bc
0A57B4  09 81                 addb RL4,#0x1
0A57B6  F7 F8 C1 CE           movb 0xcec1,RL4
0A57BA  0D 03                 jmpr cc_UC,0x0a57c2
0A57BC  E1 18                 movb RL4,0x1
0A57BE  F7 F8 C1 CE           movb 0xcec1,RL4
0A57C2  E0 1C                 mov r12,0x1
0A57C4  DA 0A 06 55           calls 0x0a5506
0A57C8  98 60                 mov r6,[r0+]
0A57CA  DB 00                 rets
0A57CC  42 F0 72 FB           cmp r0,0xfb72
0A57D0  9D 05                 jmpr cc_NC,0x0a57dc
0A57D2  BE 88                 bclr 0xff10,0xb
0A57D4  E6 07 25 00           mov 0xfe0e,#0x25
0A57D8  FA 00 D6 02           jmps 0x0002d6
0A57DC  E1 08                 movb RL4,0x0
0A57DE  F2 F5 22 DC           mov r5,0xdc22
0A57E2  E4 85 01 00           movb [r5+#0x1],RL4
0A57E6  F6 8E B2 DC           mov 0xdcb2,0xff1c
0A57EA  E0 1C                 mov r12,0x1
0A57EC  DA 0A 06 55           calls 0x0a5506
0A57F0  DA 0A F6 5C           calls 0x0a5cf6
0A57F4  E1 48                 movb RL4,0x4
0A57F6  F7 F8 65 F9           movb 0xf965,RL4
0A57FA  E1 4A                 movb RL5,0x4
0A57FC  F7 FA 59 F9           movb 0xf959,RL5
0A5800  E1 16                 movb RL3,0x1
0A5802  F7 F6 86 CE           movb 0xce86,RL3
0A5806  F7 8E 64 F9           movb 0xf964,0xff1c
0A580A  24 8F 76 CE           sub 0xce76,0xff1e
0A580E  DB 00                 rets
0A5810  88 60                 mov [-r0],r6
0A5812  42 F0 72 FB           cmp r0,0xfb72
0A5816  9D 05                 jmpr cc_NC,0x0a5822
0A5818  BE 88                 bclr 0xff10,0xb
0A581A  E6 07 25 00           mov 0xfe0e,#0x25
0A581E  FA 00 D6 02           jmps 0x0002d6
0A5822  E1 18                 movb RL4,0x1
0A5824  F7 F8 BF CE           movb 0xcebf,RL4
0A5828  F3 FA 87 CE           movb RL5,0xce87
0A582C  EA 20 68 58           jmpa cc_EQ,0x0a5868
