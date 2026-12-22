---
title: Functions
---
# Functions

In the signatures, `x` and `y` denote numbers, `s` and `t` denote strings, and `v` denotes a variable.
A byte argument uses integer conversion and must be in the range 0 through 255.
A string position starts at 1. A type mismatch gives error 13.
The [numeric formats](numbers.md) define conversion and precision.

## Mathematics

| Function | Result and restrictions |
| --- | --- |
| `ABS(x)` | Magnitude of `x`. The magnitude of −32768 requires floating point. |
| `SGN(x)` | −1 for a negative number, 0 for zero, 1 for a positive number |
| `INT(x)` | Greatest integer no larger than `x`. `INT(-1.2)` gives −2. |
| `FIX(x)` | Integer part toward zero. `FIX(-1.2)` gives −1. |
| `SQR(x)` | Nonnegative square root. Negative input gives error 5. |
| `EXP(x)` | Natural exponential. A large positive argument can cause overflow. |
| `LOG(x)` | Natural logarithm. Zero or a negative argument gives error 5. |
| `SIN(x)` | Sine of an angle in radians |
| `COS(x)` | Cosine of an angle in radians |
| `TAN(x)` | Tangent of an angle in radians. A near-zero cosine can give a large result. |
| `ATN(x)` | Principal arctangent in radians, between −π/2 and π/2 |
| `RND` or `RND(x)` | Pseudorandom single-precision value from 0 up to, but excluding, 1 |

The dispatch code converts the argument of `SQR`, `RND`, `LOG`, `EXP`, `SIN`, `COS`, `TAN` and `ATN` to single precision.
These functions return single precision.

### Random sequence

A positive argument or bare `RND` advances the generator.
Zero returns the last value. A negative argument starts a repeatable sequence from that argument.
`RND()` gives a syntax error. [RANDOMIZE](statements.md) sets the seed.
After a fresh start, `PRINT RND;RND(0);RND(1)` prints the values `.245121`, `.245121` and `.305003`.

## Conversion and representation

| Function | Result and restrictions |
| --- | --- |
| `CINT(x)` | Signed 16-bit integer, rounded to nearest. A result outside the range gives overflow. |
| `CSNG(x)` | Single-precision approximation |
| `CDBL(x)` | Double-precision conversion of the input value |
| `STR$(x)` | Free numeric text with a minus sign or a leading space. No extra space at the end. |
| `VAL(s)` | Numeric prefix of `s`. Stops at the first character outside the number. Returns 0 without a numeric prefix. Accepts octal and hex. |
| `HEX$(x)` | Uppercase hexadecimal text of a 16-bit pattern, without `&H` or leading zeros. Zero gives `"0"`. |
| `OCT$(x)` | Octal text of a 16-bit pattern, without `&O` or leading zeros. `OCT$(-1)` gives `"177777"`. |
| `MKI$(x)` | Two bytes after integer conversion |
| `MKS$(x)` | Four bytes after single-precision conversion |
| `MKD$(x)` | Eight bytes after double-precision conversion |
| `CVI(s)` | Signed integer from the first two bytes |
| `CVS(s)` | Single-precision value from the first four bytes |
| `CVD(s)` | Double-precision value from the first eight bytes |

The three `CV` functions ignore extra bytes. A short string gives error 5.
The `MK` functions can return zero bytes within a string. `LEN` counts those bytes.
The binary conversions preserve the byte order of [random records](files.md).

```basic
10 B$=MKI$(-2)+MKS$(1.5)
20 PRINT LEN(B$);CVI(B$);CVS(MID$(B$,3))
```

Line 20 prints the values `6`, `-2` and `1.5`.

## Strings

| Function | Result and restrictions |
| --- | --- |
| `LEN(s)` | Number of bytes in `s`, from 0 to 255 |
| `ASC(s)` | Unsigned code of the first byte. An empty string gives error 5. |
| `CHR$(n)` | One byte with code `n` |
| `SPACE$(n)` | A string of `n` spaces |
| `STRING$(n,x)` | `n` copies of the byte with code `x` |
| `STRING$(n,s)` | `n` copies of the first byte of `s`. An empty `s` gives error 5. |
| `LEFT$(s,n)` | First `n` bytes, or all of `s` if shorter |
| `RIGHT$(s,n)` | Last `n` bytes, or all of `s` if shorter |
| `MID$(s,i[,n])` | Up to `n` bytes from position `i`. Without `n`, returns the rest. A start beyond the end gives an empty string. |
| `INSTR([i,]s,t)` | First position of `t` in `s` at or after `i`. Default start 1. Returns 0 if absent. |

Counts use the byte range. A count of zero gives an empty string.
The start `i` must be from 1 through 255.
`INSTR` first checks the start against the length of `s`.
A start beyond the end gives 0, even for an empty search string.
Otherwise an empty search string gives `i`.

```basic
10 PRINT INSTR(3,"ABABA","BA");INSTR("A","");INSTR("","")
20 PRINT LEFT$("ABC",2);RIGHT$("ABC",1);MID$("ABC",4)
```

Line 10 prints `4`, `1` and `0`. Line 20 prints `ABC`.
The [MID$ statement](statements.md) can change bytes in a string.

## Console, printer and files

| Function | Result and restrictions |
| --- | --- |
| `INKEY$` | Next available console character, or the empty string if none is ready. Does not wait. |
| `INPUT$(n[,#f])` | Reads exactly 1 through 255 characters. Without `f`, waits for console input without echo. The file number can omit `#`. |
| `POS(x)` | Next console column, from 1. The interpreter evaluates the argument and ignores its value. |
| `LPOS(x)` | Next printer column, from 1. Same argument convention as `POS`. |
| `EOF(f)` | −1 at end of input and 0 otherwise. A sequential output file gives error 54. |
| `LOC(f)` | Sequential record counter or current logical record number for a random file |
| `LOF(f)` | Record count from the current CP/M extent in the file control block |

Sequential input recognizes Ctrl+Z. The input buffer can advance `LOC` before the program consumes all the bytes.
For a random file, `EOF` tests the result of the record read.
`LOF` reads the CP/M record count for the current extent. It does not calculate the byte length of a multi-extent file.
See [files](files.md) for units and modes.

`TAB(` and `SPC(` are [print items](statements.md). They cannot supply a string in an expression.

## Memory, hardware and user functions

| Form | Result and restrictions |
| --- | --- |
| `FRE(x)` | Free bytes between the end of array storage and the bottom of string storage |
| `FRE(s)` | Same count after the interpreter collects unused string space |
| `PEEK(x)` | Unsigned byte at the 16-bit address. Direct use in protected mode gives error 5. |
| `INP(n)` | Unsigned byte from input port `n` |
| `VARPTR(v)` | Address of the value of an existing variable or array element. An undefined variable gives error 5. |
| `VARPTR(#f)` | Address of the data buffer for file number `f` |
| `USR[digit](x)` | Result of the machine routine at the address from `DEF USR`. Default slot 0. Also accepts a string argument. |
| `FNname[(arguments)]` | Value of the expression from the corresponding `DEF FN`, with actual arguments in parameter order |
| `ERR` | Most recent error number |
| `ERL` | Line number of the error |

`VARPTR` returns a signed integer. A negative address denotes the corresponding 16-bit pattern.

For a string variable, the address points to its three-byte descriptor.
The descriptor holds a byte count and a little-endian pointer to the first byte.
Array addresses can change when the interpreter creates variables. String data can move during garbage collection.

At a `USR` call, register A gives the type code (2, 3, 4 or 8).
HL points to `FACLO`. For a string, DE points to the descriptor.
The interpreter takes the result from its accumulator and type state.
An unset slot gives error 5. A missing `DEF FN` gives error 18.

## Source

[bintrp.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/bintrp.mac) contains `FUNDSP`, `EVAL`, `ISFUN` and `USRFN`.
[f4.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/f4.mac) supplies arithmetic.
[bistrs.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/bistrs.mac) supplies string operations.
[dskcom.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/dskcom.mac) and
[dcpm.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/dcpm.mac) implement file functions.
