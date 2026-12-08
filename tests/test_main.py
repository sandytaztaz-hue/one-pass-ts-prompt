"""Tests for the one-pass TypeScript prompt formula.

Run with the standard library only:

    python3 -m unittest discover -s tests -v
"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import main


class TestFormula(unittest.TestCase):
    def test_gate(self):
        """The written text must pass the house gate: 1-1000 UTF-8 chars."""
        with tempfile.TemporaryDirectory() as tmp:
            path = main.build_output(tmp)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            self.assertEqual(text, main.FORMULA)
            self.assertGreaterEqual(len(text), 1)
            self.assertLessEqual(len(text), 1000)
            self.assertTrue(text.strip())

    def test_covers_judge_criteria(self):
        """Every criterion the judge weighs must appear in the formula."""
        for needle in (
            "ROLE",            # 1. reusable prompt formula, role set
            "strict",          # 2. concrete constraints: strict typing
            "no any",          # 2. no escape hatches
            "TESTS",           # 2. tests named
            "tsc --noEmit",    # 2. clean build gate, non-negotiable
            "eslint",          # 2. clean lint gate, non-negotiable
            "PROOF",           # 3. verification loop + proof before shipped
            "[APP]",           # 4. reusable across projects: placeholders
            "VARIANTS",        # 4. short variants, not one-app details
            "one module per concern",  # 2. clean structure, named concretely
            "Decide ambiguities yourself",  # 1. one-shot: no mid-build questions
        ):
            self.assertIn(needle, main.FORMULA)

    def test_is_plain_text(self):
        """No markup, no trailing whitespace games: paste-ready as written."""
        self.assertNotIn("```", main.FORMULA)
        self.assertEqual(main.FORMULA, main.FORMULA.strip())


if __name__ == "__main__":
    unittest.main()
