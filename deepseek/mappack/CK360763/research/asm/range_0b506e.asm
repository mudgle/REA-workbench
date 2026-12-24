0B506E  42 F0 72 FB           cmp r0,0xfb72
0B5072  9D 05                 jmpr cc_NC,0x0b507e
0B5074  BE 88                 bclr 0xff10,0xb
0B5076  E6 07 25 00           mov 0xfe0e,#0x25
0B507A  FA 00 D6 02           jmps 0x0002d6
0B507E  EC F1                 push r1
0B5080  F0 4C                 mov r4,r12
0B5082  F0 1D                 mov r1,r13
0B5084  DA 09 C6 00           calls 0x0900c6
0B5088  FC F1                 pop r1
0B508A  DB 00                 rets
0B50B8  42 F0 72 FB           cmp r0,0xfb72
0B50BC  9D 05                 jmpr cc_NC,0x0b50c8
0B50BE  BE 88                 bclr 0xff10,0xb
0B50C0  E6 07 25 00           mov 0xfe0e,#0x25
0B50C4  FA 00 D6 02           jmps 0x0002d6
0B50C8  06 08 18 00           add 0xfe10,#0x18
0B50CC  DA 09 82 00           calls 0x090082
0B50D0  EC F4                 push r4
0B50D2  26 08 18 00           sub 0xfe10,#0x18
0B50D6  CC 00                 nop
0B50D8  FC F4                 pop r4
0B50DA  DB 00                 rets
0B50DC  42 F0 72 FB           cmp r0,0xfb72
0B50E0  9D 05                 jmpr cc_NC,0x0b50ec
0B50E2  BE 88                 bclr 0xff10,0xb
0B50E4  E6 07 25 00           mov 0xfe0e,#0x25
0B50E8  FA 00 D6 02           jmps 0x0002d6
0B50EC  EC FB                 push r11
0B50EE  F0 B0                 mov r11,r0
0B50F0  06 08 16 00           add 0xfe10,#0x16
0B50F4  CC 00                 nop
0B50F6  D4 F0 02 00           mov r15,[r0+#0x2]
0B50FA  F0 C4                 mov r12,r4
0B50FC  D4 70 04 00           mov r7,[r0+#0x4]
0B5100  D4 80 06 00           mov r8,[r0+#0x6]
0B5104  D4 90 08 00           mov r9,[r0+#0x8]
0B5108  A8 00                 mov r0,r0
0B510A  F0 42                 mov r4,r2
0B510C  F0 23                 mov r2,r3
0B510E  F0 34                 mov r3,r4
0B5110  98 4F                 mov r4,[r15+]
0B5112  A8 5F                 mov r5,[r15]
0B5114  A8 6C                 mov r6,[r12]
0B5116  EC FC                 push r12
0B5118  DA 0A 30 CD           calls 0x0acd30
0B511C  FC FC                 pop r12
0B511E  B8 5F                 mov [r15],r5
