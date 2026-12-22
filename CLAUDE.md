# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Reconstructed 8080/Z80 assembly sources for historic Microsoft BASICs. The goal is a byte-for-byte match with the original binaries, so any source change, including cleanup of comments, labels or macros, must keep the build identical to its reference.

## Build and verify

Needs Python 3 and `pip install um80` (assembler `um80`, linker `ul80`, disassembler `ud80`); the parser also needs `pip install uplox`. Run the MBASIC scripts from their own directory:

```bash
# 5.21, modular source. build.sh does not compare, and does not stop on assembler errors: always run the cmp
(cd mbasic_521 && ./build.sh && cmp com/mbasic.com out/mbasic_go.com)

# Same binary from one Z80-mnemonic file; the script compares
(cd mbasicz && ./build.sh)

# Altair ROMs, linked at 0; the scripts compare
4k8k/4k/build_4k.sh      # builds 4kbas40_new.mac (raw), not the annotated 4kbas40.mac
4k8k/8k/build_8k.sh

# Annotated 4K source (compare only 3833 bytes: ul80 pads to 128-byte records)
(cd 4k8k/4k && python3 -m um80.um80 4kbas40.mac -o 4kbas40.rel && python3 -m um80.ul80 4kbas40.rel -o 4kbas40_built.bin -p 0 && head -c 3833 4kbas40_built.bin | cmp 4kbas40.bin -)
```

Do not run `4k8k/4k/build_4k_hack.sh` in the repository: it overwrites the annotated `4kbas40.mac`.

Parser and language-spec tests (unittest, from the repository root):

```bash
python3 -B parser/test_mbasic521.py -v
python3 -B parser/test_mbasic521.py Specification.test_scanner   # one test
python3 parser/mbasic521.py parser/example.bas                   # check a listing
```

The `Interpreter` tests run the real `mbasic.com` and are skipped unless `cpmemu` is on the path or `CPMEMU=/path/to/cpmemu` is set.

## How the pieces relate

- `mbasic_52/` is the original 5.2 source, kept as a reference. `mbasic_521/mbasic_src/` is that source with minimal changes to produce 5.21; changed code is marked `;5.21`.
- `mbasic_521` is 14 separately assembled modules joined by PUBLIC/EXTRN symbols. Link order determines the binary and is fixed in `build.sh` (see `docs/source_modules.md`).
- `mbasicz/mbasicz.mac` is the same program concatenated into one `.Z80` file. A fix in one usually needs the matching fix in the other. It builds only with um80, not genuine M80.
- `4k8k/8k/8kbas_src.mac` was annotated by pattern matching against the 4K and 5.21 sources. `mystery_8k/` is an OCR of a listing and is not built.
- `docs/` is the GitHub Pages language specification (chapter list in `docs/_config.yml`). The source and `mbasic.com` are its authority. The tests parse every BASIC example in it and compare the keyword table with the binary, so run them after editing docs or `parser/mbasic521.uplox`.

## Source constraints

- PUBLIC and EXTRN names in `mbasic_521` must have six characters or fewer, because genuine MACRO-80 keeps only six.
- Sources use LF line endings. Genuine M80 needs CR LF and silently assembles nothing without it; see `docs/building.md`.

## Stale material

- `mbasic_521/MODULE_ORDER.md` and both `CLAUDE_INSTRUCTIONS.md` files date from before the match was reached. Their size differences, "remaining work", `safe_run.sh` and `src/um80` paths no longer apply.
- Many scripts in `mbasic_521/utils/`, including `walk_compare.py`, hardcode `/home/wohl/mbasic2025/...` paths and need them corrected before use.

## Terminal Output

- NEVER output raw binary data to the terminal - it can put the terminal in graphics mode and make output unreadable
- When displaying binary data, always use hex encoding (e.g., `.hex()` in Python)
- Use `xxd` or similar tools that produce safe ASCII output

## Disassembly Reference

- Pre-generated disassemblies are in the `mbasic_521/disasm/` directory
- Use `mbasic_521/disasm/mbasic.mac` to look up reference code at specific addresses
- This is faster and more accurate than using xxd for understanding code structure

## Binary Comparison Procedure

When comparing reference mbasic.com to our build:
1. Compare byte by byte from the beginning of the file
2. Skip address bytes in instructions (CALL, JMP, JZ, JNZ, LDA, STA, LHLD, SHLD, LXI, etc.) and DW data - these are relocations
3. Find the FIRST actual opcode or immediate data difference
4. Fix it in the source
5. Rebuild and repeat
6. Do NOT look ahead to later differences
7. Do NOT calculate, report, or think about total byte differences or percentages

## README stays short
README.md is at most 150 lines. New detail goes in docs/<topic>.md with a one-line link from the README; never add sections to the README.
