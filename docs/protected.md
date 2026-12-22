---
title: Protected mode
---
# Protected mode

Protection is a property of a saved program and of the program that `LOAD` installs.
The interpreter can run a protected program. It restricts access to program text.

**WARNING**

Keep a separate source copy. A save can replace the destination before the interpreter checks the save option.

## File and memory states

| Operation | File effect | Interpreter state |
| --- | --- | --- |
| `SAVE "JOB",P` | Writes `FE` and the protected binary body | Restores the resident program after the write. An ordinary program stays ordinary. |
| `LOAD "JOB"` with a first byte of `FE` | Reads a protected program | Sets `PROFLG`, restores the executable image, rebuilds the links and returns to the prompt |
| `LOAD "JOB",R` or `RUN "JOB"` | Reads the program | Starts execution with protection active |
| `RUN` | No file transfer | Starts the resident program and retains protection |
| `NEW` | No file transfer | Discards the program and clears protection |
| Successful ordinary `LOAD` | Replaces the resident program | Starts with the protection state of the new file |

The protected body covers the same region as [binary SAVE](tokens.md), from `TXTTAB` through `VARTAB−1`.
It includes line links, line numbers, statement bytes, line terminators and the zero link.
The interpreter converts cached branch pointers to line numbers before the write.

The body has the same length as the ordinary binary body. The header and sector padding lie outside that region.
A reader must identify the format before it interprets the bytes as line records.
The built-in loader handles the protected body before `LINKER` traverses the records.

## Command behavior after a protected load

| Action | Result in 5.21 |
| --- | --- |
| Execute the stored program | Allowed |
| Execute a direct arithmetic command such as `PRINT 2` | Allowed |
| Enter, replace or remove a line by number | Error 5 |
| `LIST`, `LLIST` or `EDIT` on a stored line | Error 5 |
| Ordinary binary `SAVE` or `SAVE ...,A` | Error 5 |
| `SAVE ...,P` | Writes another protected file |
| Direct `PEEK` or `POKE` | Error 5 |
| `MERGE` with a protected input file | Error 54, as for an ordinary binary input file |

`PROCHK` tests the flag. `PRODIR` applies the check only in direct mode.
The interpreter does not reject all commands at the prompt.
For example, the reference program accepted `RENUM` and `DELETE 10` on a protected test program.
Those commands can change program storage.

## Compatibility example

In an empty workspace the reference interpreter accepted these commands.

```basic
10 PRINT "GOOD"
20 END
SAVE "LOCK",P
```

A later `LOAD "LOCK"` followed by `LIST` produced `Illegal function call`.
A separate `RUN "LOCK"` printed `GOOD`.
The [interpreter tests](https://github.com/avwohl/mbasic2025/blob/main/parser/test_mbasic521.py) check the header and both results in a temporary directory.

## Source

[fivdsk.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/fivdsk.mac) implements `PROSAV`, `PROLOD`, `PRODIR` and `PROCHK`.
[dskcom.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/dskcom.mac) selects the file format.
[bimisc.mac](https://github.com/avwohl/mbasic2025/blob/main/mbasic_521/mbasic_src/bimisc.mac) clears `PROFLG` at program initialization.
