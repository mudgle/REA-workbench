== 0a5352
func 0a5352 size bytes

/* WARNING: Control flow encountered bad instruction data */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_0a5352(undefined1 param_1)

{
  undefined1 *puVar1;
  ushort uVar2;
  undefined1 uStack0000;
  
  puVar1 = (undefined1 *)DAT_00fb72;
  if (&param_1 < puVar1) {
    uVar2 = PSW;
    PSW = uVar2 & 0xf7ff;
                    /* WARNING: Bad instruction - Truncating control flow here */
    halt_baddata();
  }
  FUN_0b506e(0x52,0xdc16);
  _DAT_00ce78 = CONCAT11(*(undefined1 *)((uint3)(_DAT_00dc16 + 1 & 0x3fff) + 0xf0000),
                         *(undefined1 *)((uint3)(_DAT_00dc16 & 0x3fff) + 0xf0000));
  FUN_0b506e(0x42,0xdc16);
  _DAT_00ce7a = CONCAT11(*(undefined1 *)((uint3)(_DAT_00dc16 + 1 & 0x3fff) + 0xf0000),
                         *(undefined1 *)((uint3)(_DAT_00dc16 & 0x3fff) + 0xf0000));
  FUN_0b506e(0x3e,0xdc16);
  _DAT_00ce7c = CONCAT11(*(undefined1 *)((uint3)(_DAT_00dc16 + 1 & 0x3fff) + 0xf0000),
                         *(undefined1 *)((uint3)(_DAT_00dc16 & 0x3fff) + 0xf0000));
  DAT_00cec0 = 0;
  DAT_00cec1 = 1;
  if ((_DAT_00ce78 == _DAT_00ce7a) && (_DAT_00ce7a == _DAT_00ce7c)) {
    _DAT_00ce7e = _DAT_00ce78;
    DAT_0f1910 = DAT_0f1910 | 0x10;
    DAT_00cec0 = 1;
  }
  else if (_DAT_00ce7a == _DAT_00ce7c) {
    _DAT_00ce7e = _DAT_00ce7a;
    DAT_00cec1 = 2;
  }
  else {
    _DAT_00ce7e = _DAT_00ce78;
  }
  DAT_00ce87 = 0;
  DAT_00cec2 = 0;
  _DAT_00c3aa = _DAT_00c13e;
  if (_DAT_00c13e == 0) {
    _DAT_00c3aa = _DAT_00ce7e;
  }
  FUN_0a5472(0xc3aa);
  _DAT_00c13e = _DAT_00c3aa;
  _DAT_00ce88 = DAT_00f93e;
  _DAT_00ce8a = 0;
  _DAT_00ce8c = 0;
  _DAT_00ce8e = 0;
  DAT_00f964._1_1_ = 3;
  DAT_00f959 = 3;
  DAT_00dcfb = 0;
  return;
}


== 0a59dc
func 0a59dc size bytes

/* WARNING: Control flow encountered bad instruction data */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

undefined4 FUN_0a59dc(undefined1 param_1)

{
  short sVar1;
  ushort uVar2;
  char cVar3;
  undefined1 *puVar4;
  ushort uVar5;
  ushort uVar6;
  undefined2 uVar7;
  undefined4 uVar8;
  undefined1 uStack0000;
  
  puVar4 = (undefined1 *)DAT_00fb72;
  if (&param_1 < puVar4) {
    uVar5 = PSW;
    PSW = uVar5 & 0xf7ff;
                    /* WARNING: Bad instruction - Truncating control flow here */
    halt_baddata();
  }
  uVar7 = DAT_00f948;
  DAT_00f962 = uVar7;
  uVar5 = *(ushort *)((uint3)(DAT_0f138a + 0x10U & 0x3fff) + 0xf0000);
  uVar6 = DAT_00f962;
  uVar2 = DAT_00f962;
  if (uVar5 == uVar2 || uVar5 < uVar6) {
    DAT_0f1910 = DAT_0f1910 | 0x1000;
  }
  else {
    DAT_0f1910 = DAT_0f1910 & 0xefff;
  }
  uVar5 = DAT_00f93e;
  if (_DAT_00ce88 < uVar5) {
    sVar1 = DAT_00f93e;
    uVar5 = (_DAT_00ce88 - sVar1) - 1;
  }
  else {
    sVar1 = DAT_00f93e;
    uVar5 = _DAT_00ce88 - sVar1;
  }
  if (((uVar5 < *(ushort *)((uint3)(DAT_0f138a + 0xeU & 0x3fff) + 0xf0000)) && (_DAT_00ce88 != 0))
     && (DAT_00cebf != '\x04')) {
    uVar7 = CONCAT11((char)(_DAT_00ce88 >> 8),3);
    DAT_00f964._1_1_ = 3;
    uVar5 = CONCAT11((char)((ushort)DAT_0f138a >> 8),3);
    DAT_00f959 = 3;
    DAT_00dcfb = 0;
    goto LAB_0a5c26;
  }
  _DAT_00ce88 = 0;
  DAT_00ce86 = 0;
  uVar5 = *(ushort *)((uint3)(DAT_0f138a + 0x10U & 0x3fff) + 0xf0000);
  uVar6 = DAT_00f962;
  uVar2 = DAT_00f962;
  if (((uVar5 == uVar2 || uVar5 < uVar6) || (_DAT_00ce8a != 0)) || (_DAT_00ce8c != 0)) {
    uVar5 = *(ushort *)((uint3)(DAT_0f138a + 0x10U & 0x3fff) + 0xf0000);
    uVar6 = DAT_00f962;
    uVar2 = DAT_00f962;
    if ((uVar5 == uVar2 || uVar5 < uVar6) && (_DAT_00ce8c == 0)) {
      DAT_00c3b4 = DAT_00c300;
      if (*(byte *)((uint3)(DAT_0f138a + 0x14U & 0x3fff) + 0xf0000) < DAT_00c300) {
        DAT_00f967 = 0;
        DAT_00f956 = 0;
        DAT_00cec2 = 1;
      }
      _DAT_00ce8c = DAT_00f93e;
      if (_DAT_00ce8a != 0) {
        uVar5 = DAT_00f93e;
        if (_DAT_00ce8a < uVar5) {
          sVar1 = DAT_00f93e;
          uVar5 = (_DAT_00ce8a - sVar1) - 1;
        }
        else {
          sVar1 = DAT_00f93e;
          uVar5 = _DAT_00ce8a - sVar1;
        }
        if (uVar5 < 200) goto LAB_0a5afa;
      }
      FUN_0a57cc();
    }
  }
  else {
    _DAT_00ce8a = DAT_00f93e;
    FUN_0a57cc();
  }
LAB_0a5afa:
  if (_DAT_00ce8a == 0) {
LAB_0a5ba4:
    if (_DAT_00ce8c != 0) {
      uVar5 = DAT_00f93e;
      if (_DAT_00ce8c < uVar5) {
        sVar1 = DAT_00f93e;
        uVar5 = (_DAT_00ce8c - sVar1) - 1;
      }
      else {
        sVar1 = DAT_00f93e;
        uVar5 = _DAT_00ce8c - sVar1;
      }
      if (0x45 < uVar5) {
        DAT_0f1910 = DAT_0f1910 | 0x100;
        FUN_0a5810();
        DAT_00f964._1_1_ = 0;
        DAT_00f959 = 0;
        DAT_00dcfb = 0;
      }
    }
  }
  else {
    uVar5 = DAT_00f93e;
    if (_DAT_00ce8a < uVar5) {
      sVar1 = DAT_00f93e;
      uVar5 = (_DAT_00ce8a - sVar1) - 1;
    }
    else {
      sVar1 = DAT_00f93e;
      uVar5 = _DAT_00ce8a - sVar1;
    }
    if ((uVar5 < 200) || (_DAT_00ce8c != 0)) goto LAB_0a5ba4;
    _DAT_00c3b0 = _DAT_00c13a;
    if (_DAT_00c13a == 5) {
      DAT_0f1910 = DAT_0f1910 | 0x80;
      uVar7 = PSW;
      uVar5 = PSW;
      uVar6 = PSW;
      PSW = uVar6 & 0xffbf | ((uVar5 & 8) >> 3 ^ 1) << 6;
      uVar7 = PSW;
      uVar5 = PSW;
      uVar6 = PSW;
      PSW = uVar6 & 0xffbf | ((uVar5 & 0x40) >> 6 ^ 1) << 6;
      uVar5 = DAT_00fd16;
      uVar7 = PSW;
      thunk_FUN_087f88();
      uVar6 = PSW;
      PSW = uVar6 & 0xffbf | (uVar5 & 1) << 6;
      uVar6 = PSW;
      uVar5 = DAT_00fd16;
      DAT_00fd16 = uVar5 & 0xfffe | (uVar6 & 0x40) >> 6;
      DAT_00f964._1_1_ = 6;
      DAT_00f959 = 6;
      DAT_00dcfb = 0;
    }
    else {
      FUN_0a5810();
      DAT_00f966 = DAT_00c3b0;
      DAT_00f957 = DAT_00c3b0;
    }
  }
  uVar6 = 0xd910;
  uVar5 = DAT_0f1910 & 0x80;
  if ((uVar5 == 0) || (uVar6 = _DAT_00ce8c, _DAT_00ce8c != 0)) {
    cVar3 = DAT_00f964._0_1_;
    uVar7 = CONCAT11((char)(uVar6 >> 8),cVar3);
    if (((cVar3 == '\0') && (uVar5 = (ushort)DAT_00ce86, DAT_00ce86 == 0)) &&
       (cVar3 = DAT_00f966, cVar3 == '\a')) {
      uVar8 = FUN_0a57cc();
      return uVar8;
    }
  }
  else {
    uVar7 = 0;
  }
LAB_0a5c26:
  return CONCAT22(uVar5,uVar7);
}


== 0a5c28
func 0a5c28 size bytes

/* WARNING: Control flow encountered bad instruction data */
/* WARNING: Removing unreachable block (ram,0x0a5c54) */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_0a5c28(undefined1 param_1)

{
  ushort uVar1;
  undefined1 *puVar2;
  undefined1 uStack0000;
  
  puVar2 = (undefined1 *)DAT_00fb72;
  if (&param_1 < puVar2) {
    uVar1 = PSW;
    PSW = uVar1 & 0xf7ff;
                    /* WARNING: Bad instruction - Truncating control flow here */
    halt_baddata();
  }
  _DAT_00dc74 = (ushort)*(byte *)((uint3)(_DAT_00dc22 & 0x3fff) + 0xf0000);
  _DAT_00dc16 = _DAT_00dc22 + _DAT_00dc74;
  if (((_DAT_00dc74 < 3) || (uVar1 = DAT_00f960, _DAT_00dc16 != uVar1)) ||
     (*(char *)((uint3)(_DAT_00dc16 & 0x3fff) + 0xf0000) != '\x03')) {
    _DAT_00dcb0 = 0;
  }
  else {
    _DAT_00dcb0 = 1;
  }
  return;
}


== 0a5c80
func 0a5c80 size bytes

/* WARNING: Control flow encountered bad instruction data */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_0a5c80(char param_1)

{
  undefined1 *puVar1;
  ushort uVar2;
  undefined1 local_2 [2];
  
  puVar1 = (undefined1 *)DAT_00fb72;
  if (local_2 < puVar1) {
    uVar2 = PSW;
    PSW = uVar2 & 0xf7ff;
                    /* WARNING: Bad instruction - Truncating control flow here */
    halt_baddata();
  }
  DAT_0f1910 = DAT_0f1910 | 0x200;
  _DAT_00dcb2 = 1;
  if (param_1 == '\x06') {
    DAT_00dcfb = 0;
    DAT_00f964._1_1_ = 0;
    DAT_00f959 = 0;
    _DAT_00dcb2 = 0;
    DAT_00cebf = 1;
  }
  else if (param_1 == '\n') {
    FUN_0a54aa();
  }
  else if (param_1 == '=') {
    FUN_0a55fc();
  }
  else {
    *(undefined1 *)((uint3)(_DAT_00dc10 & 0x3fff) + 0xf0000) = 3;
    *(undefined1 *)((uint3)(_DAT_00dc10 + 2 & 0x3fff) + 0xf0000) = 10;
  }
  return;
}


== 0a5cf6
func 0a5cf6 size bytes

/* WARNING: Control flow encountered bad instruction data */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

undefined2 FUN_0a5cf6(undefined1 param_1)

{
  undefined1 *puVar1;
  ushort uVar2;
  undefined2 uVar3;
  undefined1 uStack0000;
  
  puVar1 = (undefined1 *)DAT_00fb72;
  if (&param_1 < puVar1) {
    uVar2 = PSW;
    PSW = uVar2 & 0xf7ff;
                    /* WARNING: Bad instruction - Truncating control flow here */
    halt_baddata();
  }
  *(char *)((uint3)(_DAT_00dc10 + 1 & 0x3fff) + 0xf0000) =
       *(char *)((uint3)(_DAT_00dc22 + 1U & 0x3fff) + 0xf0000) + '\x01';
  _DAT_00dc12 = _DAT_00dc10 + *(byte *)((uint3)(_DAT_00dc10 & 0x3fff) + 0xf0000);
  *(undefined1 *)((uint3)(_DAT_00dc12 & 0x3fff) + 0xf0000) = 3;
  _DAT_00c3a8 = _DAT_00dc12;
  _DAT_00c260 = _DAT_00dc12;
  if (_DAT_00dcb2 == 0) {
    uVar3 = 0;
  }
  else {
    DAT_00f964._1_1_ = 2;
    uVar3 = CONCAT11((char)((ushort)_DAT_00dcb2 >> 8),2);
    DAT_00f959 = 2;
  }
  return uVar3;
}


== 0a602c
func 0a602c size bytes

/* WARNING: Control flow encountered bad instruction data */

uint FUN_0a602c(undefined1 param_1)

{
  byte bVar1;
  undefined1 *puVar2;
  ushort uVar3;
  undefined1 uStack0000;
  
  puVar2 = (undefined1 *)DAT_00fb72;
  if (&param_1 < puVar2) {
    uVar3 = PSW;
    PSW = uVar3 & 0xf7ff;
                    /* WARNING: Bad instruction - Truncating control flow here */
    halt_baddata();
  }
  bVar1 = *(byte *)((uint3)(DAT_0f1000 + 0x1aU & 0x3fff) + 0xf0000);
  if ((bVar1 & 2) == 0) {
    uVar3 = P2;
    return (uint)CONCAT12(bVar1,uVar3 >> 0xf) & 0x2ffff;
  }
  return CONCAT22(bVar1 & 2,0xffff);
}


== 0a63a8
func 0a63a8 size bytes

/* WARNING: Control flow encountered bad instruction data */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_0a63a8(void)

{
  bool bVar1;
  undefined1 *puVar2;
  ushort uVar3;
  undefined1 auStack_82 [128];
  
  puVar2 = (undefined1 *)DAT_00fb72;
  if (auStack_82 + 0x80 < puVar2) {
    uVar3 = PSW;
    PSW = uVar3 & 0xf7ff;
                    /* WARNING: Bad instruction - Truncating control flow here */
    halt_baddata();
  }
  if ((DAT_00cf08 == '\0') || (DAT_00cf08 == '\x02')) {
    FUN_0b506e(0x126,0xceb0);
    FUN_0b506e(0x158,0xceb2);
    FUN_0b506e(0x188,0xceb4);
    DAT_00cec0 = 0;
    DAT_00cec1 = 1;
    uVar3 = FUN_0b50b8(8,_DAT_00ceb0,_DAT_00ceb2,_DAT_00ceb4);
    if (uVar3 == 0xffff) {
      _DAT_00ceb6 = _DAT_00ceb0;
      DAT_0f1910 = DAT_0f1910 | 0x10;
      DAT_00cec0 = 1;
    }
    else if ((uVar3 & 4) == 0) {
      _DAT_00ceb6 = _DAT_00ceb0;
    }
    else {
      _DAT_00ceb6 = _DAT_00ceb2;
      DAT_00cec1 = 2;
    }
  }
  else {
    _DAT_00ceb6 = 0x97c;
  }
  DAT_00cec2 = 0;
  _DAT_00c3a8 = _DAT_00c13e;
  FUN_0a6508(0xc3a8,7);
  _DAT_00ceaa = 0;
  _DAT_00ceac = _DAT_00c3a8;
  FUN_0a6508(0xc3a8,5);
  _DAT_00ceae = _DAT_00c3a8;
  FUN_0a6508(0xc3a8,4);
  bVar1 = CARRY2(_DAT_00ceaa,_DAT_00c3a8);
  _DAT_00ceaa = _DAT_00ceaa + _DAT_00c3a8;
  _DAT_00ceac = _DAT_00ceac + ((short)_DAT_00c3a8 >> 0xf) + (ushort)bVar1;
  _DAT_00c13e = _DAT_00c3a8;
  if ((*(byte *)((uint3)(DAT_0f1000 + 0x1aU & 0x3fff) + 0xf0000) & 0x80) != 0) {
    _DAT_00ceac = *(short *)((uint3)(DAT_0f1408 + 0x1eU & 0x3fff) + 0xf0000);
    _DAT_00ceaa = *(short *)((uint3)(DAT_0f1408 + 0x20U & 0x3fff) + 0xf0000);
  }
  _DAT_00ce88 = DAT_00f93e;
  DAT_00cebe = 0;
  _DAT_00ce8a = 0;
  _DAT_00ce8c = 0;
  _DAT_00ce8e = 0;
  _DAT_00ce90 = 0;
  return;
}


== 0a5fdc
func 0a5fdc size bytes

/* WARNING: Control flow encountered bad instruction data */

ushort FUN_0a5fdc(short param_1,undefined1 param_2)

{
  byte bVar1;
  undefined1 *puVar2;
  undefined2 in_r5;
  ushort uVar3;
  undefined1 uStack0000;
  
  puVar2 = (undefined1 *)DAT_00fb72;
  if (&param_2 < puVar2) {
    uVar3 = PSW;
    PSW = uVar3 & 0xf7ff;
                    /* WARNING: Bad instruction - Truncating control flow here */
    halt_baddata();
  }
  bVar1 = *(byte *)((uint3)(DAT_0f1000 + 0x1aU & 0x3fff) + 0xf0000);
  uVar3 = CONCAT11((char)((ushort)in_r5 >> 8),bVar1) & 0xff02;
  if ((bVar1 & 2) == 0) {
    if (param_1 == 0) {
      DAT_00d33c = 0;
      uVar3 = 0xd910;
      DAT_0f1910 = DAT_0f1910 & 0xbfff;
    }
    if (param_1 == 1) {
      DAT_00d33c = 1;
      uVar3 = DAT_0f1910 | 0x4000;
      DAT_0f1910 = uVar3;
    }
  }
  return uVar3;
}


