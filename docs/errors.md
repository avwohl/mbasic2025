---
title: Error codes
---
# Error codes

`ERR` gives the code. `ERL` gives the line number.
An [error handler](statements.md) can use both to select a recovery action.
The text below follows the case and punctuation of `ERRTAB` in the interpreter.

## Language and execution

| Code | Message | Typical cause |
| ---: | --- | --- |
| 1 | `NEXT without FOR` | No active loop for the counter |
| 2 | `Syntax error` | Invalid statement or punctuation |
| 3 | `RETURN without GOSUB` | No saved subroutine return |
| 4 | `Out of DATA` | No field left for `READ` |
| 5 | `Illegal function call` | Invalid argument or operation |
| 6 | `Overflow` | Value outside the available numeric range |
| 7 | `Out of memory` | Insufficient space for the program, variables or stack |
| 8 | `Undefined line number` | Target line absent |
| 9 | `Subscript out of range` | Invalid index or number of dimensions |
| 10 | `Duplicate Definition` | Repeated `DIM` or late `OPTION BASE` |
| 11 | `Division by zero` | Zero divisor |
| 12 | `Illegal direct` | Program-only statement at the prompt |
| 13 | `Type mismatch` | Incompatible operand or destination |
| 14 | `Out of string space` | Insufficient space for string data |
| 15 | `String too long` | More than 255 bytes |
| 16 | `String formula too complex` | Too many temporary strings |
| 17 | `Can't continue` | No valid continuation position |
| 18 | `Undefined user function` | No active definition for the called function |
| 19 | `No RESUME` | Program ends with an active error handler |
| 20 | `RESUME without error` | No active error handler |
| 21 | `Unprintable error` | No message for the requested code |
| 22 | `Missing operand` | Expression ends before a required operand |
| 23 | `Line buffer overflow` | Input or token conversion exceeds the buffer |
| 26 | `FOR Without NEXT` | No matching `NEXT` during a loop scan |
| 29 | `WHILE without WEND` | No matching `WEND` during a loop scan |
| 30 | `WEND without WHILE` | No active matching loop |

## Files and disks

| Code | Message | Typical cause |
| ---: | --- | --- |
| 50 | `FIELD overflow` | Field widths exceed the record length |
| 51 | `Internal error` | Internal disk processing error |
| 52 | `Bad file number` | File number outside the table or file absent from the required slot |
| 53 | `File not found` | No matching file |
| 54 | `Bad file mode` | Incompatible operation and file mode |
| 55 | `File already open` | File number in use |
| 57 | `Disk I/O error` | CP/M transfer failure |
| 58 | `File already exists` | Name conflict |
| 61 | `Disk full` | Insufficient disk space for output |
| 62 | `Input past end` | No more input available |
| 63 | `Bad record number` | Invalid record selection |
| 64 | `Bad file name` | Invalid file specification |
| 66 | `Direct statement in file` | Unnumbered command in an ASCII program |
| 67 | `Too many files` | File allocation limit |

The table has `?` entries at 24, 25, 27, 28, 56, 59, 60 and 65.
There is no block of messages for 31 through 49.
For example, `ERROR 200` without a handler reports `Unprintable error`.
`ERROR 0` itself raises error 5.

[bintrp.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/bintrp.mac) defines `ERRTAB`, `ERROR`, `ERRORS`, `ONGOTO` and `RESUME`.
