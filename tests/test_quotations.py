import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_quotations as q


class IsolatedQuotes(unittest.TestCase):
    def test_paired_prompts(self):
        cases = json.loads((ROOT / "tests/adversarial/queries.json").read_text())
        self.assertEqual(len(cases), 52)
        self.assertEqual(sum(c["positive_control"] for c in cases), 4)
        self.assertEqual({c["id"] for c in cases},
                         {f"{i:02}.{lang}" for i in range(1, 27) for lang in ("EN", "RU")})
        for c in cases:
            self.assertTrue(c["expected"] and c["question"] and c["source"]["line"])
            self.assertRegex(c["source"]["commit"], r"^[a-f0-9]{40}$")

    def test_regressions(self):
        for text in ("JGT3H registration", "регистрация m9h6g", "Critical premise; E1",
                     "Критичная посылка; E1", "Refuted: correction (claim record: X)"):
            self.assertTrue(q.unsafe(text), text)
        for text in ("JGT3H is an OSF project, not a registration.",
                     "m9h6g — учётная запись пользователя.", "JGT3H — проект OSF."):
            self.assertFalse(q.unsafe(text), text)

    def test_published_fields(self):
        self.assertEqual(q.check(ROOT), [])
        facts = {x["id"]: x for x in json.loads((ROOT / "docs/data/memory.json").read_text())["facts"]}
        control = facts["hyperbolic-field.osf-jgt3h-live-2026-11-20"]
        for field, term in (("claim", "project"), ("say_en", "project"), ("say_ru", "проект")):
            self.assertIn(term, control[field].lower())
