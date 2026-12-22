---
title: Tokenized BASIC
---
# Tokenized BASIC

## File structure

`SAVE "TINY"` writes a binary program. `SAVE "TINY",A` writes an ASCII listing.
`SAVE "TINY",P` writes a [protected file](protected.md).
The interpreter uses the first byte to select the program format.

| First byte | Format | Body |
| --- | --- | --- |
| `FF` | Ordinary binary | Linked line records and a zero link |
| `FE` | Protected binary | Protected program image |
| Other | ASCII | The first byte belongs to the text. The reader parses numbered lines. |

In a binary program the header byte occurs once. It does not occupy space in the loaded program area.
All words use little-endian order.

```text
binary         = FF { record } 00 00
record         = nonzero-link line-number { item } 00
nonzero-link   = word
line-number    = word
item           = text-byte | keyword | FF selector | numeric-constant
```

A record begins with a two-byte address. It points to the link of the next record in memory.
The last record points to a zero word. A zero word in the link position ends the program immediately.
For an empty program, the first bytes contain `FF 00 00`.

The address depends on the memory configuration at save time.
`LINKER` scans the records and reconstructs these addresses after a load.
The record length is four header bytes plus the body length plus one terminator.
A file reader can use this length to find the next record without a load address.

CP/M writes physical records of 128 bytes. The close routine adds Ctrl+Z after the final link. The last sector can contain unused data.
That data does not belong to the BASIC program.
Both `00` and `1A` can occur inside a constant.

## Constant codes

| Hex | Bytes after code | Interpretation |
| --- | ---: | --- |
| `0B` | 2 | Octal integer, 16-bit pattern |
| `0C` | 2 | Hexadecimal integer, 16-bit pattern |
| `0D` | 2 | Cached branch address in memory |
| `0E` | 2 | Unsigned line number reference |
| `0F` | 1 | Unsigned integer, normally 10 through 255 |
| `11` through `1A` | 0 | Integer 0 through 9, equal to the code minus `11` hex |
| `1C` | 2 | Signed integer, normally 256 through 32767 for a positive decimal literal |
| `1D` | 4 | Single precision |
| `1F` | 8 | Double precision |

The [numeric formats](numbers.md) define the payloads.
`10` and `1E` serve as internal scan markers. The ordinary writer does not emit them as numeric literals.
The literal `10` uses `0F 0A`. Only the digits 0 through 9 have one-byte forms.

## How the scanner selects a code

`CRUNCH` starts in ordinary numeric mode.
A digit or period can introduce a numeric value. The interpreter uses the resulting type to select the shortest applicable code.
A name keeps its internal digits and periods as ASCII.
A punctuation mark after a name normally permits numeric input again.

These tokens in `LNTKTB` select the mode for line numbers.

```text
RESTORE  AUTO  RENUM  DELETE  EDIT  RESUME  ERL
ELSE     RUN   LIST   LLIST   GOTO  THEN    GOSUB
```

In that mode a decimal number takes code `0E`. A period remains text.
A comma can retain the mode, as in `ON I GOTO 100,200`.
A colon cancels it. A new keyword sets the mode for that keyword.

At execution, `GOTO2` can replace `0E` and its number with `0D` and the address one byte before the target record.
`SCCPTR` restores the line numbers before a binary save.

## Text and special sequences

Ordinary names, suffixes, parentheses, separators and spaces retain their character bytes.
The scanner converts letters in names to uppercase.
Quotes, comments and `DATA` obey the [literal text rules](lexical.md).
The [keyword table](keywords.md) gives each code, including the second byte for a function.

| Source | Bytes | Explanation |
| --- | --- | --- |
| `?` | `91` | Same as `PRINT` |
| `ELSE` | `3A A2` | Hidden colon before the keyword |
| `'` | `3A 8F DB` | Hidden colon, `REM` and the apostrophe code, then raw text |
| `WHILE` | `B4 F2` | The interpreter inserts unary plus |
| `TAB(`, `SPC(` | `D0`, `D4` | The code includes the left parenthesis |
| `LEFT$(` | `FF 81 28` | The left parenthesis follows the function code |
| `<=` | `F1 F0` | Two separate comparison tokens |
| `-1` | `F3 12` | Unary minus followed by the small integer |

The listing routine suppresses the inserted punctuation in the special sequences.
It reconstructs the numeric text from values. A listing can change the text of a literal or expand an abbreviation.

## Worked file

```basic
10 PRINT "A"
20 GOTO 10
```

The reference interpreter with its default file buffers wrote this prefix.

```text
FF
D4 61  0A 00  91 20 22 41 22 00
DE 61  14 00  89 20 0E 0A 00 00
00 00
1A
```

The records start at file offsets 1 and 11. Both have length 10.
The link words contain `61D4` and `61DE` hex. The final link starts at offset 21.
On line 20 the first zero after `0A` is the high byte of the target. The next zero ends the line.

## Reader checks

1. Read the header byte.
2. For an ordinary binary file, read a link word.
3. If the link is zero, stop.
4. Read the line number.
5. Read each item and its full payload. Treat the next zero at an item boundary as the line terminator.
6. Repeat from step 2.

A truncated word, missing selector, incomplete payload or missing end marker indicates an incomplete file.
An unknown code needs a diagnostic because its length can affect the next record.

## Source

[dskcom.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/dskcom.mac) contains `BINSAV`, `BINPSV` and `BINLOD`.
[bintrp.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/bintrp.mac) contains `CRUNCH`, `LNTKTB`, `CHRCON`, `GOTO2`, `CHEAD` and `LISPRT`.
