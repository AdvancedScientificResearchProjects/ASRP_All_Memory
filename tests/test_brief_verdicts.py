import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from gen_views import _outside, _say, esc
from check_quotations import verdict


class BriefVerdicts(unittest.TestCase):
    def test_refuted_label_is_not_a_fallback_for_missing_text(self):
        fact = dict(status="refuted", external="caveat", say_en="Corrected wording.")
        self.assertEqual(_say(fact, True), "")
        self.assertEqual(_say(fact, False), verdict(fact) + fact["say_en"])
        self.assertEqual(_say(dict(fact, status="open"), False), fact["say_en"])

    def test_refuted_brief_lines_match_public_corrections(self):
        data = json.loads((ROOT / "docs/data/memory.json").read_text())
        facts, neurons = data["facts"], {n["id"]: n for n in data["neurons"]}
        corrections = {f["id"]: f for f in facts if f["status"] == "refuted"}

        def listed(fact, name):
            # the evidence brief rates only neurons with a direction, plus outside literature; fact-check lists all
            n = neurons[fact["neuron"]]
            return name != "evidence.md" or bool(n.get("direction")) or _outside(n, fact)
        for ru in (False, True):
            folder = ROOT / ("views/ru/briefs" if ru else "views/briefs")
            for name in ("evidence.md", "factcheck.md"):
                seen = set()
                for line in (folder / name).read_text().splitlines():
                    body, _, link = line.partition(" <sub>")
                    fid = link.partition("#")[2].partition(")")[0]
                    if fid not in corrections:
                        continue
                    fact = corrections[fid]
                    self.assertIn(fact["external"], ("ok", "caveat"))
                    text = fact["say_ru" if ru else "say_en"]
                    self.assertTrue(text.startswith(verdict(fact, ru)), fid)
                    caveat = (" (с оговоркой)" if ru else " (caveat)") if fact["external"] == "caveat" else ""
                    self.assertEqual(body, "- " + esc(text) + caveat, fid)
                    seen.add(fid)
                self.assertEqual(seen, {k for k, f in corrections.items()
                                        if f["external"] in ("ok", "caveat") and f["say_en"] and f["say_ru"]
                                        and listed(f, name)})
