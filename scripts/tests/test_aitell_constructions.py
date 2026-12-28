#!/usr/bin/env python3
"""
Tests for the constructions scripts/aitell.py warns about. Standard library only.

    python -m unittest discover -s scripts/tests -v     # from the repo root
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import aitell  # noqa: E402


def counts(text):
    return [count for _, count, _, _ in aitell.constructions(text.lower())]


class Constructions(unittest.TestCase):
    def test_each_pattern_is_caught(self):
        self.assertEqual(counts("Prices rose, highlighting a gap. The rule changed, ensuring clarity."), [2, 0, 0, 0])
        self.assertEqual(counts("Rents fell. This matters for hawkers. Why this matters: rent."), [0, 2, 0, 0])
        self.assertEqual(counts("The levy is more than a tax, it is a signal."), [0, 0, 1, 0])
        self.assertEqual(counts("I test it rather than trust it."), [0, 0, 0, 1])

    def test_ordinary_prose_passes(self):
        for text in (
            "1,965 records from 2010 to 2026, giving the quota and the bids.",
            "This is the question that matters.",
            "The smallest step that matters, so the thesis held.",
            "The rise was more than a third.",
            "Why it matters to someone like me.",
        ):
            self.assertEqual(counts(text), [0, 0, 0, 0], text)


if __name__ == "__main__":
    unittest.main()
