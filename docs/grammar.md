---
title: Grammar and precedence
---
# Grammar and precedence

The [uplox grammar](https://github.com/avwohl/mbasic2025/blob/main/parser/mbasic521.uplox) gives the productions for individual statements and functions.
These rules describe the structure of a program. They use the [lexical rules](lexical.md).

## Notation

Quotes enclose literal text. A vertical bar separates alternatives.
Brackets enclose an optional part. Braces enclose zero or more repetitions.
`EOL` marks the end of a logical line. The examples use uppercase keywords.

## Program and branches

```text
program     = { line EOL }
line        = [ line-number ] sequence [ apostrophe-comment ]
sequence    = { [ simple ] ":" } [ simple | conditional ]
conditional = "IF" expr [ "," ] ("THEN" | "GOTO") arm [ "ELSE" arm ]
arm         = sequence | line-number [ ":" sequence ]
simple      = assignment | control | declaration | input-output
            | file-command | program-command | machine-command
            | data-statement | remark
assignment  = [ "LET" ] variable "=" expr
            | "MID$(" variable "," expr [ "," expr ] ")" "=" expr
control     = ("GOTO" | "GOSUB") line-number | "RETURN"
            | "ON" expr ("GOTO" | "GOSUB") targets
            | "ON" "ERROR" "GOTO" line-number
            | "ERROR" expr | "RESUME" [ line-number | "NEXT" ]
            | "FOR" scalar "=" expr "TO" expr [ "STEP" expr ]
            | "NEXT" [ scalar { "," scalar } ]
            | "WHILE" expr | "WEND" | "END" | "STOP"
targets     = line-number { "," line-number }
```

The command prompt accepts numbered edits and direct statements. Each line in an ASCII program needs a number.
Program storage orders the lines by number. Each stored line can have several statements.

A true condition selects the first arm. A false condition selects the second arm, if present.
The nearest unmatched `IF` takes each `ELSE`. A colon continues the current arm.
A line number at the start of an arm transfers control to that line.

```basic
10 IF A THEN IF B THEN PRINT "AB" ELSE PRINT "A":PRINT "ONLY" ELSE PRINT "NEITHER"
20 IF N<0 GOTO 50 ELSE PRINT N
30 END
50 PRINT "NEGATIVE"
```

On line 10, only `A` true and `B` false prints both `A` and `ONLY`.
If `A` is false, the outer `ELSE` prints `NEITHER` without a test of `B`.

## Names and lists

```text
name        = letter { letter | digit | "." }
scalar      = name [ "%" | "!" | "#" | "$" ]
array       = scalar ( "(" expressions ")" | "[" expressions "]" )
variable    = scalar | array
variables   = variable { "," variable }
expressions = expr { "," expr }
declaration = "DIM" array { "," array }
            | "ERASE" scalar { "," scalar }
            | "OPTION" "BASE" ("0" | "1")
            | type-rule letters { "," letters }
            | "DEF" "FN" scalar [ "(" scalar { "," scalar } ")" ] "=" expr
            | "DEF" "USR" [ digit ] "=" expr
            | "COMMON" common-item { "," common-item }
letters     = letter [ "-" letter ]
type-rule   = "DEFINT" | "DEFSNG" | "DEFDBL" | "DEFSTR"
common-item = scalar [ "(" ")" ]
```

A scalar and an array can share a name. Parentheses after a variable select array subscripts.
The `FN` prefix selects a user function. The [function signatures](functions.md) define the argument counts of built-in functions.

## Expressions

```text
expr        = equivalence { "IMP" equivalence }
equivalence = exclusive { "EQV" exclusive }
exclusive   = disjunction { "XOR" disjunction }
disjunction = conjunction { "OR" conjunction }
conjunction = negation { "AND" negation }
negation    = { "NOT" } comparison
comparison  = sum { relation sum }
sum         = remainder { ("+" | "-") remainder }
remainder   = quotient { "MOD" quotient }
quotient    = product { "\" product }
product     = signed { ("*" | "/") signed }
signed      = { "+" | "-" } power
power       = primary { "^" exponent }
exponent    = primary | ("+" | "-") signed
primary     = number | string | variable | "(" expr ")" | function
relation    = "=" | "<" | ">" | "<=" | "=<" | ">=" | "=>" | "<>" | "><"
            | "<=>" | "<>=" | "=<>" | "=><" | "><=" | ">=<"
```

The table lists the highest priority first. Binary operators of equal priority act from left to right.
A sign before the base acts after exponentiation. A sign after `^` starts a signed operand.

| Priority | Operators | Operation |
| ---: | --- | --- |
| 127 | `^` | Raise to a power in single precision |
| 125 | Unary `-` | Change the sign. Unary `+` leaves the operand unchanged. |
| 124 | `*`, `/` | Multiply or divide |
| 123 | `\` | Round both operands to integers, then divide and discard the fraction |
| 122 | `MOD` | Remainder after integer division, with the sign of the dividend |
| 121 | `+`, `-` | Add or subtract numbers. `+` also concatenates two strings. |
| 100 | Relations | Compare values |
| 90 | `NOT` | Complement each bit |
| 80 | `AND` | Both bits set |
| 70 | `OR` | Either bit set or both set |
| 60 | `XOR` | Exactly one bit set |
| 50 | `EQV` | Equal bits |
| 40 | `IMP` | First bit clear or second bit set |

```basic
10 PRINT 2^3^2;-2^2;2^-2;2^-2^2
20 PRINT -7\2;-7 MOD 2;5.5 MOD 2
30 PRINT 1<2;NOT 0=1;5 IMP 3;5 EQV 3
```

```text
 64 -4  .25  .0625
-3 -1  0
-1 -1 -5 -7
```

## Evaluation

A relation returns −1 for true and 0 for false. A condition treats any nonzero numeric value as true.
The scanner combines adjacent comparison signs into a set of acceptable outcomes.
A repeated sign gives error 2. All three different signs accept any order.
Chained comparisons use the numeric result of the previous comparison as the next left operand.

Strings compare by byte value from the left. If one string is a prefix of the other, the shorter string sorts first.
A numeric value and a string cannot share an arithmetic or comparison operation.
Logical operations convert both operands to signed 16-bit integers. They evaluate both operands.

At run time `EVAL` also accepts `NOT` at the start of an operand inside arithmetic.
The grammar uses parentheses for that uncommon form, as in `1+(NOT 0)`.

## Output

```text
print       = ( ("PRINT" | "?") [ "#" expr "," ] | "LPRINT" )
              { expr | "," | ";" | "TAB(" expr ")" | "SPC(" expr ")" }
              [ "USING" expr ";" formatted ]
formatted   = expr { separator expr } [ separator ]
separator   = "," | ";"
write       = "WRITE" [ "#" expr "," ] [ expr { separator expr } ]
```

[Statements](statements.md) and [file operations](files.md) give the remaining command forms.
[PRINT USING](print-using.md) defines the format language inside the string expression.

## Source

[bintrp.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/bintrp.mac) contains `OPTAB`, `FRMEVL`, `LOPREL`, `EVAL`, `IFS` and `PRINT`.
[f4.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/f4.mac) contains `IDIV`, `IMOD` and `FPWR`.
