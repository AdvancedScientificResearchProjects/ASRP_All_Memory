"""Current state of projects and channels: the status of a neuron and the fact it rests on must agree."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import current_state as cs  # noqa: E402


def ent(status="active", **extra):
    return {"id": "x", "name": "X", "kind": "project", "visibility": "public", "status": status, **extra}


def fact(status="stated", **extra):
    return {"id": "x.current-status", "status": status, "as_of": "2026-01-02", "say_en": "It runs.", "say_ru": "Работает.", **extra}


class Agree(unittest.TestCase):
    def errors(self, e, x=None):
        return cs.errors([e], {x["id"]: x} if x else {})

    def test_valid(self):
        self.assertEqual(self.errors(ent(), fact()), [])
        self.assertEqual(self.errors(ent("unknown"), fact("open")), [])

    def test_state_without_a_fact(self):
        self.assertTrue(self.errors(ent()))
        self.assertTrue(self.errors(ent("unknown")))

    def test_unknown_and_open_go_together(self):
        self.assertTrue(self.errors(ent("unknown"), fact("stated")))
        self.assertTrue(self.errors(ent("active"), fact("open")))
        self.assertTrue(self.errors(ent("active"), fact("refuted")))

    def test_value_outside_the_schema(self):
        self.assertTrue(self.errors(ent("in-development"), fact()))
        self.assertTrue(cs.errors([ent("live", kind="work")], {}))

    def test_other_kinds_and_closed_neurons_need_no_fact(self):
        self.assertEqual(cs.errors([ent(kind="work")], {}), [])
        self.assertEqual(cs.errors([ent(visibility="internal")], {}), [])


class Page(unittest.TestCase):
    def page(self, e, facts, ru=False):
        return cs.render({"x": e}, facts, (lambda a, b: b if ru else a), str, lambda e: e["name"],
                         lambda x, t: f"[{t}](#{x['id']})", lambda x: x["status"])

    def test_row(self):
        self.assertIn("| X<br>**active** | It runs. | 2026-01-02<br>[stated](#x.current-status) |", self.page(ent(), [fact()]))
        self.assertIn("| X<br>**действует** | Работает. |", self.page(ent(), [fact()], ru=True))

    def test_missing_fact_is_said(self):
        self.assertIn("no state is recorded", self.page(ent(), []))


if __name__ == "__main__":
    unittest.main()
