import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from gen_views import open_item

PREFIX = {
    "no": ("Open question. Do not cite externally.", "Открытый вопрос. Нельзя цитировать вовне."),
    "caveat": ("Open question. Cite only with the caveat in the fact card.",
               "Открытый вопрос. Цитировать только с оговоркой из карточки."),
    "ok": ("Open question. External citation allowed.", "Открытый вопрос. Внешнее цитирование разрешено."),
}


class OpenQuestionTests(unittest.TestCase):
    def test_only_a_prefix_is_added(self):
        body = "Тест **sample** — [card](../facts/test.md#example) ⟵ `source`  "
        for external, labels in PREFIX.items():
            for ru in (False, True):
                expected = f"- **{labels[ru]}** {body}"
                self.assertEqual(open_item(body, external, ru).encode(), expected.encode())
        with self.assertRaises(KeyError):
            open_item(body, "unknown")

    def test_every_public_open_item_starts_with_its_limit(self):
        facts = json.loads((ROOT / "docs/data/memory.json").read_text())["facts"]
        for ru, path in [(False, "views/open-questions.md"), (True, "views/ru/open-questions.md")]:
            items = [line for line in (ROOT / path).read_text().splitlines() if line.startswith("- ")]
            for fact in facts:
                if fact["status"] != "open":
                    continue
                key = fact["id"]
                matches = [line for line in items if f"#{key})" in line]
                self.assertEqual(len(matches), 1, key)
                label = PREFIX[fact["external"]][ru]
                self.assertTrue(matches[0].startswith(f"- **{label}** "), key)
