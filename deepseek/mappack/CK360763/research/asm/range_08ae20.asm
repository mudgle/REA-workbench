08AE20  88 50                 mov [-r0],r5
08AE22  E6 FC D2 B6           mov r12,#0xb6d2
08AE26  E6 FD 08 00           mov r13,#0x8
08AE2A  E6 FE D5 FA           mov r14,#0xfad5
08AE2E  C2 FF D4 FA           movbz r15,0xfad4
08AE32  DA 08 D2 B6           calls 0x08b6d2
08AE36  E0 14                 mov r4,0x1
08AE38  B8 40                 mov [r0],r4
08AE3A  E6 FC 36 B6           mov r12,#0xb636
08AE3E  E6 FD 08 00           mov r13,#0x8
08AE42  C2 FE D4 FA           movbz r14,0xfad4
08AE46  E6 FF 52 FB           mov r15,#0xfb52
08AE4A  DA 08 36 B6           calls 0x08b636
08AE4E  08 02                 add r0,#0x2
08AE50  F3 F8 D5 FA           movb RL4,0xfad5
08AE54  43 F8 52 FB           cmpb RL4,0xfb52
08AE58  2D 17                 jmpr cc_EQ,0x08ae88
08AE5A  F6 8E CE FB           mov 0xfbce,0xff1c
08AE5E  0D 14                 jmpr cc_UC,0x08ae88
08AE60  C2 F4 D3 FA           movbz r4,0xfad3
08AE64  88 40                 mov [-r0],r4
08AE66  E6 FC 36 B6           mov r12,#0xb636
08AE6A  E6 FD 08 00           mov r13,#0x8
08AE6E  C2 FE D4 FA           movbz r14,0xfad4
08AE72  E6 FF 52 FB           mov r15,#0xfb52
08AE76  DA 08 36 B6           calls 0x08b636
08AE7A  08 02                 add r0,#0x2
08AE7C  0D 05                 jmpr cc_UC,0x08ae88
08AE7E  F6 8E CE FB           mov 0xfbce,0xff1c
08AE82  0D 02                 jmpr cc_UC,0x08ae88
08AE84  F6 8E CE FB           mov 0xfbce,0xff1c
