; ===== function FUN_090934 @ 090934 =====
090934  F6 8E AE C3           mov 0xc3ae,0xff1c
090938  F2 F0 AE C3           mov r0,0xc3ae
09093C  F6 F0 36 C5           mov 0xc536,r0
090940  F6 8E A8 C3           mov 0xc3a8,0xff1c
090944  F2 F0 A8 C3           mov r0,0xc3a8
090948  F6 F0 3C C5           mov 0xc53c,r0
09094C  F6 8F AA C3           mov 0xc3aa,0xff1e
090950  E6 F0 FF 7F           mov r0,#0x7fff
090954  F6 F0 AC C3           mov 0xc3ac,r0
090958  BE 88                 bclr 0xff10,0xb
09095A  E6 F1 AA C3           mov r1,#0xc3aa
09095E  E6 F0 38 C5           mov r0,#0xc538
090962  E8 01                 mov [r0],[r1+]
090964  08 02                 add r0,#0x2
090966  C8 01                 mov [r0],[r1]
090968  BF 88                 bset 0xff10,0xb
09096A  E7 F0 FF 00           movb RL0,#0xff
09096E  F7 F0 B8 C3           movb 0xc3b8,RL0
090972  D2 F0 B8 C3           movbs r0,0xc3b8
090976  F7 F0 9B C5           movb 0xc59b,RL0
09097A  E1 10                 movb RL0,0x1
09097C  F7 F0 BC C3           movb 0xc3bc,RL0
090980  D2 F0 BC C3           movbs r0,0xc3bc
090984  F7 F0 A0 C5           movb 0xc5a0,RL0
090988  F2 F1 96 17           mov r1,0x1796
09098C  F4 01 01 00           movb RL0,[r1+#0x1]
090990  23 F0 1E FF           subb RL0,0xff1e
090994  F7 F0 BD C3           movb 0xc3bd,RL0
090998  D2 F0 BD C3           movbs r0,0xc3bd
09099C  F7 F0 A1 C5           movb 0xc5a1,RL0
0909A0  CB 00                 ret

