#!/usr/bin/env python3
"""Tests for the strict comparison in extract_ethics_structure.py (stdlib unittest, no network).

Run: python3 -m unittest discover -s scripts -p "test_*.py"
"""

import copy
import importlib.util
import json
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("extract", HERE / "extract_ethics_structure.py")
ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ex)
INDEX = json.loads((HERE / "corpus_index.json").read_text(encoding="utf-8"))


def sources(part4):
    """Minimal source data: empty structure everywhere except Part IV."""
    return {p: {"propositions": 0, "structure": dict(part4) if p == "4" else {}} for p in "12345"}


def index_with(part4, adjudications=None):
    return {"provenance": {"adjudications": adjudications or {}},
            "ethics": {p: {"structure": dict(part4) if p == "4" else {}} for p in "12345"}}


class StrictComparison(unittest.TestCase):
    def test_reordered_sequence_is_an_error(self):
        # Reported in review (2026-12-08): 'sccs' -> 'ccss' used to pass because only counts were compared.
        errors, _ = ex.compare(sources({"45": "sccs"}), sources({"45": "sccs"}), index_with({"45": "ccss"}))
        self.assertTrue(errors)

    def test_deleted_entry_with_ruling_is_an_error(self):
        # Reported in review: deleting an adjudicated entry used to show as "[adjudicated]".
        ruling = {"E4p45": {"ruling": "sccs", "note": "test"}}
        errors, _ = ex.compare(sources({"45": "sccs"}), sources({"45": "ccs"}), index_with({}, ruling))
        self.assertTrue(errors)

    def test_index_must_match_ruling_exactly(self):
        ruling = {"E4p45": {"ruling": "sccs", "note": "test"}}
        errors, _ = ex.compare(sources({"45": "sccs"}), sources({"45": "ccs"}), index_with({"45": "ccs"}, ruling))
        self.assertTrue(errors)

    def test_disagreement_without_ruling_is_an_error(self):
        errors, _ = ex.compare(sources({"45": "sccs"}), sources({"45": "ccs"}), index_with({"45": "sccs"}))
        self.assertTrue(errors)

    def test_consistent_data_passes(self):
        ruling = {"E4p45": {"ruling": "sccs", "note": "test"}}
        errors, notes = ex.compare(sources({"45": "sccs", "7": "c"}), sources({"45": "ccs", "7": "c"}),
                                   index_with({"45": "sccs", "7": "c"}, ruling))
        self.assertEqual(errors, [])
        self.assertEqual(len(notes), 1)


class RepositoryIndex(unittest.TestCase):
    def test_every_ruling_matches_the_index(self):
        for tag, entry in INDEX["provenance"]["adjudications"].items():
            part, prop = tag[1], tag.split("p", 1)[1]
            with self.subTest(tag=tag):
                self.assertIn("ruling", entry)
                self.assertEqual(INDEX["ethics"][part]["structure"].get(prop, ""), entry["ruling"])

    def test_mutating_the_real_index_is_caught(self):
        # Use the repository index as both "sources", then corrupt one entry in a copy.
        src = {p: {"propositions": 0, "structure": dict(e["structure"])} for p, e in INDEX["ethics"].items()}
        bad = copy.deepcopy(INDEX)
        bad["provenance"]["adjudications"] = {}
        bad["ethics"]["4"]["structure"]["45"] = "ccss"
        errors, _ = ex.compare(src, src, bad)
        self.assertTrue(any("E4p45" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
