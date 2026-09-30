# Notes for Claude

## Terminal Output

- NEVER output raw binary data to the terminal - it can put the terminal in graphics mode and make output unreadable
- When displaying binary data, always use hex encoding (e.g., `.hex()` in Python)
- Use `xxd` or similar tools that produce safe ASCII output

## Disassembly Reference

- Pre-generated disassemblies are in the `disasm/` directory
- Use `disasm/mbasic.mac` to look up reference code at specific addresses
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
