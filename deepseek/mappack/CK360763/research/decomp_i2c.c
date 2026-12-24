== 08b620
func 08b620 size bytes

void FUN_08b620(void)

{
  ushort uVar1;
  
  uVar1 = P2;
  P2 = uVar1 | 0x300;
  uVar1 = DP2;
  DP2 = uVar1 | 0x300;
  return;
}


== 08b636
func 08b636 size bytes

ushort FUN_08b636(undefined2 param_1,undefined2 param_2,short param_3,ushort param_4,
                 short unaff_00000000)

{
  byte bVar1;
  undefined1 uVar2;
  ushort uVar3;
  
  FUN_08b7c2(param_1,param_2);
  bVar1 = (byte)((param_3 + 0x600U & 0x700) >> 7);
  FUN_08b856(bVar1 | 0xa0);
  FUN_08b950();
  FUN_08b856(param_3 + 0x600U & 0xff);
  FUN_08b950();
  FUN_08b7c2();
  FUN_08b856(bVar1 | 0xa1);
  FUN_08b950();
  for (uVar3 = 0; uVar3 < unaff_00000000 - 1U; uVar3 = uVar3 + 1) {
    uVar2 = FUN_08b8dc();
    *(undefined1 *)(uint3)(param_4 & 0x3fff) = uVar2;
    FUN_08b9b0(0);
    if ((uVar3 & 0x7f) == 0) {
      FUN_0887cc();
    }
    param_4 = param_4 + 1;
  }
  uVar2 = FUN_08b8dc();
  *(undefined1 *)(uint3)(param_4 & 0x3fff) = uVar2;
  FUN_08b9b0(1);
  FUN_08b80c();
  return uVar3;
}


== 08b6d2
func 08b6d2 size bytes

ushort FUN_08b6d2(undefined2 param_1,undefined2 param_2,ushort param_3,short param_4,
                 ushort unaff_00000000)

{
  ushort uVar1;
  bool bVar2;
  undefined2 uVar3;
  char cVar4;
  ushort uVar5;
  ushort uVar6;
  ushort local_2;
  
  uVar1 = param_4 + 0x600;
  FUN_08b7c2(param_1,param_2);
  FUN_08b856((byte)((uVar1 & 0x700) >> 7) | 0xa0);
  FUN_08b950();
  FUN_08b856(uVar1 & 0xff);
  FUN_08b950();
  uVar6 = 0;
  local_2 = param_3;
  while (uVar5 = uVar1, uVar6 < unaff_00000000) {
    FUN_08b856(*(undefined1 *)(uint3)(local_2 & 0x3fff));
    FUN_08b950();
    local_2 = local_2 + 1;
    uVar1 = uVar5 + 1;
    uVar6 = uVar6 + 1;
    if (((uVar1 & 7) == 0) || (unaff_00000000 <= uVar6)) {
      FUN_08b80c();
      bVar2 = true;
      uVar3 = T0;
      DAT_00fc04 = uVar3;
      do {
        FUN_088794();
        DAT_00fc06 = 1000;
        FUN_0888e0();
        FUN_08b7c2(param_1,param_2);
        FUN_08b856((uVar5 & 0x700) >> 7 | 0xa0);
        cVar4 = FUN_08b950();
        if (cVar4 == '\0') {
          bVar2 = false;
        }
        FUN_08b80c();
      } while (bVar2);
      if (uVar6 < unaff_00000000) {
        FUN_08b7c2(param_1,param_2);
        FUN_08b856((byte)((uVar1 & 0x700) >> 7) | 0xa0);
        FUN_08b950();
        FUN_08b856(uVar1 & 0xff);
        FUN_08b950();
      }
    }
  }
  return uVar6;
}


== 08b7c2
func 08b7c2 size bytes

void FUN_08b7c2(void)

{
  undefined2 uVar1;
  ushort uVar2;
  
  uVar1 = T0;
  DAT_00fc04 = uVar1;
  uVar2 = P2;
  P2 = uVar2 | 0x100;
  uVar2 = DP2;
  DP2 = uVar2 | 0x100;
  uVar2 = P2;
  P2 = uVar2 | 0x200;
  DAT_00fc06 = 0x19;
  FUN_0888e0();
  uVar2 = P2;
  P2 = uVar2 & 0xfeff;
  DAT_00fc06 = 0x19;
  FUN_0888e0();
  return;
}


== 08b80c
func 08b80c size bytes

void FUN_08b80c(void)

{
  undefined2 uVar1;
  ushort uVar2;
  
  uVar1 = T0;
  DAT_00fc04 = uVar1;
  uVar2 = DP2;
  DP2 = uVar2 | 0x100;
  uVar2 = P2;
  P2 = uVar2 & 0xfeff;
  DAT_00fc06 = 0x19;
  FUN_0888e0();
  uVar2 = P2;
  P2 = uVar2 | 0x200;
  DAT_00fc06 = 0x19;
  FUN_0888e0();
  uVar2 = P2;
  P2 = uVar2 | 0x100;
  return;
}


== 08b856
func 08b856 size bytes

void FUN_08b856(ushort param_1)

{
  bool bVar1;
  byte bVar2;
  undefined2 uVar3;
  ushort uVar4;
  byte bVar5;
  
  uVar3 = T0;
  DAT_00fc04 = uVar3;
  uVar4 = DP2;
  DP2 = uVar4 | 0x100;
  bVar5 = 0;
  do {
    uVar4 = P2;
    P2 = uVar4 & 0xfdff;
    if ((param_1 & 0x80) == 0x80) {
      uVar4 = P2;
      P2 = uVar4 | 0x100;
    }
    else {
      uVar4 = P2;
      P2 = uVar4 & 0xfeff;
    }
    DAT_00fc06 = 0x19;
    FUN_0888e0();
    param_1 = (param_1 & 0xff) << 1;
    uVar4 = P2;
    P2 = uVar4 | 0x200;
    DAT_00fc06 = 0x19;
    FUN_0888e0();
    bVar2 = bVar5 + 1;
    bVar1 = bVar5 == 6;
    bVar5 = bVar2;
  } while (bVar1 || bVar2 < 7);
  uVar4 = P2;
  P2 = uVar4 & 0xfdff;
  return;
}


