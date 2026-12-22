"""Parse an ASCII BASIC-80 listing with the MBASIC 5.21 uplox grammar."""

import argparse
import sys
from dataclasses import replace
from functools import cache
from pathlib import Path

from uplox.lex.build import lex_from_ir
from uplox.lex.scanner import ScanError, Scanner
from uplox.parse.grammar import compile_grammar
from uplox.parse.lr1 import build_table
from uplox.parse.runtime import ParseError, ParseNode, parse
from uplox.spec.reader import read_file


@cache
def frontend():
    grammar = read_file(str(Path(__file__).with_suffix(".uplox")))
    dfa, _, skip = lex_from_ir(grammar)
    table = build_table(compile_grammar(grammar))
    if table.conflicts:
        raise ValueError(table.conflicts[0].describe(table.grammar))
    return Scanner(dfa=dfa, skip_tokens=frozenset(skip)), table


def scan(source):
    """Fold ASCII letters for recognition. Keep the original token text."""
    scanner, _ = frontend()
    source = source.partition("\x1a")[0].replace("\r\n", "\n").replace("\r", "\n")
    if not source.isascii():
        raise ValueError("Use an ASCII source file.")
    if not source.endswith("\n"):
        source += "\n"
    for i, line in enumerate(source.split("\n"), 1):
        if len(line) > 255:
            raise ValueError(f"Line {i} exceeds 255 characters.")
    previous = None
    for token in scanner.scan(source.upper()):
        if token.name in ("IDENT", "FN_NAME"):
            limit = 42 if token.name == "FN_NAME" else 40
            if len(token.text) > limit:
                raise ValueError(f"Line {token.line} has a name over 40 characters.")
        if token.name == "UINT" and previous == "RUN":
            check_line_number(token)
        previous = token.name
        yield replace(token, text=source[token.offset:token.offset + len(token.text)])


def check_line_number(token):
    if int(token.text) > 65529:
        raise ValueError(f"Line {token.line} has a line number above 65529.")


def parse_source(source):
    """Return the uplox parse tree for a listing or direct commands."""
    _, table = frontend()
    tree = parse(table, scan(source))
    # The same digits can denote a line number or a numeric operand.
    pending = [tree]
    while pending:
        node = pending.pop()
        for child in node.children:
            if not isinstance(child, ParseNode):
                continue
            if child.kind == "uint" and node.kind != "atom":
                check_line_number(child.children[0])
            if child.kind == "id" and node.kind == "letters":
                token = child.children[0]
                if len(token.text) != 1:
                    raise ValueError(f"Line {token.line} requires a single letter.")
            pending.append(child)
    return tree


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("files", type=Path, nargs="+", help="ASCII BASIC files")
    failed = False
    for path in cli.parse_args().files:
        try:
            parse_source(path.read_bytes().decode("latin-1"))
        except (ParseError, ScanError, OSError, ValueError) as exc:
            print(f"{path}: {exc}", file=sys.stderr)
            failed = True
        else:
            print(f"{path}: OK")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
