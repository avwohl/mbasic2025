---
title: Statements and commands
---
# Statements and commands

A numbered line enters program storage. A direct command runs at the prompt.
Both forms use the same statement dispatch table.
The [grammar](grammar.md) defines expressions and lists. See [files](files.md) for disk commands, `CHAIN` and `COMMON`.

## Variables and declarations

| Form | Effect |
| --- | --- |
| `[LET] v=expr` | Evaluates the expression, converts the result to the type of `v` and stores it. Numeric and string assignments require compatible types. |
| `SWAP v,w` | Exchanges two values of the same type. Either variable can be an array element. |
| `MID$(v,i[,n])=s` | Replaces bytes in a string variable from position `i`. Leaves the length unchanged. |
| `DEFINT ranges` | Makes names in the letter ranges integer by default |
| `DEFSNG ranges` | Makes them single precision |
| `DEFDBL ranges` | Makes them double precision |
| `DEFSTR ranges` | Makes them strings |
| `OPTION BASE 0` or `OPTION BASE 1` | Sets the lower bound for every array. Default 0. Must precede all arrays and occur only once before a reset. |
| `DIM a(bounds)[,b(bounds)]...` | Allocates an array for each name. Each expression gives an inclusive upper bound. |
| `ERASE a[,b]...` | Releases the named arrays. A later `DIM` can specify new bounds. |
| `DEF FNname[(parameters)]=expr` | Defines a function in a stored program. Its name determines the result type. |
| `RANDOMIZE [x]` | Converts `x` to an integer seed. Without an argument it requests a seed from the console. |

A range consists of one letter or two letters in alphabetical order with a hyphen between them.
A comma separates ranges. An explicit [type suffix](lexical.md) takes priority over the default.

An array reference without an earlier `DIM` creates an array with upper bound 10 in each dimension.
Each subscript uses integer conversion. A wrong number of subscripts or an index outside the bounds gives error 9.
A second dimension declaration gives error 10. The first subscript varies fastest in storage.

```basic
10 DEFINT I-N:OPTION BASE 1
20 DIM TABLE(3,2)
30 DEF FNPLUS(A,B)=A+B
40 TABLE(1,2)=FNPLUS(3,4)
50 T$="ABCDE":MID$(T$,2,2)="xyz"
60 PRINT TABLE(1,2);T$
```

Line 60 prints the number `7` and the string `AxyDE`.
The `MID$` assignment copies at most the specified count, the source length and the available destination length.
Without a count it uses the available bytes. A start outside the destination gives error 5.

The interpreter registers a `DEF FN` when execution reaches it.
A call evaluates the arguments and binds them to local parameters for the expression.
Other names refer to program variables. The call must match the parameter count.
An undefined function gives error 18. A direct definition gives error 12.

## Flow of control

| Form | Effect |
| --- | --- |
| `GOTO n` or `GO TO n` | Continues at line `n`. An absent target gives error 8. |
| `GOSUB n` or `GO SUB n` | Saves the return position and transfers control to `n` |
| `RETURN` | Continues after the last active `GOSUB`. Without one, gives error 3. |
| `IF x THEN arm [ELSE arm]` | Selects the first arm for a nonzero value. Otherwise selects the second arm or skips to the next line. |
| `IF x GOTO n [ELSE arm]` | Uses a line target for the true case. A comma can precede `THEN` or `GOTO`. |
| `ON x GOTO n[,n]...` | Converts `x` to a byte and selects target 1, 2 and so on. Zero or an index beyond the list continues after the statement. |
| `ON x GOSUB n[,n]...` | Selects the same way and saves a return position for a selected target |
| `FOR v=x TO y [STEP z]` | Initializes an integer or single-precision scalar and saves the limit and step. Default step 1. |
| `NEXT [v[,w]...]` | Adds the saved step and tests the limit. An omitted name selects the innermost loop. |
| `WHILE x` | Tests `x` before each pass. Zero transfers control past the matching `WEND`. |
| `WEND` | Returns to the condition of the matching `WHILE` |
| `STOP` | Prints a break message and returns to the prompt. Keeps open files and the continuation position. |
| `END` | Closes files and returns to the prompt without a break message |
| `CONT` | Resumes after a stop or an interruption if the continuation position is still valid. Otherwise gives error 17. |

### Loops

A `FOR` loop tests the initial value before the first pass.
A positive step permits values up to the limit. A negative step permits values down to the limit.

A zero step cannot advance the counter. A string or double-precision counter gives error 13.
The interpreter evaluates the limit and step at entry. Later changes to the variables in those expressions do not change the saved values.

```basic
10 FOR I=3 TO 1 STEP -1
20 FOR J=1 TO 2
30 PRINT I;J
40 NEXT J,I
50 WHILE I<3:I=I+1:WEND
```

`NEXT J,I` completes the inner loop before it advances the outer loop.
A named `NEXT` searches for that counter and can discard inner loop entries.
Unmatched loop statements give [errors 1, 26, 29 or 30](errors.md).

### Error control

| Form | Effect |
| --- | --- |
| `ON ERROR GOTO n` | Registers the handler at an existing nonzero line |
| `ON ERROR GOTO 0` | Disables the handler. In an active handler, reports the original error. |
| `ERROR x` | Raises the error with code 1 through 255. Zero gives error 5. |
| `RESUME` or `RESUME 0` | Leaves the handler and retries the statement that failed |
| `RESUME NEXT` | Continues with the next statement, possibly on the same line |
| `RESUME n` | Continues at the specified nonzero line |

The handler can inspect `ERR` and `ERL`. It cannot catch another error until `RESUME` ends the active error state.
A normal branch alone does not end that state.

```basic
10 ON ERROR GOTO 100
20 ERROR 5:PRINT "Continued"
30 END
100 PRINT ERR;ERL
110 RESUME NEXT
```

The handler prints `5` and `20`. Execution continues at the `PRINT` after the colon.

## Comments and program data

| Form | Effect |
| --- | --- |
| `REM text` or `'text` | Ignores the rest of the line. An apostrophe can follow another statement directly. |
| `DATA item[,item]...` | Supplies literal fields in program order. Execution skips the fields. |
| `READ v[,w]...` | Assigns one field to each variable and advances the shared data position |
| `RESTORE [n]` | Resets the position to the start of the program or to the start of existing line `n` |

`READ` scans for the next `DATA`, even on a line that control flow never executes.
A quoted field can contain commas and colons. An unquoted colon ends the data statement.
A numeric destination requires a numeric field. A malformed numeric field can give a syntax error at the data line.
A read past the last field gives error 4.

```basic
10 DATA 4,"Red, green"
20 READ N,A$:RESTORE 10:READ M
30 PRINT N;M;A$
```

## Console input

| Form | Effect |
| --- | --- |
| `INPUT [;] ["prompt";] v[,w]...` | Displays the optional literal and `? `, then reads fields for the variables |
| `INPUT "prompt",v[,w]...` | Suppresses the question mark |
| `LINE INPUT [;] ["prompt";] v` | Reads a whole line into one string variable. A comma can replace the prompt semicolon. |

A semicolon immediately after `INPUT` suppresses the normal line break after the response.
`INPUT` uses commas between fields. Quotes protect a comma within a string.
An invalid response can cause `?Redo from start` and a new request for the values.

`LINE INPUT` keeps commas and quotes as data. It does not add a question mark.
Ctrl+C can interrupt console input. [File input](files.md) uses a file number in place of the prompt.

## Console and printer output

| Form | Effect |
| --- | --- |
| `PRINT [items]` or `? [items]` | Prints expressions, separators and positioning items on the console |
| `LPRINT [items]` | Sends the same output to the printer |
| `PRINT USING format;values` | Applies the [format string](print-using.md) to the values |
| `WRITE [values]` | Quotes strings, removes the initial space from positive numbers, separates values with commas and ends the line |
| `WIDTH x` | Sets the terminal width in columns. The initial width is 80. |
| `WIDTH LPRINT x` | Sets the printer width. The initial width is 132. |
| `NULL x` | Sets the number of null characters for terminal line-end padding |

### Spacing and line breaks

`PRINT` alone ends the line. Strings print without quotation marks.
A number normally has a leading sign or space and a final space.
A semicolon adds no gap. Adjacent expressions can also print without a separator.

A comma advances to the next 14-column zone or starts another line after the last available zone.
A final comma or semicolon suppresses the usual line break.
`WRITE` accepts comma or semicolon separators in the source and emits a comma for either one.

```basic
10 PRINT "ID";42;"OK"
20 WRITE "ID",42,"OK"
30 PRINT TAB(5);"A";SPC(2);"B"
```

```text
ID 42 OK
"ID",42,"OK"
    A  B
```

`TAB(n)` advances to column `n`, from 1. A target behind the current position starts another line.
`SPC(n)` emits spaces. The interpreter clamps negative offsets to zero.

On the terminal and printer it reduces the offset modulo the width, except at width 255.
At width 255, the device does not wrap lines automatically. A final `TAB` or `SPC` also suppresses the line break.

## Program management

**WARNING**

Save changes before a command that removes or replaces program lines. The interpreter does not keep an undo copy.

| Form | Effect |
| --- | --- |
| `RUN [n]` | Clears run-time state and starts at the first line or at line `n`. See also [RUN from disk](files.md). |
| `NEW` | Removes all lines, clears variables and resets tracing, automatic line entry and protection |
| `CLEAR [x][,[top][,stack]]` | Clears variables, arrays, user functions, stacks and error traps. Resets default types, data position and random state. |
| `LIST [range]` | Expands tokens and prints the selected lines on the console |
| `LLIST [range]` | Sends the listing to the printer |
| `DELETE range` | Removes a range of lines. The final line of the deletion must exist. |
| `EDIT n` | Opens the line editor at the specified line |
| `AUTO [n][,step]` | Prompts for numbered lines. Defaults to 10 and an increment of 10. A final comma selects the previous increment. |
| `RENUM [new][,[old][,step]]` | Renumbers from the first line at or above `old`. Defaults to new number 10, old number 0 and increment 10. |
| `TRON` | Displays line numbers in brackets as execution reaches them |
| `TROFF` | Stops trace output |

`LIST` and `LLIST` accept `n`, `n-m`, `-m` or `n-`.
Both ends are inclusive. Without a range, the listing includes all lines.
A period can identify the current line in a range, `EDIT` or `AUTO`.
A bare line number at the prompt removes that line.

`RENUM` updates recognized line references. It cannot update numbers in strings, comments or data.
It rejects a zero increment and a sequence that would overlap earlier lines or exceed the line number range.
A missing target can produce an undefined-line diagnostic.

In this build `CLEAR` checks that the first argument is a nonnegative integer.
It does not reserve a fixed string area from that value.
The second argument sets the top address. The third sets the stack size in bytes.
The interpreter checks that space remains for the program and the stack.
A program edit or `CLEAR` invalidates an old continuation position.

### Editor commands

An optional decimal count repeats a movement or a character operation.
Insert mode ends on Escape. Return accepts the line.

| Key | Operation |
| --- | --- |
| Space, Backspace | Move right or left |
| `I`, `X` | Insert here or append at the end |
| `D`, `C` | Delete characters or replace them with typed characters |
| `S`, `K` | Search for the next typed character or delete up to it |
| `H` | Remove the rest of the line and enter insert mode |
| `L`, `A` | List the current edit or start the edit again |
| `E`, `Q` | Accept without an echo of the rest of the line or quit without acceptance |

## Machine interface

**WARNING**

Check addresses and ports before use. A wrong address can damage the program or the operating system.

| Form | Effect |
| --- | --- |
| `POKE address,byte` | Stores a byte at a 16-bit address. Negative addresses denote the upper part of memory. |
| `OUT port,byte` | Writes one byte to an output port |
| `WAIT port,mask[,invert]` | Repeats the port read until `(input XOR invert) AND mask` is nonzero. Default `invert` is zero. The loop can wait indefinitely. |
| `DEF USR[digit]=address` | Installs one of ten machine function addresses. Default slot 0. See [USR](functions.md). |
| `CALL addressVariable[(variables)]` | Calls the routine at the address in a scalar. Passes up to 32 variable addresses. |

For one to three arguments, `CALL` supplies their addresses in HL, DE and BC, in order.
For more than three, BC points to a list of addresses from the third onward.
A machine routine can change the variables through these addresses.

## Source

[bintrp.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/bintrp.mac) contains the main statement dispatch.
[bimisc.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/bimisc.mac) implements `NEXT`, `CLEAR` and continuation.
[fiveo.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/fiveo.mac) implements `WHILE`, `CALL` and `WRITE`.
[biedit.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/biedit.mac) implements the line editor.
