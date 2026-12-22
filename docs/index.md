---
title: Language specification
---
# MBASIC 5.21 for CP/M

This specification describes the interpreter that identifies itself as `BASIC-80 Rev. 5.21`, dated 28 July 1981.
It covers text input, program storage, execution and disk files.

## Find a rule

| Task | Reference |
| --- | --- |
| Recognize names, numbers, comments and lines | [Lexical rules](lexical.md) |
| Parse a statement or evaluate an expression | [Grammar and precedence](grammar.md) · [uplox parser](parser.md) |
| Find a reserved word or a token by byte value | [Keyword and token index](keywords.md) |
| Read a program file | [Tokenized BASIC](tokens.md) · [Protected mode](protected.md) |
| Interpret binary values | [Integer, single and double precision](numbers.md) |
| Check an argument or a return value | [Functions](functions.md) |
| Follow program flow or edit a program | [Statements and commands](statements.md) |
| Transfer data or programs | [Files and program transfer](files.md) |
| Format a report | [PRINT USING](print-using.md) |
| Identify an error | [Error codes](errors.md) |

## One line in three forms

```basic
10 PRINT 10
```

The first `10` identifies the line. The second `10` is a value.
The parser recognizes the statement and the integer operand.
The interpreter stores the line number as `0A 00` in the record header.
It stores the body as `91 20 0F 0A 00`, including the line terminator.
Execution prints a space, `10`, another space and a line break.

## Scope and evidence

The [reconstructed source](https://github.com/avwohl/mbasic2025/tree/main/mbasic_521/mbasic_src) defines this dialect.
The [reference program](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/com/mbasic.com) supplies the byte and output examples.
A rebuild from the 14 [source modules](source_modules.md) matched all 24,320 bytes.
Module names and assembly labels identify the implementation of each rule.

The [VT180 BASIC-80 manual](https://github.com/avwohl/retro_docs/blob/main/mbasic/basic_ref.txt),
[Python interpreter](https://github.com/avwohl/mbasic) and
[C++ interpreter](https://github.com/avwohl/mbasicc) give additional examples and comparisons.
Their extensions do not define this build. For example, this build has no cassette commands.

## Terms and notation

| Term | Meaning |
| --- | --- |
| Direct command | An unnumbered line that the interpreter executes at the prompt |
| Stored line | A numbered record in the program area |
| Statement | One instruction within a line |
| Token | One code for a keyword, operator or constant in program storage |
| Field | A part of a format string or a slice of a file buffer |
| Byte | An unsigned value from 0 to 255 |
| Word | Two bytes, low byte first |
| `x`, `y` | Numeric expressions |
| `s`, `t` | String expressions |
| `v` | A variable or an array element |
| `n` | A line number in a branch or a count in a function |
| `f` | A file number |
| `[item]` | An optional item in a syntax pattern |
| `...` | A repetition of the preceding form |

The examples use literal BASIC punctuation. Hexadecimal byte sequences put the first byte on the left.
