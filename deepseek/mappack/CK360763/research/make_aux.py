#!/usr/bin/env python3
"""Build auxiliary CSV/JSON for the security/login research."""
import csv, json, os
ROOT = r'C:\REA\deepseek\mappack\CK360763\research'
EXP = r'C:\REA\deepseek\mappack\CK360763\ghidra\exports'
BIN = r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin'
b = open(BIN, 'rb').read()

# ---- functions ----
funcs = []
with open(os.path.join(EXP, 'functions.csv'), newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        funcs.append(row)
def fname(addr):
    v = int(addr, 16)
    for row in funcs:
        if int(row['body_min'], 16) <= v <= int(row['body_max'], 16):
            return row['name'], row['entry']
    return '', ''

# ---- readers of the 0xF2FBC / 0xD2FBC parameter block ----
readers = []
with open(os.path.join(EXP, 'references.csv'), newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        try:
            ta = int(row['to'], 16)
        except Exception:
            continue
        if (0xF2FBC <= ta <= 0xF2FE8) or (0xD2FBC <= ta <= 0xD2FE8):
            n, e = fname(row['from'])
            readers.append(dict(reference_from=row['from'], target=row['to'],
                                type=row['type'], instruction=row['instruction'],
                                function_entry=e, function_name=n))
with open(os.path.join(ROOT, 'immo_record_readers.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['reference_from','target','type','instruction','function_entry','function_name'])
    w.writeheader(); w.writerows(readers)

# ---- record bytes/fields ----
def u16(o): return b[o] | (b[o+1] << 8)
fields = []
for off in range(0, 0x40, 2):
    fields.append(dict(offset=f'0x{off:02X}', cpu=f'0x{0xF2FBC+off:05X}',
                       file=f'0x{0x72FBC+off:05X}', word=f'0x{u16(0x72FBC+off):04X}'))
rec = dict(
    structure_base=dict(cpu='0xF2FBC', file='0x72FBC',
        pointer_source=dict(table_cpu='0xF138A', table_file='0x7138A', stored_pointer='0x2FBC'),
        note='The word at 0xF138A is a 16-bit near pointer 0x2FBC; DPP0=0x3C maps it to CPU 0xF2FBC.'),
    copy=dict(cpu='0xD2FBC', file='0x52FBC'),
    fields=fields,
    claims_checked=dict(
        prior_record_start_cpu='0xF2FC4', prior_record_start_file='0x72FC4',
        prior_record_start_is_offset_8_of_structure=True,
        prior_bytes='70 17 70 17 30 75 08 00 2C 01 08 00',
        prior_state_byte_offset_9_value='0x01',
        finding='Byte +9 from 0xF2FC4 is the high byte of the 16-bit little-endian word 0x012C at 0xF2FCC (structure+0x10). It is not accessed as a byte or compared with 0x01/0xFF by any reference found. No writes to this block exist in flash.'
    ),
    readers=readers,
    function_count=len(set(r['function_entry'] for r in readers)),
)
with open(os.path.join(ROOT, 'immo_records.json'), 'w', encoding='utf-8') as f:
    json.dump(rec, f, indent=2)

# ---- EEPROM init descriptor table (read only when word[0xC832]==0xD0D0) ----
rows = []
for i in range(0xF3):
    base = 0x10402 + i*4
    dest = u16(base); flags = u16(base+2)
    rows.append(dict(index=i, dest=f'0x{dest:04X}', flags=f'0x{flags:04X}',
                     source_offset=f'0x{flags & 0x1FF:03X}',
                     source_cpu=f'0x{0xF1408 + (flags & 0x1FF):05X}'))
with open(os.path.join(ROOT, 'eeprom_init_descriptors.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['index','dest','flags','source_offset','source_cpu'])
    w.writeheader(); w.writerows(rows)

# ---- EEPROM field map (offset in 512-byte image; RAM buffer base 0xC800) ----
fields = [
 dict(eeprom_offset='0x04F', size=1, ram_copy='0xC84F', used_at='0x91550, 0x93540', meaning='signature byte; must equal 0xD1 for the boot path to accept; task00_init also gates calibration byte 0xF1019 on it'),
 dict(eeprom_offset='0x12E', size=2, ram_copy='0xC92E', used_at='0x932AC', meaning='validated with check constant 0x55 (two copies at +0x32)'),
 dict(eeprom_offset='0x131', size=14, ram_copy='0xC931', used_at='0x932BE', meaning='key/coding string (VAGSuite 305); copy at 0x163; check byte at 0x131+14 with XOR key 0xBA'),
 dict(eeprom_offset='0x140', size=17, ram_copy='0xC940', used_at='0x932D0', meaning='VIN string (VAGSuite 320); copy at 0x172; check byte at 0x140+17 with XOR key 0xAE'),
 dict(eeprom_offset='0x152', size=3, ram_copy='0xC952', used_at='0x932E4', meaning='validated with check constant 0xA5 (two copies at +0x32)'),
 dict(eeprom_offset='0x19C', size=0x2E, ram_copy='0xC99C->0xCA00', used_at='0x93204', meaning='46-byte block copied to RAM; selector 0xC99B (offset 0x19B) chooses destination slot'),
 dict(eeprom_offset='0x1AA', size=2, ram_copy='0xCA0E->0xC13E', used_at='0x9330A, 0xA5428', meaning='16-bit immobiliser code; used by task63 auth at 0xA5506/0xA561E'),
 dict(eeprom_offset='0x1AC', size=2, ram_copy='0xCA10->0xC1CC', used_at='0x93326', meaning='16-bit value copied to engine RAM'),
 dict(eeprom_offset='0x1AE', size=2, ram_copy='0xCA12->0xC1DE', used_at='0x93316', meaning='16-bit value copied to engine RAM'),
 dict(eeprom_offset='0x1B0', size=1, ram_copy='0xCA14->0xC394->0xC2FC', used_at='0x93274, 0x93302', meaning='immobiliser byte (VAGSuite 432); 0x60 off, 0x73 on; copy at 0x1DE'),
 dict(eeprom_offset='0x1B1', size=1, ram_copy='0xCA15->0xC39A', used_at='0x93336', meaning='byte copied to 0xC39A'),
 dict(eeprom_offset='0x1BF', size=4, ram_copy='0xCA23..0xCA26->0xC018..0xC01B', used_at='0x933C4', meaning='mileage field (VAGSuite 447-450)'),
 dict(eeprom_offset='0x1C6', size=1, ram_copy='0xCA2A', used_at='0x9323E', meaning='nibble-swapped byte copied to 0xC5B6/0xC52A'),
 dict(eeprom_offset='0x03E', size=2, ram_copy='0xC83E', used_at='0xA5352', meaning='first of three redundant 16-bit copies (0x3E/0x42/0x52) majority-voted by task63'),
 dict(eeprom_offset='0x042', size=2, ram_copy='0xC842', used_at='0xA5352', meaning='second redundant copy'),
 dict(eeprom_offset='0x052', size=2, ram_copy='0xC852', used_at='0xA5352', meaning='third redundant copy'),
 dict(eeprom_offset='0x040/0x050/0x060', size=2, ram_copy='0xC840/0xC850/0xC860', used_at='0x92B66..0x92BCA', meaning='three redundant 16-bit values with check bytes at 0x4E/0x5E/0x67'),
 dict(eeprom_offset='0x06F..0x091,0x0CA..0x101,0x191..0x1D7,0x1F8..0x1FF', size=0, ram_copy='', used_at='0x92F00..0x92FB4', meaning='default-fill/init destinations described by table at CPU 0x90402 when word[0xC832]==0xD0D0'),
 dict(eeprom_offset='0x1F8', size=7, ram_copy='0xC9F8->0xCAB6', used_at='0x93560', meaning='7-byte block copied to RAM 0xCAB6'),
]
with open(os.path.join(ROOT, 'eeprom_field_map.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['eeprom_offset','size','ram_copy','used_at','meaning'])
    w.writeheader(); w.writerows(fields)

# ---- call graph edges (verified direct calls in refs) ----
edges = []
with open(os.path.join(EXP, 'references.csv'), newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        if row['from'] in ('091440','092a86','092ab6','092af4','092f92','093610','0932b6','0932c8','0932dc','0932ee','093680','093698'):
            n, e = fname(row['from'])
            edges.append(dict(from_addr=row['from'], from_func=n, from_entry=e,
                              to_addr=row['to'], type=row['type'], instruction=row['instruction']))
with open(os.path.join(ROOT, 'eeprom_call_graph.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['from_addr','from_func','from_entry','to_addr','type','instruction'])
    w.writeheader(); w.writerows(edges)

print('readers', len(readers), 'functions', rec['function_count'])
print('descriptors', len(rows))
print('edges', len(edges))
