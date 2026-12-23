# Building with MACRO-80 and the um80 Toolchain

The default build of MBASIC 5.21 uses um80 and ul80. The optional build
uses Microsoft MACRO-80 (M80) and LINK-80 (L80). Each build compares
the complete output with `mbasic_521/com/mbasic.com`.

## Microsoft MACRO-80 and LINK-80

Supply your own CP/M copies of `M80.COM` and `L80.COM`. We tested version
3.44 of both tools. [cpmemu](https://github.com/avwohl/cpmemu) runs them
directly on host files. This build requires neither um80 nor a disk image.

The script uses `CPMEMU` if you set it. Otherwise, it searches `PATH`
and then tries `../cpmemu/src/cpmemu` relative to the repository root.

1. If you have the source in `../cpmemu`, run `make -C ../cpmemu/src` from the repository root.
2. If the executable is elsewhere and outside `PATH`, set `CPMEMU` to its path.
3. From the repository root, run the build with the paths to both tools.

```bash
cd mbasic_521
export M80_COM=/path/to/M80.COM
export L80_COM=/path/to/L80.COM
./build.sh --m80
```

The file `m80.cfg` maps drive B to `mbasic_src/` and drive A to `out/m80/`.
M80 writes object files (`.rel`) and listings (`.prn`). L80 writes
`mbasic.com` and `mbasic.sym`. The script saves a log for each command in
`out/m80/`.

cpmemu converts LF to CR LF when M80 reads a source file. The files in
`mbasic_src/` stay unchanged. With LF alone, M80 can write an empty
object file and report "%No END statement" without a fatal error.
The script treats that warning as an error. A cpmemu warning about a
comma or slash in a file name is harmless here. M80 and L80 read the
full command line, which uses those characters as separators.

### Why the L80 command includes `/D:6000`

`DS` reserves space without a value. For example, in `bintrp.mac`,
`prmstk: dw 0` puts two zero bytes in the object file. The next line,
`prmlen: ds 2`, advances the address by two bytes and supplies no data.
The reference has zeros in both locations. A comparison that skips all
zeros would miss an error in `prmstk`.

The final `ds 7` in `init.mac` is only one example, as
[pull request 1](https://github.com/avwohl/mbasic2025/pull/1) explains. The M80 object
files leave 1,234 bytes in 14 ranges without data. The table gives the
first and last addresses in hexadecimal at a load address of `0100H`.

| Module | Address ranges |
| --- | --- |
| `bintrp.mac` | 0145–0146, 0169–016C, 017D–017E, 0181–0182, 01DD–01F2, 01F9–01FA, 048D–048E |
| `bintrp.mac` | 079E–0821, 0823–0960, 0962–0AE3, 0AE6–0C3F |
| `fivdsk.mac` | 5D6F–5D75 |
| `init.mac` | 5D8A–5D8B, 5FF9–5FFF |

With `/P:100` alone, L80 can write the previous contents of memory in
these ranges. The program ends at `5FFFH`. The script adds `/D:6000`
to place the empty data segment at the next address. With both options,
L80 3.44 under cpmemu wrote zeros in all 14 ranges. A test with RAM
set to `A5H` gave the same result. The script compares all 24,320 bytes
without changes to the output.

### Compatibility with other builds

- M80 keeps six characters of each external name. All PUBLIC and EXTRN
  names in `mbasic_521` fit this limit. Either linker can use object files
  from both assemblers together.
- M80 and L80 also build 4K BASIC (`4kbas40_new.mac` and the annotated
  `4kbas40.mac`) and 8K BASIC. Link the Altair ROMs at zero with `/P:0`.
  Answer Y to "Origin below loader memory, move anyway".
- L80 and ul80 write whole 128-byte records. For 4K BASIC, compare the
  first 3,833 bytes of the 3,840-byte file. ul80 pads the file with seven
  zeros. L80 can leave other values there.
- `mbasicz` builds only with um80. In `.Z80` mode M80 reads `SET` as the
  Z80 instruction. It requires `ASET` for the directive and two operands
  for `ADD A,r`, `ADC A,r` and `SBC A,r`.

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
