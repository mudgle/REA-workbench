VWK503MH 00AE — merged sweep + no-immobilizer-LED-after-sweep candidates

Built from the unmodified VWK503MH 00AE sweep blocks in tools/vwcluster_sweeps.py
and the same one-record serializer fix that was bench-verified on its own.

The user's requested behavior: the immobilizer LED MAY light during the LED
sweep itself, but it must remain off in normal operation after the sweep.
Therefore the stock sweep LED tables are intentionally left untouched.
The only functional addition is our serializer record.

led_sweep + no-immo LED after sweep
  block:     VWK503MH_00AE_led_sweep_no_immo_led_block.bin     (556 bytes)
  EEPROM:    VWK503MH_00AE_led_sweep_no_immo_led_candidate.bin (2048 bytes)
  header:    73 12 14 02 00 AE   (code 532, data 18, 4 records)
  records:   0055F9<-4C, 0055FB<-0F, 01465A<-10, 0148D8<-00
  data ends: 00 1F

full_sweep + no-immo LED after sweep
  block:     VWK503MH_00AE_full_sweep_no_immo_led_block.bin     (384 bytes)
  EEPROM:    VWK503MH_00AE_full_sweep_no_immo_led_candidate.bin (2048 bytes)
  header:    59 1A 60 01 00 AE   (code 352, data 26, 6 records)
  records:   0055F9<-4C, 0055FA<-83, 0055FB<-0E,
             014659<-26, 01465A<-0F, 0148D8<-00
  data ends: 00 7F

What changed relative to each stock sweep block
------------------------------------------------
1. Appended the validated no-immo-LED record to the sweep's patch data:

     0x0148D8 <- 0x00   (was 0x04)

   This is CPU bank-2 0xC8D8, the immediate operand of the C805 serializer's
   "LDA #$04", which fed "TSB $0ACA". It blocks the normal
   CAF-bit-6 -> ACA-bit-2 (immobilizer warning) path.

2. Nothing in the sweep code or its LED tables was changed.
   The sweep still writes its full 0x0ACA mask directly (including bit 2),
   so it can light the immobilizer LED during the sweep as before.

Header fields were recomputed for the new data length and H0 checksum.
Trailer values now cover all records: 00 1F for led_sweep, 00 7F for
full_sweep. The H1 always-install bit remains clear, exactly as in the
stock sweep blocks.

Validation performed:
  - parse_patch_bytes(..., "VWK503") valid for both blocks
  - all original records retained in order; one new final record
  - trailer exact and matches the record count
  - sweep code and LED tables byte-identical to the stock blocks
  - candidate EEPROM is the original 2048-byte dump with only the block
    at 0x4F6 replaced

These merged candidates are generated and statically validated, but have NOT
been flashed or bench-tested. The stock sweeps overwrite the factory patch;
these candidates carry our fix inside the sweep block instead.

BENCH RESULTS: BOTH MERGED CANDIDATES FAILED.

- led_sweep merged (556 B): flashed and read back; after power-cycle the
  speedometer twitched briefly, sweep did not run, traction-control lamp
  stayed lit. A 30-second key-off retry also failed. Reverted to the verified
  simple-fix EEPROM and confirmed normal behavior.
- full_sweep merged (384 B): flashed and read back; same failure (brief
  speedo twitch, no sweep, traction-control lamp lit). Ordinary power-cycle
  and 30-second power-off both failed. Reverted to the verified simple-fix
  EEPROM; full 2048-byte read-back matched and normal behavior was confirmed:
  immobilizer LED off, coolant warning blinking, traction-control lamp off.

Do not use these merged candidates as working modifications. Since both
merged candidates fail the same way, the next diagnostic is the unmodified
stock full_sweep block alone, to distinguish a merge fault from a sweep /
bench activation fault.

STOCK FULLSWEEP CONTROL TEST: flashed the unmodified 380-byte hayperek block
(header F4 16 60 01 00 AE, no LED-off record) at 0x4F6; read-back matched.
It also failed: no full sweep ran, with no speedometer twitch. The verified
simple-fix EEPROM was restored, read-back matched, and the user confirmed
normal behavior again.

Conclusion: the stock published FullSweep block does not activate on this
bench cluster either. The merge record is therefore not shown to be the
cause; sweep activation on this bench setup is an independent problem.
