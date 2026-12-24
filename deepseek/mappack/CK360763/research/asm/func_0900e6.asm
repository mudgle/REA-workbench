; ===== function FUN_0900e6 @ 0900e6 =====
0900E6  F2 F1 1C FF           mov r1,0xff1c
0900EA  A8 34                 mov r3,[r4]
0900EC  B8 35                 mov [r5],r3
0900EE  08 12                 add r1,#0x2
0900F0  08 42                 add r4,#0x2
0900F2  08 52                 add r5,#0x2
0900F4  40 12                 cmp r1,r2
0900F6  8D F9                 jmpr cc_C,0x0900ea
0900F8  DB 00                 rets

