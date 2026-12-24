0935E8  F2 F0 AE FF           mov r0,0xffae
0935EC  EC F0                 push r0
0935EE  F2 F0 AE FE           mov r0,0xfeae
0935F2  EC F0                 push r0
0935F4  E6 F0 01 F8           mov r0,#0xf801
0935F8  F6 F0 AE FF           mov 0xffae,r0
0935FC  A7 58 A7 A7           srvwdt
093600  48 90                 cmp r9,#0x0
093602  2D 16                 jmpr cc_EQ,0x093630
093604  A9 A7                 movb RL5,[r7]
093606  F0 28                 mov r2,r8
093608  E6 F0 00 C8           mov r0,#0xc800
09360C  00 02                 add r0,r2
09360E  B9 A0                 movb [r0],RL5
093610  DA 09 BE 02           calls 0x0902be
093614  9A F2 08 F0           jnb r2,0xf,0x093628
093618  F2 F0 AE FE           mov r0,0xfeae
09361C  66 F0 00 FF           and r0,#0xff00
093620  46 F0 00 FD           cmp r0,#0xfd00
093624  FD EB                 jmpr cc_ULE,0x0935fc
093626  0D 04                 jmpr cc_UC,0x093630
093628  28 91                 sub r9,#0x1
09362A  08 71                 add r7,#0x1
09362C  08 81                 add r8,#0x1
09362E  0D E6                 jmpr cc_UC,0x0935fc
093630  FC F0                 pop r0
093632  66 F0 00 FF           and r0,#0xff00
093636  78 01                 or r0,#0x1
093638  F6 F0 AE FF           mov 0xffae,r0
09363C  A7 58 A7 A7           srvwdt
093640  FC F0                 pop r0
093642  F6 F0 AE FF           mov 0xffae,r0
093646  CB 00                 ret
