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
| `END` | `81` | [Flow of control](statements.md#flow-of-control) |
| `FOR` | `82` | [Loops](statements.md#loops) |
| `NEXT` | `83` | [Loops](statements.md#loops) |
| `DATA` | `84` | [Comments and program data](statements.md#comments-and-program-data) |
| `INPUT` | `85` | [Console input](statements.md#console-input) |
| `DIM` | `86` | [Variables and declarations](statements.md#variables-and-declarations) |
| `READ` | `87` | [Comments and program data](statements.md#comments-and-program-data) |
| `LET` | `88` | [Variables and declarations](statements.md#variables-and-declarations) |
| `GOTO` | `89` | [Flow of control](statements.md#flow-of-control) |
| `GO TO` | `89` | [Flow of control](statements.md#flow-of-control) |
| `RUN` | `8A` | [Program management](statements.md#program-management) |
| `IF` | `8B` | [Flow of control](statements.md#flow-of-control) |
| `RESTORE` | `8C` | [Comments and program data](statements.md#comments-and-program-data) |
| `GOSUB` | `8D` | [Flow of control](statements.md#flow-of-control) |
| `RETURN` | `8E` | [Flow of control](statements.md#flow-of-control) |
| `REM` | `8F` | [Comments and program data](statements.md#comments-and-program-data) |
| `STOP` | `90` | [Flow of control](statements.md#flow-of-control) |
| `PRINT` | `91` | [Console and printer output](statements.md#console-and-printer-output) |
| `CLEAR` | `92` | [Program management](statements.md#program-management) |
| `LIST` | `93` | [Program management](statements.md#program-management) |
| `NEW` | `94` | [Program management](statements.md#program-management) |
| `ON` | `95` | [Flow of control](statements.md#flow-of-control) |
| `NULL` | `96` | [Console and printer output](statements.md#console-and-printer-output) |
| `WAIT` | `97` | [Machine interface](statements.md#machine-interface) |
| `DEF` | `98` | [Variables and declarations](statements.md#variables-and-declarations) |
| `POKE` | `99` | [Machine interface](statements.md#machine-interface) |
| `CONT` | `9A` | [Flow of control](statements.md#flow-of-control) |
| `OUT` | `9D` | [Machine interface](statements.md#machine-interface) |
| `LPRINT` | `9E` | [Console and printer output](statements.md#console-and-printer-output) |
| `LLIST` | `9F` | [Program management](statements.md#program-management) |
| `WIDTH` | `A1` | [Console and printer output](statements.md#console-and-printer-output) |
| `ELSE` | `A2` | [Program and branches](grammar.md#program-and-branches) |
| `TRON` | `A3` | [Program management](statements.md#program-management) |
| `TROFF` | `A4` | [Program management](statements.md#program-management) |
| `SWAP` | `A5` | [Variables and declarations](statements.md#variables-and-declarations) |
| `ERASE` | `A6` | [Variables and declarations](statements.md#variables-and-declarations) |
| `EDIT` | `A7` | [Editor commands](statements.md#editor-commands) |
| `ERROR` | `A8` | [Error control](statements.md#error-control) |
| `RESUME` | `A9` | [Error control](statements.md#error-control) |
| `DELETE` | `AA` | [Program management](statements.md#program-management) |
| `AUTO` | `AB` | [Program management](statements.md#program-management) |
| `RENUM` | `AC` | [Program management](statements.md#program-management) |
| `DEFSTR` | `AD` | [Variables and declarations](statements.md#variables-and-declarations) |
| `DEFINT` | `AE` | [Variables and declarations](statements.md#variables-and-declarations) |
| `DEFSNG` | `AF` | [Variables and declarations](statements.md#variables-and-declarations) |
| `DEFDBL` | `B0` | [Variables and declarations](statements.md#variables-and-declarations) |
| `LINE` | `B1` | [Console input](statements.md#console-input) |
| `WHILE` | `B4` | [Loops](statements.md#loops) |
| `WEND` | `B5` | [Loops](statements.md#loops) |
| `CALL` | `B6` | [Machine interface](statements.md#machine-interface) |
| `WRITE` | `B7` | [Console and printer output](statements.md#console-and-printer-output) |
| `COMMON` | `B8` | [CHAIN and COMMON](files.md#chain-and-common) |
| `CHAIN` | `B9` | [CHAIN and COMMON](files.md#chain-and-common) |
| `OPTION` | `BA` | [Variables and declarations](statements.md#variables-and-declarations) |
| `RANDOMIZE` | `BB` | [Variables and declarations](statements.md#variables-and-declarations) |
| `SYSTEM` | `BD` | [Open and close](files.md#open-and-close) |
| `OPEN` | `BF` | [Open and close](files.md#open-and-close) |
| `FIELD` | `C0` | [Random records](files.md#random-records) |
| `GET` | `C1` | [Random records](files.md#random-records) |
| `PUT` | `C2` | [Random records](files.md#random-records) |
| `CLOSE` | `C3` | [Open and close](files.md#open-and-close) |
| `LOAD` | `C4` | [Program transfer](files.md#program-transfer) |
| `MERGE` | `C5` | [Program transfer](files.md#program-transfer) |
| `FILES` | `C6` | [Directory operations](files.md#directory-operations) |
| `NAME` | `C7` | [Directory operations](files.md#directory-operations) |
| `KILL` | `C8` | [Directory operations](files.md#directory-operations) |
| `LSET` | `C9` | [Random records](files.md#random-records) |
| `RSET` | `CA` | [Random records](files.md#random-records) |
| `SAVE` | `CB` | [Program transfer](files.md#program-transfer) |
| `RESET` | `CC` | [Open and close](files.md#open-and-close) |

## Other single-byte forms

| Spelling | Hex | Reference |
| --- | --- | --- |
| `TO` | `CE` | [Loops](statements.md#loops) |
| `THEN` | `CF` | [Program and branches](grammar.md#program-and-branches) |
| `TAB(` | `D0` | [Spacing and line breaks](statements.md#spacing-and-line-breaks) |
| `STEP` | `D1` | [Loops](statements.md#loops) |
| `USR` | `D2` | [Memory, hardware and user functions](functions.md#memory-hardware-and-user-functions) |
| `FN` | `D3` | [Memory, hardware and user functions](functions.md#memory-hardware-and-user-functions) |
| `SPC(` | `D4` | [Spacing and line breaks](statements.md#spacing-and-line-breaks) |
| `NOT` | `D5` | [Expressions](grammar.md#expressions) |
| `ERL` | `D6` | [Memory, hardware and user functions](functions.md#memory-hardware-and-user-functions) |
| `ERR` | `D7` | [Memory, hardware and user functions](functions.md#memory-hardware-and-user-functions) |
| `STRING$` | `D8` | [Strings](functions.md#strings) |
| `USING` | `D9` | [PRINT USING](print-using.md#print-using) |
| `INSTR` | `DA` | [Strings](functions.md#strings) |
| `'` | `DB` | [Comments and program data](statements.md#comments-and-program-data) |
| `VARPTR` | `DC` | [Memory, hardware and user functions](functions.md#memory-hardware-and-user-functions) |
| `INKEY$` | `DD` | [Console, printer and files](functions.md#console-printer-and-files) |

## Operators

| Spelling | Hex | Reference |
| --- | --- | --- |
| `>` | `EF` | [Expressions](grammar.md#expressions) |
| `=` | `F0` | [Expressions](grammar.md#expressions) |
| `<` | `F1` | [Expressions](grammar.md#expressions) |
| `+` | `F2` | [Expressions](grammar.md#expressions) |
| `-` | `F3` | [Expressions](grammar.md#expressions) |
| `*` | `F4` | [Expressions](grammar.md#expressions) |
| `/` | `F5` | [Expressions](grammar.md#expressions) |
| `^` | `F6` | [Expressions](grammar.md#expressions) |
| `AND` | `F7` | [Expressions](grammar.md#expressions) |
| `OR` | `F8` | [Expressions](grammar.md#expressions) |
| `XOR` | `F9` | [Expressions](grammar.md#expressions) |
| `EQV` | `FA` | [Expressions](grammar.md#expressions) |
| `IMP` | `FB` | [Expressions](grammar.md#expressions) |
| `MOD` | `FC` | [Expressions](grammar.md#expressions) |
| `\` | `FD` | [Expressions](grammar.md#expressions) |

## Functions with prefix FF

| Spelling | Hex | Reference |
| --- | --- | --- |
| `LEFT$` | `FF 81` | [Strings](functions.md#strings) |
| `RIGHT$` | `FF 82` | [Strings](functions.md#strings) |
| `MID$` | `FF 83` | [Strings](functions.md#strings) |
| `SGN` | `FF 84` | [Mathematics](functions.md#mathematics) |
| `INT` | `FF 85` | [Mathematics](functions.md#mathematics) |
| `ABS` | `FF 86` | [Mathematics](functions.md#mathematics) |
| `SQR` | `FF 87` | [Mathematics](functions.md#mathematics) |
| `RND` | `FF 88` | [Random sequence](functions.md#random-sequence) |
| `SIN` | `FF 89` | [Mathematics](functions.md#mathematics) |
| `LOG` | `FF 8A` | [Mathematics](functions.md#mathematics) |
| `EXP` | `FF 8B` | [Mathematics](functions.md#mathematics) |
| `COS` | `FF 8C` | [Mathematics](functions.md#mathematics) |
| `TAN` | `FF 8D` | [Mathematics](functions.md#mathematics) |
| `ATN` | `FF 8E` | [Mathematics](functions.md#mathematics) |
| `FRE` | `FF 8F` | [Memory, hardware and user functions](functions.md#memory-hardware-and-user-functions) |
| `INP` | `FF 90` | [Memory, hardware and user functions](functions.md#memory-hardware-and-user-functions) |
| `POS` | `FF 91` | [Console, printer and files](functions.md#console-printer-and-files) |
| `LEN` | `FF 92` | [Strings](functions.md#strings) |
| `STR$` | `FF 93` | [Conversion and representation](functions.md#conversion-and-representation) |
| `VAL` | `FF 94` | [Conversion and representation](functions.md#conversion-and-representation) |
| `ASC` | `FF 95` | [Strings](functions.md#strings) |
| `CHR$` | `FF 96` | [Strings](functions.md#strings) |
| `PEEK` | `FF 97` | [Memory, hardware and user functions](functions.md#memory-hardware-and-user-functions) |
| `SPACE$` | `FF 98` | [Strings](functions.md#strings) |
| `OCT$` | `FF 99` | [Conversion and representation](functions.md#conversion-and-representation) |
| `HEX$` | `FF 9A` | [Conversion and representation](functions.md#conversion-and-representation) |
| `LPOS` | `FF 9B` | [Console, printer and files](functions.md#console-printer-and-files) |
| `CINT` | `FF 9C` | [Conversion and representation](functions.md#conversion-and-representation) |
| `CSNG` | `FF 9D` | [Conversion and representation](functions.md#conversion-and-representation) |
| `CDBL` | `FF 9E` | [Conversion and representation](functions.md#conversion-and-representation) |
| `FIX` | `FF 9F` | [Mathematics](functions.md#mathematics) |
| `CVI` | `FF AB` | [Conversion and representation](functions.md#conversion-and-representation) |
| `CVS` | `FF AC` | [Conversion and representation](functions.md#conversion-and-representation) |
| `CVD` | `FF AD` | [Conversion and representation](functions.md#conversion-and-representation) |
| `EOF` | `FF AF` | [Console, printer and files](functions.md#console-printer-and-files) |
| `LOC` | `FF B0` | [Console, printer and files](functions.md#console-printer-and-files) |
| `LOF` | `FF B1` | [Console, printer and files](functions.md#console-printer-and-files) |
| `MKI$` | `FF B2` | [Conversion and representation](functions.md#conversion-and-representation) |
| `MKS$` | `FF B3` | [Conversion and representation](functions.md#conversion-and-representation) |
| `MKD$` | `FF B4` | [Conversion and representation](functions.md#conversion-and-representation) |

## Source

[bintrp.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/bintrp.mac) defines `STMDSP`, `FUNDSP`, `ALPTAB`, `RESLST` and `SPCTAB`.
