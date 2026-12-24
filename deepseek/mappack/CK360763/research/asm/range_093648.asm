093648  F0 1A                 mov r1,r10
09364A  F0 0B                 mov r0,r11
09364C  F0 2C                 mov r2,r12
09364E  DA 09 A6 00           calls 0x0900a6
093652  C0 83                 movbz r3,RL4
093654  F0 1A                 mov r1,r10
093656  06 F1 32 00           add r1,#0x32
09365A  F0 0B                 mov r0,r11
09365C  F0 2C                 mov r2,r12
09365E  DA 09 A6 00           calls 0x0900a6
093662  E0 02                 mov r2,0x0
093664  49 60                 cmpb RL3,#0x0
093666  2D 0E                 jmpr cc_EQ,0x093684
093668  49 80                 cmpb RL4,#0x0
09366A  2D 02                 jmpr cc_EQ,0x093670
09366C  E0 0A                 mov r10,0x0
09366E  0D 15                 jmpr cc_UC,0x09369a
093670  F0 8A                 mov r8,r10
093672  26 F8 00 C8           sub r8,#0xc800
093676  F0 9B                 mov r9,r11
093678  08 91                 add r9,#0x1
09367A  F0 7A                 mov r7,r10
09367C  06 F7 32 00           add r7,#0x32
093680  BB B3                 callr 0x0935e8
093682  0D 0B                 jmpr cc_UC,0x09369a
093684  49 80                 cmpb RL4,#0x0
093686  2D 09                 jmpr cc_EQ,0x09369a
093688  F0 8A                 mov r8,r10
09368A  06 F8 32 00           add r8,#0x32
09368E  26 F8 00 C8           sub r8,#0xc800
093692  F0 9B                 mov r9,r11
093694  08 91                 add r9,#0x1
093696  F0 7A                 mov r7,r10
093698  BB A7                 callr 0x0935e8
09369A  5A F2 79 F3           bor 0xfdf2,0x3,r2,0xf
09369E  CB 00                 ret
