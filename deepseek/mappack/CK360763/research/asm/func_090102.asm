; ===== function FUN_090102 @ 090102 =====
090102  D6 F7 0E 00           scxt r7,0xe
090106  F2 F3 0C 00           mov r3,0xc
09010A  F0 03                 mov r0,r3
09010C  DC 57                 extp r7, #0x2
09010E  98 53                 mov r5,[r3+]
090110  48 1B                 cmp r1,[r3]
090112  8D 2E                 jmpr cc_C,0x090170
090114  F0 25                 mov r2,r5
090116  5C 15                 shl r5,0x1
090118  00 05                 add r0,r5
09011A  F0 40                 mov r4,r0
09011C  DC 47                 extp r7, #0x1
09011E  48 1C                 cmp r1,[r0+]
090120  ED 27                 jmpr cc_UGT,0x090170
090122  2B 62                 prior r6,r2
090124  56 F6 0F 00           xor r6,#0xf
090128  E0 12                 mov r2,0x1
09012A  4C 26                 shl r2,r6
09012C  F0 62                 mov r6,r2
09012E  28 21                 sub r2,#0x1
090130  5C 12                 shl r2,0x1
090132  00 23                 add r2,r3
090134  DC 47                 extp r7, #0x1
090136  48 1A                 cmp r1,[r2]
090138  2D 0D                 jmpr cc_EQ,0x090154
09013A  8D 05                 jmpr cc_C,0x090146
09013C  00 26                 add r2,r6
09013E  40 42                 cmp r4,r2
090140  9D 03                 jmpr cc_NC,0x090148
090142  F0 24                 mov r2,r4
090144  0D 01                 jmpr cc_UC,0x090148
090146  20 26                 sub r2,r6
090148  1E F6                 bclr r6,0x1
09014A  7C 16                 shr r6,0x1
09014C  3D F3                 jmpr cc_NE,0x090134
09014E  DC 47                 extp r7, #0x1
090150  48 1A                 cmp r1,[r2]
090152  3D 0E                 jmpr cc_NE,0x090170
090154  20 23                 sub r2,r3
090156  00 02                 add r0,r2
090158  7C 12                 shr r2,0x1
09015A  F0 42                 mov r4,r2
09015C  DC 67                 extp r7, #0x3
09015E  A8 30                 mov r3,[r0]
090160  00 05                 add r0,r5
090162  A8 20                 mov r2,[r0]
090164  00 05                 add r0,r5
090166  DC 47                 extp r7, #0x1
090168  A8 50                 mov r5,[r0]
09016A  A8 05                 mov r0,[r5]
09016C  FC F7                 pop r7
09016E  DB 00                 rets
090170  E6 F4 FF FF           mov r4,#0xffff
090174  FC F7                 pop r7
090176  DB 00                 rets

