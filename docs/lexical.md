---
title: Lexical rules
---
# Lexical rules

## Lines and program entry

The console reads up to 255 characters per logical line, including the line number and spaces.
A carriage return ends the line. On disk, text normally has CR LF and a final Ctrl+Z (`1A`).
A line feed within a console line can continue the same logical line.
The interpreter ignores empty input.

At the first nonblank character, a decimal digit selects program entry.
The line number range is 0 through 65529. `LINGET` stops before another digit if the accumulated value exceeds 6552.
The interpreter removes one space after the number, if present.

It sorts lines from the lowest number to the highest. A new line with the same number replaces the old line.
A number alone deletes that line. An absent line can give error 8.

A line without a number executes immediately at the prompt. A direct statement in a program file gives error 66.
The interpreter can store a line with a syntax error. It checks most syntax when execution reaches the statement.

## Character recognition

Outside literal text, `CRUNCH` converts lowercase ASCII letters to uppercase.
It keeps ordinary spaces. The execution scanner skips spaces, tabs and line feeds between items.
A colon separates statements. The question mark is an abbreviation for `PRINT`.

```basic
10 a.b2%=7:? "Case stays here";a.b2%
20 PRINT1=4:PRINT PRINT1
30 PRINT "A:B" ' A comment: PRINT 7
```

## Names and reserved words

A name starts with a letter. It can contain up to 40 characters before the type suffix.
Other characters in the name can be letters, digits or periods.
The period can occur more than once. An underscore cannot occur in a name.

| Suffix | Type | Initial value |
| --- | --- | --- |
| `%` | Signed integer | 0 |
| `!` | Single precision | 0 |
| `#` | Double precision | 0 |
| `$` | String | Empty string |
| None | Type for the first letter, initially single precision | As above |

The name, type and scalar or array status identify the variable.
Initially `X` and `X!` denote the same scalar. `X%` and `X(1)` denote different storage.
The `DEFINT`, `DEFSNG`, `DEFDBL` and `DEFSTR` statements change the default for subsequent references.
The suffix must touch the name.

The scanner tries the [reserved words](keywords.md) for the first letter.
A letter, digit or period after a match normally makes the whole name an identifier.
Thus `PRINT1` and `TOTAL` are names. A type suffix does not cancel a keyword match.
For example, `NAME$` starts with the command `NAME` and cannot name a variable.

* `FN` and `USR` can start `FNSUM` and `USR2`.
* `TAB(` and `SPC(` include the left parenthesis. A space before it changes the meaning.
* `GO TO` and `GO SUB` also select `GOTO` and `GOSUB`.
* `AS`, `ALL` and `BASE` have special meanings only in the statements that expect them.
* `INPUT$` consists of `INPUT` and a dollar sign. Several other names, such as `LEFT$`, include the dollar sign in the token.

## Numbers

```text
digit      = "0" … "9"
digits     = digit { digit }
decimal    = digits [ "." [ digits ] ] | "." digits
exponent   = ("E" | "D") [ "+" | "-" ] digits
number     = decimal [ exponent | "%" | "!" | "#" ]
           | "&H" hex-digits | "&" [ "O" ] octal-digits
```

`FIN` reads the magnitude. The expression evaluator handles a separate leading sign.
`E` scales by a power of ten. `D` also selects double precision.

The explicit suffixes select integer, single or double precision.
An exponent ends the numeric form. A suffix after its digits remains a separate character.

A period alone can denote numeric zero.
In commands such as `EDIT .`, it denotes the current line.
The decimal scanner can skip spaces inside a number. For example, `PRINT 1 2` prints `12`.
A following `ELSE` or `EQV` does not start an exponent.

`&H` introduces up to four hexadecimal digits. `&O` or `&` introduces octal digits.
The 16-bit pattern denotes a signed integer. Both `&HFFFF` and `&177777` represent −1.
A fifth hexadecimal digit or an octal value above 65535 causes overflow.
See [numeric storage and conversion](numbers.md) for the automatic choice of precision.

## Literal text

| Context | End | Treatment |
| --- | --- | --- |
| `"text"` | Next double quote or end of line | Keeps case, spaces, colons and apostrophes |
| `REM` | End of line | Copies the rest of the line without token conversion |
| `'` | End of line | Starts a comment even after a statement without a colon |
| `DATA` | Unquoted colon or end of line | Keeps the field text for `READ` |

A string contains 0 through 255 bytes. A backslash represents itself.
`CHR$(34)` supplies a double quote within a string expression.
A missing final quote extends the string to the end of the line.

```basic
10 DATA "A:B",blue,17:READ A$,B$,N
20 PRINT A$;CHR$(34);B$;N
30 REM The colon here has no effect: END
```

## Source

[binlin.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/binlin.mac) contains `INLIN` and `GOODCH`.
[bintrp.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/bintrp.mac) contains `MAIN`, `CRUNCH`, `TSTANM`, `LINGET` and `OCTCNS`.
[biptrg.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/biptrg.mac) checks names at `PTRGET`.
