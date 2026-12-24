== 091002
func 091002 size bytes

/* WARNING: Control flow encountered bad instruction data */
/* WARNING: This function may have set the stack pointer */
/* WARNING: Removing unreachable block (ram,0x09129e) */
/* WARNING: Removing unreachable block (ram,0x0912ae) */
/* WARNING: Removing unreachable block (ram,0x0912a6) */
/* WARNING: Removing unreachable block (ram,0x0912b8) */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void boot_entry(void)

{
  bool bVar1;
  undefined1 uVar2;
  short sVar3;
  short *psVar4;
  short *psVar5;
  short *psVar6;
  short *psVar7;
  short *psVar8;
  short *psVar9;
  short *psVar10;
  short *psVar11;
  short *psVar12;
  short *psVar13;
  short *psVar14;
  short *psVar15;
  short *psVar16;
  short *psVar17;
  undefined2 *puVar18;
  byte bVar21;
  undefined1 *puVar19;
  short sVar20;
  ushort extraout_r1;
  short sVar22;
  ushort uVar23;
  ushort extraout_r1_00;
  short extraout_r1_01;
  short extraout_r2;
  ushort uVar24;
  undefined1 extraout_RL3;
  ushort extraout_r3;
  undefined2 extraout_r3_00;
  undefined2 uVar25;
  undefined2 uVar26;
  ushort unaff_CP;
  ushort extraout_PSW;
  ushort uVar27;
  
  uVar27 = SYSCON;
  SYSCON = uVar27 | 0x100;
  FUN_090d6c();
  BUSCON4 = 0x4ae;
  DAT_00dfc0 = 4;
  func_0x00278e();
  _DAT_00dff2 = extraout_r2;
  if (extraout_r2 == 2) {
    _DAT_00dff2 = 0x782;
    func_0x002a1e();
  }
  DAT_00dfc0 = 0;
  _DAT_0000f9 = DPP0;
  DPP0 = 0x24;
  FUN_0900e6();
  FUN_00fdc0();
  DPP0 = _DAT_0000f9;
  uVar26 = DPP0;
  uVar26 = DPP0;
  uVar26 = DPP0;
  BUSCON4 = 0x49f;
  DPP2 = 0x24;
  func_0x001584();
  if (-(ushort)(extraout_r1 < DAT_09000c) != DAT_09000e || extraout_r1 != DAT_09000c) {
    uVar27 = unaff_CP + 6;
    *(undefined1 *)(uint3)(uVar27 & 0x3fff) = 0;
    do {
      uVar24 = unaff_CP & 0x3fff;
      unaff_CP = unaff_CP + 1;
      uVar23 = S0TIC;
      S0TIC = uVar23 & 0xff7f;
      S0TBUF._0_1_ = *(byte *)(uint3)uVar24;
      *(byte *)(uint3)(uVar27 & 0x3fff) = *(byte *)(uint3)(uVar27 & 0x3fff) ^ *(byte *)(uint3)uVar24
      ;
      do {
        uVar24 = S0TIC;
      } while ((uVar24 & 0x80) == 0);
    } while (unaff_CP <= uVar27);
    do {
      __service_watchdog();
      uVar27 = PSW;
      PSW = uVar27 & 0xf7ff;
      uVar27 = SYSCON;
      SYSCON = uVar27 & 0xfeff;
      DP8._0_1_ = 0;
      DP7._0_1_ = 0;
      DP6._0_1_ = 0;
      DP3 = 0;
      DP2 = 0;
      BUSCON1 = 0;
      BUSCON2 = 0;
      BUSCON3 = 0;
    } while( true );
  }
  DPP0 = 0x3c;
  DPP1 = 0x3d;
  bVar21 = RP0H;
  if ((bVar21 & 0x18) != 0) {
    func_0x002a1e();
    uVar27 = PSW;
    PSW = uVar27 & 0xf7ff;
    halt_baddata();
  }
  func_0x0029a8();
  if (_RESET_VECTOR != 0x67f9) {
                    /* WARNING: Bad instruction - Truncating control flow here */
    halt_baddata();
  }
  uVar27 = ((_DAT_00df72 & 0x800) >> 0xb) << 4;
  bVar21 = DAT_00f66e._1_1_;
  DAT_00f66e._1_1_ = bVar21 | (byte)uVar27;
  if (_DAT_00df70 >> 4 != 0x22c) {
    func_0x002a1e();
    uVar27 = PSW;
    PSW = uVar27 & 0xf7ff;
    halt_baddata();
  }
  FUN_0916dc();
  uVar24 = DAT_00fdf6;
  DAT_00fdf6 = uVar24 | 0x8000;
  uVar26 = DPP2;
  *(undefined2 *)((uVar27 | 0x8000) - 2) = uVar26;
  DPP2 = 0x24;
  psVar4 = (short *)&DAT_008c46;
  while( true ) {
    DPP2 = psVar4[2];
    if (*psVar4 == -1) break;
    *(short *)(uint3)(psVar4[1] & 0x3fff) = *psVar4;
    psVar5 = psVar4 + 2;
    psVar4 = psVar4 + 2;
    uVar26 = DPP2;
    *psVar5 = uVar26;
    DPP2 = 0x24;
  }
  uVar26 = DPP2;
  psVar4[2] = uVar26;
  DPP2 = 0x24;
  psVar6 = (short *)&DAT_008c46;
  while( true ) {
    DPP2 = psVar6[2];
    if (*psVar6 == -1) break;
    if (*(short *)(uint3)(psVar6[1] & 0x3fff) != *psVar6) goto LAB_091214;
    psVar7 = psVar6 + 2;
    psVar6 = psVar6 + 2;
    uVar26 = DPP2;
    *psVar7 = uVar26;
    DPP2 = 0x24;
  }
  uVar26 = DPP2;
  psVar6[2] = uVar26;
  DPP2 = 0x24;
  psVar8 = (short *)&DAT_008ca8;
  while( true ) {
    DPP2 = psVar8[2];
    if (*psVar8 == -1) break;
    *(char *)(uint3)(psVar8[1] + 1U & 0x3fff) = (char)((ushort)*psVar8 >> 8);
    psVar9 = psVar8 + 2;
    psVar8 = psVar8 + 2;
    uVar26 = DPP2;
    *psVar9 = uVar26;
    DPP2 = 0x24;
  }
  uVar26 = DPP2;
  psVar8[2] = uVar26;
  DPP2 = 0x24;
  psVar10 = (short *)&DAT_008ca8;
  while( true ) {
    DPP2 = psVar10[2];
    if (*psVar10 == -1) break;
    if (*(short *)(uint3)(psVar10[1] & 0x3fff) != *psVar10) goto LAB_091214;
    psVar11 = psVar10 + 2;
    psVar10 = psVar10 + 2;
    uVar26 = DPP2;
    *psVar11 = uVar26;
    DPP2 = 0x24;
  }
  uVar26 = DPP2;
  psVar10[2] = uVar26;
  DPP2 = 0x24;
  psVar12 = (short *)&DAT_008d0a;
  while( true ) {
    DPP2 = psVar12[2];
    if (*psVar12 == -1) break;
    *(char *)(uint3)(psVar12[1] & 0x3fff) = (char)*psVar12;
    psVar13 = psVar12 + 2;
    psVar12 = psVar12 + 2;
    uVar26 = DPP2;
    *psVar13 = uVar26;
    DPP2 = 0x24;
  }
  uVar26 = DPP2;
  psVar12[2] = uVar26;
  DPP2 = 0x24;
  psVar14 = (short *)&DAT_008d0a;
  while( true ) {
    DPP2 = psVar14[2];
    if (*psVar14 == -1) break;
    if (*(short *)(uint3)(psVar14[1] & 0x3fff) != *psVar14) {
LAB_091214:
      func_0x002a1e();
      uVar27 = PSW;
      PSW = uVar27 & 0xf7ff;
      halt_baddata();
    }
    psVar15 = psVar14 + 2;
    psVar14 = psVar14 + 2;
    uVar26 = DPP2;
    *psVar15 = uVar26;
    DPP2 = 0x24;
  }
  func_0x001716();
  if (!(bool)((byte)(extraout_PSW >> 3) & 1)) {
    func_0x002a1e();
    uVar27 = PSW;
    PSW = uVar27 & 0xf7ff;
    halt_baddata();
  }
  _DAT_00dff0 = DAT_00f670;
  _DAT_00c004 = _DAT_00dff0 | 0x1000;
  DAT_00c013 = 2;
  ADDRSEL1 = 0x104;
  BUSCON1 = 0x4af;
  uVar26 = DPP2;
  _DAT_00c016 = _DAT_00c004;
  *(undefined2 *)(CONCAT11((char)(_DAT_00c004 >> 8),2) + -2) = uVar26;
  DPP2 = 4;
  _DAT_008008 = 0x738c;
  _DAT_008006 = 0xbb44;
  _DAT_008004 = 0xaaaa;
  _DAT_008002 = 0x5555;
  DPP2 = _DAT_00800a;
  _DAT_00800a = DPP2;
  DPP2 = 4;
  psVar16 = (short *)&DAT_008000;
  sVar22 = -1;
  do {
    *psVar16 = sVar22;
    psVar16 = psVar16 + 1;
    if (((ushort)psVar16 & 0x4000) != 0) {
      psVar16 = (short *)((ushort)psVar16 & 0xbfff);
      sVar3 = DPP2;
      DPP2 = sVar3 + 1;
      __service_watchdog();
    }
    bVar1 = sVar22 != 1;
    sVar22 = sVar22 + -2;
  } while (bVar1);
  DPP2 = *psVar16;
  uVar26 = DPP2;
  *psVar16 = uVar26;
  DPP2 = 4;
  sVar22 = -1;
  uVar27 = 0;
  psVar16 = (short *)(undefined1 *)&DAT_008000;
  do {
    psVar17 = psVar16 + 1;
    if (((ushort)(psVar16 + 1) & 0x4000) != 0) {
      psVar17 = (short *)((ushort)(psVar16 + 1) & 0xbfff);
      sVar3 = DPP2;
      DPP2 = sVar3 + 1;
      __service_watchdog();
    }
    if (sVar22 != *psVar16) break;
    uVar27 = uVar27 + 1;
    bVar1 = sVar22 != 1;
    sVar22 = sVar22 + -2;
    psVar16 = psVar17;
  } while (bVar1);
  DPP2 = *psVar17;
  if (uVar27 < 0x2000) {
    _DAT_00c018 = (undefined2 *)0x0;
    _DAT_00c01a = 0;
  }
  else {
    uVar26 = DPP2;
    *psVar17 = uVar26;
    DPP2 = 4;
    uVar24 = 0;
    uVar26 = DPP0;
    psVar17[-1] = uVar26;
    DPP0 = 0x4c;
    uVar23 = 0;
    if (uVar27 < 0x4000) {
      puVar18 = (undefined2 *)&DAT_000010;
    }
    else if (uVar27 < 0x8000) {
      puVar18 = (undefined2 *)&DAT_000020;
    }
    else {
      puVar18 = (undefined2 *)0x40;
    }
    _DAT_00c01a = 0;
    while( true ) {
      _DAT_00c01a = _DAT_00c01a + (*(ushort *)(uint3)(uVar23 & 0x3fff) & 0xff) +
                    (*(ushort *)(uint3)(uVar23 & 0x3fff) >> 8);
      uVar27 = uVar23 & 0x3fff;
      uVar23 = uVar23 + 2;
      *(undefined2 *)(uint3)(uVar24 & 0x3fff) = *(undefined2 *)(uint3)uVar27;
      uVar24 = uVar24 + 2;
      uVar27 = PSW;
      if ((uVar27 & 8) != 0) break;
      if ((uVar24 & 0x4000) != 0) {
        uVar24 = uVar24 & 0xbfff;
        sVar22 = DPP2;
        DPP2 = sVar22 + 1;
        __service_watchdog();
      }
      if ((uVar23 & 0x4000) != 0) {
        uVar23 = uVar23 & 0xbfff;
        sVar22 = DPP0;
        DPP0 = sVar22 + 1;
      }
    }
    DPP0 = *puVar18;
    uVar26 = DPP0;
    uVar26 = DPP0;
    uVar26 = DPP0;
    DPP2 = puVar18[1];
    _DAT_00c018 = puVar18 + 2;
    uVar26 = DPP2;
    uVar26 = DPP2;
    uVar26 = DPP2;
  }
  sVar22 = _DAT_00c01a;
  _DAT_00c006 = (undefined1 *)_DAT_00c018;
  _DAT_00c008 = _DAT_00c01a;
  FUN_092a26();
  *(short *)(sVar22 + -2) = sVar22;
  uVar27 = 0;
  uVar24 = PSW;
  PSW = uVar24 & 0xfffd | ((extraout_r3 & 0x4000) >> 0xe) << 1;
  do {
    sVar22 = DPP2;
    DPP2 = sVar22 + (uVar27 >> 1);
    func_0x001584();
    uVar24 = DPP2;
    uVar27 = (ushort)(uVar24 < 0x32) << 1;
  } while (uVar24 < 0x32);
  DPP2 = 0x24;
  _DAT_00bffe = DPP0;
  DPP0 = 0x20;
  _DAT_00bffc = DPP1;
  DPP1 = 0x21;
  func_0x001584();
  DPP1 = _DAT_008000;
  uVar26 = DPP1;
  uVar26 = DPP1;
  uVar26 = DPP1;
  DPP0 = _DAT_008002;
  uVar26 = DPP0;
  uVar26 = DPP0;
  uVar26 = DPP0;
  _DAT_008002 = DPP0;
  DPP0 = 0x22;
  _DAT_008000 = DPP1;
  DPP1 = 0x23;
  func_0x001584();
  DPP1 = _DAT_007ffe;
  uVar26 = DPP1;
  uVar26 = DPP1;
  uVar26 = DPP1;
  DPP0 = _DAT_008000;
  uVar26 = DPP0;
  uVar26 = DPP0;
  uVar26 = DPP0;
  _DAT_008000 = DPP0;
  DPP0 = 0x3c;
  func_0x001584();
  DPP0 = _DAT_000b80;
  uVar26 = DPP0;
  uVar26 = DPP0;
  uVar26 = DPP0;
  uVar26 = func_0x001584();
  if (extraout_r1_00 < 0x8631 != 0xeb07 || extraout_r1_00 != 0x8631) {
    uVar2 = RP0H;
    uRam000b7c = uVar26;
    uRam000b7e = extraout_r3_00;
    func_0x002a1e();
    uVar27 = PSW;
    PSW = uVar27 & 0xf7ff;
    halt_baddata();
  }
  sVar22 = DPP0;
  DAT_00f90c = sVar22;
  DPP2 = sVar22 + 2;
  func_0x001584();
  sVar22 = DPP2;
  DPP2 = sVar22 + -3;
  uVar26 = func_0x001584();
  sVar22 = DPP2;
  DPP2 = sVar22 + 3;
  sVar22 = (DAT_0f0b76 + 0x2cc3) - (ushort)(DAT_0f0b76 < DAT_0f0b78);
  bVar21 = (byte)((ushort)sVar22 >> 8);
  if (sVar22 == 0 && DAT_0f0b76 == DAT_0f0b78) {
    puVar19 = (undefined1 *)CONCAT11(bVar21,0xd1);
    DAT_00caed = 0xd1;
    if ((char)uVar26 == -0x2f) goto boot_os_setup;
    uVar25 = CONCAT11(0x2a,extraout_RL3);
  }
  else {
    puVar19 = (undefined1 *)((ushort)bVar21 << 8);
    DAT_00caed = 0;
    uVar25 = CONCAT11(0x1f,extraout_RL3);
  }
  if (extraout_r1_01 == -0x79cf) {
boot_os_setup:
    sVar20 = *(short *)puVar19;
    if ((-1 < sVar20 + 2) && ((sVar20 + 2U & 0x8000) == 0)) {
      boot_app_crc_launch();
    }
    if ((sVar20 + 2U & 0x8000) == 0) {
      DAT_00c013 = DAT_00c013 | 1;
    }
    DAT_00c010 = DAT_00c013;
    DAT_00f908 = 0x8000;
    DAT_00f90a = 0x24;
    _DAT_00c014 = 0x8022;
    _DAT_00c002 = 0x8022;
    bVar21 = DAT_00f66e._1_1_;
    DAT_00c358 = bVar21 >> 4 & 1;
    DAT_00c595 = DAT_00c358;
    uVar27 = T01CON;
    T01CON = uVar27 & 0xffb0 | 0x41;
    _DAT_00d2e4 = 8;
    _DAT_00d2e6 = 0;
    _DAT_00d2e8 = 0;
    _DAT_00d2ea = 0;
    __end_of_init();
    return;
  }
  uVar2 = RP0H;
  *(undefined2 *)(puVar19 + -2) = uVar25;
  *(undefined2 *)(puVar19 + -4) = uVar26;
  func_0x002a1e();
  uVar27 = SYSCON;
  SYSCON = uVar27 | 0x100;
  if ((char)((ushort)*(undefined2 *)(puVar19 + -2) >> 8) == '\x1f') {
    uVar27 = PSW;
    PSW = uVar27 & 0xf7ff;
  }
  else {
    if ((*(ushort *)(puVar19 + -4) & 0x8000) == 0) goto boot_os_setup;
    boot_app_crc_launch();
    uVar27 = PSW;
    PSW = uVar27 & 0xf7ff;
  }
                    /* WARNING: Bad instruction - Truncating control flow here */
  halt_baddata();
}


== 0914d0
func 0914d0 size bytes

/* WARNING: Control flow encountered bad instruction data */
/* WARNING: This function may have set the stack pointer */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void boot_flash_crc(void)

{
  short sVar1;
  undefined1 uVar2;
  ushort uVar3;
  byte bVar6;
  undefined1 *puVar4;
  short sVar5;
  short extraout_r1;
  undefined1 extraout_RL3;
  undefined2 uVar7;
  undefined2 uVar8;
  ushort in_PSW;
  
  if ((bool)((byte)(in_PSW >> 3) & 1)) {
    sVar1 = DPP0;
    DAT_00f90c = sVar1;
    DPP2 = sVar1 + 2;
    func_0x001584();
    sVar1 = DPP2;
    DPP2 = sVar1 + -3;
    uVar8 = func_0x001584();
    sVar1 = DPP2;
    DPP2 = sVar1 + 3;
    sVar1 = (DAT_0f0b76 + 0x2cc3) - (ushort)(DAT_0f0b76 < DAT_0f0b78);
    bVar6 = (byte)((ushort)sVar1 >> 8);
    if (sVar1 == 0 && DAT_0f0b76 == DAT_0f0b78) {
      puVar4 = (undefined1 *)CONCAT11(bVar6,0xd1);
      DAT_00caed = 0xd1;
      if ((char)uVar8 == -0x2f) goto boot_os_setup;
      uVar7 = CONCAT11(0x2a,extraout_RL3);
    }
    else {
      puVar4 = (undefined1 *)((ushort)bVar6 << 8);
      DAT_00caed = 0;
      uVar7 = CONCAT11(0x1f,extraout_RL3);
    }
    if (extraout_r1 == -0x79cf) {
boot_os_setup:
      sVar5 = *(short *)puVar4;
      if ((-1 < sVar5 + 2) && ((sVar5 + 2U & 0x8000) == 0)) {
        boot_app_crc_launch();
      }
      if ((sVar5 + 2U & 0x8000) == 0) {
        DAT_00c013 = DAT_00c013 | 1;
      }
      DAT_00c010 = DAT_00c013;
      DAT_00f908 = 0x8000;
      DAT_00f90a = 0x24;
      _DAT_00c014 = 0x8022;
      _DAT_00c002 = 0x8022;
      bVar6 = DAT_00f66e._1_1_;
      DAT_00c358 = bVar6 >> 4 & 1;
      DAT_00c595 = DAT_00c358;
      uVar3 = T01CON;
      T01CON = uVar3 & 0xffb0 | 0x41;
      _DAT_00d2e4 = 8;
      _DAT_00d2e6 = 0;
      _DAT_00d2e8 = 0;
      _DAT_00d2ea = 0;
      __end_of_init();
      return;
    }
    uVar2 = RP0H;
    *(undefined2 *)(puVar4 + -2) = uVar7;
    *(undefined2 *)(puVar4 + -4) = uVar8;
    func_0x002a1e();
    uVar3 = SYSCON;
    SYSCON = uVar3 | 0x100;
    if ((char)((ushort)*(undefined2 *)(puVar4 + -2) >> 8) == '\x1f') {
      uVar3 = PSW;
      PSW = uVar3 & 0xf7ff;
    }
    else {
      if ((*(ushort *)(puVar4 + -4) & 0x8000) == 0) goto boot_os_setup;
      boot_app_crc_launch();
      uVar3 = PSW;
      PSW = uVar3 & 0xf7ff;
    }
  }
  else {
    uVar2 = RP0H;
    func_0x002a1e();
    uVar3 = PSW;
    PSW = uVar3 & 0xf7ff;
  }
                    /* WARNING: Bad instruction - Truncating control flow here */
  halt_baddata();
}


== 0915aa
func 0915aa size bytes

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void boot_os_setup(short unaff_00000000)

{
  byte bVar1;
  ushort uVar2;
  
  if ((-1 < unaff_00000000 + 2) && ((unaff_00000000 + 2U & 0x8000) == 0)) {
    boot_app_crc_launch();
  }
  if ((unaff_00000000 + 2U & 0x8000) == 0) {
    DAT_00c013 = DAT_00c013 | 1;
  }
  DAT_00c010 = DAT_00c013;
  DAT_00f908 = 0x8000;
  DAT_00f90a = 0x24;
  _DAT_00c014 = 0x8022;
  _DAT_00c002 = 0x8022;
  bVar1 = DAT_00f66e._1_1_;
  DAT_00c358 = bVar1 >> 4 & 1;
  DAT_00c595 = DAT_00c358;
  uVar2 = T01CON;
  T01CON = uVar2 & 0xffb0 | 0x41;
  _DAT_00d2e4 = 8;
  _DAT_00d2e6 = 0;
  _DAT_00d2e8 = 0;
  _DAT_00d2ea = 0;
  __end_of_init();
  return;
}


== 0916dc
func 0916dc size bytes

/* WARNING: Control flow encountered bad instruction data */
/* WARNING: This function may have set the stack pointer */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

undefined4 FUN_0916dc(void)

{
  short sVar1;
  undefined1 uVar2;
  ushort uVar3;
  short extraout_r1;
  short extraout_r1_00;
  short extraout_r1_01;
  undefined2 uVar4;
  
  uVar3 = T01CON;
  T01CON = uVar3 & 0xffb0 | 0x41;
  _DAT_00d982 = 0;
  _DAT_00d97e = 0;
  _DAT_00df60 = 0;
  do {
    FUN_0916d2();
  } while (extraout_r1 != 1);
  uVar4 = 1;
  _DAT_00d97e = 1;
  if ((_DAT_00df62 & 0x8ff0) == 0x80) {
    do {
      FUN_0916d2();
    } while (extraout_r1_00 != 1);
    uVar4 = 2;
    _DAT_00d97e = 2;
    if ((_DAT_00df62 & 0x8ff0) == 0x8450) {
      do {
        sVar1 = (_DAT_00df62 & 0xf ^ 0xf) + (_DAT_00df62 & 0xf) * 0x400;
        FUN_0916d2();
      } while (extraout_r1_01 != 1);
      uVar4 = 3;
      _DAT_00d97e = 3;
      if ((_DAT_00df62 & 0x8ff0) == 0x80) {
        return CONCAT22(*(undefined2 *)(sVar1 + -0x3d56),*(undefined2 *)(sVar1 + -0x3d54));
      }
    }
  }
  _DAT_00d982 = 0xffff;
  uVar2 = MDH;
  _DAT_00d97e = uVar4;
  func_0x002a1e();
  uVar3 = PSW;
  PSW = uVar3 & 0xf7ff;
                    /* WARNING: Bad instruction - Truncating control flow here */
  halt_baddata();
}


== 0918fc
func 0918fc size bytes

/* WARNING: This function may have set the stack pointer */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

undefined2 boot_app_crc_launch(void)

{
  short sVar1;
  undefined2 *puVar2;
  ushort extraout_r1;
  ushort uVar3;
  undefined2 uVar4;
  undefined2 unaff_r6;
  undefined1 auStack_2 [2];
  
  puVar2 = (undefined2 *)auStack_2;
  _DAT_00d33e = 0x30;
  uVar3 = FUN_091960();
  sVar1 = DAT_0f0002;
  if ((uVar3 & 4) != 0) {
    uVar4 = DPP0;
    DPP0 = 0x22;
    uVar4 = DPP1;
    DPP1 = 0x23;
    _DAT_007ffc = unaff_r6;
    func_0x001584();
    if (sVar1 + 0xcab0U == (ushort)(extraout_r1 < 0x4531) && extraout_r1 == 0x4531) {
      DPP1 = *(undefined2 *)(_DAT_007ffe + 6);
      uVar4 = DPP1;
      uVar4 = DPP1;
      uVar4 = DPP1;
      DPP0 = *(undefined2 *)(_DAT_007ffe + 8);
      uVar4 = DPP0;
      uVar4 = DPP0;
      uVar4 = DPP0;
      uVar4 = app_entry();
      return uVar4;
    }
    DPP1 = *(undefined2 *)(_DAT_007ffe + 6);
    uVar4 = DPP1;
    uVar4 = DPP1;
    uVar4 = DPP1;
    DPP0 = *(undefined2 *)(_DAT_007ffe + 8);
    puVar2 = (undefined2 *)(_DAT_007ffe + 10);
    uVar4 = DPP0;
    uVar4 = DPP0;
    uVar4 = DPP0;
  }
  _DAT_00d33e = 0;
  return *puVar2;
}


== 091960
func 091960 size bytes

ushort FUN_091960(void)

{
  undefined2 uVar1;
  undefined2 *puVar2;
  ushort in_r4;
  ushort uVar3;
  
  uVar1 = DPP0;
  DPP0 = 0x22;
  uVar3 = in_r4 & 0xfffb;
  puVar2 = (undefined2 *)CONCAT11((undefined1)DAT_0f0000,DAT_0f0000._1_1_);
  if (((puVar2 == (undefined2 *)0x5453) &&
      (puVar2 = (undefined2 *)CONCAT11((undefined1)DAT_0f0002,DAT_0f0002._1_1_),
      puVar2 == (undefined2 *)0x5720)) &&
     (puVar2 = (undefined2 *)CONCAT11((undefined1)DAT_0f0002,DAT_0f0004), DAT_0f0004 == 'V')) {
    DPP0 = 0x23;
    puVar2 = (undefined2 *)CONCAT11(DAT_0f3fe0,DAT_0f3fe1);
    if (((puVar2 == (undefined2 *)0x5453) &&
        (puVar2 = (undefined2 *)CONCAT11(DAT_0f3fe2,DAT_0f3fe3), puVar2 == (undefined2 *)0x5720)) &&
       (puVar2 = (undefined2 *)CONCAT11(DAT_0f3fe2,DAT_0f3fe4), DAT_0f3fe4 == 'V')) {
      uVar3 = uVar3 | 4;
    }
  }
  DPP0 = *puVar2;
  uVar1 = DPP0;
  uVar1 = DPP0;
  uVar1 = DPP0;
  return uVar3;
}


== 08e060
func 08e060 size bytes

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void app_main(void)

{
  bool bVar1;
  char cVar2;
  ushort uVar3;
  short sVar4;
  short sStack_4;
  ushort uStack_2;
  
  T01CON = 0x4141;
  CCM1 = 0x444c;
  CC4IC = 0;
  CC5IC = 0;
  CC6IC = 0;
  CC7IC = 0;
  DAT_00fdfe = 0;
  uVar3 = PSW;
  PSW = uVar3 & 0xf7ff;
  FUN_08ffb8();
  uVar3 = PSW;
  PSW = uVar3 | 0x800;
  DAT_00fdfc = 2;
  _DAT_00c0c0 = 3;
  FUN_08e314(8);
  uStack_2 = 0;
  sStack_4 = T1;
  do {
    _DAT_00c0c0 = 0x10;
    sStack_4 = sStack_4 + 1000;
    CC4 = sStack_4;
    uVar3 = CC4IC;
    CC4IC = uVar3 & 0xff7f;
    bVar1 = 0x12 < uStack_2;
    uStack_2 = uStack_2 + 1;
    if (bVar1) {
      FUN_088794();
      uStack_2 = 0;
    }
    _DAT_00c0c2 = 0x10;
    _DAT_00c0c4 = 0x10;
    sVar4 = sStack_4;
    FUN_08fb38();
    _DAT_00c0c4 = 0x20;
    FUN_08fc90();
    _DAT_00c0c4 = 0x30;
    FUN_08f4cc();
    _DAT_00c0c4 = 0x40;
    FUN_08a426();
    _DAT_00c0c4 = 0x50;
    FUN_08f7c0();
    _DAT_00c0c2 = 0;
    _DAT_00c0c4 = 0;
    _DAT_00c0c0 = sVar4;
    do {
      cVar2 = DAT_00f689;
      if (cVar2 == '\x02') {
LAB_08e156:
        uVar3 = S0RIC;
        if ((uVar3 & 0x80) != 0) {
          uVar3 = S0RIC;
          S0RIC = uVar3 & 0xff7f;
          FUN_08ebc2();
        }
      }
      else {
        cVar2 = DAT_00f689;
        if (cVar2 == '\b') {
          uVar3 = T3IC;
          if ((uVar3 & 0x80) != 0) {
            uVar3 = T3IC;
            T3IC = uVar3 & 0xff7f;
            FUN_08ea42();
          }
        }
        else {
          cVar2 = DAT_00f689;
          if (cVar2 == ' ') goto LAB_08e156;
        }
      }
      uVar3 = CC4IC;
    } while ((uVar3 & 0x80) == 0);
  } while( true );
}


== 08864c
func 08864c size bytes

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

undefined2 app_entry(undefined2 param_1)

{
  undefined2 uVar1;
  undefined2 uVar2;
  undefined2 uVar3;
  undefined2 uVar4;
  undefined2 uVar5;
  undefined2 uVar6;
  undefined2 uVar7;
  undefined2 in_r4;
  ushort uVar8;
  undefined2 uVar9;
  
  uVar7 = CC0IC;
  uVar9 = CC0IC;
  uVar9 = CC0IC;
  uVar6 = CCM0;
  uVar9 = CCM0;
  uVar9 = CCM0;
  uVar5 = T01CON;
  uVar9 = T01CON;
  uVar9 = T01CON;
  uVar4 = T78CON;
  uVar9 = T78CON;
  uVar9 = T78CON;
  uVar9 = DPP0;
  DPP0 = 0;
  uVar1 = DPP1;
  DPP1 = 0;
  uVar2 = DPP2;
  DPP2 = 2;
  uVar3 = DPP3;
  DPP3 = 3;
  uVar8 = CCM0;
  CCM0 = uVar8 & 0xfff0 | 4;
  uVar8 = T01CON;
  T01CON = uVar8 & 0xffb0 | 0x41;
  uVar8 = T78CON;
  T78CON = uVar8 & 0xffb0 | 0x41;
  CC0IC = 0;
  _DAT_00c000 = 0x40;
  _DAT_00c00c = FUN_088904(uVar3,uVar2,uVar1,uVar9,uVar4,uVar5,uVar6,uVar7,param_1);
  _DAT_00c00c = _DAT_00c00c & 3;
  if (2 < _DAT_00c00c) {
    _DAT_00c000 = 0x50;
    uVar8 = PSW;
    PSW = uVar8 & 0xf7ff;
    STKUN = 0xfa8c;
    STKOV = 0xfa3c;
    uVar9 = STKUN;
    SP = uVar9;
    uVar8 = CC0IC;
    CC0IC = uVar8 & 0xffbf;
    uVar8 = CC1IC;
    CC1IC = uVar8 & 0xffbf;
    uVar8 = CC2IC;
    CC2IC = uVar8 & 0xffbf;
    uVar8 = CC3IC;
    CC3IC = uVar8 & 0xffbf;
    uVar8 = CC4IC;
    CC4IC = uVar8 & 0xffbf;
    uVar8 = CC5IC;
    CC5IC = uVar8 & 0xffbf;
    uVar8 = CC6IC;
    CC6IC = uVar8 & 0xffbf;
    uVar8 = CC7IC;
    CC7IC = uVar8 & 0xffbf;
    uVar8 = CC8IC;
    CC8IC = uVar8 & 0xffbf;
    uVar8 = CC9IC;
    CC9IC = uVar8 & 0xffbf;
    uVar8 = CC10IC;
    CC10IC = uVar8 & 0xffbf;
    uVar8 = CC11IC;
    CC11IC = uVar8 & 0xffbf;
    uVar8 = CC12IC;
    CC12IC = uVar8 & 0xffbf;
    uVar8 = CC13IC;
    CC13IC = uVar8 & 0xffbf;
    uVar8 = CC14IC;
    CC14IC = uVar8 & 0xffbf;
    uVar8 = CC15IC;
    CC15IC = uVar8 & 0xffbf;
    uVar8 = T0IC;
    T0IC = uVar8 & 0xffbf;
    uVar8 = T1IC;
    T1IC = uVar8 & 0xffbf;
    uVar8 = T2IC;
    T2IC = uVar8 & 0xffbf;
    uVar8 = T3IC;
    T3IC = uVar8 & 0xffbf;
    uVar8 = T4IC;
    T4IC = uVar8 & 0xffbf;
    uVar8 = T5IC;
    T5IC = uVar8 & 0xffbf;
    uVar8 = T6IC;
    T6IC = uVar8 & 0xffbf;
    uVar8 = CRIC;
    CRIC = uVar8 & 0xffbf;
    uVar8 = ADCIC;
    ADCIC = uVar8 & 0xffbf;
    uVar8 = ADEIC;
    ADEIC = uVar8 & 0xffbf;
    uVar8 = S0TIC;
    S0TIC = uVar8 & 0xffbf;
    uVar8 = S0EIC;
    S0EIC = uVar8 & 0xffbf;
    uVar8 = SSCTIC;
    SSCTIC = uVar8 & 0xffbf;
    uVar8 = SSCRIC;
    SSCRIC = uVar8 & 0xffbf;
    uVar8 = SSCRIC;
    SSCRIC = uVar8 & 0xffbf;
    uVar8 = CC16IC;
    CC16IC = uVar8 & 0xffbf;
    uVar8 = CC17IC;
    CC17IC = uVar8 & 0xffbf;
    uVar8 = CC18IC;
    CC18IC = uVar8 & 0xffbf;
    uVar8 = CC19IC;
    CC19IC = uVar8 & 0xffbf;
    uVar8 = CC20IC;
    CC20IC = uVar8 & 0xffbf;
    uVar8 = CC21IC;
    CC21IC = uVar8 & 0xffbf;
    uVar8 = CC22IC;
    CC22IC = uVar8 & 0xffbf;
    uVar8 = CC23IC;
    CC23IC = uVar8 & 0xffbf;
    uVar8 = CC24IC;
    CC24IC = uVar8 & 0xffbf;
    uVar8 = CC25IC;
    CC25IC = uVar8 & 0xffbf;
    uVar8 = CC26IC;
    CC26IC = uVar8 & 0xffbf;
    uVar8 = CC27IC;
    CC27IC = uVar8 & 0xffbf;
    uVar8 = CC28IC;
    CC28IC = uVar8 & 0xffbf;
    uVar8 = CC29IC;
    CC29IC = uVar8 & 0xffbf;
    uVar8 = CC30IC;
    CC30IC = uVar8 & 0xffbf;
    uVar8 = CC31IC;
    CC31IC = uVar8 & 0xffbf;
    uVar8 = T7IC;
    T7IC = uVar8 & 0xffbf;
    uVar8 = T8IC;
    T8IC = uVar8 & 0xffbf;
    uVar8 = S0TBIC;
    S0TBIC = uVar8 & 0xffbf;
    uVar8 = PWMIC;
    PWMIC = uVar8 & 0xffbf;
    uVar8 = XP0IC;
    XP0IC = uVar8 & 0xffbf;
    uVar8 = XP1IC;
    XP1IC = uVar8 & 0xffbf;
    uVar8 = XP2IC;
    XP2IC = uVar8 & 0xffbf;
    uVar8 = XP3IC;
    XP3IC = uVar8 & 0xffbf;
    FUN_0882b2();
    uVar8 = PSW;
    PSW = uVar8 & 0xff | 0x800;
    CCM0 = 0x4444;
    uVar8 = T01CON;
    T01CON = uVar8 & 0xffb0 | 0x41;
    uVar8 = T01CON;
    T01CON = uVar8 & 0xb0ff | 0x4100;
    CC0IC = 0;
    CC1IC = 0;
    CC2IC = 0;
    CC3IC = 0;
    _DAT_00c000 = 0x60;
    uVar9 = app_main();
    return uVar9;
  }
  _DAT_00c000 = 0x45;
  uVar8 = FUN_088cfa();
  if ((uVar8 & 8) != 0) {
    _DAT_00c000 = 0x4a;
    FUN_0893e6();
  }
  DPP3 = uVar3;
  uVar3 = DPP3;
  uVar3 = DPP3;
  uVar3 = DPP3;
  DPP2 = uVar2;
  uVar2 = DPP2;
  uVar2 = DPP2;
  uVar2 = DPP2;
  DPP1 = uVar1;
  uVar1 = DPP1;
  uVar1 = DPP1;
  uVar1 = DPP1;
  DPP0 = uVar9;
  uVar9 = DPP0;
  uVar9 = DPP0;
  uVar9 = DPP0;
  T78CON = uVar4;
  uVar9 = T78CON;
  uVar9 = T78CON;
  uVar9 = T78CON;
  T01CON = uVar5;
  uVar9 = T01CON;
  uVar9 = T01CON;
  uVar9 = T01CON;
  CCM0 = uVar6;
  uVar9 = CCM0;
  uVar9 = CCM0;
  uVar9 = CCM0;
  CC0IC = uVar7;
  uVar9 = CC0IC;
  uVar9 = CC0IC;
  uVar9 = CC0IC;
  _DAT_00c000 = 0;
  return in_r4;
}


