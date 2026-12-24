Ghidra project and evidence
===========================

../ghidra_project is a Ghidra 12.2 project (EDC15P) with the raw-imported images
(processor C166:LE:16:default, binary loader base 0x80000). Requires the keyhana
c166-ghidra-module v1.2.4, installed in this machine's Ghidra under
Ghidra/Extensions/c166. ../../tools/ghidra/C166Dump.java is the listing script.

Programs: KC_fixed.bin (donor), DF.bin, DFp.bin (patched), CC.bin,
CCp.bin (patched), work_ng.bin (gauge-off build).

Listings:
  stub_KC_9A000.txt          the 676-byte donor stub (annotated in docs/STUB.md)
  ee_write_KC_9036A.txt      the ECU EEPROM byte-write routine
  DF_boot_dpp.txt            boot code setting DPP0/DPP1 = 0x3C/0x3D
  DF_patched_hook_stub.txt   installed DF: CALLS at the hook + relocated stub
  CC_patched_hook_stub.txt   installed CC: CALLS at the hook + relocated stub
  gauge_off_patch.txt        gauge-off build around stub+0x292 (jmpr -> epilogue)
  selftest_output.txt        CLI regression output
  web_test_output.txt        browser engine vs Python (byte-for-byte)
  browser_test_output.txt    headless Chrome end-to-end (engine)
  ui_test_output.txt         headless Chrome end-to-end (index.html UI)
