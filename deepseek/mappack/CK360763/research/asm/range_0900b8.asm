0900B8  09 8D                 addb RL4,[r1+]
0900BA  02 F2 1E FF           add r2,0xff1e
0900BE  3D FC                 jmpr cc_NE,0x0900b8
0900C0  57 F8 DA 00           xorb RL4,#0xda
0900C4  DB 00                 rets
0900C6  06 F4 00 C8           add r4,#0xc800
0900CA  B8 41                 mov [r1],r4
0900CC  E0 04                 mov r4,0x0
0900CE  DB 00                 rets
