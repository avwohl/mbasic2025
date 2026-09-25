the main file to work on here is 4kbas40.mac, the annotated source.
build_4k.sh does not build it: build_4k.sh builds 4kbas40_new.mac,
the raw disassembly. Build 4kbas40.mac with:
  python3 -m um80.um80 4kbas40.mac -o 4kbas40.rel
  python3 -m um80.ul80 4kbas40.rel -o 4kbas40_built.bin -p 0
  head -c 3833 4kbas40_built.bin | cmp 4kbas40.bin -
Both sources should always match byte for byte with 4kbas40.bin
the historical basic from year 1980ish.
(ul80 pads its output to 3840 bytes, a whole 128-byte record, so
compare only the first 3833 bytes.)
Do not run build_4k_hack.sh here: it overwrites 4kbas40.mac with
fix_overlaps.py's output from 4kbas40_new.mac.
The manual for the assembler is
~/um80_and_friends/docs/external/m80.pdf and l80.pdf for the linker.
Sources of um80 ul80 are in ~/um80_and_friends
