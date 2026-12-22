# Building with MACRO-80 and the um80 Toolchain

The README covers the basic build. This page has the details of the two assembler toolchains.

## Microsoft MACRO-80 and LINK-80

The genuine MACRO-80 and LINK-80 (version 3.44, run under a CP/M emulator
such as [cpmemu](https://github.com/avwohl/cpmemu)) also build
`mbasic_521`, 4K BASIC (`4kbas40_new.mac` and the annotated
`4kbas40.mac`) and 8K BASIC byte for byte, apart from uninitialized
memory (see `DS` below). The .REL files of M80 and
um80 mix, with either linker. Notes:

- Give M80 the sources with CR LF line endings. The files here end their
  lines with LF only, and given LF only, M80 assembles nothing: it writes
  an empty .REL, warns only "%No END statement" and reports no error.
- M80 keeps six characters of a name. Every PUBLIC and EXTRN name in
  `mbasic_521` has six characters or fewer, so that a module from M80
  links with a module from um80.
- LINK-80 does not clear the memory that `DS` reserves. In `mbasic_521`
  those bytes (mostly the data area, up to 0C3F, and the `ds 7` at
  5FF9-5FFF) come out as whatever L80 had in its memory. ul80 writes
  zeros there, as the historic binary has. To compare an L80 build, see
  [`altairsim/README.md`](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/altairsim/README.md#checking-the-build).
- Link the Altair ROMs at 0 (L80 `/P:0`; answer Y to "Origin below loader
  memory, move anyway").
- L80 and ul80 write whole 128-byte records. 4K BASIC is 3833 bytes, so
  the file is 3840 bytes: compare the first 3833. ul80 fills the last 7
  bytes with zeros; L80 leaves whatever was in its memory there.
- `mbasicz` builds only with um80. In `.Z80` mode M80 reads `SET` as the
  Z80 instruction (the directive is `ASET`), and it wants the
  two-operand forms `ADD A,r`, `ADC A,r` and `SBC A,r`.

## um80 Toolchain

The um80 toolchain includes:

**um80** - MACRO-80 compatible assembler
```
um80 source.mac -o output.rel [-l listing.prn]
```

**ul80** - LINK-80 compatible linker
```
ul80 -o output.com [-s] file1.rel file2.rel ...
```
- `-s` generates a `.sym` symbol file
- `-x` outputs Intel HEX format
- `-p ORIGIN` sets program origin (default: 0x100)
