---
title: Files and program transfer
---
# Files and program transfer

## CP/M conventions

A file name is a string expression. A CP/M name has up to eight characters and an optional extension of up to three characters.
An optional drive letter and colon precede the name.
For program files, the interpreter adds `.BAS` by default. A final period suppresses that default.
Data files do not acquire a `.BAS` extension.

File number 0 serves program transfers. The normal user file numbers are 1 through 3.
The startup option `/F:n` sets the highest user file number from 0 through 15.

`/S:n` sets the maximum random record length in bytes. Its default is 128.
`/M:n` specifies the top memory address. File buffers reduce the memory available to BASIC.

## Open and close

**WARNING**

Check the file name before output. Output mode replaces an existing file.

| Form | Effect |
| --- | --- |
| `OPEN mode,[#]f,name[,length]` | Evaluates the mode string, file number and file name. Only random mode accepts a record length. |
| `CLOSE [[#]f[,[#]g]...]` | Closes the specified files and writes pending output. Without arguments, closes all user files. |
| `RESET` | Closes files, resets the CP/M disk system and restores the selected drive |
| `SYSTEM` | Closes open files and returns control to CP/M |

The first character of the mode selects the operation. The interpreter ignores its case.

| Mode | Operation | Initial state |
| --- | --- | --- |
| `"I"` | Sequential input | Opens an existing file and prepares the first input buffer |
| `"O"` | Sequential output | Creates an empty file |
| `"R"` | Random input and output | Opens or creates a file. Default logical record length 128 bytes. |

A file number already in use gives error 55. A wrong mode gives error 54.
An ordinary `RUN`, `CLEAR`, `NEW` or `END` closes user files. `STOP` leaves them open.

## Sequential transfers

| Form | Effect |
| --- | --- |
| `PRINT #f,items` | Writes ordinary print output, including the effects of commas and semicolons |
| `PRINT #f,USING format;values` | Writes [formatted output](print-using.md) |
| `WRITE #f,values` | Writes comma-separated values and a line break. Surrounds strings with double quotes. |
| `INPUT #f,v[,w]...` | Reads fields into variables. A quoted string can include commas. Numeric input converts to the destination type. |
| `LINE INPUT #f,v` | Reads a line into a string variable. Keeps spaces, quotes and commas. Removes the line terminator. |
| `INPUT$(n,#f)` | Reads a specified number of characters as a string expression |

The comma after the file number belongs to the command.
It does not advance to a print zone. A final semicolon on `PRINT #` suppresses the line break.
`WRITE #` does not add an escape sequence for an embedded double quote.
The sequential reader recognizes Ctrl+Z as end of file. A read past the end gives error 62.

```basic
10 OPEN "O",#1,"TEST.DAT"
20 WRITE #1,"Red, green",5
30 CLOSE #1
40 OPEN "I",#1,"TEST.DAT"
50 INPUT #1,T$,N
60 PRINT T$;N;EOF(1);LOC(1);LOF(1)
70 CLOSE #1
```

Line 20 writes `"Red, green",5` and a line break.
Line 60 prints the string, the value 5 and the three file results −1, 1 and 1.

## Random records

A logical record has the length from `OPEN`.
Record numbers start at 1. Record `r` starts at byte offset `(r−1) × length`.
A logical record can cross a 128-byte CP/M record boundary.

An explicit record number passes through nonnegative integer conversion.
Zero gives error 63. Without a number, the next transfer uses the previous record number plus one.

| Form | Effect |
| --- | --- |
| `FIELD [#]f,width AS v[,width AS w]...` | Maps consecutive parts of the buffer to string variables. Each width is a byte count. The sum cannot exceed the logical record length. |
| `LSET v=s` | Copies into the existing string from the left. Pads on the right with spaces. |
| `RSET v=s` | Aligns a short value at the right. Pads on the left with spaces. |
| `PUT [#]f[,r]` | Writes the logical buffer to the selected record |
| `GET [#]f[,r]` | Reads the selected record into the logical buffer |

`FIELD` changes string descriptors. It transfers no disk data.
Each `FIELD` statement starts at the start of the buffer, so multiple layouts can overlap.
A field that extends beyond the record gives error 50.
`LSET` and `RSET` preserve the destination length and keep the leftmost bytes of a long source.
Ordinary assignment can detach a variable from its field.

```basic
10 OPEN "R",#1,"ROW.DAT",12
20 FIELD #1,2 AS N$,10 AS T$
30 LSET N$=MKI$(42):LSET T$="BLUE"
40 PUT #1,1
50 GET #1,1
60 PRINT CVI(N$);T$
70 CLOSE #1
```

The first two bytes contain `2A 00`. The next ten contain `BLUE` and six spaces.
[Binary conversion functions](functions.md) also support four-byte and eight-byte values.

Character transfers can also use a random buffer.
`GET` and `PUT` reset the buffer positions.
`PRINT #` and `WRITE #` can fill the buffer before `PUT`.
`INPUT #` and `LINE INPUT #` can read the contents after `GET`.

### Position and length

* `LOC(f)` reports the current logical record number for a random file.
  For sequential transfers it counts 128-byte records that the interpreter reads or writes.
* `LOF(f)` returns the record count byte of the current CP/M extent.
  It need not equal the number of logical records.
* `EOF(f)` on sequential input checks the buffer and the next character.
  On a random file it checks the record input state. It does not compare `LOC` with `LOF`.

## Directory operations

**WARNING**

Check the name before `KILL`. The command deletes the file.

| Form | Effect |
| --- | --- |
| `FILES [pattern]` | Lists matching files. Without a pattern, lists all names and extensions on the current drive. Supports CP/M wildcards. |
| `NAME old AS new` | Renames a file on the same drive. A destination that already exists gives error 58. |
| `KILL name` | Removes a file from disk. An absent file gives error 53. |

## Program transfer

**WARNING**

Save the current program before a replacement or merge. A program transfer can discard lines or replace files.

| Form | Effect |
| --- | --- |
| `SAVE name` | Writes a [tokenized program](tokens.md) |
| `SAVE name,A` | Writes an ASCII listing |
| `SAVE name,P` | Writes a [protected program](protected.md) |
| `LOAD name` | Replaces the current program and returns to the prompt |
| `LOAD name,R` | Loads and runs the program. Keeps user files open. |
| `RUN name[,R]` | Loads and runs the program. The `R` option keeps user files open. |
| `MERGE name` | Reads numbered ASCII lines into the current program. Equal line numbers replace current lines. Either binary header gives error 54. |

`RUN 100` starts at a line in memory. `RUN "100"` reads a program file.
`SAVE` takes one option at most.
An ASCII load uses the normal line scanner. A binary load rebuilds the links.

## CHAIN and COMMON

```text
CHAIN [MERGE] name[,[start][,ALL][,DELETE range]]
COMMON variable[,variable]...
```

`CHAIN` transfers execution to another program. The optional start expression supplies a line number.
An omitted start selects the first line. Two commas before `ALL` omit the start expression.
Open files stay open.

Without `ALL`, the interpreter scans the old program for `COMMON` statements.
It keeps the listed variables, including arrays with empty parentheses.
The scan can find `COMMON` even if execution did not reach it.
A missing variable can give error 5. With `ALL`, the interpreter keeps all variables.

`CHAIN MERGE` retains the old program and overlays numbered ASCII lines.
The `DELETE` clause identifies an inclusive range to remove for the overlay.
The upper line must exist. A merge also retains default type and array base settings.

```basic
10 DIM A(5):A(1)=42:N=1
20 COMMON A(),N
30 CHAIN "PART2",100
```

If `PART2.BAS` contains line 100, execution starts there with `A(1)` equal to 42 and `N` equal to 1.

## Source

[init.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/init.mac) defines startup defaults.
[dcpm.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/dcpm.mac) contains `OPEN`, `EOF`, `LOC`, `LOF` and directory operations.
[dskcom.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/dskcom.mac) contains the transfer and field routines.
[fivdsk.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/fivdsk.mac) implements logical records.
[fiveo.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/fiveo.mac) implements `CHAIN` and `WRITE`.
