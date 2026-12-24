08ACB0  C2 F4 D3 FA           movbz r4,0xfad3
08ACB4  42 F4 D0 FB           cmp r4,0xfbd0
08ACB8  ED EF                 jmpr cc_UGT,0x08ac98
08ACBA  EA 00 88 AE           jmpa cc_UC,0x08ae88
08ACBE  C2 F4 D3 FA           movbz r4,0xfad3
08ACC2  88 40                 mov [-r0],r4
08ACC4  E6 FC 36 B6           mov r12,#0xb636
08ACC8  E6 FD 08 00           mov r13,#0x8
08ACCC  C2 FE D4 FA           movbz r14,0xfad4
08ACD0  06 FE 12 00           add r14,#0x12
08ACD4  E6 FF 52 FB           mov r15,#0xfb52
08ACD8  DA 08 A6 8A           calls 0x088aa6
08ACDC  08 02                 add r0,#0x2
08ACDE  EA 00 88 AE           jmpa cc_UC,0x08ae88
08ACE2  F6 8E CE FB           mov 0xfbce,0xff1c
08ACE6  EA 00 88 AE           jmpa cc_UC,0x08ae88
08ACEA  C2 F4 D2 FA           movbz r4,0xfad2
08ACEE  66 F4 7F 00           and r4,#0x7f
08ACF2  46 F4 20 00           cmp r4,#0x20
08ACF6  CD 0A                 jmpr cc_SLT,0x08ad0c
08ACF8  C2 F4 D2 FA           movbz r4,0xfad2
08ACFC  66 F4 7F 00           and r4,#0x7f
08AD00  46 F4 27 00           cmp r4,#0x27
08AD04  AD 03                 jmpr cc_SGT,0x08ad0c
08AD06  E0 14                 mov r4,0x1
08AD08  F6 F4 D8 FB           mov 0xfbd8,r4
08AD0C  F2 F4 D8 FB           mov r4,0xfbd8
08AD10  48 41                 cmp r4,#0x1
08AD12  EA 30 88 AE           jmpa cc_NE,0x08ae88
08AD16  C2 F5 D2 FA           movbz r5,0xfad2
08AD1A  66 F5 7F 00           and r5,#0x7f
08AD1E  26 F5 10 00           sub r5,#0x10
08AD22  F6 F5 D0 FB           mov 0xfbd0,r5
08AD26  EC 00                 push 0xfe00
08AD28  EC F1                 push r1
08AD2A  EC F2                 push r2
08AD2C  E6 00 22 00           mov 0xfe00,#0x22
