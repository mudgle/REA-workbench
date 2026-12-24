08B6D2  88 E0                 mov [-r0],r14
08B6D4  88 D0                 mov [-r0],r13
08B6D6  88 C0                 mov [-r0],r12
08B6D8  88 90                 mov [-r0],r9
08B6DA  88 80                 mov [-r0],r8
08B6DC  88 70                 mov [-r0],r7
08B6DE  88 60                 mov [-r0],r6
08B6E0  D4 60 0E 00           mov r6,[r0+#0xe]
08B6E4  F0 7F                 mov r7,r15
08B6E6  06 F7 00 06           add r7,#0x600
08B6EA  DA 08 C2 B7           calls 0x08b7c2
08B6EE  E6 F4 00 07           mov r4,#0x700
08B6F2  60 47                 and r4,r7
08B6F4  7C 74                 shr r4,0x7
08B6F6  77 F8 A0 00           orb RL4,#0xa0
08B6FA  C0 8C                 movbz r12,RL4
08B6FC  DA 08 56 B8           calls 0x08b856
08B700  DA 08 50 B9           calls 0x08b950
08B704  E6 FC FF 00           mov r12,#0xff
08B708  60 C7                 and r12,r7
08B70A  DA 08 56 B8           calls 0x08b856
08B70E  DA 08 50 B9           calls 0x08b950
08B712  E0 09                 mov r9,0x0
08B714  0D 4D                 jmpr cc_UC,0x08b7b0
08B716  D4 40 0C 00           mov r4,[r0+#0xc]
08B71A  A9 A4                 movb RL5,[r4]
08B71C  C0 AC                 movbz r12,RL5
08B71E  DA 08 56 B8           calls 0x08b856
08B722  DA 08 50 B9           calls 0x08b950
08B726  D4 40 0C 00           mov r4,[r0+#0xc]
08B72A  08 41                 add r4,#0x1
08B72C  C4 40 0C 00           mov [r0+#0xc],r4
