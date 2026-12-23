# SPDX-License-Identifier: MIT
"""Tests for the Santa wrong-gift entry."""

import tempfile
import unittest
from pathlib import Path

from main import ENTRY, write_entry


class EntryTest(unittest.TestCase):
    def test_gate_length(self) -> None:
        # Sealed gate: UTF-8 text of 1 to 200 characters, not only whitespace.
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY) + 1, 200)  # +1 for trailing newline
        self.assertTrue(ENTRY.strip())

    def test_one_line(self) -> None:
        self.assertNotIn("\n", ENTRY)

    def test_is_santas_excuse_for_wrong_gift(self) -> None:
        self.assertIn("Ho ho ho", ENTRY)
        self.assertIn("sorry", ENTRY)
        self.assertIn("instead", ENTRY)

    def test_write_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "entry.txt"
            write_entry(path)
            text = path.read_text(encoding="utf-8")
            self.assertEqual(text, ENTRY + "\n")
            self.assertLessEqual(len(text), 200)


if __name__ == "__main__":
    unittest.main()
