"""Check the grammar, the token table and examples from the specification."""

import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from mbasic521 import ParseError, ScanError, parse_source, scan

ROOT = Path(__file__).resolve().parents[1]
BINARY = ROOT / "mbasic_521/com/mbasic.com"
CPMEMU = shutil.which(os.environ.get("CPMEMU", "cpmemu"))


def reserved_words():
    """Read RESLST and SPCTAB from the reference COM file."""
    image = BINARY.read_bytes()
    pos = image.index(b"UT\xcf\xabN\xc4")
    words = {}
    for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        while image[pos]:
            word = letter
            while image[pos] < 128:
                word += chr(image[pos])
                pos += 1
            word += chr(image[pos] & 127)
            code = image[pos + 1]
            words[word] = f"{code:02X}" if code >= 128 else f"FF {128 + code:02X}"
            pos += 2
        pos += 1
    while image[pos]:
        words[chr(image[pos] & 127)] = f"{image[pos + 1]:02X}"
        pos += 2
    return words


class Specification(unittest.TestCase):
    def test_keyword_table(self):
        page = (ROOT / "docs/keywords.md").read_text()
        rows = re.findall(r"^\| `([^`]+)` \| `([0-9A-F ]+)` \|", page, re.M)
        self.assertEqual(len(rows), 141)
        self.assertEqual(dict(rows), reserved_words())

    def test_examples(self):
        for path in (ROOT / "docs").glob("*.md"):
            for code in re.findall(r"^```basic\n(.*?)^```", path.read_text(), re.M | re.S):
                with self.subTest(page=path.name, code=code):
                    parse_source(code)
        parse_source((ROOT / "parser/example.bas").read_text())

    def test_scanner(self):
        line = '10 data "Mi:x",Ab:prInt1=2:? "ok"\'Hi:stop\r\n\x1aIgnored'
        tokens = list(scan(line))
        self.assertEqual([t.text for t in tokens], [
            '10', 'data "Mi:x",Ab', ':', 'prInt1', '=', '2', ':', '?',
            '"ok"', "'Hi:stop", '\n'])
        self.assertEqual(tokens[3].name, 'IDENT')
        self.assertEqual([t.name for t in scan("rem X:Y")], ["REMARK", "EOL"])
        self.assertEqual([t.name for t in scan('DATA"1:2":PRINT "ok"')],
                         ["DATA_TEXT", "COLON", "PRINT", "STRING", "EOL"])

    def test_statements(self):
        for line in (
            '0 rem abc:else', '65529', 'print 12345678', '10print "end',
            'DEFINT A-C,X:DEFDBL Y:DEFSTR J:DEFSNG W',
            'DEF FNS$(X$,Y%)=LEFT$(X$,Y%):PRINT FNS$("ab",1)',
            'ON ERROR GO TO 500:ON I GO SUB 10,20,30',
            'IF X THEN IF Y THEN 10 ELSE PRINT 5:STOP ELSE 20',
            'IF A,GOTO 100 ELSE IF B THEN :PRINT 2',
            'FOR I=1 TO 9 STEP 2:FOR J=7 TO 1 STEP -1:NEXT J,I',
            'while a<10:a=a+1:wend', 'OPTION BASE 1:DIM A[3,2],B(1)',
            'INPUT ;"Cost";A,B:LINE INPUT "Note",C$',
            'MID$(A$,I,3)="XYZ":PRINT TAB(5)A$;SPC(4);CHR$(65),',
            'PRINT #1,USING "##";1,-2;:LPRINT USING "!";A$',
            'WRITE #2,14;"Z":LINE INPUT #3,A$:INPUT #1,A%,B$',
            'OPEN "R",#1,"T",32:FIELD #1,2 AS I$,30 AS S$',
            'LSET I$=MKI$(1):RSET S$="ABC":PUT 1,3:GET #1:CLOSE #1,2',
            'CALL X(A,B(2)):DEF USR2=&HABCD:Y=USR2(VARPTR(#1))',
            'A$=INPUT$(3,#2):PRINT INKEY$;ERR;ERL;RND;RND(0)',
            'SWAP A(1),B(1):ERASE A,B:COMMON X,A()',
            'CHAIN MERGE "B",,ALL,DELETE 10-40', 'RENUM 100,,5:LIST -100',
            'LOAD "A",R', 'SAVE "B",P', 'RUN 65529', 'CLEAR ,&H8000,512',
            'A.B%=-2^3^2+&77 MOD 3\\2:IF NOT A.B%=2 AND X THEN 10',
            'A=1.2D-12:B=.5!:C=4#:D=&O17:E=0.25E+2:F=1%',
        ):
            with self.subTest(line=line):
                parse_source(line)

    def test_invalid(self):
        for line in (
            '65530 END', '10 GOTO 65530', 'RUN 65530', 'PRINT1', 'A'*41 + '=3', 'REM ' + 'X'*252,
            'PRINT (1+)', 'DATA "x:y":IF', 'IF A PRINT 1', 'GOTO A', 'FOR I=1',
            'DIM X()', 'DEFINT AA-B', 'OPTION BASE 2', 'PRINT USING "#",1',
            'PRINT LEFT$("a")', 'PRINT RND()', 'A=SPC(1)', 'INPUT #2',
            'OPEN "R",#1', 'WRITE A,', 'SAVE "A",Z', 'RUN ,R', 'A=2==2',
            'PRINT @', 'PRINT 1:IF', 'CSAVE "P"', 'RETURN 10',
        ):
            with self.subTest(line=line), self.assertRaises((ParseError, ScanError, ValueError)):
                parse_source(line)


@unittest.skipUnless(CPMEMU, "Set CPMEMU to the path of cpmemu.")
class Interpreter(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)
        shutil.copyfile(BINARY, self.work / "mbasic.com")

    def console(self, commands):
        result = subprocess.run([CPMEMU, "mbasic.com"], cwd=self.work,
                                input=(commands + "\n\n\nSYSTEM\n").encode("ascii"),
                                capture_output=True, check=True, timeout=10)
        return result.stdout.replace(b"\r", b"")

    def test_save(self):
        self.console('10 PRINT "A"\n20 GOTO 10\nSAVE "TINY"')
        data = (self.work / "tiny.bas").read_bytes()
        self.assertTrue(data.startswith(bytes.fromhex(
            "FF D4 61 0A 00 91 20 22 41 22 00 DE 61 14 00 89 20 0E 0A 00 00 00 00 1A")))

    def test_numbers(self):
        self.console('10 ?9;10;255;256;1.5!;1.5#\nSAVE "NUM"')
        data = (self.work / "num.bas").read_bytes()
        self.assertEqual(data[5:36], bytes.fromhex(
            "91 1A 3B 0F 0A 3B 0F FF 3B 1C 00 01 3B 1D 00 00 40 81 3B "
            "1F 00 00 00 00 00 00 40 81 00 00 00"))

    def test_protected(self):
        self.console('10 PRINT "GOOD"\n20 END\nSAVE "LOCK",P')
        self.assertEqual((self.work / "lock.bas").read_bytes()[0], 0xFE)
        self.assertIn(b"Illegal function call", self.console('LOAD "LOCK"\n\n\nLIST'))
        self.assertIn(b"\nGOOD\n", self.console('RUN "LOCK"'))

    def test_operators(self):
        output = self.console(
            "10 PRINT 2^3^2;-2^2;2^-2;2^-2^2\n"
            "20 PRINT -7\\2;-7 MOD 2;5.5 MOD 2\n"
            "30 PRINT 1<2;NOT 0=1;5 IMP 3;5 EQV 3\nRUN")
        self.assertIn(b" 64 -4  .25  .0625 \n-3 -1  0 \n-1 -1 -5 -7 ", output)

    def test_print_using(self):
        cases = [
            ('"A#B#C";7;8;9', 'A7B8CA9B'),
            ('"##.##";123.456', '%123.46'),
            ('"**$###.##";-12.5', '**-$12.50'),
            ('"##.##^^^^";1234#', ' 1.23D+03'),
            ('"###,###.##";1234.567', '  1,234.57'),
            ('"##.##";9.999', '10.00'),
            ('"###-";42', ' 42 '),
            ('"$$###.##";12.5', '  $12.50'),
            ('"\\  \\";"XY"', 'XY  '),
            ('"_! _# _& &";"Hi"', '! # & Hi'),
        ]
        lines = [f'{i} PRINT USING {args}' for i, (args, _) in enumerate(cases, 1)]
        output = self.console("\n".join(lines + ["RUN"]))
        self.assertIn("".join(value + "\n" for _, value in cases).encode(), output)


if __name__ == "__main__":
    unittest.main()
