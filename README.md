# cdrom-tools
This project implements tools in Python for inspecting raw CD-ROM images. It is intended as a training exercise to understand Mode 2 formats, EDC, and ECC calculations for educational purposes.
It is based on C code from the [edccchk](https://github.com/claunia/edccchk/tree/master) and [edcre](https://github.com/alex-free/edcre/tree/master) projects.

# Sector Types

CD-ROMs organize data into 2352 byte long sectors with different amounts of user-accessible data determined by the sector type.
The terminology describing each sector type can be pretty confusing. For simplicity, I chose to focus on two common types for
storing data for PCs:
1. Mode 2 (XA) Form 1
2. Mode 2 (XA) Form 2

Mode 2 (XA) Form 1 has 2048 user-accessible data bytes. The remaining bytes are 12 bytes of sync data, 3 bytes for address information
given as HH:MM:SS where SS goes from 0-74 (75 'seconds' per minute), 1 byte 0x02 to specify Mode 2, 8 bytes of flags, a 4 byte EDC cyclical
redundancy check (CRC), and 276 bytes of ECC data. This is organized as follows:
```
       0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F
0000h 00 FF FF FF FF FF FF FF FF FF FF 00 [-ADDR-] 02
0010h [--FLAGS--] [--FLAGS--] [---DATA...
...
0810h             ...DATA---] [---EDC---] [---ECC...
...
0920h                                      ...ECC---]
```
Mode 2 (XA) Form 2 differs from Mode 2 (XA) Form 1 by removing the 276 bytes of ECC data in favor of increasing user-accessible data to 2324 bytes.
This is typically used for compressed audio/video files where data integrity is less critical since errors don't typically crash the
PC program running from the CD-ROM. It is orgaanized as follows:
```
       0  1  2  3  4  5  6  7  8  9  A  B  C  D  E  F
0000h 00 FF FF FF FF FF FF FF FF FF FF 00 [-ADDR-] 02
0010h [--FLAGS--] [--FLAGS--] [---DATA...
...
0920h                         ...DATA---] [---EDC---
```
Note that in both cases the FLAGS field is duplicated for redundancy.

# Acknowledgements
Many thanks to the authors of the [edccchk](https://github.com/claunia/edccchk/tree/master) and [edcre](https://github.com/alex-free/edcre/tree/master) projects.
