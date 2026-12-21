import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class QuoteRoutingTests(unittest.TestCase):
    def test_identifier_join_and_usage_labels(self):
        data = json.loads((ROOT / "docs/data/memory.json").read_text())
        graph = json.loads((ROOT / "docs/data/memory.jsonld").read_text())
        facts = {f["id"]: f for f in data["facts"]}
        claims = [c for c in graph["@graph"] if c["@type"] == "Claim"]
        self.assertEqual(len(facts), len(data["facts"]))
        self.assertCountEqual([c["identifier"] for c in claims], list(facts))
        for claim in claims:
            record = facts[claim["identifier"]]
            self.assertIn("external use: " + record["external"], claim["keywords"])
            self.assertEqual(claim["subjectOf"]["@id"], record["url"])
            self.assertEqual(claim["text"], record["claim"])
            if record["status"] == "refuted":
                self.assertTrue(claim["text"].startswith("Original claim refuted."))


    def test_external_gate_before_audience_links(self):
        start, sep, _ = (ROOT / "llms.txt").read_text().partition("## By audience")
        self.assertTrue(sep)
        self.assertIn("Without an exact match, withhold the quote.", start)
        self.assertIn("This also prohibits publishing a correction for a refuted claim.", start)
        self.assertIn("For `refuted` with `ok` or `caveat`, quote only the correction with its verdict.", start)
        self.assertIn("python3 tools/check.py <file>", start)
        for term in ("Claim.identifier", "facts[].id", "external", "no", "caveat", "ok",
                     "say_en", "say_ru", "status", "as_of"):
            self.assertIn(f"`{term}`", start)
