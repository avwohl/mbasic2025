---
title: Running the parser
---
# Running the uplox parser

The [grammar](https://github.com/avwohl/mbasic2025/blob/main/parser/mbasic521.uplox) defines the lexer and the LALR parser.
The [Python driver](https://github.com/avwohl/mbasic2025/blob/main/parser/mbasic521.py) accepts ASCII listings and direct commands.
It uses [uplox](https://github.com/avwohl/uplox) to build the tables once per process.
It does not execute the input program.

## Installation

1. Clone the repository.

   ```sh
   git clone https://github.com/avwohl/mbasic2025.git
   ```

2. Enter the repository.

   ```sh
   cd mbasic2025
   ```

3. Create a virtual environment.

   ```sh
   python3 -m venv .venv
   ```

4. Activate the environment.

   ```sh
   . .venv/bin/activate
   ```

5. Install uplox.

   ```sh
   python3 -m pip install --upgrade uplox
   ```

## Checking a file

Run the driver from the repository root.

```sh
python3 parser/mbasic521.py parser/example.bas
```

For the [sample program](https://github.com/avwohl/mbasic2025/blob/main/parser/example.bas) the driver prints `parser/example.bas: OK`.
One command can check several files. It reports the first error per file.
Exit status 0 indicates success. Status 1 indicates a file or syntax error.

The driver accepts CR, LF and CR LF line endings. It supplies a final line break if necessary.
It stops at the first CP/M Ctrl+Z.
It folds ASCII letters for recognition and preserves the original token text.
It checks the 255-character line limit, name lengths, line numbers and default type letters.

## Building a parser bundle

1. Check the grammar for conflicts.

   ```sh
   uplox check parser/mbasic521.uplox
   ```

2. Build the JSON tables.

   ```sh
   uplox build parser/mbasic521.uplox -o mbasic521.json
   ```

3. Print the parse tree for the sample program.

   ```sh
   uplox parse mbasic521.json parser/example.bas
   ```

The standalone bundle expects uppercase keywords and names and a final line break.
The grammar gives `ELSE` to the nearest `IF`.
In a print list, a left parenthesis after a name starts an argument or subscript list.
A binary sign continues the current expression.
It also gives exponentiation priority over a leading sign.

## Checking the specification

Run the [test suite](https://github.com/avwohl/mbasic2025/blob/main/parser/test_mbasic521.py).

```sh
python3 -B parser/test_mbasic521.py -v
```

The tests compare the keyword table with `mbasic.com` and parse each BASIC example in the specification.
They also check valid and invalid input.
If [cpmemu](https://github.com/avwohl/cpmemu) is on the command path, the tests run the reference interpreter in temporary directories.
Otherwise the tests skip the interpreter checks.

If the emulator is elsewhere, specify its absolute path.

```sh
CPMEMU=/path/to/cpmemu python3 -B parser/test_mbasic521.py -v
```

## Scope

The parser checks the structure of a listing before execution.
The original interpreter can store invalid statements until a program reaches them.
The parser accepts both direct commands and stored lines. A program on disk requires [numbered lines](lexical.md).

* The lexer keeps `DATA` fields, comments and format strings as text. The interpreter checks their contents at run time.
* The parser does not resolve branch targets, variable types, file modes or loop pairs.
* Each physical text line is a separate input line. The parser does not emulate console control keys or line continuations.
* The grammar uses contiguous digits and matched array brackets. It does not reproduce every permissive input form of `FIN` or `EVAL`.
* The parser reads source text. Binary program files have a [separate format](tokens.md).
