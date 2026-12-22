---
title: Keywords and tokens
---
# Keywords and tokens

The tables list the 141 entries of `RESLST` and `SPCTAB` in byte order.
A space between hex bytes separates a prefix from its selector.
The [parser tests](https://github.com/avwohl/mbasic2025/blob/main/parser/test_mbasic521.py) compare every row with the reference COM file.

`GO TO` and `GOTO` have the same code. The special `GO` scanner also accepts `GO SUB` for `GOSUB`.
`?` has the code for `PRINT`. The scanner inserts extra bytes for `ELSE`, `WHILE` and the apostrophe.
See [tokenized BASIC](tokens.md) for those sequences and the numeric codes.

`AS`, `BASE`, `ALL` and the file options `A`, `P` and `R` remain text.
`INPUT$` uses `85 24`. The forms `PRINT#`, `INPUT#` and `WRITE#` retain the ASCII `#`.
Unused dispatch slots do not define additional keywords. For example, `RESLST` omits `CSAVE` and `CLOAD`.

## Statements and commands

| Spelling | Hex | Reference |
| --- | --- | --- |
| `END` | `81` | [Statements](statements.md) |
| `FOR` | `82` | [Statements](statements.md) |
| `NEXT` | `83` | [Statements](statements.md) |
| `DATA` | `84` | [Lexical rules](lexical.md) |
| `INPUT` | `85` | [Statements](statements.md) |
| `DIM` | `86` | [Statements](statements.md) |
| `READ` | `87` | [Statements](statements.md) |
| `LET` | `88` | [Statements](statements.md) |
| `GOTO` | `89` | [Statements](statements.md) |
| `GO TO` | `89` | [Statements](statements.md) |
| `RUN` | `8A` | [Statements](statements.md) |
| `IF` | `8B` | [Statements](statements.md) |
| `RESTORE` | `8C` | [Statements](statements.md) |
| `GOSUB` | `8D` | [Statements](statements.md) |
| `RETURN` | `8E` | [Statements](statements.md) |
| `REM` | `8F` | [Lexical rules](lexical.md) |
| `STOP` | `90` | [Statements](statements.md) |
| `PRINT` | `91` | [Statements](statements.md) |
| `CLEAR` | `92` | [Statements](statements.md) |
| `LIST` | `93` | [Statements](statements.md) |
| `NEW` | `94` | [Statements](statements.md) |
| `ON` | `95` | [Statements](statements.md) |
| `NULL` | `96` | [Statements](statements.md) |
| `WAIT` | `97` | [Statements](statements.md) |
| `DEF` | `98` | [Statements](statements.md) |
| `POKE` | `99` | [Statements](statements.md) |
| `CONT` | `9A` | [Statements](statements.md) |
| `OUT` | `9D` | [Statements](statements.md) |
| `LPRINT` | `9E` | [Statements](statements.md) |
| `LLIST` | `9F` | [Statements](statements.md) |
| `WIDTH` | `A1` | [Statements](statements.md) |
| `ELSE` | `A2` | [Grammar](grammar.md) |
| `TRON` | `A3` | [Statements](statements.md) |
| `TROFF` | `A4` | [Statements](statements.md) |
| `SWAP` | `A5` | [Statements](statements.md) |
| `ERASE` | `A6` | [Statements](statements.md) |
| `EDIT` | `A7` | [Statements](statements.md) |
| `ERROR` | `A8` | [Statements](statements.md) |
| `RESUME` | `A9` | [Statements](statements.md) |
| `DELETE` | `AA` | [Statements](statements.md) |
| `AUTO` | `AB` | [Statements](statements.md) |
| `RENUM` | `AC` | [Statements](statements.md) |
| `DEFSTR` | `AD` | [Statements](statements.md) |
| `DEFINT` | `AE` | [Statements](statements.md) |
| `DEFSNG` | `AF` | [Statements](statements.md) |
| `DEFDBL` | `B0` | [Statements](statements.md) |
| `LINE` | `B1` | [Statements](statements.md) |
| `WHILE` | `B4` | [Statements](statements.md) |
| `WEND` | `B5` | [Statements](statements.md) |
| `CALL` | `B6` | [Statements](statements.md) |
| `WRITE` | `B7` | [Statements](statements.md) |
| `COMMON` | `B8` | [Files](files.md) |
| `CHAIN` | `B9` | [Files](files.md) |
| `OPTION` | `BA` | [Statements](statements.md) |
| `RANDOMIZE` | `BB` | [Statements](statements.md) |
| `SYSTEM` | `BD` | [Files](files.md) |
| `OPEN` | `BF` | [Files](files.md) |
| `FIELD` | `C0` | [Files](files.md) |
| `GET` | `C1` | [Files](files.md) |
| `PUT` | `C2` | [Files](files.md) |
| `CLOSE` | `C3` | [Files](files.md) |
| `LOAD` | `C4` | [Files](files.md) |
| `MERGE` | `C5` | [Files](files.md) |
| `FILES` | `C6` | [Files](files.md) |
| `NAME` | `C7` | [Files](files.md) |
| `KILL` | `C8` | [Files](files.md) |
| `LSET` | `C9` | [Files](files.md) |
| `RSET` | `CA` | [Files](files.md) |
| `SAVE` | `CB` | [Files](files.md) |
| `RESET` | `CC` | [Files](files.md) |

## Other single-byte forms

| Spelling | Hex | Reference |
| --- | --- | --- |
| `TO` | `CE` | [Grammar](grammar.md) |
| `THEN` | `CF` | [Grammar](grammar.md) |
| `TAB(` | `D0` | [Statements](statements.md) |
| `STEP` | `D1` | [Grammar](grammar.md) |
| `USR` | `D2` | [Functions](functions.md) |
| `FN` | `D3` | [Functions](functions.md) |
| `SPC(` | `D4` | [Statements](statements.md) |
| `NOT` | `D5` | [Grammar](grammar.md) |
| `ERL` | `D6` | [Functions](functions.md) |
| `ERR` | `D7` | [Functions](functions.md) |
| `STRING$` | `D8` | [Functions](functions.md) |
| `USING` | `D9` | [PRINT USING](print-using.md) |
| `INSTR` | `DA` | [Functions](functions.md) |
| `'` | `DB` | [Lexical rules](lexical.md) |
| `VARPTR` | `DC` | [Functions](functions.md) |
| `INKEY$` | `DD` | [Functions](functions.md) |

## Operators

| Spelling | Hex | Reference |
| --- | --- | --- |
| `>` | `EF` | [Grammar](grammar.md) |
| `=` | `F0` | [Grammar](grammar.md) |
| `<` | `F1` | [Grammar](grammar.md) |
| `+` | `F2` | [Grammar](grammar.md) |
| `-` | `F3` | [Grammar](grammar.md) |
| `*` | `F4` | [Grammar](grammar.md) |
| `/` | `F5` | [Grammar](grammar.md) |
| `^` | `F6` | [Grammar](grammar.md) |
| `AND` | `F7` | [Grammar](grammar.md) |
| `OR` | `F8` | [Grammar](grammar.md) |
| `XOR` | `F9` | [Grammar](grammar.md) |
| `EQV` | `FA` | [Grammar](grammar.md) |
| `IMP` | `FB` | [Grammar](grammar.md) |
| `MOD` | `FC` | [Grammar](grammar.md) |
| `\` | `FD` | [Grammar](grammar.md) |

## Functions with prefix FF

| Spelling | Hex | Reference |
| --- | --- | --- |
| `LEFT$` | `FF 81` | [Functions](functions.md) |
| `RIGHT$` | `FF 82` | [Functions](functions.md) |
| `MID$` | `FF 83` | [Functions](functions.md) |
| `SGN` | `FF 84` | [Functions](functions.md) |
| `INT` | `FF 85` | [Functions](functions.md) |
| `ABS` | `FF 86` | [Functions](functions.md) |
| `SQR` | `FF 87` | [Functions](functions.md) |
| `RND` | `FF 88` | [Functions](functions.md) |
| `SIN` | `FF 89` | [Functions](functions.md) |
| `LOG` | `FF 8A` | [Functions](functions.md) |
| `EXP` | `FF 8B` | [Functions](functions.md) |
| `COS` | `FF 8C` | [Functions](functions.md) |
| `TAN` | `FF 8D` | [Functions](functions.md) |
| `ATN` | `FF 8E` | [Functions](functions.md) |
| `FRE` | `FF 8F` | [Functions](functions.md) |
| `INP` | `FF 90` | [Functions](functions.md) |
| `POS` | `FF 91` | [Functions](functions.md) |
| `LEN` | `FF 92` | [Functions](functions.md) |
| `STR$` | `FF 93` | [Functions](functions.md) |
| `VAL` | `FF 94` | [Functions](functions.md) |
| `ASC` | `FF 95` | [Functions](functions.md) |
| `CHR$` | `FF 96` | [Functions](functions.md) |
| `PEEK` | `FF 97` | [Functions](functions.md) |
| `SPACE$` | `FF 98` | [Functions](functions.md) |
| `OCT$` | `FF 99` | [Functions](functions.md) |
| `HEX$` | `FF 9A` | [Functions](functions.md) |
| `LPOS` | `FF 9B` | [Functions](functions.md) |
| `CINT` | `FF 9C` | [Functions](functions.md) |
| `CSNG` | `FF 9D` | [Functions](functions.md) |
| `CDBL` | `FF 9E` | [Functions](functions.md) |
| `FIX` | `FF 9F` | [Functions](functions.md) |
| `CVI` | `FF AB` | [Functions](functions.md) |
| `CVS` | `FF AC` | [Functions](functions.md) |
| `CVD` | `FF AD` | [Functions](functions.md) |
| `EOF` | `FF AF` | [Functions](functions.md) |
| `LOC` | `FF B0` | [Functions](functions.md) |
| `LOF` | `FF B1` | [Functions](functions.md) |
| `MKI$` | `FF B2` | [Functions](functions.md) |
| `MKS$` | `FF B3` | [Functions](functions.md) |
| `MKD$` | `FF B4` | [Functions](functions.md) |

## Source

[bintrp.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/bintrp.mac) defines `STMDSP`, `FUNDSP`, `ALPTAB`, `RESLST` and `SPCTAB`.
