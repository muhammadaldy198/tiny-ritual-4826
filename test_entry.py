import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main

EXPECTED = "Jar Fairy Day — Secretly loosen one stubborn jar lid, then let the next person feel mighty."
HERE = Path(__file__).resolve().parent

def run_once(out: Path) -> bytes:
    env = dict(os.environ, ENTRY_OUTPUT=str(out))
    subprocess.run([sys.executable, str(HERE / "main.py")], env=env,
                   check=True, capture_output=True)
    return out.read_bytes()


class EntryTest(unittest.TestCase):
    def test_exact_line(self):
        self.assertEqual(main.LINE, EXPECTED)
    def test_two_runs_byte_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = run_once(Path(tmp) / "a" / "entry.txt")
            second = run_once(Path(tmp) / "b" / "entry.txt")
        self.assertEqual(first, second)
        self.assertEqual(first, (EXPECTED + "\n").encode("utf-8"))

    def test_single_line_and_length(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)
        self.assertTrue(1 <= len(main.LINE) <= 140)
    def test_name_and_celebration_separator(self):
        name, sep, celebration = main.LINE.partition(" — ")
        self.assertEqual(sep, " — ")
        self.assertTrue(name.strip())
        self.assertTrue(celebration.strip())


if __name__ == "__main__":
    unittest.main()
