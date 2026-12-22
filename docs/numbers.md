---
title: Numeric formats
---
# Numeric formats

The interpreter uses signed integers and two sizes of Microsoft Binary Format (MBF).
Single precision occupies four bytes. Double precision occupies eight bytes.
All offsets below start at zero.

## Integer

An integer occupies two bytes in little-endian order.
For bytes `lo hi`, let `u = lo + 256 × hi`. Values below 32768 represent `u`. Larger values represent `u − 65536`.
The range is −32768 through 32767. The bytes `FE FF` represent −2.

## Single and double precision

| Property | Single (`!`) | Double (`#`) |
| --- | --- | --- |
| Fraction bytes, low end first | 0–2 | 0–6 |
| Sign bit | Bit 7 of byte 2 | Bit 7 of byte 6 |
| Exponent byte `E` | 3 | 7 |
| Stored fraction bits `p` | 23 | 55 |
| Significant bits with the implicit bit | 24 | 56 |
| Usual significant decimal digits in free output | 6 | 16 |
| Storage in the accumulator | `FACLO` through `FAC` | `DFACLO` through `FAC` |

If `E = 0`, the value is zero. The other bytes can contain old data.
For all other exponents, the sign bit `s` is 1 for a negative value.
The remaining fraction bits form an unsigned little-endian integer `F`.
The highest significant bit is implicit.

```text
value = (−1)^s × (1 + F / 2^p) × 2^(E − 129)
```

The source describes a fraction from 0.5 up to 1 and an exponent bias of octal `200` (decimal 128).
The formula above shifts that fraction left once. Thus `81` hex represents exponent zero for a significand of 1.
Both formats have a minimum positive value of `2^−128`.
The maximum magnitude equals `(2 − 2^−p) × 2^126`, approximately `1.70 × 10^38`.
There are no subnormal values, infinities or NaNs.

## Byte examples

| Value | Single | Double |
| ---: | --- | --- |
| 0 | `00 00 00 00` | `00 00 00 00 00 00 00 00` |
| 0.5 | `00 00 00 80` | `00 00 00 00 00 00 00 80` |
| 1 | `00 00 00 81` | `00 00 00 00 00 00 00 81` |
| 1.5 | `00 00 40 81` | `00 00 00 00 00 00 40 81` |
| −1.5 | `00 00 C0 81` | `00 00 00 00 00 00 C0 81` |
| 2 | `00 00 00 82` | `00 00 00 00 00 00 00 82` |
| 32768 | `00 00 00 90` | `00 00 00 00 00 00 00 90` |

For example, in single precision `00 00 C0 81` has `s = 1` and `F = 0x400000`.
The fraction adds one half to 1. The exponent factor is 1. The result is −1.5.

`MKI$`, `MKS$` and `MKD$` return these bytes without a token or a length prefix.
`CVI`, `CVS` and `CVD` read them from a string.
A [tokenized constant](tokens.md) adds a type code before the bytes.
The sign of a negative source literal normally occupies a separate operator token.

## Precision of a decimal literal

`FIN` starts an ordinary decimal magnitude as an integer.
The accumulator changes to single precision on a decimal point or when the positive integer exceeds 32767.
For each new digit, the scanner multiplies the accumulated magnitude by ten and adds the digit.
If the magnitude already reached 1000000 before the next digit, the scanner first changes single to double precision.
Leading zeros therefore do not count toward this threshold.
The scanner applies the decimal scale after the digit scan.

| Input | Type | Reason |
| --- | --- | --- |
| `32767` | Integer | Fits in the positive range |
| `32768`, `1.` | Single | Magnitude or decimal point |
| `1234567` | Single | Seven significant digits |
| `12345678` | Double | Eighth significant digit |
| `1E3` | Single | `E` requests at least single precision |
| `1D3` | Double | `D` requests double precision |
| `1.9%` | Integer, value 2 | Explicit integer conversion |
| `1!`, `1#` | Single, double | Explicit precision |

## Arithmetic and conversion

Addition, subtraction, multiplication and comparison use the wider numeric type.
Integer arithmetic can promote an out-of-range result to single precision.
Ordinary division of integers gives a single-precision result.
A double operand selects double precision for ordinary division.
Exponentiation and the transcendental functions use single precision in this build.

`CINT` and assignment to an integer round to the nearest integer. A half rounds away from zero.
`INT` rounds down. `FIX` discards the fractional part.

Conversion to single precision rounds the discarded low bits.
Conversion from single to double adds four low bytes of zeros. It cannot recover earlier precision.

```basic
10 PRINT CINT(-2.5);INT(-2.5);FIX(-2.5)
20 PRINT 1/3;1#/3;CDBL(1.1)
```

```text
-3 -3 -2
 .333333  .3333333333333333  1.100000023841858
```

Underflow produces zero. A floating-point overflow or division by zero can print a diagnostic and continue with a limit value.
For example, without an error handler, `PRINT 1/0;2` prints `Division by zero` and then `1.70141E+38` and `2`.
An active error handler can intercept the error. See [error codes](errors.md).

## Source

[f4.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/f4.mac) defines the accumulator layout and arithmetic.
Relevant labels include `ROUND`, `FRCINT`, `FRCSNG`, `FRCDBL`, `FIN`, `FINDIG` and `FOUT`.
[dskcom.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/dskcom.mac) implements the binary string conversions.
