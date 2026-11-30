
import argparse

from edc import edc

def join_as_hex(data):
    return " ".join(["%02X" % byte for byte in data])

SECTOR_SIZE = 2352
MODE2_FORM1_DATA_LEN = 2048
MODE2_FORM2_DATA_LEN = 2324

parser = argparse.ArgumentParser(__file__, "Script for inspecting raw CD-ROM images")
parser.add_argument("input", help="Path to input file in .bin format")
parser.add_argument("-m", "--max-sector", default=-1, type=int, help="Maximum read sector")
args = parser.parse_args()


f = open(args.input, 'rb')

mode_count = {"mode2_form1": 0, "mode2_form2": 0}
sector_count = 0
while True:
    sector_data = f.read(SECTOR_SIZE)

    if len(sector_data) < SECTOR_SIZE:
        break

    sync_data = sector_data[0:12]
    addr_data = sector_data[12:15]
    mode_type = sector_data[15]
    flag_data = sector_data[16:24]

    if sync_data != b'\x00\xFF\xFF\xFF\xFF\xFF\xFF\xFF\xFF\xFF\xFF\x00':
        # skip non-data sector
        continue

    if mode_type == 2:
        print(
            join_as_hex(sync_data), "|",
            join_as_hex(addr_data), "| %02X |" % mode_type,
            join_as_hex(flag_data)
        )
        form1 = (flag_data[2] & 0x20) == 0
        if form1:
            edc_data = sector_data[24 + MODE2_FORM1_DATA_LEN:][:4]
            ecc_data = sector_data[24 + MODE2_FORM1_DATA_LEN:][4:]
            mode_count["mode2_form1"] += 1
            print(" EDC", join_as_hex(edc_data))
            edc_val = edc(sector_data[16:24 + MODE2_FORM1_DATA_LEN])
            print(" computed EDC", join_as_hex(edc_val.to_bytes(4, 'little')))
            #print("Form1")
        else:
            edc_data = sector_data[24 + MODE2_FORM2_DATA_LEN:][:4]
            mode_count["mode2_form2"] += 1
            #print("Form2")

    sector_count += 1

    if args.max_sector >= 0 and sector_count == args.max_sector:
        break

f.close()

print(mode_count)
