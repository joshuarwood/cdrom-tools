# Implementation of Error Detection Code (EDC) which is a 
# 32-bit cyclical redundancy check (CRC) using polynomial
# 0xD801800 and a seed value of 0.

# look-up tables for EDC computation
lut   = 256 * [0] # 32 bit

def init():
    for i in range(256):
        edc = i
        for j in range(8):
            edc = (edc >> 1) ^ (0xD8018001 if edc & 1 else 0);
        lut[i] = edc & 0xFFFFFFFF;

def edc(data):
    crc = 0
    for byte in data:
        crc = (crc >> 8) ^ lut[(crc ^ byte) & 0xFF]
    return crc

if sum(lut) == 0:
    init()

