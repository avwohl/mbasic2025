---
title: PRINT USING
---
# PRINT USING

The format string is a second language inside the print statement.
The interpreter evaluates the string once. It scans the characters at run time and consumes one value per field.

```text
PRINT [#file,] USING format;value[,value ...]
LPRINT USING format;value[;value ...]
```

The semicolon after the format expression is mandatory. Commas and semicolons can separate the values.
Either separator at the end suppresses the final line break.
Inside the value list a comma does not select a print zone.
The same rules apply to the console, a file and the printer.

## A complete report

```basic
10 DATA "Bolts",12.5,"Washers",3.25
20 FOR I=1 TO 2
30 READ ITEM$,COST
40 PRINT USING "\        \ **$###.##";ITEM$;COST
50 NEXT I
```

```text
Bolts      ***$12.50
Washers    ****$3.25
```

The first field has two backslashes and eight spaces. It occupies ten columns.
One literal space separates it from a nine-column amount.
The amount includes a dollar sign and two decimal places.
Asterisks fill the spare positions.

## Scan order and reuse

1. Evaluate the format expression as a string.
2. Copy literal characters to the output until a field starts.
3. If no value remains, stop before that field.
4. Evaluate the next value and check its type against the field.
5. Print the value according to the field.
6. Continue at the next format character.
7. If the format ends with values left, restart at its first character.

After the last value, the scanner still prints literals up to the next field or the end.
If a complete pass consumes no value, the interpreter reports error 5.
A format can therefore print some text before an error.

```basic
10 PRINT USING "A#B#C";7
20 PRINT USING "A#B#C";7;8;9
30 PRINT USING "(#)";1,2,3
40 PRINT USING "&";"x";:PRINT "y"
```

```text
A7B
A7B8CA9B
(1)(2)(3)
xy
```

## Literal and string fields

| Form | Meaning | Example input | Output |
| --- | --- | --- | --- |
| `!` | First character, or one space for the empty string | `"AB"` | `A` |
| `&` | Whole string, with no padding | `"Hi!"` | `Hi!` |
| `\\` | Two-character field | `"ABCDE"` | `AB` |
| `\  \` | Four-character field | `"ABCDE"` | `ABCD` |
| `_#` | Literal number sign | No value | `#` |
| `__` | Literal underscore | No value | `_` |

A pair of backslashes makes a field only if the only characters between them are spaces.
The width includes both backslashes.
The scanner takes the leftmost bytes of a long value. It pads a short value on the right with spaces.
If the pair does not form a field, the first backslash prints literally and the scan continues.

An underscore quotes the next format character. A final underscore prints as itself.
The rule applies within the format string. It does not escape the quote that ends a BASIC string literal.

```basic
10 PRINT USING "[\  \][!]";"XY";""
20 PRINT USING "_! _# _& &";"Hi"
```

```text
[XY  ][ ]
! # & Hi
```

## Numeric fields

The scanner recognizes a numeric field at `#`, a period before `#`, `**` or `$$`.
A leading plus can precede the field. A plus without a numeric field prints literally.

| Part | Characters | Rule |
| --- | --- | --- |
| Sign prefix | `+` | Reserves a position for an explicit plus or minus |
| Fill prefix | `**` | Adds two positions and replaces leading spaces with asterisks |
| Currency prefix | `$$` | Adds two positions. A single dollar sign floats immediately before the magnitude. |
| Combined prefix | `**$` | Adds three positions. Uses asterisk fill and a floating dollar sign. |
| Integer part | `#` | Reserves a digit position. Unused positions on the left become spaces or asterisks. |
| Group separator | `,` | Adds one position and enables groups of three digits to the left of the decimal point |
| Fraction | `.##` | Prints the point and one digit per following `#`. A point can also end an integer field. |
| Exponent | `^^^^` | Requests scientific notation. The four positions hold a letter, a sign and two digits. |
| Sign suffix | `+` or `-` | Moves the sign to the right if there was no leading plus |

### Decimal places and rounding

The point ends the scan of integer positions. Only consecutive number signs extend the fractional part.
The interpreter rounds the value to the requested decimal places and retains final zeros.
Rounding can increase the width of the integer part.
A field that starts with `.##` has no integer positions.
A comma after the fractional part is ordinary text.

The tables below use `·` for one output space. The actual output contains spaces.

| Format | Value | Output |
| --- | ---: | --- |
| `##.##` | 1.236 | `·1.24` |
| `##.##` | 0.5 | `·0.50` |
| `.##` | 0.4 | `.40` |
| `##.` | 5 | `·5.` |
| `##.##` | 9.999 | `10.00` |
| `###,###` | 12345 | `·12,345` |
| `###,###.##` | 1234.567 | `··1,234.57` |

### Signs, fill and currency

Without a sign control a negative value uses a position before the digits.
A final `-` prints a minus for a negative value and a space otherwise.
A final `+` prints the sign in both cases.
A leading `+` prevents recognition of a sign suffix on that field.
A single dollar sign before `#` is literal and stays in place.

| Format | Value | Output |
| --- | ---: | --- |
| `+###` | 42 | `·+42` |
| `###-` | 42 | `·42·` |
| `###+` | −42 | `·42-` |
| `+###+` | 1 | `··+1+` |
| `$###` | 2 | `$··2` |
| `$$###.##` | 12.5 | `··$12.50` |
| `**###` | 42 | `***42` |
| `**$###.##` | −12.5 | `**-$12.50` |

### Scientific notation

Four consecutive carets after the number select a power of ten.
The exponent uses `E` for integer or single precision and `D` for double precision.
The number of positions before the point controls the scale of the mantissa.
The formatter ignores the comma flag in this mode.

| Format | Value | Output |
| --- | --- | --- |
| `##.##^^^^` | `1234` | `·1.23E+03` |
| `##.##^^^^` | `1234#` | `·1.23D+03` |
| `##.##^^^^` | `.01234` | `·1.23E-02` |
| `###.##^^^^` | `12345` | `·12.35E+03` |
| `+#.##^^^^` | `1.25` | `+1.25E+00` |
| `##.##^^^^` | `0` | `·0.00E+00` |

## Width limits and errors

The scanner counts the prefix, integer positions, commas, decimal point and fractional positions.
Their total must be at most 24. The four exponent positions and a sign suffix do not enter that count.
A field of 24 number signs accepts 1. A field of 25 gives error 5.

If the value does not fit, the formatter prints `%` and extends the field.
For example, `##.##` with `123.456` produces `%123.46`.
Even the sign can cause this result. The field `##` with `-42` produces `%-42`.
A value too large for fixed notation can produce a percent sign and exponential notation.

| Condition | Result |
| --- | --- |
| Missing semicolon after the format or invalid value separator | 2, Syntax error |
| Empty format, no usable field or numeric width above 24 | 5, Illegal function call |
| Numeric format expression or wrong value type for a field | 13, Type mismatch |
| First field has no first value | 22, Missing operand |
| Value wider than its field | A percent sign before the extended output |

## Source

[biprtu.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/biprtu.mac) scans the format at `PRINUS`, `PRCCHR`, `BGSTRF`, `NUMNUM`, `FINNUM` and `ENDNUM`.
[f4.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/f4.mac) formats the number at `PUFOUT`.
The formatter uses bit 7 for formatted output, 6 for groups of three digits, 5 for asterisks and 4 for currency.
Bit 3 requests an explicit plus, bit 2 moves the sign to the end and bit 0 selects exponential notation.
