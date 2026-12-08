#!/usr/bin/env python3
"""Regression tests for verify_skill.py and corpus_index.json (stdlib unittest).

Run: python3 -m unittest discover -s scripts -p "test_*.py"

Known-good coordinates were checked against the Latin text (The Latin Library) and
R. H. M. Elwes's translation; see corpus_index.json -> provenance.
"""

import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("verify_skill", HERE / "verify_skill.py")
vs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vs)
IDX = vs.load_index()


def errors_in(text):
    return vs.scan_text(text, IDX)[1]


class EthicsCoordinates(unittest.TestCase):
    KNOWN_GOOD = [
        "E1d8", "E1a7", "E1app", "E2pref", "E2post6", "E3pref", "E4app", "E5pref", "E5a2",
        "E1p8s2", "E1p17c2", "E1p25s", "E1p25c", "E1p33s1",
        "E2p8c", "E2p8s", "E2p10cs", "E2p13s", "E2p17s", "E2p40s2", "E2p44c1s", "E2p44c2", "E2p49s",
        "E3p2s", "E3p27c3s", "E3p35s", "E3p50s", "E3p55s", "E3p55c2s", "E3p59s",
        "E4p7c", "E4p20s", "E4p22c", "E4p37s1", "E4p45s", "E4p45c2s", "E4p54s", "E4p72s",
        "E5p4s", "E5p20s", "E5p34c", "E5p42s",
    ]
    KNOWN_BAD = [
        "E4p22s",        # E4p22 has a corollary only
        "E4p45c2s99",    # scholium number after a corollary-scholium
        "E4p45c3",       # only two corollaries
        "E4p7s",         # E4p7 has a corollary only
        "E4p72c",        # E4p72 has a scholium only
        "E3p55c3s",      # only two corollaries
        "E1p37",         # Part I has 36 propositions
        "E5p43",         # Part V has 42 propositions
        "E1pref",        # Part I has no preface
        "E2app",         # Part II has no appendix
        "E1d9", "E3a1", "E4post1",
    ]

    def test_known_good(self):
        for tok in self.KNOWN_GOOD:
            with self.subTest(tok=tok):
                self.assertEqual(errors_in(f"see `{tok}` here"), [], tok)

    def test_known_bad(self):
        for tok in self.KNOWN_BAD:
            with self.subTest(tok=tok):
                self.assertNotEqual(errors_in(f"see `{tok}` here"), [], tok)

    def test_range_end_is_checked(self):
        self.assertEqual(errors_in("`E4p3–p4` and `E5p21–23` and `E1d3–d6`"), [])
        self.assertNotEqual(errors_in("`E4p70–p74`"), [])
        self.assertNotEqual(errors_in("`E1d3–d9`"), [])

    def test_slash_list_items_are_checked(self):
        self.assertEqual(errors_in("`E4p7/14/45c2s/54/72`"), [])
        self.assertNotEqual(errors_in("`E4p7/14/22s`"), [])

    def test_chained_ranges_and_lists(self):
        # Every link of a chain is resolved and checked (cases reported in review, 2026-12-08).
        self.assertNotEqual(errors_in("`E1p8s1–s99`"), [])
        self.assertNotEqual(errors_in("`E4p7/14–p99`"), [])
        self.assertEqual(errors_in("`E1p8s1–s2`, `E4p7/14–p22`, `E1d3–6`, `E2p13s/E3p2s`"), [])
        self.assertNotEqual(errors_in("`E4p20–p7`"), [])  # descending range

    def test_unparsed_tail_is_reported(self):
        self.assertNotEqual(errors_in("`E4p7x`"), [])
        self.assertNotEqual(errors_in("`E4p7–q2`"), [])
        self.assertEqual(errors_in("E4p20s里讲到"), [])


class MarkdownTables(unittest.TestCase):
    GOOD = "| a | b |\n|---|---|\n| 1 | 2 |\n"

    def test_good_table(self):
        self.assertEqual(vs.check_table_text(self.GOOD), [])

    def test_extra_cell(self):
        self.assertNotEqual(vs.check_table_text("| a | b |\n|---|---|\n| 1 | 2 | 3 |\n"), [])

    def test_stray_rows_after_a_table(self):
        broken = self.GOOD + "\n---|---|---|\n| old | row | here |\n"
        self.assertNotEqual(vs.check_table_text(broken), [])

    def test_code_blocks_are_ignored(self):
        self.assertEqual(vs.check_table_text("```\n| not | a | table\n```\n"), [])


class OtherWorks(unittest.TestCase):
    def test_letters_lists_and_ranges(self):
        self.assertEqual(errors_in("Letters 12, 17, 19–27, 30, 80–83"), [])
        self.assertNotEqual(errors_in("Letters 80–85"), [])
        self.assertNotEqual(errors_in("Letters 81, 90"), [])
        self.assertNotEqual(errors_in("Letter 0"), [])

    def test_tp_sections_and_ranges(self):
        self.assertEqual(errors_in("`TP 1.6`, `TP 2.10–11`, TP 1.4/1.6/5.4/5.7, TP 11.4"), [])
        self.assertNotEqual(errors_in("`TP 11.5`"), [])
        self.assertNotEqual(errors_in("`TP 2.10–25`"), [])
        self.assertNotEqual(errors_in("TP 1.4/5.9"), [])

    def test_tie_ttp_cm(self):
        self.assertEqual(errors_in("TIE §17/§30–31/§96–97, `TTP` Ch. 20, CM II.12"), [])
        self.assertNotEqual(errors_in("TIE §200"), [])
        self.assertNotEqual(errors_in("`TTP` Ch. 21"), [])
        self.assertNotEqual(errors_in("CM II.13"), [])


if __name__ == "__main__":
    unittest.main()
