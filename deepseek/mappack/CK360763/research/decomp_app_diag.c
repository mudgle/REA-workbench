== 08a874
func 08a874 size bytes

void FUN_08a874(void)

{
  bool bVar1;
  undefined1 uVar2;
  char cVar3;
  byte bVar4;
  undefined1 uVar5;
  char cVar6;
  ushort uVar7;
  short sVar8;
  ushort uVar9;
  byte bVar10;
  short extraout_r3;
  short sVar11;
  undefined2 uVar12;
  
  FUN_08b620();
  uVar12 = FUN_088ade(0,(short)&DAT_00c200);
  DAT_00fbd8 = uVar12;
  DAT_00fbce = 1;
  bVar10 = DAT_00fad2;
  bVar10 = bVar10 & 0x7f;
  if (bVar10 == 0xd) {
    sVar11 = DAT_00fbd8;
    if (sVar11 == 1) {
      bVar10 = DAT_00fad3;
      bVar4 = DAT_00fad4;
      if ((ushort)bVar10 + (ushort)bVar4 < 0xd) {
        bVar10 = DAT_00fad2;
        if ((bVar10 & 0x80) == 0) {
          uVar2 = DAT_00fad3;
          bVar10 = DAT_00fad4;
          FUN_088aa6(0xb6d2,8,(short)&DAT_00fad5,bVar10 + 0x1a,uVar2);
          uVar2 = DAT_00fad3;
          bVar10 = DAT_00fad4;
          FUN_088aa6(0xb636,8,bVar10 + 0x1a,(short)&DAT_00fb55,uVar2);
          DAT_00fbd0 = 0;
          while( true ) {
            bVar10 = DAT_00fad3;
            uVar9 = DAT_00fbd0;
            uVar7 = DAT_00fbd0;
            if (bVar10 == uVar7 || bVar10 < uVar9) break;
            uVar9 = DAT_00fbd0;
            if ((&DAT_00fb55)[uVar9] != (&DAT_00fad5)[uVar9]) {
              DAT_00fbce = 0;
              break;
            }
            sVar11 = DAT_00fbd0;
            DAT_00fbd0 = sVar11 + 1;
          }
        }
        else {
          uVar2 = DAT_00fad3;
          bVar10 = DAT_00fad4;
          FUN_088aa6(0xb636,8,bVar10 + 0x1a,(short)&DAT_00fb52,uVar2);
        }
      }
      else {
        DAT_00fbce = 0;
      }
    }
  }
  else if (bVar10 == 0xe) {
    sVar11 = DAT_00fbd8;
    if (sVar11 == 1) {
      bVar10 = DAT_00fad3;
      bVar4 = DAT_00fad4;
      if ((ushort)bVar10 + (ushort)bVar4 < 9) {
        bVar10 = DAT_00fad2;
        if ((bVar10 & 0x80) == 0) {
          uVar12 = DPP0;
          DPP0 = 0x22;
          uVar9 = 0;
          sVar11 = extraout_r3;
          do {
            bVar10 = *(byte *)(uint3)(uVar9 + 0x11 & 0x3fff);
            if ((bVar10 & 0x40) != 0) {
              bVar10 = (bVar10 & 0xbf) + 0x39;
            }
            sVar11 = CONCAT11((char)((ushort)(sVar11 << 4) >> 8),(byte)(sVar11 << 4) | bVar10 & 0xcf
                             );
            bVar1 = uVar9 < 3;
            uVar9 = uVar9 + 1;
          } while (bVar1);
          DAT_00fbd4 = sVar11;
          DPP0 = uVar12;
          uVar12 = DPP0;
          uVar12 = DPP0;
          uVar12 = DPP0;
          FUN_088aa6(0xb636,8,7,(short)&DAT_00fb52,9);
          DAT_00fbd2 = 0;
          DAT_00fbd0 = 0;
          while (uVar9 = DAT_00fbd0, uVar9 < 8) {
            uVar9 = DAT_00fbd0;
            sVar11 = DAT_00fbd2;
            DAT_00fbd2 = sVar11 + (ushort)(byte)(&DAT_00fb52)[uVar9];
            DAT_00fbd0 = uVar9 + 1;
          }
          sVar11 = DAT_00fbd2;
          DAT_00fbd2 = sVar11 + 1;
          cVar6 = DAT_00fbd2._0_1_;
          cVar3 = DAT_00fb5a;
          if (cVar6 != cVar3) {
            FUN_088aa6(0xb6d2,8,(short)&DAT_00fbd4,5,2);
            FUN_088aa6(0xb636,8,5,(short)&DAT_00fbd2,2);
            sVar8 = DAT_00fbd4;
            sVar11 = DAT_00fbd2;
            if (sVar8 != sVar11) {
              DAT_00fbce = 0;
            }
            sVar11 = DAT_00fbce;
            if (sVar11 != 0) {
              uVar2 = DAT_00fad3;
              bVar10 = DAT_00fad4;
              FUN_088aa6(0xb6d2,8,(short)&DAT_00fad5,bVar10 + 7,uVar2);
              FUN_088aa6(0xb636,8,7,(short)&DAT_00fb52,8);
              DAT_00fbd0 = 0;
              while( true ) {
                bVar10 = DAT_00fad3;
                uVar9 = DAT_00fbd0;
                uVar7 = DAT_00fbd0;
                if (bVar10 == uVar7 || bVar10 < uVar9) break;
                uVar9 = DAT_00fbd0;
                bVar10 = DAT_00fad4;
                sVar11 = DAT_00fbd0;
                if ((&DAT_00fad5)[uVar9] != (&DAT_00fb4e)[bVar10 + 4 + sVar11]) {
                  DAT_00fbce = 0;
                }
                sVar11 = DAT_00fbd0;
                DAT_00fbd0 = sVar11 + 1;
              }
            }
            sVar11 = DAT_00fbce;
            if (sVar11 != 0) {
              DAT_00fbd2 = 0;
              DAT_00fbd0 = 0;
              while (uVar9 = DAT_00fbd0, uVar9 < 8) {
                uVar9 = DAT_00fbd0;
                sVar11 = DAT_00fbd2;
                DAT_00fbd2 = sVar11 + (ushort)(byte)(&DAT_00fb52)[uVar9];
                DAT_00fbd0 = uVar9 + 1;
              }
              sVar11 = DAT_00fbd2;
              DAT_00fbd2 = sVar11 + 1;
              FUN_088aa6(0xb6d2,8,(short)&DAT_00fbd2,0xf,1);
              FUN_088aa6(0xb636,8,0xf,(short)&DAT_00fbd0,1);
              cVar3 = DAT_00fbd0._0_1_;
              cVar6 = DAT_00fbd2._0_1_;
              if (cVar3 != cVar6) {
                DAT_00fbce = 0;
              }
            }
          }
          sVar11 = DAT_00fbce;
          if (sVar11 != 0) {
            FUN_088aa6(0xb6d2,8,(short)&DAT_00fbd4,0x10,2);
            FUN_088aa6(0xb636,8,0x10,(short)&DAT_00fbd2,2);
            sVar8 = DAT_00fbd4;
            sVar11 = DAT_00fbd2;
            if (sVar8 != sVar11) {
              DAT_00fbce = 0;
            }
            uVar2 = DAT_00fad3;
            bVar10 = DAT_00fad4;
            FUN_088aa6(0xb6d2,8,(short)&DAT_00fad5,bVar10 + 0x12,uVar2);
            uVar2 = DAT_00fad3;
            bVar10 = DAT_00fad4;
            FUN_088aa6(0xb636,8,bVar10 + 0x12,(short)&DAT_00fb52,uVar2);
            DAT_00fbd0 = 0;
            while( true ) {
              bVar10 = DAT_00fad3;
              uVar9 = DAT_00fbd0;
              uVar7 = DAT_00fbd0;
              if (bVar10 == uVar7 || bVar10 < uVar9) break;
              uVar9 = DAT_00fbd0;
              if ((&DAT_00fad5)[uVar9] != (&DAT_00fb52)[uVar9]) {
                DAT_00fbce = 0;
              }
              sVar11 = DAT_00fbd0;
              DAT_00fbd0 = sVar11 + 1;
            }
          }
        }
        else {
          uVar2 = DAT_00fad3;
          bVar10 = DAT_00fad4;
          FUN_088aa6(0xb636,8,bVar10 + 0x12,(short)&DAT_00fb52,uVar2);
        }
      }
      else {
        DAT_00fbce = 0;
      }
    }
  }
  else if (((((((((bVar10 == 0x10) || (bVar10 == 0x11)) || (bVar10 == 0x12)) ||
               ((bVar10 == 0x13 || (bVar10 == 0x14)))) || (bVar10 == 0x15)) ||
             (((bVar10 == 0x16 || (bVar10 == 0x17)) ||
              ((bVar10 == 0x18 || (((bVar10 == 0x19 || (bVar10 == 0x1a)) || (bVar10 == 0x1b))))))))
            || ((bVar10 == 0x1c || (bVar10 == 0x1d)))) ||
           ((bVar10 == 0x1e ||
            (((bVar10 == 0x1f || (bVar10 == 0x20)) ||
             ((bVar10 == 0x21 || (((bVar10 == 0x22 || (bVar10 == 0x23)) || (bVar10 == 0x24))))))))))
          || (((bVar10 == 0x25 || (bVar10 == 0x26)) || (bVar10 == 0x27)))) {
    bVar10 = DAT_00fad2;
    if ((0x1f < (bVar10 & 0x7f)) && (bVar10 = DAT_00fad2, (bVar10 & 0x7f) < 0x28)) {
      DAT_00fbd8 = 1;
    }
    sVar11 = DAT_00fbd8;
    if (sVar11 == 1) {
      bVar10 = DAT_00fad2;
      DAT_00fbd0 = (bVar10 & 0x7f) - 0x10;
      uVar12 = DPP0;
      DPP0 = 0x22;
      sVar11 = DAT_00fbd0;
      DAT_00fbd2 = *(undefined2 *)(uint3)(sVar11 * 4 + 0x2814U & 0x3fff);
      DAT_00fbd4 = *(undefined2 *)(uint3)(sVar11 * 4 + 0x2816U & 0x3fff);
      DPP0 = uVar12;
      sVar11 = DAT_00fbd4;
      if (sVar11 != 0) {
        bVar10 = DAT_00fad3;
        bVar4 = DAT_00fad4;
        uVar9 = DAT_00fbd4;
        uVar7 = DAT_00fbd4;
        if ((ushort)bVar10 + (ushort)bVar4 == uVar7 || (ushort)bVar10 + (ushort)bVar4 < uVar9) {
          bVar10 = DAT_00fad2;
          if ((bVar10 & 0x80) == 0) {
            uVar2 = DAT_00fad3;
            bVar10 = DAT_00fad4;
            sVar11 = DAT_00fbd2;
            FUN_08b6d2(0xb6d2,8,(short)&DAT_00fad5,(ushort)bVar10 + sVar11,uVar2);
            uVar2 = DAT_00fad3;
            bVar10 = DAT_00fad4;
            sVar11 = DAT_00fbd2;
            FUN_08b636(0xb636,8,(ushort)bVar10 + sVar11,(short)&DAT_00fb52,uVar2);
            DAT_00fbd6 = 0;
            while( true ) {
              bVar10 = DAT_00fad3;
              uVar9 = DAT_00fbd6;
              uVar7 = DAT_00fbd6;
              if (bVar10 == uVar7 || bVar10 < uVar9) break;
              uVar9 = DAT_00fbd6;
              if ((&DAT_00fad5)[uVar9] != (&DAT_00fb52)[uVar9]) {
                DAT_00fbce = 0;
                break;
              }
              sVar11 = DAT_00fbd6;
              DAT_00fbd6 = sVar11 + 1;
            }
          }
          else {
            uVar2 = DAT_00fad3;
            bVar10 = DAT_00fad4;
            sVar11 = DAT_00fbd2;
            FUN_08b636(0xb636,8,(ushort)bVar10 + sVar11,(short)&DAT_00fb52,uVar2);
          }
          goto LAB_08ae88;
        }
      }
      DAT_00fbce = 0;
    }
  }
  else if (bVar10 == 0x70) {
    DAT_00fbd8 = 1;
    bVar10 = DAT_00fad3;
    bVar4 = DAT_00fad4;
    if ((ushort)bVar10 + (ushort)bVar4 < 6) {
      bVar10 = DAT_00fad2;
      if ((bVar10 & 0x80) == 0) {
        uVar2 = DAT_00fad4;
        FUN_08b6d2(0xb6d2,8,(short)&DAT_00fad5,uVar2,1);
        uVar2 = DAT_00fad4;
        FUN_08b636(0xb636,8,uVar2,(short)&DAT_00fb52,1);
        cVar3 = DAT_00fad5;
        cVar6 = DAT_00fb52;
        if (cVar3 != cVar6) {
          DAT_00fbce = 0;
        }
      }
      else {
        uVar2 = DAT_00fad3;
        uVar5 = DAT_00fad4;
        FUN_08b636(0xb636,8,uVar5,(short)&DAT_00fb52,uVar2);
      }
    }
    else {
      DAT_00fbce = 0;
    }
  }
  else {
    DAT_00fbce = 0;
  }
LAB_08ae88:
  bVar10 = DAT_00fad2;
  if (((bVar10 & 0x80) == 0x80) && (sVar11 = DAT_00fbce, sVar11 != 0)) {
    cVar3 = DAT_00fad3;
    cVar6 = DAT_00fb4e;
    DAT_00fb4e = cVar6 + cVar3;
  }
  else {
    uVar2 = DAT_00fbce._0_1_;
    DAT_00fb52 = uVar2;
    cVar3 = DAT_00fb4e;
    DAT_00fb4e = cVar3 + '\x01';
  }
  sVar11 = DAT_00fbd8;
  if (sVar11 == 0xf0) {
    FUN_088288();
  }
  return;
}


== 08a550
func 08a550 size bytes

void FUN_08a550(void)

{
  byte bVar1;
  char cVar2;
  short sVar3;
  ushort uVar4;
  ushort uVar5;
  undefined1 uVar6;
  undefined1 in_RL4;
  undefined2 uVar7;
  ushort unaff_r6;
  
  while( true ) {
    (&DAT_00fb52)[unaff_r6] = in_RL4;
    uVar6 = DAT_00fbd0._0_1_;
    (&DAT_00fb53)[unaff_r6] = uVar6;
    cVar2 = DAT_00fb4e;
    DAT_00fb4e = cVar2 + '\x02';
    sVar3 = DAT_00fbce;
    DAT_00fbce = sVar3 + 1;
    bVar1 = DAT_00fad7;
    uVar4 = DAT_00fbce;
    uVar5 = DAT_00fbce;
    if (bVar1 == uVar5 || bVar1 < uVar4) break;
    sVar3 = DAT_00fbce;
    FUN_088aba((&DAT_00fad8)[(ushort)(sVar3 << 1)]);
    DAT_00fc06 = 100;
    FUN_0888e0();
    sVar3 = DAT_00fbce;
    uVar7 = FUN_088a22((&DAT_00fad9)[(ushort)(sVar3 << 1)]);
    DAT_00fbd0 = uVar7;
    in_RL4 = DAT_00fbd0._1_1_;
    sVar3 = DAT_00fbce;
    unaff_r6 = sVar3 << 1;
  }
  return;
}


== 08a5ac
func 08a5ac size bytes

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_08a5ac(void)

{
  undefined1 uVar1;
  byte bVar2;
  undefined1 uVar3;
  char cVar4;
  short sVar5;
  ushort uVar6;
  undefined2 uVar7;
  short sVar8;
  short sVar9;
  short in_r4;
  ushort uVar10;
  ushort uVar11;
  ushort uVar12;
  
  sVar5 = DAT_00fbda;
  if ((ushort)(in_r4 * 6) < 0x80U - sVar5) {
    FUN_088794();
    FUN_0887e0();
    _DAT_00c002 = 0x10;
    sVar5 = DAT_00fbd8;
    cVar4 = DAT_00fb4e;
    DAT_00fb4e = cVar4 + (char)(sVar5 << 1);
    DAT_00fbce = 0;
    while( true ) {
      uVar11 = DAT_00fbce;
      uVar10 = DAT_00fbd8;
      if (uVar10 <= uVar11) break;
      sVar5 = DAT_00fbce;
      (&DAT_00fb52)[(ushort)(sVar5 << 1)] = 0;
      (&DAT_00fb53)[(ushort)(sVar5 << 1)] = 0;
      sVar5 = DAT_00fbce;
      DAT_00fbce = sVar5 + 1;
    }
    sVar5 = DAT_00fbda;
    uVar11 = (short)&DAT_00face + sVar5;
    DAT_00fbce = 0;
    DAT_00fbd0 = 1;
    while( true ) {
      uVar10 = DAT_00fbce;
      uVar12 = DAT_00fbd8;
      if (uVar12 <= uVar10) break;
      sVar5 = DAT_00fbce;
      uVar10 = FUN_088b38(0,(&DAT_00fad6)[(ushort)(sVar5 << 1)]);
      sVar5 = DAT_00fbce;
      if (((&DAT_00fad6)[(ushort)(sVar5 << 1)] & 0x80) == 0) {
        DAT_00fbd2 = *(undefined2 *)(uint3)(uVar10 & 0x3fff);
        *(undefined2 *)(uint3)(uVar11 & 0x3fff) = 0;
      }
      else {
        DAT_00fbd2 = (ushort)*(byte *)(uint3)(uVar10 & 0x3fff);
        *(undefined2 *)(uint3)(uVar11 & 0x3fff) = 0xffff;
      }
      uVar12 = *(ushort *)((uint3)((uVar10 >> 0xe) << 1) + 0xfe00);
      *(ushort *)(uint3)(uVar11 + 2 & 0x3fff) =
           uVar10 & 0x3fff | (uVar12 & 1) << 0xe | ((uVar12 & 2) >> 1) << 0xf;
      sVar5 = DAT_00fbce;
      *(short *)(uint3)(uVar11 + 4 & 0x3fff) =
           1 << (ushort)(byte)(&DAT_00fad7)[(ushort)(sVar5 << 1)];
      uVar10 = DAT_00fbd2;
      if ((*(ushort *)(uint3)(uVar11 + 4 & 0x3fff) & uVar10) != 0) {
        uVar10 = DAT_00fbd0;
        uVar12 = DAT_00fbd4;
        DAT_00fbd4 = uVar12 | uVar10;
      }
      uVar11 = uVar11 + 6;
      sVar5 = DAT_00fbce;
      DAT_00fbce = sVar5 + 1;
      sVar5 = DAT_00fbd0;
      DAT_00fbd0 = sVar5 << 1;
    }
    sVar5 = T0;
    CC1 = sVar5 + -1;
    uVar11 = CC1IC;
    CC1IC = uVar11 & 0xff7f;
    uVar1 = DAT_00fad2;
    uVar11 = FUN_088b38(1,uVar1);
    if (uVar11 == 0) {
      FUN_088288();
    }
    else {
      bVar2 = DAT_00fad2;
      if ((bVar2 & 0x80) == 0) {
        uVar1 = DAT_00fad3;
        uVar3 = DAT_00fad4;
        *(ushort *)(uint3)(uVar11 & 0x3fff) = CONCAT11(uVar1,uVar3);
      }
      else {
        uVar1 = DAT_00fad4;
        *(undefined1 *)(uint3)(uVar11 & 0x3fff) = uVar1;
      }
      uVar7 = T0;
      DAT_00fc04 = uVar7;
      uVar7 = DAT_00fbd8;
      DAT_00fbd6 = uVar7;
      sVar5 = DAT_00fbda;
      DAT_00fbda = (short)&DAT_00face + sVar5;
      do {
        uVar11 = DAT_00fbda;
        DAT_00fbce = 0;
        DAT_00fbd0 = 1;
        while( true ) {
          if (*(short *)(uint3)(uVar11 & 0x3fff) == 0) {
            DAT_00fbd2 = *(undefined2 *)(uint3)(*(ushort *)(uint3)(uVar11 + 2 & 0x3fff) & 0x3fff);
          }
          else {
            DAT_00fbd2 = (ushort)*(byte *)(uint3)(*(ushort *)(uint3)(uVar11 + 2 & 0x3fff) & 0x3fff);
          }
          uVar12 = uVar11 + 4;
          uVar11 = uVar11 + 6;
          uVar10 = DAT_00fbd2;
          if ((*(ushort *)(uint3)(uVar12 & 0x3fff) & uVar10) == 0) {
            DAT_00fbd2 = 0;
          }
          else {
            DAT_00fbd2 = 0xffff;
          }
          uVar6 = DAT_00fbd4;
          uVar12 = DAT_00fbd2;
          uVar10 = DAT_00fbd0;
          if (((uVar6 ^ uVar12) & uVar10) != 0) {
            uVar10 = DAT_00fbd0;
            uVar12 = DAT_00fbd4;
            DAT_00fbd4 = uVar12 ^ uVar10;
            sVar9 = T0;
            sVar8 = DAT_00fc04;
            sVar5 = DAT_00fbce;
            *(short *)(uint3)((short)&DAT_00fb52 + sVar5 * 2 & 0x3fff) = sVar9 - sVar8;
            sVar5 = DAT_00fbd6;
            DAT_00fbd6 = sVar5 + -1;
          }
          _DAT_00c002 = 0;
          sVar5 = DAT_00fbce;
          DAT_00fbce = sVar5 + 1;
          uVar10 = DAT_00fbce;
          uVar12 = DAT_00fbd8;
          if (uVar12 <= uVar10) break;
          sVar5 = DAT_00fbd0;
          DAT_00fbd0 = sVar5 << 1;
        }
        sVar5 = DAT_00fbd6;
      } while ((sVar5 != 0) && (uVar11 = CC1IC, (uVar11 & 0x80) == 0));
      DAT_00fbda = 4;
      sVar5 = DAT_00fbd8;
      DAT_00fbd0 = sVar5 * 2 + 4;
      DAT_00fbce = 0;
      while( true ) {
        uVar11 = DAT_00fbce;
        uVar10 = DAT_00fbd8;
        if (uVar10 <= uVar11) break;
        uVar10 = DAT_00fbda;
        sVar5 = DAT_00fbd0;
        uVar11 = (short)&DAT_00fb4e + sVar5;
        *(undefined1 *)(uint3)(uVar11 & 0x3fff) = (&DAT_00fb4e)[uVar10];
        DAT_00fbda = uVar10 + 1;
        DAT_00fbda = uVar10;
        (&DAT_00fb4e)[uVar10] = (&DAT_00fb4e)[uVar10 + 1];
        sVar5 = DAT_00fbda;
        DAT_00fbda = sVar5 + 1;
        uVar10 = DAT_00fbda;
        sVar5 = DAT_00fbda;
        DAT_00fbda = sVar5 + 1;
        (&DAT_00fb4e)[uVar10] = *(undefined1 *)(uint3)(uVar11 & 0x3fff);
        sVar5 = DAT_00fbce;
        DAT_00fbce = sVar5 + 1;
      }
    }
  }
  else {
    FUN_088288();
  }
  return;
}


== 08a600
func 08a600 size bytes

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_08a600(void)

{
  undefined1 uVar1;
  byte bVar2;
  undefined1 uVar3;
  short sVar4;
  ushort uVar5;
  undefined2 uVar6;
  short sVar7;
  short sVar8;
  ushort in_r4;
  ushort uVar9;
  ushort uVar10;
  ushort uVar11;
  
  while (uVar10 = DAT_00fbd8, in_r4 < uVar10) {
    sVar4 = DAT_00fbce;
    (&DAT_00fb52)[(ushort)(sVar4 << 1)] = 0;
    (&DAT_00fb53)[(ushort)(sVar4 << 1)] = 0;
    sVar4 = DAT_00fbce;
    DAT_00fbce = sVar4 + 1;
    in_r4 = DAT_00fbce;
  }
  sVar4 = DAT_00fbda;
  uVar10 = (short)&DAT_00face + sVar4;
  DAT_00fbce = 0;
  DAT_00fbd0 = 1;
  while( true ) {
    uVar9 = DAT_00fbce;
    uVar11 = DAT_00fbd8;
    if (uVar11 <= uVar9) break;
    sVar4 = DAT_00fbce;
    uVar9 = FUN_088b38(0,(&DAT_00fad6)[(ushort)(sVar4 << 1)]);
    sVar4 = DAT_00fbce;
    if (((&DAT_00fad6)[(ushort)(sVar4 << 1)] & 0x80) == 0) {
      DAT_00fbd2 = *(undefined2 *)(uint3)(uVar9 & 0x3fff);
      *(undefined2 *)(uint3)(uVar10 & 0x3fff) = 0;
    }
    else {
      DAT_00fbd2 = (ushort)*(byte *)(uint3)(uVar9 & 0x3fff);
      *(undefined2 *)(uint3)(uVar10 & 0x3fff) = 0xffff;
    }
    uVar11 = *(ushort *)((uint3)((uVar9 >> 0xe) << 1) + 0xfe00);
    *(ushort *)(uint3)(uVar10 + 2 & 0x3fff) =
         uVar9 & 0x3fff | (uVar11 & 1) << 0xe | ((uVar11 & 2) >> 1) << 0xf;
    sVar4 = DAT_00fbce;
    *(short *)(uint3)(uVar10 + 4 & 0x3fff) = 1 << (ushort)(byte)(&DAT_00fad7)[(ushort)(sVar4 << 1)];
    uVar9 = DAT_00fbd2;
    if ((*(ushort *)(uint3)(uVar10 + 4 & 0x3fff) & uVar9) != 0) {
      uVar9 = DAT_00fbd0;
      uVar11 = DAT_00fbd4;
      DAT_00fbd4 = uVar11 | uVar9;
    }
    uVar10 = uVar10 + 6;
    sVar4 = DAT_00fbce;
    DAT_00fbce = sVar4 + 1;
    sVar4 = DAT_00fbd0;
    DAT_00fbd0 = sVar4 << 1;
  }
  sVar4 = T0;
  CC1 = sVar4 + -1;
  uVar10 = CC1IC;
  CC1IC = uVar10 & 0xff7f;
  uVar1 = DAT_00fad2;
  uVar10 = FUN_088b38(1,uVar1);
  if (uVar10 == 0) {
    FUN_088288();
  }
  else {
    bVar2 = DAT_00fad2;
    if ((bVar2 & 0x80) == 0) {
      uVar1 = DAT_00fad3;
      uVar3 = DAT_00fad4;
      *(ushort *)(uint3)(uVar10 & 0x3fff) = CONCAT11(uVar1,uVar3);
    }
    else {
      uVar1 = DAT_00fad4;
      *(undefined1 *)(uint3)(uVar10 & 0x3fff) = uVar1;
    }
    uVar6 = T0;
    DAT_00fc04 = uVar6;
    uVar6 = DAT_00fbd8;
    DAT_00fbd6 = uVar6;
    sVar4 = DAT_00fbda;
    DAT_00fbda = (short)&DAT_00face + sVar4;
    do {
      uVar10 = DAT_00fbda;
      DAT_00fbce = 0;
      DAT_00fbd0 = 1;
      while( true ) {
        if (*(short *)(uint3)(uVar10 & 0x3fff) == 0) {
          DAT_00fbd2 = *(undefined2 *)(uint3)(*(ushort *)(uint3)(uVar10 + 2 & 0x3fff) & 0x3fff);
        }
        else {
          DAT_00fbd2 = (ushort)*(byte *)(uint3)(*(ushort *)(uint3)(uVar10 + 2 & 0x3fff) & 0x3fff);
        }
        uVar11 = uVar10 + 4;
        uVar10 = uVar10 + 6;
        uVar9 = DAT_00fbd2;
        if ((*(ushort *)(uint3)(uVar11 & 0x3fff) & uVar9) == 0) {
          DAT_00fbd2 = 0;
        }
        else {
          DAT_00fbd2 = 0xffff;
        }
        uVar5 = DAT_00fbd4;
        uVar11 = DAT_00fbd2;
        uVar9 = DAT_00fbd0;
        if (((uVar5 ^ uVar11) & uVar9) != 0) {
          uVar9 = DAT_00fbd0;
          uVar11 = DAT_00fbd4;
          DAT_00fbd4 = uVar11 ^ uVar9;
          sVar8 = T0;
          sVar7 = DAT_00fc04;
          sVar4 = DAT_00fbce;
          *(short *)(uint3)((short)&DAT_00fb52 + sVar4 * 2 & 0x3fff) = sVar8 - sVar7;
          sVar4 = DAT_00fbd6;
          DAT_00fbd6 = sVar4 + -1;
        }
        _DAT_00c002 = 0;
        sVar4 = DAT_00fbce;
        DAT_00fbce = sVar4 + 1;
        uVar9 = DAT_00fbce;
        uVar11 = DAT_00fbd8;
        if (uVar11 <= uVar9) break;
        sVar4 = DAT_00fbd0;
        DAT_00fbd0 = sVar4 << 1;
      }
      sVar4 = DAT_00fbd6;
    } while ((sVar4 != 0) && (uVar10 = CC1IC, (uVar10 & 0x80) == 0));
    DAT_00fbda = 4;
    sVar4 = DAT_00fbd8;
    DAT_00fbd0 = sVar4 * 2 + 4;
    DAT_00fbce = 0;
    while( true ) {
      uVar10 = DAT_00fbce;
      uVar9 = DAT_00fbd8;
      if (uVar9 <= uVar10) break;
      uVar9 = DAT_00fbda;
      sVar4 = DAT_00fbd0;
      uVar10 = (short)&DAT_00fb4e + sVar4;
      *(undefined1 *)(uint3)(uVar10 & 0x3fff) = (&DAT_00fb4e)[uVar9];
      DAT_00fbda = uVar9 + 1;
      DAT_00fbda = uVar9;
      (&DAT_00fb4e)[uVar9] = (&DAT_00fb4e)[uVar9 + 1];
      sVar4 = DAT_00fbda;
      DAT_00fbda = sVar4 + 1;
      uVar9 = DAT_00fbda;
      sVar4 = DAT_00fbda;
      DAT_00fbda = sVar4 + 1;
      (&DAT_00fb4e)[uVar9] = *(undefined1 *)(uint3)(uVar10 & 0x3fff);
      sVar4 = DAT_00fbce;
      DAT_00fbce = sVar4 + 1;
    }
  }
  return;
}


