08B7C2  F6 28 04 FC           mov 0xfc04,0xfe50
08B7C6  F2 F4 C0 FF           mov r4,0xffc0
08B7CA  76 F4 00 01           or r4,#0x100
08B7CE  F6 F4 C0 FF           mov 0xffc0,r4
08B7D2  E6 F5 00 01           mov r5,#0x100
08B7D6  74 F5 C2 FF           or 0xffc2,r5
08B7DA  F2 F2 C0 FF           mov r2,0xffc0
08B7DE  76 F2 00 02           or r2,#0x200
08B7E2  F6 F2 C0 FF           mov 0xffc0,r2
08B7E6  E6 F4 19 00           mov r4,#0x19
08B7EA  F6 F4 06 FC           mov 0xfc06,r4
08B7EE  DA 08 E0 88           calls 0x0888e0
08B7F2  F2 F4 C0 FF           mov r4,0xffc0
08B7F6  66 F4 FF FE           and r4,#0xfeff
08B7FA  F6 F4 C0 FF           mov 0xffc0,r4
08B7FE  E6 F5 19 00           mov r5,#0x19
08B802  F6 F5 06 FC           mov 0xfc06,r5
08B806  DA 08 E0 88           calls 0x0888e0
08B80A  DB 00                 rets
08B80C  F6 28 04 FC           mov 0xfc04,0xfe50
08B810  E6 F4 00 01           mov r4,#0x100
08B814  74 F4 C2 FF           or 0xffc2,r4
08B818  F2 F4 C0 FF           mov r4,0xffc0
08B81C  66 F4 FF FE           and r4,#0xfeff
08B820  F6 F4 C0 FF           mov 0xffc0,r4
08B824  E6 F5 19 00           mov r5,#0x19
08B828  F6 F5 06 FC           mov 0xfc06,r5
08B82C  DA 08 E0 88           calls 0x0888e0
08B830  F2 F4 C0 FF           mov r4,0xffc0
08B834  76 F4 00 02           or r4,#0x200
08B838  F6 F4 C0 FF           mov 0xffc0,r4
08B83C  E6 F5 19 00           mov r5,#0x19
08B840  F6 F5 06 FC           mov 0xfc06,r5
08B844  DA 08 E0 88           calls 0x0888e0
08B848  F2 F4 C0 FF           mov r4,0xffc0
08B84C  76 F4 00 01           or r4,#0x100
08B850  F6 F4 C0 FF           mov 0xffc0,r4
08B854  DB 00                 rets
08B856  88 70                 mov [-r0],r7
08B858  88 60                 mov [-r0],r6
08B85A  F0 7C                 mov r7,r12
08B85C  F6 28 04 FC           mov 0xfc04,0xfe50
08B860  E6 F4 00 01           mov r4,#0x100
08B864  74 F4 C2 FF           or 0xffc2,r4
08B868  E1 0C                 movb RL6,0x0
08B86A  F2 F4 C0 FF           mov r4,0xffc0
08B86E  66 F4 FF FD           and r4,#0xfdff
08B872  F6 F4 C0 FF           mov 0xffc0,r4
08B876  C0 E5                 movbz r5,RL7
08B878  66 F5 80 00           and r5,#0x80
08B87C  46 F5 80 00           cmp r5,#0x80
08B880  3D 07                 jmpr cc_NE,0x08b890
08B882  F2 F5 C0 FF           mov r5,0xffc0
08B886  76 F5 00 01           or r5,#0x100
08B88A  F6 F5 C0 FF           mov 0xffc0,r5
08B88E  0D 06                 jmpr cc_UC,0x08b89c
08B890  F2 F4 C0 FF           mov r4,0xffc0
08B894  66 F4 FF FE           and r4,#0xfeff
08B898  F6 F4 C0 FF           mov 0xffc0,r4
08B89C  E6 F4 19 00           mov r4,#0x19
08B8A0  F6 F4 06 FC           mov 0xfc06,r4
08B8A4  DA 08 E0 88           calls 0x0888e0
08B8A8  C0 E7                 movbz r7,RL7
08B8AA  5C 17                 shl r7,0x1
08B8AC  F2 F4 C0 FF           mov r4,0xffc0
08B8B0  76 F4 00 02           or r4,#0x200
08B8B4  F6 F4 C0 FF           mov 0xffc0,r4
08B8B8  E6 F5 19 00           mov r5,#0x19
08B8BC  F6 F5 06 FC           mov 0xfc06,r5
08B8C0  DA 08 E0 88           calls 0x0888e0
08B8C4  09 C1                 addb RL6,#0x1
08B8C6  49 C7                 cmpb RL6,#0x7
08B8C8  FD D0                 jmpr cc_ULE,0x08b86a
08B8CA  F2 F4 C0 FF           mov r4,0xffc0
08B8CE  66 F4 FF FD           and r4,#0xfdff
08B8D2  F6 F4 C0 FF           mov 0xffc0,r4
08B8D6  98 60                 mov r6,[r0+]
08B8D8  98 70                 mov r7,[r0+]
08B8DA  DB 00                 rets
