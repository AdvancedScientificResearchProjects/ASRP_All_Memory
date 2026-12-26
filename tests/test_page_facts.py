"""What a page may cite, and where the state of an entry on the definitions pages comes from (tools/check.py)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check  # noqa: E402

FEXT = {"a.closed": "no", "a.open": "ok", "a.careful": "caveat", "alpha.current-status": "caveat"}


class External(unittest.TestCase):
    def test_a_page_never_cites_a_fact_that_is_not_for_outside_use(self):
        self.assertEqual(len(check.page_external("p.md", "One [f:a.closed](x). Two [f:a.closed](x).", FEXT, {})), 1)
        self.assertEqual(check.page_external("p.md", "[f:a.open](x) [f:a.careful](x) [f:private]", FEXT, {}), [])

    def test_a_line_that_waits_for_the_owner_is_named_and_leaves_the_list_when_fixed(self):
        waits = {"p.md": ("a.closed",)}
        self.assertEqual(check.page_external("p.md", "[f:a.closed](x)", FEXT, waits), [])
        self.assertEqual(len(check.page_external("other.md", "[f:a.closed](x)", FEXT, waits)), 1)
        self.assertEqual(len(check.page_external("p.ru.md", "[f:a.closed](x)", FEXT, waits)), 1)
        self.assertIn("remove it", check.page_external("p.md", "[f:a.open](x)", FEXT, waits)[0])


class States(unittest.TestCase):
    def entry(self, neuron, line):
        return f"### Name — [[{neuron}]]\n\n{line}\n\nText.\n"

    def test_the_state_line_cites_the_current_status_fact(self):
        for line in ("Type: project · State: planned [f:a.open](x)", "Тип: проект · Состояние: запланировано"):
            self.assertEqual(len(check.state_lines("p.md", self.entry("alpha", line), FEXT)), 1)
        self.assertEqual(check.state_lines("p.md", self.entry("alpha", "Type: project · State: planned [f:alpha.current-status](x)"), FEXT), [])
        self.assertEqual(check.state_lines("p.md", self.entry("beta", "Type: concept · State: hypothesis"), FEXT), [])


if __name__ == "__main__":
    unittest.main()
