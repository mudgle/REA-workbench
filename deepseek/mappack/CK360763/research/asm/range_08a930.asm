08A932  47 F8 1F 00           cmpb RL4,#0x1f
08A936  EA 20 EA AC           jmpa cc_EQ,0x08acea
08A93A  47 F8 20 00           cmpb RL4,#0x20
08A93E  EA 20 EA AC           jmpa cc_EQ,0x08acea
08A942  47 F8 21 00           cmpb RL4,#0x21
08A946  EA 20 EA AC           jmpa cc_EQ,0x08acea
08A94A  47 F8 22 00           cmpb RL4,#0x22
08A94E  EA 20 EA AC           jmpa cc_EQ,0x08acea
08A952  47 F8 23 00           cmpb RL4,#0x23
08A956  EA 20 EA AC           jmpa cc_EQ,0x08acea
08A95A  47 F8 24 00           cmpb RL4,#0x24
08A95E  EA 20 EA AC           jmpa cc_EQ,0x08acea
08A962  47 F8 25 00           cmpb RL4,#0x25
08A966  EA 20 EA AC           jmpa cc_EQ,0x08acea
08A96A  47 F8 26 00           cmpb RL4,#0x26
08A96E  EA 20 EA AC           jmpa cc_EQ,0x08acea
08A972  47 F8 27 00           cmpb RL4,#0x27
08A976  EA 20 EA AC           jmpa cc_EQ,0x08acea
08A97A  47 F8 70 00           cmpb RL4,#0x70
08A97E  EA 20 00 AE           jmpa cc_EQ,0x08ae00
08A982  EA 00 84 AE           jmpa cc_UC,0x08ae84
08A986  F2 F4 D8 FB           mov r4,0xfbd8
08A98A  48 41                 cmp r4,#0x1
08A98C  EA 30 88 AE           jmpa cc_NE,0x08ae88
08A990  C2 F5 D3 FA           movbz r5,0xfad3
08A994  C2 F2 D4 FA           movbz r2,0xfad4
08A998  00 52                 add r5,r2
08A99A  46 F5 0C 00           cmp r5,#0xc
08A99E  AD 4E                 jmpr cc_SGT,0x08aa3c
08A9A0  C2 F5 D2 FA           movbz r5,0xfad2
08A9A4  66 F5 80 00           and r5,#0x80
08A9A8  3D 37                 jmpr cc_NE,0x08aa18
08A9AA  C2 F5 D3 FA           movbz r5,0xfad3
08A9AE  88 50                 mov [-r0],r5
