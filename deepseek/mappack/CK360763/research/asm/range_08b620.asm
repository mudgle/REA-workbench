08B620  F2 F4 C0 FF           mov r4,0xffc0
08B624  76 F4 00 03           or r4,#0x300
08B628  F6 F4 C0 FF           mov 0xffc0,r4
08B62C  E6 F5 00 03           mov r5,#0x300
08B630  74 F5 C2 FF           or 0xffc2,r5
08B634  DB 00                 rets
08B636  88 D0                 mov [-r0],r13
08B638  88 C0                 mov [-r0],r12
08B63A  88 90                 mov [-r0],r9
08B63C  88 80                 mov [-r0],r8
08B63E  88 70                 mov [-r0],r7
08B640  88 60                 mov [-r0],r6
08B642  F0 7F                 mov r7,r15
08B644  F0 8E                 mov r8,r14
08B646  06 F8 00 06           add r8,#0x600
08B64A  DA 08 C2 B7           calls 0x08b7c2
08B64E  E6 F6 00 07           mov r6,#0x700
08B652  60 68                 and r6,r8
08B654  7C 76                 shr r6,0x7
08B656  F0 46                 mov r4,r6
08B658  77 F8 A0 00           orb RL4,#0xa0
08B65C  C0 8C                 movbz r12,RL4
08B65E  DA 08 56 B8           calls 0x08b856
08B662  DA 08 50 B9           calls 0x08b950
08B666  E6 FC FF 00           mov r12,#0xff
08B66A  60 C8                 and r12,r8
08B66C  DA 08 56 B8           calls 0x08b856
08B670  DA 08 50 B9           calls 0x08b950
08B674  DA 08 C2 B7           calls 0x08b7c2
08B678  F0 46                 mov r4,r6
08B67A  77 F8 A1 00           orb RL4,#0xa1
08B67E  C0 8C                 movbz r12,RL4
08B680  DA 08 56 B8           calls 0x08b856
08B684  DA 08 50 B9           calls 0x08b950
08B688  E0 09                 mov r9,0x0
08B68A  0D 0F                 jmpr cc_UC,0x08b6aa
08B68C  DA 08 DC B8           calls 0x08b8dc
08B690  F0 57                 mov r5,r7
08B692  08 71                 add r7,#0x1
08B694  B9 85                 movb [r5],RL4
08B696  E0 0C                 mov r12,0x0
08B698  DA 08 B0 B9           calls 0x08b9b0
08B69C  E6 F4 7F 00           mov r4,#0x7f
08B6A0  60 49                 and r4,r9
08B6A2  3D 02                 jmpr cc_NE,0x08b6a8
08B6A4  DA 08 CC 87           calls 0x0887cc
08B6A8  08 91                 add r9,#0x1
08B6AA  D4 40 0C 00           mov r4,[r0+#0xc]
08B6AE  28 41                 sub r4,#0x1
08B6B0  40 94                 cmp r9,r4
08B6B2  8D EC                 jmpr cc_C,0x08b68c
08B6B4  DA 08 DC B8           calls 0x08b8dc
08B6B8  B9 87                 movb [r7],RL4
08B6BA  E0 1C                 mov r12,0x1
08B6BC  DA 08 B0 B9           calls 0x08b9b0
08B6C0  DA 08 0C B8           calls 0x08b80c
08B6C4  F0 49                 mov r4,r9
08B6C6  98 60                 mov r6,[r0+]
08B6C8  98 70                 mov r7,[r0+]
08B6CA  98 80                 mov r8,[r0+]
08B6CC  98 90                 mov r9,[r0+]
08B6CE  08 04                 add r0,#0x4
08B6D0  DB 00                 rets
