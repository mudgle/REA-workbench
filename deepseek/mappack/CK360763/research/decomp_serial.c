== 0902be
func 0902be size bytes

void FUN_0902be(void)

{
  ushort extraout_r2;
  ushort extraout_PSW;
  ushort extraout_PSW_00;
  ushort extraout_PSW_01;
  
  FUN_090222();
  if (((((extraout_r2 & 0x8000) == 0) && (FUN_090264(), !(bool)((byte)(extraout_PSW >> 2) & 1))) &&
      (FUN_090264(), !(bool)((byte)(extraout_PSW_00 >> 2) & 1))) &&
     (FUN_090264(), !(bool)((byte)(extraout_PSW_01 >> 2) & 1))) {
    FUN_090246();
  }
  return;
}


== 0902f2
func 0902f2 size bytes

void FUN_0902f2(void)

{
  undefined2 uVar1;
  ushort extraout_r2;
  ushort extraout_r2_00;
  short in_r5;
  short sVar2;
  ushort uVar3;
  ushort extraout_MDH;
  ushort extraout_PSW;
  ushort extraout_PSW_00;
  ushort extraout_PSW_01;
  undefined4 uVar4;
  
  if ((0 < in_r5) && (FUN_090222(), (extraout_r2 & 0x8000) == 0)) {
    uVar3 = (extraout_r2 >> 8) << 9 | 0xac80;
    FUN_090264(uVar3);
    if ((!(bool)((byte)(extraout_PSW >> 2) & 1)) &&
       (((FUN_090264(uVar3), !(bool)((byte)(extraout_PSW_00 >> 2) & 1) &&
         (FUN_090222(), (extraout_r2_00 & 0x8000) == 0)) &&
        (sVar2 = FUN_090264(), !(bool)((byte)(extraout_PSW_01 >> 2) & 1))))) {
      do {
        uVar1 = PSW;
        uVar4 = FUN_090282();
        uVar3 = (ushort)((uint)uVar4 >> 0x10);
        *(char *)((uint3)(uVar3 & 0x3fff) + 0xf0000) = (char)uVar4;
      } while (uVar3 <= extraout_MDH);
      *(undefined2 *)(sVar2 + -3) = (short)uVar4;
    }
  }
  return;
}


== 090222
func 090222 size bytes

void FUN_090222(void)

{
  ushort uVar1;
  ushort uVar2;
  undefined2 uVar3;
  
  uVar1 = DAT_00fd52;
  uVar2 = P2;
  P2 = uVar2 & 0xfdff | ((uVar1 & 4) >> 2 ^ 1) << 9;
  uVar1 = DP2;
  DP2 = uVar1 | 0x200;
  uVar1 = DAT_00fd52;
  DAT_00fd52 = uVar1 | 4;
  if ((uVar1 & 4) == 4) {
    uVar1 = DP2;
    DP2 = uVar1 & 0xfeff;
    FUN_092a0a();
    uVar1 = P2;
    P2 = uVar1 | 0x200;
  }
  FUN_092a0a();
  uVar3 = P2;
  uVar1 = P2;
  P2 = uVar1 & 0xfeff;
  uVar1 = DP2;
  DP2 = uVar1 | 0x100;
  FUN_092a0a();
  return;
}


== 090246
func 090246 size bytes

void FUN_090246(void)

{
  undefined2 uVar1;
  ushort uVar2;
  ushort uVar3;
  
  uVar2 = P2;
  P2 = uVar2 & 0xfdff;
  uVar2 = DP2;
  DP2 = uVar2 | 0x100;
  FUN_092a0a();
  uVar2 = P2;
  P2 = uVar2 | 0x200;
  FUN_092a0a();
  uVar2 = DP2;
  DP2 = uVar2 & 0xfeff;
  FUN_092a0a();
  uVar1 = DAT_00fd52;
  uVar3 = P2;
  uVar2 = DAT_00fd52;
  DAT_00fd52 = uVar2 & 0xfffb | ((uVar3 & 0x100) >> 8 ^ 1) << 2;
  uVar1 = PSW;
  return;
}


== 090264
func 090264 size bytes

void FUN_090264(void)

{
  undefined2 uVar1;
  ushort uVar2;
  ushort uVar3;
  ushort in_r4;
  short sVar4;
  
  do {
    uVar2 = P2;
    P2 = uVar2 & 0xfdff;
    uVar1 = DP2;
    uVar2 = DP2;
    DP2 = uVar2 & 0xfeff | (in_r4 >> 0xf ^ 1) << 8;
    FUN_092a0a();
    uVar2 = P2;
    P2 = uVar2 | 0x200;
    sVar4 = FUN_092a0a();
    in_r4 = sVar4 << 1;
  } while (in_r4 != 0);
  uVar1 = DAT_00fd52;
  uVar3 = P2;
  uVar2 = DAT_00fd52;
  DAT_00fd52 = uVar2 & 0xfffb | ((uVar3 & 0x100) >> 8 ^ 1) << 2;
  uVar1 = PSW;
  return;
}


== 090282
func 090282 size bytes

void FUN_090282(void)

{
  ushort uVar1;
  undefined2 uVar2;
  short extraout_r2;
  short sVar3;
  ushort uVar4;
  
  uVar4 = P2;
  P2 = uVar4 & 0xfdff;
  uVar4 = DP2;
  DP2 = uVar4 & 0xfeff;
  do {
    FUN_092a0a();
    uVar4 = P2;
    P2 = uVar4 | 0x200;
    sVar3 = FUN_092a0a();
    uVar4 = P2;
    uVar1 = P2;
    P2 = uVar1 & 0xfdff;
  } while (-1 < (short)(sVar3 << 1 | (uVar4 & 0x100) >> 8));
  uVar2 = DP2;
  uVar4 = DP2;
  DP2 = uVar4 & 0xfeff | ((sVar3 << 1 & 0x4000U) >> 0xe ^ 1) << 8;
  FUN_092a0a();
  uVar4 = P2;
  P2 = uVar4 | 0x200;
  uVar4 = FUN_092a0a();
  if ((uVar4 & 0x4000) != 0) {
    uVar4 = DAT_00fd52;
    DAT_00fd52 = uVar4 | 4;
    uVar2 = P2;
    if (extraout_r2 < 0) {
      FUN_090246();
    }
  }
  return;
}


== 090202
func 090202 size bytes

void FUN_090202(void)

{
  ushort uVar1;
  short extraout_r2;
  
  uVar1 = P2;
  P2 = uVar1 | 0x200;
  uVar1 = DP2;
  DP2 = uVar1 | 0x200;
  uVar1 = DP2;
  DP2 = uVar1 & 0xfeff;
  do {
    FUN_092a0a();
    uVar1 = P2;
    if ((uVar1 & 0x100) != 0) {
      return;
    }
    uVar1 = P2;
    P2 = uVar1 & 0xfdff;
    FUN_092a0a();
    uVar1 = P2;
    P2 = uVar1 | 0x200;
  } while (extraout_r2 != 1);
  return;
}


== 092a0a
func 092a0a size bytes

void FUN_092a0a(void)

{
  undefined2 uVar1;
  ushort uVar2;
  ushort in_r3;
  
  uVar2 = PSW;
  PSW = uVar2 & 0xfffd | ((in_r3 & 0x4000) >> 0xe) << 1;
  uVar1 = DPP2;
  DPP2 = uVar1;
  func_0x001584();
  return;
}


== 092a26
func 092a26 size bytes

/* WARNING: Removing unreachable block (ram,0x092d66) */
/* WARNING: Removing unreachable block (ram,0x092d88) */
/* WARNING: Removing unreachable block (ram,0x092dae) */
/* WARNING: Removing unreachable block (ram,0x092dd0) */
/* WARNING: Removing unreachable block (ram,0x092df2) */
/* WARNING: Removing unreachable block (ram,0x092e14) */
/* WARNING: Removing unreachable block (ram,0x092e36) */
/* WARNING: Removing unreachable block (ram,0x092e56) */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

ushort FUN_092a26(void)

{
  bool bVar1;
  short *psVar2;
  ushort uVar3;
  ushort uVar4;
  ushort uVar5;
  ushort uVar6;
  ushort uVar7;
  ushort uVar8;
  ushort uVar9;
  short sVar10;
  undefined2 uVar11;
  ushort uVar12;
  ushort uVar13;
  ushort uVar14;
  undefined2 uVar15;
  undefined1 *puVar16;
  undefined2 in_r1;
  char cVar17;
  ushort extraout_r2;
  short extraout_r2_00;
  short extraout_r2_01;
  ushort uVar18;
  ushort uVar19;
  ushort uVar20;
  short *psVar21;
  undefined2 in_r3;
  ushort uVar22;
  undefined2 unaff_r6;
  
  _DAT_00cad6 = DPP2;
  DAT_00cac0 = -3;
  _DAT_00cad0 = in_r3;
  _DAT_00cad2 = unaff_r6;
  _DAT_00cad4 = in_r1;
  do {
    uVar18 = DAT_00fdf2;
    DAT_00fdf2 = uVar18 & 0xfdff;
    FUN_090202();
    FUN_0902f2();
    uVar18 = DAT_00fdf2;
    uVar22 = DAT_00fdf2;
    DAT_00fdf2 = uVar22 & 0xfff7 | (extraout_r2 >> 0xf) << 3;
    if ((uVar18 & 8) == 8) {
      DAT_00cac0 = DAT_00cac0 + '\x01';
      if (-1 < DAT_00cac0) {
        uVar18 = 0xc800;
        do {
          *(undefined2 *)((uint3)(uVar18 & 0x3fff) + 0xf0000) = 0;
          bVar1 = uVar18 < 0xc9fe;
          uVar18 = uVar18 + 2;
        } while (bVar1);
        goto LAB_092aa6;
      }
    }
    else {
LAB_092aa6:
      if (DAT_00c9ff == -1) {
        FUN_0902be();
        do {
          FUN_092a0a();
        } while (extraout_r2_00 != 1);
        DAT_00cac0 = DAT_00cac0 + '\x01';
        if (DAT_00cac0 < '\0') goto LAB_092a40;
        uVar18 = DAT_00fdf2;
        DAT_00fdf2 = uVar18 | 8;
        uVar18 = 0xc800;
        do {
          *(undefined2 *)((uint3)(uVar18 & 0x3fff) + 0xf0000) = 0;
          bVar1 = uVar18 < 0xc9fe;
          uVar18 = uVar18 + 2;
        } while (bVar1);
      }
      uVar18 = DAT_00fdf2;
      if ((uVar18 & 0x80) == 0) {
        uVar18 = DAT_00fdf2;
        DAT_00fdf2 = uVar18 | 0x80;
        if ((char)(DAT_00c83d + '\x01') != '\0') {
          DAT_00c83d = DAT_00c83d + '\x01';
          FUN_0902be();
          do {
            FUN_092a0a();
          } while (extraout_r2_01 != 1);
        }
      }
      DAT_00cac4 = DAT_00c83d;
      _DAT_00cace = DPP2;
      uVar18 = 0xcaa8;
      do {
        uVar18 = uVar18 - 2;
        *(undefined2 *)((uint3)(uVar18 & 0x3fff) + 0xf0000) = 0xffff;
      } while (0xca92 < uVar18);
      puVar16 = (undefined1 *)0x34;
      do {
        DPP0 = puVar16;
        DPP1 = puVar16 + 1;
        DPP2 = puVar16 + 2;
        puVar16 = puVar16 + 4;
        if (DAT_0f0000 == 0x67f9) {
          uVar22 = DAT_0f1002;
          if ((DAT_0f1002 & 1) != 0) {
            uVar22 = 0xff1e;
          }
        }
        else {
          uVar22 = 0xff1e;
        }
        uVar3 = uVar18 & 0x3fff;
        uVar18 = uVar18 + 2;
        *(undefined2 *)((uint3)uVar3 + 0xf0000) =
             *(undefined2 *)((uint3)(uVar22 & 0x3fff) + 0xf0000);
      } while (puVar16 < 0x3d);
      if (*(short *)((uint3)(uVar22 & 0x3fff) + 0xf0000) == 0) goto LAB_092d26;
      uVar12 = PSW;
      uVar4 = (uVar12 & 8) >> 3;
      uVar13 = PSW;
      uVar5 = (uVar13 & 8) >> 3;
      uVar18 = uVar5 << 1;
      uVar19 = uVar4 | uVar18;
      uVar22 = PSW;
      uVar6 = (uVar22 & 8) >> 3;
      uVar22 = uVar6 << 2;
      uVar14 = PSW;
      uVar3 = PSW;
      uVar7 = (uVar3 & 8) >> 3;
      uVar3 = uVar7 << 6;
      uVar8 = PSW;
      uVar8 = (uVar8 & 8) >> 3;
      uVar9 = PSW;
      uVar9 = (uVar9 & 8) >> 3;
      uVar20 = uVar19 | uVar22 | uVar14 & 8 | uVar3 | uVar8 << 4 | uVar9 << 5;
      _DAT_00eb0a = _DAT_00c860;
      _DAT_00eb08 = uVar20;
      if (uVar20 != 0x7f) {
        if ((uVar14 & 8) == 0) {
          _DAT_00eb08 = uVar20 | 0x80;
          if (((uVar19 | uVar8 << 4) != 0x13) && ((uVar4 | uVar22 | uVar9 << 5) != 0x25)) {
            _DAT_00eb0a = _DAT_00c840;
            if ((uVar18 | uVar22 | uVar3) != 0x46) {
              if ((uVar12 & 8 ^ uVar13 & 8) >> 3 == uVar6) {
LAB_092c42:
                _DAT_00eb0a = (undefined1 *)0xffff;
                _DAT_00eb08 = uVar20;
              }
              else {
                _DAT_00eb08 = uVar20;
                if (uVar5 == 0) {
                  _DAT_00eb0a = _DAT_00c860;
                  if (uVar4 == 0) {
                    _DAT_00eb0a = _DAT_00c850;
                    if (uVar6 == 0) goto LAB_092c42;
                  }
                }
              }
            }
          }
        }
        else {
          if ((uVar7 == 0 && uVar8 == 0) && uVar9 == 0) goto LAB_092c42;
          _DAT_00eb0a = _DAT_00c860;
          _DAT_00eb08 = uVar20 | 0x80;
          if (uVar8 != 0 || uVar9 != 0) {
            _DAT_00eb0a = _DAT_00c840;
          }
        }
      }
      if ((_DAT_00eb08 & 0x80) != 0) {
        uVar18 = _DAT_00eb08 & 0x70 | (_DAT_00eb08 & 1 ^ 1) << 2 | ((_DAT_00eb08 & 2) >> 1 ^ 1) << 1
                 | (_DAT_00eb08 & 4) >> 2 ^ 1 | (_DAT_00eb08 & 0x70) >> 4;
        _DAT_00caae = CONCAT11((char)uVar18,DAT_00caae);
        cVar17 = 'g';
        if (((uVar18 & 4) == 0) && (cVar17 = 'N', (uVar18 & 2) == 0)) {
          cVar17 = '\\';
        }
        DAT_00cac1 = (char)_DAT_00eb0a + (char)((ushort)_DAT_00eb0a >> 8) + cVar17 ^ 0xda;
      }
      if (_DAT_00c832 == -0x2f30) {
        _DAT_00eb0a = *(undefined1 **)((uint3)(DAT_0f1408 & 0x3fff) + 0xf0000);
      }
      uVar18 = DAT_00fdf2;
      uVar3 = PSW;
      uVar22 = DAT_00fdf2;
      DAT_00fdf2 = uVar22 & 0xffdf | ((uVar3 & 8) >> 3) << 5;
      if ((uVar18 & 0x20) != 0x20) {
        psVar21 = (short *)0xca92;
        do {
          psVar2 = psVar21;
          psVar21 = psVar21 + 1;
          if (_DAT_00eb0a == (undefined1 *)*psVar2) goto LAB_092cc8;
        } while (psVar21 < (short *)0xcaa8);
        psVar21 = (short *)0xca98;
        uVar18 = DAT_00fdf2;
        DAT_00fdf2 = uVar18 | 0x20;
LAB_092cc8:
        sVar10 = (short)(psVar21 + 0x1ab6) * 2;
        DPP0 = sVar10 + 0x34;
        DPP1 = sVar10 + 0x35;
        DPP2 = sVar10 + 0x36;
      }
      uVar18 = DAT_00fdf2;
      if (((uVar18 & 0x20) != 0) && (DAT_00cac0 = DAT_00cac0 + '\x02', DAT_00cac0 < '\0'))
      goto LAB_092a40;
      uVar18 = DAT_00fdf2;
      if ((uVar18 & 8) == 0) {
        DAT_00eb0e = (byte)PTR_task76_init_0f083c;
        if ((byte)(-((byte)PTR_task76_init_0f083c * '\x10' - ((byte)PTR_task76_init_0f083c & 0xf)) -
                  0x30) != (byte)PTR_task76_init_0f083c) {
          uVar18 = DAT_00fdf2;
          DAT_00fdf2 = uVar18 | 0x200;
          DAT_00cac0 = DAT_00cac0 + '\x02';
          if (DAT_00cac0 < '\0') goto LAB_092a40;
          goto LAB_092d26;
        }
      }
      else {
LAB_092d26:
        PTR_task76_init_0f083c._0_1_ = *(char *)((uint3)(DAT_0f1002 + 9 & 0x3fff) + 0xf0000) != '\0'
        ;
        if (*(char *)((uint3)(DAT_0f1002 + 0xd & 0x3fff) + 0xf0000) != '\0') {
          PTR_task76_init_0f083c._0_1_ = (byte)PTR_task76_init_0f083c | 2;
        }
      }
      uVar22 = PSW;
      uVar18 = DAT_00fdf2;
      DAT_00fdf2 = uVar18 | 0x100;
      _DAT_00c844 = *(undefined2 *)((uint3)(DAT_0f1004 + 4U & 0x3fff) + 0xf0000);
      uVar3 = PSW;
      uVar18 = DAT_00fdf2;
      DAT_00fdf2 = uVar18 | 0x100;
      _DAT_00c846 = *(short *)((uint3)(DAT_0f1004 + 6U & 0x3fff) + 0xf0000) + -10000;
      uVar4 = PSW;
      uVar18 = DAT_00fdf2;
      DAT_00fdf2 = uVar18 | 0x100;
      _DAT_00c848 = *(undefined2 *)((uint3)(DAT_0f1004 + 8U & 0x3fff) + 0xf0000);
      uVar5 = PSW;
      uVar18 = DAT_00fdf2;
      DAT_00fdf2 = uVar18 | 0x100;
      _DAT_00c84a = *(undefined2 *)((uint3)(DAT_0f1004 + 10U & 0x3fff) + 0xf0000);
      uVar6 = PSW;
      uVar18 = DAT_00fdf2;
      DAT_00fdf2 = uVar18 | 0x100;
      _DAT_00c84c = *(undefined2 *)((uint3)(DAT_0f1004 + 0xcU & 0x3fff) + 0xf0000);
      uVar7 = PSW;
      uVar18 = DAT_00fdf2;
      DAT_00fdf2 = uVar18 | 0x100;
      _DAT_00c8c8 = *(undefined2 *)((uint3)(DAT_0f1004 + 0x10U & 0x3fff) + 0xf0000);
      uVar8 = PSW;
      uVar18 = DAT_00fdf2;
      DAT_00fdf2 = uVar18 | 0x100;
      _DAT_00c862 = *(undefined2 *)((uint3)(DAT_0f1004 + 0xeU & 0x3fff) + 0xf0000);
      uVar18 = PSW;
      _DAT_00eb0c = (uVar22 & 8) >> 3 | ((uVar3 & 8) >> 3) << 1 | ((uVar4 & 8) >> 3) << 2 |
                    uVar5 & 8 | ((uVar6 & 8) >> 3) << 4 | ((uVar7 & 8) >> 3) << 5 |
                    ((uVar8 & 8) >> 3) << 6 | ((uVar18 & 8) >> 3) << 7;
      uVar18 = DAT_00fdf2;
      DAT_00fdf2 = uVar18 | 0x100;
      DAT_00c868 = *(undefined1 *)((uint3)(DAT_0f1004 + 0x12U & 0x3fff) + 0xf0000);
      uVar18 = DAT_00fdf2;
      if (((uVar18 & 0x100) == 0) || (DAT_00cac0 = DAT_00cac0 + '\x02', -1 < DAT_00cac0)) {
        uVar11 = DAT_00fdf2;
        uVar18 = PSW;
        DPP2 = _DAT_00cace;
        return CONCAT11((char)((((uVar18 & 8) >> 3 ^ 1) << 0xf) >> 8),DAT_00c84f) | 0x5000;
      }
    }
LAB_092a40:
    uVar11 = WDT;
    uVar15 = WDTCON;
    WDTCON = CONCAT11((char)((ushort)uVar11 >> 8) + -0x1e,(char)uVar15);
    __service_watchdog();
    DPP2 = _DAT_00cad6;
    _DAT_00caae = 0;
    uVar18 = DAT_00fdf2;
    DAT_00fdf2 = uVar18 & 0xffdf;
    uVar18 = DAT_00fdf2;
    DAT_00fdf2 = uVar18 & 0xffbf;
    uVar18 = DAT_00fdf2;
    DAT_00fdf2 = uVar18 & 0xfeff;
    uVar18 = DAT_00fdf2;
    DAT_00fdf2 = uVar18 & 0xfff7;
  } while( true );
}


== 092e8e
func 092e8e size bytes

/* WARNING: This function may have set the stack pointer */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void task00_init(void)

{
  ushort uVar1;
  ushort *puVar2;
  byte bVar3;
  undefined2 uVar4;
  byte bVar5;
  undefined1 *puVar6;
  ushort uVar7;
  ushort extraout_r2;
  ushort extraout_r3;
  ushort extraout_r3_00;
  char cVar8;
  ushort uVar9;
  short sVar10;
  short extraout_r10;
  short extraout_r10_00;
  short extraout_r10_01;
  short extraout_r10_02;
  
  uVar4 = DPP0;
  DPP2 = uVar4;
  sVar10 = DPP2;
  DPP2 = sVar10 + 2;
  uVar9 = PSW;
  if (!SUB21((uVar9 & 0x40) >> 6,0)) {
    WDTCON = 0xc100;
    __service_watchdog();
    sVar10 = DPP0;
    DPP2 = sVar10 + 2;
    _DAT_00cae2 = *(ushort *)(DAT_0f1408 + 0x22) & *(ushort *)(DAT_0f1000 + 0x2a);
    _DAT_00cae4 = *(ushort *)(DAT_0f1408 + 0x24) & *(ushort *)(DAT_0f1000 + 0x2c);
    _DAT_00cae6 = _DAT_00cae2;
    _DAT_00cae8 = _DAT_00cae4;
    DAT_00caea = FUN_0900b8();
    if (_DAT_00c832 == -0x2f30) {
      sVar10 = WDTCON;
      *(short *)(sVar10 + -2) = sVar10 + -2;
      sVar10 = WDT;
      *(short *)(sVar10 + -2) = sVar10 + -2;
      puVar6 = (undefined1 *)0xf801;
      WDTCON = 0xf801;
      _DAT_00cad4 = DPP2;
      uVar9 = 0;
      do {
        while( true ) {
          __service_watchdog();
          if ((0xf2 < uVar9) || ((uVar9 & 0x200) != 0)) goto LAB_092fb4;
          *(ushort *)(puVar6 + -2) = uVar9;
          uVar7 = *(ushort *)((uint3)(uVar9 * 4 + 0x402 & 0x3fff) + 0x90000);
          uVar9 = *(ushort *)((uint3)(uVar9 * 4 + 0x404 & 0x3fff) + 0x90000);
          if ((uVar9 & 0x2000) == 0) {
            if ((uVar9 & 0x1000) == 0) {
              uVar1 = (uVar9 & 0x1ff) + DAT_0f1408;
              if ((uVar9 & 0x8000) == 0) {
                uVar9 = (ushort)*(byte *)((uint3)(uVar1 & 0x3fff) + 0xf0000);
              }
              else {
                cVar8 = *(char *)((uint3)(uVar1 + 1 & 0x3fff) + 0xf0000);
                if ((uVar9 & 0x4000) != 0) {
                  cVar8 = '\0';
                }
                uVar9 = (ushort)(byte)((byte)((byte)(*(char *)((uint3)(uVar1 & 0x3fff) + 0xf0000) +
                                                    cVar8) + uVar7) ^ 0xda);
              }
            }
            else {
              uVar9 = (ushort)*(byte *)(uVar7 & 0xfc00 | uVar9 & 0x3ff);
              uVar7 = uVar7 & 0x1ff;
            }
          }
          puVar2 = (ushort *)(uVar7 + 0xc800);
          *(char *)puVar2 = (char)uVar9;
          DPP2 = _DAT_00cad4;
          FUN_0902be();
          uVar9 = DAT_00fdf2;
          uVar1 = DAT_00fdf2;
          DAT_00fdf2 = uVar1 & 0xfff7 | (extraout_r2 >> 0xf) << 3;
          if ((uVar9 & 8) == 8) break;
          puVar6 = (undefined1 *)(uVar7 + 0xc802);
          uVar9 = *puVar2 + 1;
        }
        uVar9 = *puVar2;
        uVar7 = WDT;
        puVar6 = (undefined1 *)(uVar7 & 0xff00);
      } while (puVar6 < 0xfd01);
LAB_092fb4:
      DPP2 = _DAT_00cad4;
      uVar9 = *(short *)puVar6 + 2U & 0xff00 | 1;
      WDTCON = uVar9;
      __service_watchdog();
      WDTCON = *(short *)uVar9 + 2;
    }
    DAT_00c33e = (byte)PTR_task76_init_0f083c & 0xf;
    if (((byte)PTR_task76_init_0f083c & 1) == 0) {
      DAT_00c33b = *(char *)(DAT_0f1002 + 9);
      if ((DAT_00c33b == '\x03') &&
         (((cVar8 = *(char *)((uint3)(DAT_0f11da + 1U & 0x3fff) + 0xf0000), cVar8 == '\x06' ||
           (cVar8 == '\t')) || (cVar8 == '\v')))) {
        DAT_00c33b = '\x02';
      }
      DAT_00c39d = DAT_00c33b;
    }
    DAT_00c011 = *(undefined1 *)((uint3)(DAT_0f1002 + 2U & 0x3fff) + 0xf0000);
    DAT_00c335 = *(undefined1 *)((uint3)(DAT_0f1002 + 4U & 0x3fff) + 0xf0000);
    DAT_00c334 = *(undefined1 *)((uint3)(DAT_0f1002 + 5U & 0x3fff) + 0xf0000);
    DAT_00c337 = *(undefined1 *)((uint3)(DAT_0f1002 + 8U & 0x3fff) + 0xf0000);
    DAT_00c338 = *(undefined1 *)((uint3)(DAT_0f1002 + 3U & 0x3fff) + 0xf0000);
    DAT_00c339 = *(undefined1 *)((uint3)(DAT_0f1002 + 7U & 0x3fff) + 0xf0000);
    DAT_00c33a = *(undefined1 *)((uint3)(DAT_0f1002 + 0x12U & 0x3fff) + 0xf0000);
    DAT_00c340 = *(undefined1 *)((uint3)(DAT_0f1002 + 6U & 0x3fff) + 0xf0000);
    DAT_00c33d = *(undefined1 *)((uint3)(DAT_0f1002 + 10U & 0x3fff) + 0xf0000);
    DAT_00c33c = *(undefined1 *)((uint3)(DAT_0f1002 + 0xbU & 0x3fff) + 0xf0000);
    DAT_00c342 = *(undefined1 *)((uint3)(DAT_0f1002 + 0xcU & 0x3fff) + 0xf0000);
    _DAT_00c36e = _DAT_00c844;
    _DAT_00c1ba = _DAT_00c844;
    _DAT_00c1be = _DAT_00c846 + 10000;
    _DAT_00c36a = _DAT_00c848;
    _DAT_00c1c0 = _DAT_00c848;
    _DAT_00c36c = _DAT_00c84a;
    _DAT_00c1c2 = _DAT_00c84a;
    _DAT_00c366 = _DAT_00c84c;
    _DAT_00c1bc = _DAT_00c84c;
    _DAT_00c370 = _DAT_00c862;
    _DAT_00c1d4 = _DAT_00c862;
    _DAT_00c0e0 = (ushort)DAT_00c868 * 100;
    _DAT_00cae2 = _DAT_00c86a;
    _DAT_00cae4 = _DAT_00c86c;
    _DAT_00c368 = _DAT_00c1be;
    _DAT_00c374 = _DAT_00c0e0;
    DAT_00c396 = DAT_00c33e;
    DAT_00c397 = DAT_00c338;
    DAT_00c398 = DAT_00c339;
    DAT_00c399 = DAT_00c337;
    DAT_00c39b = DAT_00c334;
    DAT_00c39c = DAT_00c011;
    DAT_00c39e = DAT_00c335;
    DAT_00c39f = DAT_00c33d;
    DAT_00c3a0 = DAT_00c33c;
    DAT_00c3a1 = DAT_00c342;
    DAT_00c3a2 = DAT_00c33a;
    DAT_00c3a4 = DAT_00c340;
    cVar8 = FUN_0900b8();
    if (cVar8 != DAT_00c86e) {
      uVar9 = DAT_00fd0a;
      thunk_FUN_087f88();
      uVar7 = DAT_00fd0a;
      DAT_00fd0a = uVar7 & 0xf7ff | uVar9 & 0x800;
      _DAT_00cae2 = 0;
      _DAT_00cae4 = 0;
    }
    _DAT_00c390 = _DAT_00cae2;
    _DAT_00c258 = _DAT_00cae2;
    _DAT_00c392 = _DAT_00cae4;
    _DAT_00c25a = _DAT_00cae4;
    DAT_00c350 = 3;
    if (((_DAT_00cae4 & 4) == 0) && (DAT_00c350 = 4, (_DAT_00cae4 & 2) == 0)) {
      DAT_00c350 = *(undefined1 *)(DAT_0f1000 + 6);
    }
    DAT_00c3a7 = DAT_00c350;
    func_0x002d12();
    uVar9 = extraout_r3 & 3;
    DAT_0f0014 = CONCAT11(*(undefined1 *)((uint3)(uVar9 + 0xca01 & 0x3fff) + 0xf0000),
                          *(undefined1 *)((uint3)(uVar9 + 0xca00 & 0x3fff) + 0xf0000));
    DAT_0f0016 = (ushort)*(byte *)((uint3)(uVar9 + 0xca02 & 0x3fff) + 0xf0000);
    uRam00c0e8 = DAT_0f0014;
    uRam00c0ea = DAT_0f0016;
    _DAT_00c5b4 = _DAT_00c8c8;
    _DAT_00c1d6 = _DAT_00c8c8;
    uVar9 = CONCAT11(DAT_0f0a2a,DAT_0f0a2a) & 0xff0f;
    _DAT_00c5b6 = CONCAT11(DAT_00c5b6_1,(char)uVar9);
    DAT_00c597 = (byte)(uVar9 >> 0xc);
    _DAT_00c52a = _DAT_00c5b6;
    _DAT_00c354 = DAT_0f0a06;
    _DAT_00c1dc = DAT_0f0a06;
    DAT_00c394 = DAT_0f0a14;
    DAT_00c5bc = DAT_00c597;
    if ((((*(char *)((uint3)(DAT_0f13ae & 0x3fff) + 0xf0000) != 'i') &&
         ((*(byte *)((uint3)(DAT_0f1000 + 0x1aU & 0x3fff) + 0xf0000) & 0x40) != 0)) &&
        (((DAT_0f0a14 & 0x7f) == 0x73 || ((DAT_0f0a14 & 0x7f) == 0x33)))) &&
       ((((FUN_093648(0x55), extraout_r10 == 0 || (FUN_093648(0xba), extraout_r10_00 == 0)) ||
         (FUN_093648(0xae), extraout_r10_01 == 0)) || (FUN_093648(0xa5), extraout_r10_02 == 0)))) {
      DAT_00c394 = 0x53;
    }
    DAT_00c2fc = DAT_00c394;
    _DAT_00c352 = DAT_0f0a0e;
    _DAT_00c13e = DAT_0f0a0e;
    _DAT_00c35a = DAT_0f0a12;
    _DAT_00c1de = DAT_0f0a12;
    _DAT_00c372 = DAT_0f0a10;
    _DAT_00c1cc = DAT_0f0a10;
    DAT_00c39a = DAT_0f0a15;
    DAT_00c341 = DAT_0f0a15;
    _DAT_00c378 = DAT_0f0a16;
    _DAT_00c18e = DAT_0f0a16;
    _DAT_00c37a = DAT_0f0a18;
    DAT_00c37c = DAT_0f0a1a;
    uRam00c190 = DAT_0f037a;
    uRam00c192 = DAT_0f037c;
    _DAT_00c376 = DAT_0f0a1c;
    _DAT_00c18c = DAT_0f0a1c;
    DAT_00c3a3 = DAT_0f0a1b;
    DAT_00c312 = DAT_0f0a1b;
    _DAT_00c37e = DAT_0f0a1e;
    _DAT_00c03a = DAT_0f0a1e;
    _DAT_00c380 = DAT_0f0a20;
    _DAT_00c1e6 = DAT_0f0a20;
    _DAT_00c1e8 = (ushort)DAT_0f0a22;
    DAT_00c018 = DAT_0f0a23;
    DAT_00c019 = DAT_0f0a24;
    DAT_00c01a = DAT_0f0a25;
    DAT_00c01b = DAT_0f0a26;
    uRam00c1c8 = DAT_0f0018;
    uRam00c1ca = DAT_0f001a;
    _DAT_00c35c = DAT_0f0a08;
    _DAT_00c35e = DAT_0f0a0a;
    uRam00c254 = DAT_0f035c;
    uRam00c256 = DAT_0f035e;
    DAT_00c395 = 1;
    DAT_00c33f = 1;
    _DAT_00c362 = 0;
    _DAT_00c360 = 0xca38;
    _DAT_00c382 = _DAT_00c1e8;
    func_0x002d12();
    bVar5 = *(byte *)((uint3)(extraout_r3_00 & 0x3fff) + 0xf0000);
    bVar3 = bVar5 >> 4;
    *(byte *)((uint3)(extraout_r3_00 & 0x3fff) + 0xf0000) = bVar3;
    if ((~bVar5 & 0xf) != bVar3) {
      *(undefined1 *)((uint3)(extraout_r3_00 & 0x3fff) + 0xf0000) = 0xff;
    }
    _DAT_00c1ce = _DAT_00c360;
    _DAT_00c1d0 = _DAT_00c362;
    uVar4 = DAT_00fdf2;
    uVar9 = DAT_00fd0a;
    thunk_FUN_087f88();
    uVar4 = DAT_00fd0a;
    uVar7 = DAT_00fd0a;
    DAT_00fd0a = uVar7 & 0xffef | uVar9 & 0x10;
    uVar4 = DAT_00fdf2;
    uVar9 = DAT_00fd0a;
    thunk_FUN_087f88();
    uVar4 = DAT_00fd0a;
    uVar7 = DAT_00fd0a;
    DAT_00fd0a = uVar7 & 0xfbff | uVar9 & 0x400;
    uVar9 = DAT_00fd0a;
    thunk_FUN_087f88();
    uVar4 = DAT_00fd0a;
    uVar7 = DAT_00fd0a;
    DAT_00fd0a = uVar7 & 0xfffd | uVar9 & 2;
    uVar4 = DAT_00fdf2;
    uVar9 = DAT_00fd0a;
    thunk_FUN_087f88();
    uVar7 = DAT_00fd0a;
    DAT_00fd0a = uVar7 & 0xf7ff | uVar9 & 0x800;
    uVar9 = DAT_00fdf2;
    DAT_00fdf2 = uVar9 & 0xffdf;
    uVar9 = DAT_00fdf2;
    DAT_00fdf2 = uVar9 & 0xffbf;
    uVar9 = DAT_00fdf2;
    DAT_00fdf2 = uVar9 & 0xff7f;
    uVar9 = DAT_00fdf2;
    DAT_00fdf2 = uVar9 | 0x100;
    _DAT_00c356 = 0xc800;
    _DAT_00c1da = 0xc800;
    _DAT_00c384 = 0xca92;
    _DAT_00c1d8 = 0xca92;
    DAT_00c3a5 = DAT_00cac4;
    DAT_00c300 = DAT_00cac4;
    DAT_00cae0 = DAT_00c990;
    bVar5 = DAT_00c990 & 0xf;
    if (bVar5 == 0) {
      _DAT_00c14a = 0;
    }
    else {
      _DAT_00c14a = 10;
      while (bVar5 = bVar5 - 1, bVar5 != 0) {
        _DAT_00c14a = _DAT_00c14a * 2;
      }
      if (0xff < _DAT_00c14a) {
        _DAT_00c14a = 0xff;
      }
    }
    DAT_00cae1 = (undefined1)_DAT_00c14a;
    DAT_00c013 = 0;
    sVar10 = DAT_00f670;
    if ((sVar10 == 0) && (DAT_00c84f == -0x2f)) {
      DAT_00c013 = *(undefined1 *)(DAT_0f1002 + 0x17);
    }
    DAT_00c30a = DAT_00c013;
    uVar9 = DAT_00fdf2;
    DAT_00fdf2 = uVar9 & 0xfdff;
    _DAT_00c38e = _DAT_00c14a;
    func_0x002d12();
    sVar10 = FUN_087fa8();
    if (_DAT_00c8bc == sVar10) {
      DAT_00c5be = 0;
    }
    else {
      DAT_00c5be = 0xff;
    }
    DAT_00c5b1 = DAT_00c5be;
    DAT_00c5bf = 0;
    DAT_00c5b2 = 0;
    DAT_00c5c0 = 0;
    DAT_00c5b3 = 0;
    _DAT_00c5ba = _DAT_00c8be;
    _DAT_00c57c = _DAT_00c8be;
  }
  WDTCON = 0xfc00;
  __service_watchdog();
  sVar10 = DPP0;
  DPP2 = sVar10 + 2;
  _DAT_00c5b8 = 0xc892;
  _DAT_00c584 = 0xc892;
  return;
}


== 0936a0
func 0936a0 size bytes

/* WARNING: Control flow encountered bad instruction data */
/* WARNING: Removing unreachable block (ram,0x093dbe) */
/* WARNING: Removing unreachable block (ram,0x093e36) */
/* WARNING: Removing unreachable block (ram,0x093e34) */
/* WARNING: Removing unreachable block (ram,0x093e44) */
/* WARNING: Removing unreachable block (ram,0x093e42) */
/* WARNING: Removing unreachable block (ram,0x093e48) */
/* WARNING: Removing unreachable block (ram,0x093d5e) */
/* WARNING: Removing unreachable block (ram,0x0936bc) */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void task82_main(void)

{
  char cVar1;
  byte bVar2;
  short sVar3;
  ushort uVar4;
  byte bVar5;
  undefined1 *puVar6;
  undefined2 uVar7;
  ushort uVar8;
  undefined2 uVar9;
  char cVar10;
  ushort uVar11;
  byte bVar15;
  undefined1 *puVar12;
  undefined1 *puVar13;
  undefined1 uVar16;
  undefined1 *puVar14;
  short extraout_r1;
  ushort uVar17;
  short sVar18;
  short sVar19;
  
  uVar7 = CC11;
  CC11 = 0x70;
  _DAT_00dbe0 = CC11;
  uVar17 = PSW;
  uVar4 = PSW;
  PSW = uVar4 & 0xffbf | ((uVar17 & 0x800) >> 0xb) << 6;
  uVar17 = PSW;
  PSW = uVar17 & 0xf7ff;
  uVar7 = PSW;
  uVar17 = PSW;
  uVar4 = PSW;
  PSW = uVar4 & 0xf7ff | ((uVar17 & 0x40) >> 6) << 0xb;
  DAT_00f92a = (char)_DAT_00dfd4;
  DAT_00f92b = (char)(_DAT_00dfd4 >> 8);
  uVar11 = _DAT_00dfd4 & 0xfffb;
  uVar7 = PSW;
  *(undefined2 *)(uVar11 - 2) = uVar7;
  PSW = 0x6000;
  sVar18 = DAT_00f668;
  sVar19 = T6;
  sVar18 = sVar18 - sVar19;
  uVar17 = T6IC;
  if ((uVar17 & 0x80) != 0) {
    sVar18 = DAT_00f668;
  }
  uVar17 = PSW;
  PSW = uVar17 | 0x800;
  *(short *)(uVar11 - 4) = sVar18;
  uVar17 = DAT_00fd30;
  uVar17 = (uVar17 & 0x2000) >> 0xd;
  thunk_FUN_087f88();
  uVar7 = DAT_00fd30;
  uVar4 = DAT_00fd30;
  DAT_00fd30 = uVar4 & 0xdfff | uVar17 << 0xd;
  uVar4 = PSW;
  PSW = uVar4 & 0xf7ff;
  func_0x00066e();
  uVar16 = DAT_00fd30._1_1_;
  uVar4 = PSW;
  uVar4 = (uVar4 & 8) >> 3 ^ 1;
  sVar18 = CONCAT11((char)((uVar11 - 4 & 0xfffe | uVar17) + 2 >> 8),(char)(uVar4 << 1));
  if (uVar4 != 0) {
    uVar7 = PSW;
    *(undefined2 *)(sVar18 + -2) = uVar7;
    PSW = 0x6000;
    sVar19 = DAT_00f668;
    sVar3 = T6;
    sVar19 = sVar19 - sVar3;
    uVar17 = T6IC;
    if ((uVar17 & 0x80) != 0) {
      sVar19 = DAT_00f668;
    }
    uVar17 = PSW;
    PSW = uVar17 | 0x800;
    *(short *)(sVar18 + -4) = sVar19;
    DAT_00e15c = 0;
    uVar17 = PSW;
    PSW = uVar17 & 0xf7ff;
    func_0x00066e();
    goto LAB_093d3c;
  }
  DAT_00c5e2 = DAT_00c344;
  _DAT_00c5d4 = _DAT_00c024;
  uVar9 = _DAT_00c5d4;
  DAT_00c5cb = DAT_00c5aa;
  uVar7 = DAT_00f980;
  DAT_00f98e = uVar7;
  uVar7 = DAT_00f948;
  DAT_00f990 = uVar7;
  _DAT_00c5d2 = _DAT_00c536;
  DAT_00c5e1 = DAT_00c5a1;
  _DAT_00c5d6 = _DAT_00c16a;
  _DAT_00c5d8 = _DAT_00c07e;
  DAT_00c5d4 = (char)_DAT_00c024;
  _DAT_00c5d4 = uVar9;
  if ((_DAT_00dfc0 & 0x100) == 0) {
    DAT_00f92e = 0;
    bVar15 = (char)((ushort)*(undefined2 *)((ushort)DAT_00c5aa * 2 + DAT_0f1796 + 0x1c) >> 8) +
             *(char *)((uint3)(DAT_0f1796 + 0x19 & 0x3fff) + 0xf0000);
    bVar2 = *(byte *)((uint3)(DAT_0f1796 + 3 & 0x3fff) + 0xf0000);
    if (bVar2 <= bVar15) {
      bVar15 = bVar15 - bVar2;
    }
    cVar10 = DAT_00f92b;
    DAT_00ec72 = cVar10 - bVar15;
    cVar10 = DAT_00f92d;
    cVar1 = DAT_00f92d;
    if ((char)(DAT_00ec72 - cVar1) < '\0' == SBORROW1(DAT_00ec72,cVar10)) {
      DAT_00ec72 = DAT_00ec72 - bVar2;
    }
    DAT_00f92c = DAT_00ec72;
    puVar12 = (undefined1 *)CONCAT11(bVar15,DAT_00c344);
    if ((DAT_00c344 == '\0') &&
       (puVar12 = (undefined1 *)CONCAT11(bVar15,DAT_00c5d4), DAT_00c5d4 != '\0')) {
      sVar18 = DAT_00f98e;
      if (sVar18 != 1) {
        cVar10 = DAT_00f92c;
        sVar18 = 0;
        do {
          if ((*(char *)((uint3)(DAT_0f1796 + 0x36 & 0x3fff) + 0xf0000) <= cVar10) &&
             (cVar10 <= *(char *)((uint3)(DAT_0f1796 + 0x37 & 0x3fff) + 0xf0000))) {
            if (sVar18 == 0) {
              DAT_00c5dc = 0;
            }
            else {
              DAT_00c5dc = 7;
            }
            DAT_00c5dd = *(char *)((uint3)(DAT_0f1796 + 0x1a & 0x3fff) + 0xf0000);
            goto LAB_0938b8;
          }
          if ((*(char *)((uint3)(DAT_0f1796 + 0x2e & 0x3fff) + 0xf0000) <= cVar10) &&
             (cVar10 <= *(char *)((uint3)(DAT_0f1796 + 0x2f & 0x3fff) + 0xf0000))) {
            DAT_00c5dd = *(char *)((uint3)(DAT_0f1796 + 0x2d & 0x3fff) + 0xf0000);
LAB_093842:
            if (sVar18 == 0) {
              DAT_00c5dc = 0x80;
            }
            else {
              DAT_00c5dc = 0x87;
            }
            goto LAB_0938b8;
          }
          if ((*(char *)((uint3)(DAT_0f1796 + 0x31 & 0x3fff) + 0xf0000) <= cVar10) &&
             (cVar10 <= *(char *)((uint3)(DAT_0f1796 + 0x32 & 0x3fff) + 0xf0000))) {
            DAT_00c5dd = *(char *)((uint3)(DAT_0f1796 + 0x30 & 0x3fff) + 0xf0000);
            goto LAB_093842;
          }
          if ((*(char *)((uint3)(DAT_0f1796 + 0x34 & 0x3fff) + 0xf0000) <= cVar10) &&
             (cVar10 <= *(char *)((uint3)(DAT_0f1796 + 0x35 & 0x3fff) + 0xf0000))) {
            DAT_00c5dd = *(char *)((uint3)(DAT_0f1796 + 0x33 & 0x3fff) + 0xf0000);
            goto LAB_093842;
          }
          if (((*(byte *)((uint3)(DAT_0f1796 + 1 & 0x3fff) + 0xf0000) & 1) != 0) || (sVar18 != 0))
          goto LAB_0938a4;
          sVar18 = -1;
          bVar2 = *(byte *)((uint3)(DAT_0f1796 & 0x3fff) + 0xf0000) >> 1;
          if ((*(char *)((uint3)(DAT_0f1000 + 1U & 0x3fff) + 0xf0000) != '\x05') ||
             (*(char *)((uint3)(DAT_0f161e + 2U & 0x3fff) + 0xf0000) != '\x01')) {
            bVar2 = -bVar2;
          }
          cVar10 = cVar10 + bVar2;
          DAT_00f92c = cVar10;
          DAT_00ec72 = cVar10;
        } while( true );
      }
      goto LAB_0938c8;
    }
    uVar7 = PSW;
    *(undefined2 *)(puVar12 + -2) = uVar7;
    PSW = 0x6000;
    sVar18 = DAT_00f668;
    sVar19 = T6;
    sVar18 = sVar18 - sVar19;
    uVar17 = T6IC;
    if ((uVar17 & 0x80) != 0) {
      sVar18 = DAT_00f668;
    }
    uVar17 = PSW;
    PSW = uVar17 | 0x800;
    *(short *)(puVar12 + -4) = sVar18;
    DAT_00e15c = 0;
    uVar17 = PSW;
    PSW = uVar17 & 0xf7ff;
    func_0x00066e();
    goto LAB_093bc2;
  }
  uVar16 = (undefined1)((_DAT_00dfc0 & 0x100) >> 8);
  puVar14 = (undefined1 *)CONCAT11(uVar16,DAT_00c344);
  if (((DAT_00c344 == '\0') &&
      (puVar14 = (undefined1 *)CONCAT11(uVar16,DAT_00c5d4), DAT_00c5d4 != '\0')) &&
     (puVar14 = *(undefined1 **)((uint3)(DAT_0f1796 + 0x38 & 0x3fff) + 0xf0000),
     puVar14 <= _DAT_00c536)) {
    uVar7 = PSW;
    *(undefined2 *)(((ushort)puVar14 | 4) - 2) = uVar7;
    PSW = 0x6000;
    sVar18 = DAT_00f668;
    sVar19 = T6;
    sVar18 = sVar18 - sVar19;
    uVar17 = T6IC;
    if ((uVar17 & 0x80) != 0) {
      sVar18 = DAT_00f668;
    }
    uVar17 = PSW;
    PSW = uVar17 | 0x800;
    *(short *)(((ushort)puVar14 | 4) - 4) = sVar18;
    uVar17 = DAT_00fd00;
    thunk_FUN_087f88();
    uVar7 = DAT_00fd00;
    uVar4 = DAT_00fd00;
    DAT_00fd00 = uVar4 & 0xbfff | uVar17 & 0x4000;
    uVar17 = PSW;
    PSW = uVar17 & 0xf7ff;
    func_0x00066e();
  }
  else {
    uVar7 = PSW;
    *(undefined2 *)(puVar14 + -2) = uVar7;
    PSW = 0x6000;
    sVar18 = DAT_00f668;
    sVar19 = T6;
    sVar18 = sVar18 - sVar19;
    uVar17 = T6IC;
    if ((uVar17 & 0x80) != 0) {
      sVar18 = DAT_00f668;
    }
    uVar17 = PSW;
    PSW = uVar17 | 0x800;
    *(short *)(puVar14 + -4) = sVar18;
    DAT_00e15c = 0;
    uVar17 = PSW;
    PSW = uVar17 & 0xf7ff;
    func_0x00066e();
  }
  bVar2 = DAT_00f92e;
  if (bVar2 <= *(byte *)((uint3)(DAT_0f1796 + 0x52 & 0x3fff) + 0xf0000)) {
    uVar17 = CC30IC;
    CC30IC = uVar17 | 0x40;
    cVar10 = DAT_00f92e;
    DAT_00f92e = cVar10 + '\x01';
    DAT_00c5e1 = *(char *)((uint3)(DAT_0f1796 + 1 & 0x3fff) + 0xf0000) + 1;
  }
  goto LAB_093d08;
LAB_0938a4:
  DAT_00c5dd = *(char *)((uint3)(DAT_0f1796 + 1 & 0x3fff) + 0xf0000) + '\x01';
  DAT_00c5dc = 0xff;
LAB_0938b8:
  DAT_00c59b = DAT_00c5dc;
  DAT_00c59c = DAT_00c5dd;
LAB_0938c8:
  cVar10 = DAT_00f928;
  if ((cVar10 == '\0') || (sVar18 = DAT_00f98e, sVar18 != 1)) {
    DAT_00c5df = DAT_00c59f;
    DAT_00c5e0 = DAT_00c5a0;
    sVar18 = DAT_00f934;
    DAT_00f934 = sVar18 + 1;
    sVar18 = DAT_00f98e;
    if (sVar18 == 1) {
      uVar17 = DAT_00fd5c;
      DAT_00fd5c = uVar17 & 0xfff7;
      cVar10 = DAT_00f92c;
      if ((cVar10 < *(char *)((uint3)(DAT_0f1796 + 0x36 & 0x3fff) + 0xf0000)) ||
         (*(char *)((uint3)(DAT_0f1796 + 0x37 & 0x3fff) + 0xf0000) < cVar10)) {
        if (*(byte *)((uint3)(DAT_0f1796 + 0x2d & 0x3fff) + 0xf0000) == DAT_00c5aa) {
          uVar17 = DAT_0f1796 + 0x2d;
        }
        else if (*(byte *)((uint3)(DAT_0f1796 + 0x30 & 0x3fff) + 0xf0000) == DAT_00c5aa) {
          uVar17 = DAT_0f1796 + 0x30;
        }
        else if (*(byte *)((uint3)(DAT_0f1796 + 0x33 & 0x3fff) + 0xf0000) == DAT_00c5aa) {
          uVar17 = DAT_0f1796 + 0x33;
        }
        else {
          sVar18 = DAT_00f930;
          DAT_00f930 = sVar18 + 1;
          uVar17 = DAT_00fd5c;
          DAT_00fd5c = uVar17 | 8;
          uVar17 = DAT_0f1796;
        }
        uVar4 = DAT_00fd5c;
        if ((uVar4 & 8) == 0) {
          if ((cVar10 < *(char *)((uint3)(uVar17 + 1 & 0x3fff) + 0xf0000)) ||
             (*(char *)((uint3)(uVar17 + 2 & 0x3fff) + 0xf0000) < cVar10)) {
            sVar18 = DAT_00f930;
            DAT_00f930 = sVar18 + 1;
          }
          else {
            cVar10 = DAT_00fcd3;
            DAT_00fcd3 = cVar10 + '\x01';
          }
        }
      }
      else {
        DAT_00fcd2 = 1;
      }
    }
    sVar19 = DAT_00f98e;
    sVar18 = DAT_00f932;
    if (sVar19 != sVar18) {
      DAT_00f932 = sVar19;
      DAT_00c5e0 = '\x01';
      DAT_00fcd3 = 0;
      DAT_00fcd2 = 0;
      DAT_00f928 = 0;
      DAT_00f934 = 0;
      DAT_00f930 = 0;
      DAT_00c5e1 = *(char *)((uint3)(DAT_0f1796 + 1 & 0x3fff) + 0xf0000) + 1;
    }
    if ((DAT_00c5e0 != '\0') && (DAT_00c59f != '\0')) {
      DAT_00fcd2 = 0;
      DAT_00f928 = 0;
      DAT_00c5df = '\0';
      DAT_00c5e0 = '\0';
      DAT_00fcd3 = 0;
      DAT_00f930 = 0;
      DAT_00f934 = 0;
    }
    _DAT_00ec68 = DAT_00f934;
    DAT_00ec6e = DAT_00fcd2;
    DAT_00ec6a = DAT_00fcd3;
    _DAT_00ec64 = DAT_00f930;
    if ((DAT_00c5e0 == '\0') && (DAT_00c5df != '\0')) {
      cVar10 = DAT_00fcd4;
      DAT_00fcd4 = cVar10 + '\x01';
      DAT_00ec6c = DAT_00fcd4;
      sVar18 = DAT_00f98e;
      if (sVar18 == 1) {
        bVar2 = DAT_00fcd3;
        if (((bVar2 < 2) || (cVar10 = DAT_00fcd2, cVar10 == '\0')) ||
           (uVar17 = DAT_00f930, *(ushort *)((uint3)(DAT_0f1796 + 0x3e & 0x3fff) + 0xf0000) < uVar17
           )) {
          DAT_00f928 = 0;
          DAT_00c5de = 0xff;
          DAT_00c5e1 = *(char *)((uint3)(DAT_0f1796 + 1 & 0x3fff) + 0xf0000) + 1;
        }
        else {
          DAT_00f928 = 1;
          DAT_00c5de = 0;
          DAT_00fcd4 = 0;
          DAT_00c5e0 = '\x01';
        }
        DAT_00c5a2 = DAT_00c5de;
        DAT_00fcd3 = 0;
        DAT_00f930 = 0;
        DAT_00fcd2 = 0;
      }
      _DAT_00ec64 = DAT_00f930;
      DAT_00ec70 = DAT_00f928;
      DAT_00ec6a = DAT_00fcd3;
      DAT_00ec6e = DAT_00fcd2;
      bVar2 = *(byte *)((uint3)(DAT_0f1796 + 2 & 0x3fff) + 0xf0000);
      bVar15 = DAT_00fcd4;
      bVar5 = DAT_00fcd4;
      if (bVar2 == bVar5 || bVar2 < bVar15) {
        puVar13 = (undefined1 *)(ushort)*(byte *)((uint3)(DAT_0f1796 + 0x16 & 0x3fff) + 0xf0000);
        puVar14 = (undefined1 *)DAT_00f934;
        puVar6 = (undefined1 *)DAT_00f934;
        if ((puVar13 == puVar6 || puVar13 < puVar14) &&
           (puVar14 = (undefined1 *)DAT_00f934,
           puVar14 <= (undefined1 *)(ushort)*(byte *)((uint3)(DAT_0f1796 + 0x12 & 0x3fff) + 0xf0000)
           )) {
          uVar17 = DAT_00fd30;
          thunk_FUN_087f88();
          uVar4 = DAT_00fd30;
          DAT_00fd30 = uVar4 & 0x7fff | uVar17 & 0x8000;
        }
        else {
          uVar17 = DAT_00fd30;
          thunk_FUN_087f88();
          uVar4 = DAT_00fd30;
          DAT_00fd30 = uVar4 & 0xbfff | uVar17 & 0x4000;
        }
      }
      DAT_00f934 = 0;
      _DAT_00ec68 = DAT_00f934;
    }
    DAT_00c5a0 = DAT_00c5e0;
  }
  DAT_00c5df = 0;
  DAT_00c59f = '\0';
  puVar14 = (undefined1 *)DAT_00f990;
  if ((puVar14 == (undefined1 *)0x0) &&
     (puVar14 = *(undefined1 **)((uint3)(DAT_0f1796 + 0x38 & 0x3fff) + 0xf0000),
     puVar14 <= _DAT_00c5d2)) {
    uVar7 = PSW;
    *(undefined2 *)(((ushort)puVar14 | 4) - 2) = uVar7;
    PSW = 0x6000;
    sVar18 = DAT_00f668;
    sVar19 = T6;
    sVar18 = sVar18 - sVar19;
    uVar17 = T6IC;
    if ((uVar17 & 0x80) != 0) {
      sVar18 = DAT_00f668;
    }
    uVar17 = PSW;
    PSW = uVar17 | 0x800;
    *(short *)(((ushort)puVar14 | 4) - 4) = sVar18;
    uVar17 = DAT_00fd00;
    thunk_FUN_087f88();
    uVar7 = DAT_00fd00;
    uVar4 = DAT_00fd00;
    DAT_00fd00 = uVar4 & 0xbfff | uVar17 & 0x4000;
    uVar17 = PSW;
    PSW = uVar17 & 0xf7ff;
    func_0x00066e();
  }
  else {
    uVar7 = PSW;
    *(undefined2 *)(puVar14 + -2) = uVar7;
    PSW = 0x6000;
    sVar18 = DAT_00f668;
    sVar19 = T6;
    sVar18 = sVar18 - sVar19;
    uVar17 = T6IC;
    if ((uVar17 & 0x80) != 0) {
      sVar18 = DAT_00f668;
    }
    uVar17 = PSW;
    PSW = uVar17 | 0x800;
    *(short *)(puVar14 + -4) = sVar18;
    DAT_00e15c = 0;
    uVar17 = PSW;
    PSW = uVar17 & 0xf7ff;
    func_0x00066e();
  }
LAB_093bc2:
  cVar10 = DAT_00f92c;
  bVar2 = *(byte *)((uint3)(DAT_0f1796 + 0x36 & 0x3fff) + 0xf0000);
  if ((cVar10 < (char)bVar2) ||
     (cVar1 = *(char *)((uint3)(DAT_0f1796 + 0x37 & 0x3fff) + 0xf0000), cVar1 < cVar10)) {
    if ((*(char *)((uint3)(DAT_0f1796 + 0x31 & 0x3fff) + 0xf0000) <= cVar10) &&
       (cVar10 <= *(char *)((uint3)(DAT_0f1796 + 0x32 & 0x3fff) + 0xf0000))) {
      DAT_00c5e1 = DAT_00c5cb;
    }
  }
  else {
    if (DAT_00c5cb != DAT_00c5e1) {
      uVar17 = CC30IC;
      CC30IC = uVar17 | 0x40;
      DAT_00c5e1 = DAT_00c5cb;
    }
    uVar16 = DAT_00f92a;
    _DAT_00d92c = CONCAT11(cVar10,uVar16) -
                  ((ushort)bVar2 * 0x100 + (ushort)(byte)((cVar1 + '\x01') - bVar2) * 0x80);
    DAT_00f920 = _DAT_00d92c;
    uVar17 = DAT_00f990;
    if ((((uVar17 < *(ushort *)((uint3)(DAT_0f1796 + 0x7e & 0x3fff) + 0xf0000)) &&
         (*(ushort *)((uint3)(DAT_0f1796 + 0x7c & 0x3fff) + 0xf0000) < uVar17)) &&
        (*(short *)((uint3)(DAT_0f1796 + 0x76 & 0x3fff) + 0xf0000) < _DAT_00c5d6)) &&
       ((*(ushort *)((uint3)(DAT_0f1796 + 0x78 & 0x3fff) + 0xf0000) < _DAT_00c5d8 &&
        (_DAT_00c5d8 < *(ushort *)((uint3)(DAT_0f1796 + 0x7a & 0x3fff) + 0xf0000))))) {
      uVar17 = DAT_00fd5c;
      DAT_00fd5c = uVar17 | 0x10;
    }
  }
LAB_093d08:
  DAT_00c5a1 = DAT_00c5e1;
LAB_093d3c:
  uVar8 = CC30;
  uVar7 = PSW;
  uVar17 = PSW;
  uVar4 = PSW;
  PSW = uVar4 & 0xffbf | ((uVar17 & 0x800) >> 0xb) << 6;
  uVar17 = PSW;
  PSW = uVar17 & 0xf7ff;
  FUN_0908d6();
  uVar17 = PSW;
  uVar4 = PSW;
  PSW = uVar4 & 0xf7ff | ((uVar17 & 0x40) >> 6) << 0xb;
  uVar7 = DAT_00fd5c;
  uVar4 = DAT_00f922;
  uVar17 = uVar8 - uVar4;
  sVar3 = extraout_r1 - (ushort)(uVar8 < uVar4);
  uVar4 = DAT_00f924;
  sVar19 = DAT_00f926;
  sVar18 = uVar4 + uVar17;
  sVar19 = sVar19 + sVar3 + (ushort)CARRY2(uVar4,uVar17);
  if (sVar19 < 0) {
    sVar19 = 0x7fff;
    sVar18 = -1;
  }
  DAT_00f926 = sVar19;
  DAT_00f924 = sVar18;
  uVar4 = DAT_00fd5c;
  if ((uVar4 & 0x20) == 0) {
    uVar4 = DAT_00fccc;
    sVar18 = DAT_00fcce;
    sVar18 = sVar18 + sVar3 + (ushort)CARRY2(uVar4,uVar17);
    DAT_00fccc = uVar4 + uVar17;
    DAT_00fcce = sVar18;
    if (sVar18 == 0) {
      DAT_00fcc8 = uVar4 + uVar17 >> 1;
    }
    else {
      uVar17 = DAT_00fd5c;
      DAT_00fd5c = uVar17 | 0x20;
      uVar7 = DAT_00fcd0;
      DAT_00fcc8 = uVar7;
    }
  }
  uVar7 = DAT_00fd5c;
  DAT_00f922 = uVar8;
  _DAT_00c5cc = 0;
  uVar16 = 0;
  _DAT_00c53c = 0;
  uVar17 = DAT_00fd5c;
  if ((uVar17 & 4) == 0) {
    cVar10 = DAT_00f929;
    DAT_00f929 = cVar10 + '\x01';
    bVar2 = *(byte *)((uint3)(DAT_0f1796 + 0x3c & 0x3fff) + 0xf0000);
    uVar16 = 0;
    bVar15 = DAT_00f929;
    bVar5 = DAT_00f929;
    if (bVar2 == bVar5 || bVar2 < bVar15) {
      _DAT_00c5ce = DAT_00f924;
      _DAT_00c5d0 = DAT_00f926;
      uVar17 = PSW;
      PSW = uVar17 & 0xf7ff;
      uRam00c538 = DAT_0f05ce;
      uVar16 = 0xc5;
      uRam00c53a = DAT_0f05d0;
      uVar17 = PSW;
      PSW = uVar17 | 0x800;
      DAT_00f924 = 0;
      DAT_00f926 = 0;
      DAT_00f929 = 0;
      _DAT_00ec74 = _DAT_00c5ce;
      _DAT_00ec76 = _DAT_00c5d0;
    }
  }
  uVar17 = DAT_00fd5c;
  DAT_00fd5c = uVar17 & 0xfffb;
  DAT_00ec66 = DAT_00f929;
  CC11 = *(undefined2 *)CONCAT11(uVar16,DAT_00ec66);
  uVar7 = CC11;
  uVar7 = CC11;
  uVar7 = CC11;
  _DAT_00dbe0 = CC11;
  uVar17 = PSW;
  PSW = uVar17 & 0xf7ff;
                    /* WARNING: Bad instruction - Truncating control flow here */
  halt_baddata();
}


== 0919c0
func 0919c0 size bytes

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void task82_init(void)

{
  ushort uVar1;
  undefined2 uVar2;
  short sVar3;
  byte in_PSW;
  
  if (!(bool)(in_PSW & 1)) {
    WDTCON = 0xe000;
    __service_watchdog();
    DAT_00fcc0 = 0;
    DAT_00fcc2 = 0;
    DAT_00fcc4 = 0;
    _DAT_00c5da = _DAT_00c57c;
    DAT_00fcc6 = _DAT_00c57c;
    DAT_00fcc8 = 0;
    DAT_00fccc = 0;
    DAT_00fcce = 0;
    DAT_00fcca = 0;
    DAT_00fcd0 = 32000;
    uVar1 = DAT_00fd5c;
    DAT_00fd5c = uVar1 & 0xffef;
    uVar1 = DAT_00fd5c;
    DAT_00fd5c = uVar1 & 0xffdf;
  }
  WDTCON = 0xe000;
  __service_watchdog();
  uVar1 = P7;
  P7 = uVar1 & 0xffbf;
  uVar1 = DP7;
  DP7 = uVar1 & 0xffbf;
  uVar1 = CCM7;
  CCM7 = uVar1 & 0xf0ff | 0x200;
  CC30IC = 0x50;
  uVar1 = CC30IC;
  CC30IC = uVar1 & 0xff7f;
  DAT_00f924 = 0;
  DAT_00f926 = 0;
  DAT_00f930 = 0;
  _DAT_00ec64 = 0;
  DAT_00f932 = 0;
  DAT_00f929 = 0;
  DAT_00ec66 = 0;
  DAT_00f934 = 0;
  _DAT_00ec68 = 0;
  DAT_00fcd3 = 0;
  DAT_00ec6a = 0;
  DAT_00fcd4 = 0;
  DAT_00ec6c = 0;
  _DAT_00c5cc = 0;
  _DAT_00c5ce = 0xffff;
  _DAT_00c5d0 = 0x7fff;
  DAT_00fcd2 = 0;
  DAT_00ec6e = 0;
  DAT_00f928 = 0;
  DAT_00ec70 = 0;
  DAT_00c5e1 = *(char *)((uint3)(DAT_0f1796 + 1 & 0x3fff) + 0xf0000) + '\x01';
  DAT_00c5dd = DAT_00c5e1;
  DAT_00f92d = *(char *)((uint3)(DAT_0f1796 + 1 & 0x3fff) + 0xf0000) *
               *(char *)((uint3)(DAT_0f1796 & 0x3fff) + 0xf0000);
  DAT_00c5e0 = 1;
  uVar1 = DAT_00fd5c;
  DAT_00fd5c = uVar1 | 4;
  DAT_00c5dc = 0xff;
  _DAT_00d92c = 0xffff;
  _DAT_00eb78 = 0;
  DAT_00f92c = 0;
  DAT_00ec72 = 0;
  DAT_00f92e = 0;
  DAT_00c5a0 = 1;
  _DAT_00c53c = 0;
  uRam00c538 = DAT_0f05ce;
  uRam00c53a = DAT_0f05d0;
  DAT_00c59b = 0xff;
  DAT_00c59c = DAT_00c5e1;
  DAT_00c5a1 = DAT_00c5e1;
  uVar2 = DPP0;
  DPP2 = uVar2;
  sVar3 = DPP2;
  DPP2 = sVar3 + 2;
  return;
}


== 090a92
func 090a92 size bytes

/* WARNING: Control flow encountered bad instruction data */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void task16_main(void)

{
  undefined2 uVar1;
  ushort uVar2;
  short sVar3;
  ushort uVar4;
  
  uVar1 = CC11;
  CC11 = 0x23;
  _DAT_00dbe0 = CC11;
  uVar1 = DAT_00f980;
  DAT_00f962 = uVar1;
  uVar1 = DAT_00f948;
  DAT_00f960 = uVar1;
  _DAT_00c3a8 = _DAT_00c53c;
  DAT_00c3b6 = DAT_00c59e;
  DAT_00c3b9 = DAT_00c5ac;
  uVar2 = DAT_00fd30;
  if ((uVar2 & 0x2000) != 0) {
    FUN_090934();
  }
  if ((DAT_00c3b9 != '\x04') && (uVar2 = DAT_00fd00, (uVar2 & 0x4000) != 0)) {
    FUN_0909a2();
    _DAT_00ec2c = 0;
    DAT_00f960 = 0;
    uVar1 = DAT_00f960;
    DAT_00f948 = uVar1;
  }
  uVar1 = DAT_00f960;
  uVar1 = DAT_00f960;
  uVar2 = DAT_00fd00;
  thunk_FUN_087f88();
  uVar4 = DAT_00fd00;
  DAT_00fd00 = uVar4 & 0xfdff | uVar2 & 0x200;
  uVar2 = PSW;
  uVar4 = PSW;
  PSW = uVar4 & 0xffbf | ((uVar2 & 0x800) >> 0xb) << 6;
  uVar2 = PSW;
  PSW = uVar2 & 0xf7ff;
  uVar2 = T7IC;
  if ((uVar2 & 0x80) != 0) {
    uVar2 = T7IC;
    T7IC = uVar2 & 0xff7f;
    uVar2 = DAT_00fd52;
    if ((uVar2 & 8) != 0) {
      _DAT_00d2e0 = _DAT_00d2e0 + 1;
    }
    uVar2 = DAT_00fd52;
    if ((uVar2 & 0x10) != 0) {
      _DAT_00d2e2 = _DAT_00d2e2 + 1;
    }
  }
  uVar2 = DAT_00fd52;
  DAT_00fd52 = uVar2 | 8;
  uVar2 = DAT_00fd52;
  DAT_00fd52 = uVar2 | 0x10;
  uVar2 = PSW;
  uVar4 = PSW;
  PSW = uVar4 & 0xf7ff | ((uVar2 & 0x40) >> 6) << 0xb;
  uVar2 = PSW;
  uVar4 = PSW;
  PSW = uVar4 & 0xffbf | ((uVar2 & 0x800) >> 0xb) << 6;
  uVar2 = PSW;
  PSW = uVar2 & 0xf7ff;
  if (_DAT_00c3a8 < *(ushort *)((uint3)(DAT_0f1796 + 0x3aU & 0x3fff) + 0xf0000)) {
    _DAT_00c3a8 = _DAT_00c3a8 + 1;
  }
  else {
    FUN_090934();
  }
  _DAT_00c53c = _DAT_00c3a8;
  uVar2 = PSW;
  uVar4 = PSW;
  PSW = uVar4 & 0xf7ff | ((uVar2 & 0x40) >> 6) << 0xb;
  uVar2 = PSW;
  uVar4 = PSW;
  PSW = uVar4 & 0xffbf | ((uVar2 & 0x800) >> 0xb) << 6;
  uVar2 = PSW;
  PSW = uVar2 & 0xf7ff;
  if (DAT_00c3b6 < *(byte *)((uint3)(DAT_0f1796 + 0x17U & 0x3fff) + 0xf0000)) {
    DAT_00c3b6 = DAT_00c3b6 + 1;
  }
  else if (DAT_00c3b9 != '\x04') {
    FUN_0909a2();
    _DAT_00ec2c = 0;
    DAT_00f960 = 0;
    uVar1 = DAT_00f960;
    DAT_00f948 = uVar1;
  }
  DAT_00c59e = DAT_00c3b6;
  uVar1 = PSW;
  uVar2 = PSW;
  uVar4 = PSW;
  PSW = uVar4 & 0xf7ff | ((uVar2 & 0x40) >> 6) << 0xb;
  _DAT_00c3ae = _DAT_00c536;
  uVar2 = PSW;
  PSW = uVar2 & 0xf7ff;
  _DAT_00c3aa = DAT_0f0538;
  _DAT_00c3ac = DAT_0f053a;
  uVar2 = PSW;
  PSW = uVar2 | 0x800;
  uVar1 = *(undefined2 *)((uint3)(DAT_0f1792 + 0xeU & 0x3fff) + 0xf0000);
  FUN_0901ae();
  _DAT_00c3ae = uVar1;
  _DAT_00c536 = uVar1;
  sVar3 = DAT_00f962;
  if (((sVar3 == 1) ||
      (_DAT_00c3b4 = _DAT_00c53e,
      _DAT_00c53e < *(short *)((uint3)(DAT_0f1796 + 0x28U & 0x3fff) + 0xf0000))) ||
     (*(short *)((uint3)(DAT_0f1796 + 0x2aU & 0x3fff) + 0xf0000) < _DAT_00c53e)) {
    DAT_00c3bb = '\0';
  }
  else {
    DAT_00c3bb = -1;
  }
  DAT_00c59d = DAT_00c3bb;
  CC11 = *(undefined2 *)(short)DAT_00c3bb;
  uVar1 = CC11;
  uVar1 = CC11;
  uVar1 = CC11;
  _DAT_00dbe0 = CC11;
  uVar2 = PSW;
  PSW = uVar2 & 0xf7ff;
                    /* WARNING: Bad instruction - Truncating control flow here */
  halt_baddata();
}


== 090d6c
func 090d6c size bytes

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_090d6c(void)

{
  undefined2 uVar1;
  ushort uVar2;
  undefined2 *puVar3;
  
  PDCR = 1;
  ADDRSEL4 = 0xc1;
  BUSCON4 = 0x49f;
  uVar1 = DPP0;
  Ram00ffff = uVar1;
  DPP0 = 0x3c;
  uVar1 = DPP1;
  DAT_00fffd = uVar1;
  DPP1 = 0x3d;
  uVar1 = DPP2;
  Ram00fffb = uVar1;
  DPP2 = 0x3e;
  puVar3 = (undefined2 *)(DAT_0f161c & 0xfffe);
  uVar2 = P2;
  P2 = uVar2 & 0x8f58 | puVar3[5] & 0x30a0;
  uVar2 = DP2;
  DP2 = uVar2 & 0xff58 | 0xa7;
  uVar2 = DP2;
  DP2 = uVar2 & 0x8fff | 0x7000;
  uVar2 = P3;
  P3 = uVar2 & 0x7dfe | puVar3[6] & 0x200 | 0x8000;
  uVar2 = DP3;
  DP3 = uVar2 & 0xfffe | 1;
  uVar2 = DP3;
  DP3 = uVar2 & 0x7dff | 0x8200;
  uVar2 = P7;
  P7 = uVar2 & 0x50 | *(byte *)(puVar3 + 7) & 0x8f;
  uVar2 = DP7;
  DP7 = uVar2 & 0xff50 | 0xaf;
  uVar2 = P8;
  P8 = uVar2 & 0xf8 | *(byte *)((short)puVar3 + 0xf) & 7;
  uVar2 = DP8;
  DP8 = uVar2 & 0xfff8 | 7;
  DPP2 = *puVar3;
  uVar1 = DPP2;
  uVar1 = DPP2;
  uVar1 = DPP2;
  DPP1 = puVar3[1];
  uVar1 = DPP1;
  uVar1 = DPP1;
  uVar1 = DPP1;
  DPP0 = puVar3[2];
  uVar1 = DPP0;
  uVar1 = DPP0;
  uVar1 = DPP0;
  _DAT_00df72 = _DAT_00df72 & 0xf8df;
  _DAT_00df78 = 0x720;
  _DAT_00df74 = _DAT_00df74 | 0x38;
  _DAT_00df76 = 0x38;
  DAT_00df7b = DAT_00df7b & 0x7f | 0xf;
  DAT_00df52 = 0x8f;
  return;
}


== 090934
func 090934 size bytes

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_090934(void)

{
  ushort uVar1;
  
  _DAT_00c3ae = 0;
  _DAT_00c536 = 0;
  _DAT_00c3a8 = 0;
  _DAT_00c53c = 0;
  _DAT_00c3aa = 0xffff;
  _DAT_00c3ac = 0x7fff;
  uVar1 = PSW;
  PSW = uVar1 & 0xf7ff;
  uRam00c538 = DAT_0f03aa;
  uRam00c53a = DAT_0f03ac;
  uVar1 = PSW;
  PSW = uVar1 | 0x800;
  DAT_00c3b8 = 0xff;
  DAT_00c59b = 0xff;
  DAT_00c3bc = 1;
  DAT_00c5a0 = 1;
  DAT_00c3bd = *(char *)((uint3)(DAT_0f1796 + 1U & 0x3fff) + 0xf0000) + '\x01';
  DAT_00c5a1 = DAT_00c3bd;
  return;
}


== 0909a2
func 0909a2 size bytes

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_0909a2(void)

{
  ushort uVar1;
  undefined2 uVar2;
  
  _DAT_00dfb6 = *(undefined2 *)((uint3)(DAT_0f1796 + 10U & 0x3fff) + 0xf0000);
  _DAT_00dfb4 = *(undefined2 *)((uint3)(DAT_0f1796 + 0xeU & 0x3fff) + 0xf0000);
  _DAT_00dfb2 = *(undefined2 *)((uint3)(DAT_0f1796 + 8U & 0x3fff) + 0xf0000);
  _DAT_00dfb0 = *(undefined2 *)((uint3)(DAT_0f1796 + 0xcU & 0x3fff) + 0xf0000);
  DAT_00dfc4 = *(undefined1 *)((uint3)(DAT_0f1796 + 5U & 0x3fff) + 0xf0000);
  DAT_00dfca = *(undefined1 *)((uint3)(DAT_0f1796 + 3U & 0x3fff) + 0xf0000);
  uVar2 = PSW;
  uVar1 = PSW;
  PSW = uVar1 & 0xffbf | ((DAT_00dfc0 & 0x10) >> 4) << 6;
  uVar2 = PSW;
  uVar1 = PSW;
  DAT_00dfc0 = (byte)(((uVar1 & 0x40) >> 6) << 4) | 1;
  DAT_00dfc6 = *(undefined1 *)((uint3)(DAT_0f1796 + 0x54U & 0x3fff) + 0xf0000);
  DAT_00c3b7 = 0;
  DAT_00c5a3 = 0;
  DAT_00c3b6 = 0;
  DAT_00c59e = 0;
  _DAT_00c3b0 = 0xffff;
  _DAT_00c3b2 = 0x7f;
  uVar1 = PSW;
  PSW = uVar1 & 0xf7ff;
  uRam00c56e = DAT_0f03b0;
  uRam00c570 = DAT_0f03b2;
  uVar1 = PSW;
  PSW = uVar1 | 0x800;
  DAT_00f962 = 0;
  _DAT_00d92e = 0;
  uVar2 = DAT_00f962;
  DAT_00f980 = uVar2;
  DAT_00c3bc = 1;
  DAT_00c5a0 = 1;
  DAT_00c3b9 = 4;
  DAT_00c5ac = 4;
  DAT_00c3ba = *(char *)((uint3)(DAT_0f1796 + 1U & 0x3fff) + 0xf0000);
  DAT_00c3bd = DAT_00c3ba + '\x01';
  DAT_00c5a1 = DAT_00c3ba + '\x01';
  DAT_00c5aa = DAT_00c3ba;
  DAT_00c3bb = 0;
  DAT_00c59d = 0;
  uVar1 = CC20IC;
  CC20IC = uVar1 & 0xff7f;
  return;
}


