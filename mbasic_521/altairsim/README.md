# Building MBASIC 5.21 under altairsim

This directory builds MBASIC 5.21 with the genuine Microsoft tools, MACRO-80
and LINK-80 3.44, running on CP/M 2.2 on a simulated Altair 8800. To build with
the `um80` cross tools instead, see [`../README.md`](../README.md).

| File | Description |
|------|-------------|
| `mbasic521.toml` | altairsim machine: 8080, 64K RAM, 2SIO console, FDC+ with a 1.5 MB floppy, host bridge |
| `MBASIC521.DSK` | Bootable CP/M 2.2 disk with `M80`, `L80`, `R`, `W`, `HDIR`, `SUBMIT` and `MAKE.SUB` |

Download the simulator from <https://altairsim.com>. You need `altairsim` on
your path, in a version that has the `fdcplus` and
`hostbridge` boards. The steps below were checked with 1.4.1.

## Quick start

Start altairsim from this directory. The machine boots CP/M by itself:

```
$ cd mbasic_521/altairsim
$ altairsim mbasic521.toml
...
62K CP/M 2.2b v1.2
For Altair 1.5Mb Floppy

A>SUBMIT MAKE
```

The build takes under a minute at the default full speed. When it finishes, run
the new BASIC:

```
A>MBASIC
BASIC-80 Rev. 5.21
[CP/M Version]
Copyright 1977-1981 (C) by Microsoft
Created: 28-Jul-81
22072 Bytes free
Ok
SYSTEM
```

`SYSTEM` returns to CP/M. To leave the simulator, press `^E` for the monitor,
then type `QUIT`.

The simulator writes to `MBASIC521.DSK` directly, and git tracks that file, so
every build shows up as a change to it. To discard the changes, quit altairsim
and restore the disk with git, or work on a copy.

## What MAKE.SUB does

1. **Copies the sources in.** `R MBASIC_SRC/*.MAC` reads
   `../mbasic_src/*.mac` onto the CP/M disk. Edit the sources on the host: each
   build overwrites the copies on `A:`.
2. **Erases** the old `MBASIC.COM` and `.REL` files.
3. **Assembles** the 14 modules, each with `M80 =name/L`. This writes
   `name.REL` and the listing `name.PRN`.
4. **Links** them into `MBASIC.COM`.
5. **Copies the results out** to this directory: the `.PRN` and `.REL` files
   and `MBASIC.COM`. The listings are then erased from `A:` to save space.

To see the script, enter `TYPE MAKE.SUB`.

`R` (host to CP/M), `W` (CP/M to host) and `HDIR` (list host files) use the host
bridge. Its root is `mbasic_521/`, set by `hostdir = ".."` in `mbasic521.toml`,
so host paths are relative to that directory.

The sources have LF line endings, and M80 needs CR LF: given LF only, it
assembles nothing and reports no error. `R` treats `.MAC` files as text and
converts the line endings, reporting `(text, by extension)`.

## Building by hand

To rebuild after changing one module, for example `bio.mac`:

```
A>R MBASIC_SRC/BIO.MAC
A>M80 =BIO/L
A>ERA MBASIC.COM
A>L80 /P:100,BINTRP,F4,BIPTRG,BIEDIT,BIPRTU,BIO,BIMISC,BISTRS,BINLIN,FIVEO,DSKCOM,DCPM,FIVDSK,INIT,MBASIC/N/E
A>W MBASIC.COM ALTAIRSIM/MBASIC.COM
```

Type the `L80` command on one line. This needs the other `.REL` files, which a
full build leaves on the disk.

- `/L` makes M80 write a listing. Leave it off if you do not need one.
- `/P:100` sets the origin to 0100H, where CP/M loads programs.
- `MBASIC/N` names the output file, and `/E` writes it and exits to CP/M.
- **Keep the module order.** It determines the binary; see
  [`source_modules.md`](../../docs/source_modules.md).

## Checking the build

Each assembly should end with `No Fatal error(s)`. The feature names M80 prints
first (`/extended/`, `/lpt/`, `/z80/` and so on) are normal. The link should
report:

```
Data    0100    6000    <24320>
```

`MBASIC.COM` is 24320 bytes, like the reference `../com/mbasic.com`, but a plain
`cmp` reports differences. LINK-80 does not clear the memory that `DS`
reserves, so those bytes hold leftover data where the reference has zeros. This
check, run on the host from this directory, ignores differences where the
reference byte is zero:

```bash
python3 - <<'EOF'
new = open("MBASIC.COM", "rb").read()
ref = open("../com/mbasic.com", "rb").read()
bad = [i for i, (n, r) in enumerate(zip(new, ref)) if n != r and r != 0]
if len(new) != len(ref):
    print("Size differs:", len(new), "expected", len(ref))
elif bad:
    print("First difference at address %04XH" % (bad[0] + 0x100))
else:
    print("OK")
EOF
```

It cannot see a wrong byte where the reference has a real zero. For an exact
comparison after a source change, use the `um80` build, which must match the
reference byte for byte.

See [`building.md`](../../docs/building.md) for more about the two toolchains.
