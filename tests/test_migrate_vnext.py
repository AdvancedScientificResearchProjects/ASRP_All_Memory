"""Изолированные примеры. Тесты не открывают файлы памяти."""
import json
from pathlib import Path
import subprocess
import sys
import unittest
from copy import deepcopy

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))
import migrate_vnext as m


def sample():
    return {
        "entity": "catalog",
        "visibility": "public",
        "facts": [{
            "id": "catalog.entries",
            "claim": "α\nβ",
            "source": "a.md:1",
            "also": ["b.md:2", "a.md:1", "b.md:2"],
            "status": "open",
            "external": "caveat",
            "value": 0,
            "unit": "count",
            "supersedes": None,
            "origin": "v1:x",
            "say_ru": "А",
            "say_en": "A",
            "as_of": "2000-01-01",
            "checked": "2000-01-02",
            "derived_from": ["x"],
            "independent_sources": 0,
            "extra": [False, 0, 0.0, -0.0, "", None, {"rank": "x"}],
        }],
        "header": {"statements": [], "format": 0},
    }


def run_cli(mode, data):
    return subprocess.run([sys.executable, "-IB", str(TOOLS / "migrate_vnext.py"), mode],
                          input=data, capture_output=True, check=False)


class Migration(unittest.TestCase):
    def setUp(self):
        self.doc = sample()
        self.fact = self.doc["facts"][0]

    def cycle(self):
        before = deepcopy(self.doc)
        wire = m.transform("forward", m.dump(self.doc))
        restored = m.transform("reverse", wire)
        self.assertEqual(m.dump(before), restored)
        self.assertEqual(m.transform("forward", restored), wire)
        self.assertEqual(before, self.doc)
        return m.load(wire)

    def test_groups_and_reference_multiplicity(self):
        graph = self.cycle()
        node = graph["statements"][0]
        self.assertEqual(len(graph["sources"]), 2)
        self.assertEqual(len(node["evidence"]["also"]), 3)
        self.assertEqual(node["evidence"]["source"], node["evidence"]["also"][1])
        self.assertEqual(node["evidence"]["source"]["level"], "LEVEL_U")
        self.assertEqual(node["measurement"], {"value": 0, "unit": "count"})
        self.assertEqual(node["provenance"]["independent_sources"], 0)
        self.assertEqual(node["qualifiers"]["checked"], self.fact["checked"])
        self.assertEqual(set(node["extensions"]), {"extra"})
        self.assertNotIn("claim", node["extensions"])

    def test_many_statements_share_locator(self):
        self.doc["facts"].append(dict(deepcopy(self.fact), id="catalog.other"))
        graph = self.cycle()
        self.assertEqual(len(graph["sources"]), 2)
        a, b = graph["statements"]
        self.assertNotEqual(a["revision"], b["revision"])

    def test_empty(self):
        self.doc["facts"] = []
        self.assertEqual(self.cycle()["sources"], {})

    def test_no_inference(self):
        for status in ("proven", "stated", "open", "refuted"):
            self.fact.update(status=status, external="no", visibility="public")
            node = self.cycle()["statements"][0]
            self.assertEqual(node["assertion"]["status"], status)
            self.assertEqual(node["assertion"]["external"], "no")
            self.assertEqual((node["rank"], node["repetitions"], node["disputes"]), (None, [], []))

    def test_absence_null_empty_distinct(self):
        revisions = set()
        for field in ("also", "source", "value", "unit", "supersedes"):
            self.fact.pop(field)
        for change in ({}, {"also": None}, {"also": []}, {"source": None},
                       {"value": None}, {"supersedes": None}, {"unit": ""}):
            self.fact.update(change)
            revisions.add(self.cycle()["statements"][0]["revision"])
        self.assertEqual(len(revisions), 7)

    def test_typed_yaml_dates_and_strings(self):
        raw = m.dump(self.doc).replace(b"'2000-01-01'", b"2000-01-01")
        out = m.load(m.transform("reverse", m.transform("forward", raw)))["facts"][0]
        self.assertEqual(type(out["as_of"]).__name__, "date")
        self.assertIs(type(out["checked"]), str)
        self.assertEqual(len({m.digest(x) for x in (False, 0, 0.0, -0.0, "0")}), 5)

    def test_key_order_is_not_revision(self):
        rev = m.forward(self.doc)["statements"][0]["revision"]
        self.doc["facts"][0] = dict(reversed(list(self.fact.items())))
        self.assertEqual(self.cycle()["statements"][0]["revision"], rev)
        self.doc["facts"][0]["checked"] = "2000-01-03"
        self.assertNotEqual(m.forward(self.doc)["statements"][0]["revision"], rev)

    def test_visibility_and_malformed_records(self):
        for bad in ({"visibility": "other"}, {"external": False}, {"claim": ""},
                    {"id": None}, {"status": "?"}, {"also": "x"}, {"also": [None]},
                    {"status": "proven", "source": None}):
            with self.subTest(keys=list(bad)), self.assertRaises(m.Invalid):
                m.forward({**self.doc, "facts": [{**self.fact, **bad}]})
        del self.doc["visibility"]
        with self.assertRaises(m.Invalid):
            m.forward(self.doc)

    def test_duplicate_id(self):
        self.doc["facts"].append(deepcopy(self.fact))
        with self.assertRaises(m.Invalid):
            m.forward(self.doc)

    def test_loader_rejects_lossy_or_ambiguous_yaml(self):
        for raw in ("a: {b: 1, b: 2}", "a: .nan", "a: &x 1\nb: *x", "1: x",
                    "a: 1\n---\nb: 2", "a: !!binary YQ==", "x: !other y", "<<: {x: 1}"):
            with self.subTest(raw=raw), self.assertRaises((m.Invalid, m.yaml.YAMLError)):
                m.load(raw)

    def test_checksum_covers_all_statements(self):
        graph = m.forward(self.doc)
        graph["statements"].clear()
        with self.assertRaises(m.Invalid):
            m.reverse(graph)

    def test_reject_loss_even_with_updated_checksum(self):
        for edit in (lambda g, s: s.update(rank="preferred"),
                     lambda g, s: s.update(disputes=[{}]),
                     lambda g, s: s.update(repetitions=[{}]),
                     lambda g, s: s.update(revision="other"),
                     lambda g, s: s["measurement"].update(value=False),
                     lambda g, s: s["evidence"]["source"].update(level="LEVEL_A"),
                     lambda g, s: s["extensions"].update(claim="z"),
                     lambda g, s: g["sources"].clear(),
                     lambda g, s: g["sources"].update(extra="x"),
                     lambda g, s: g.update(extra=True)):
            graph = m.forward(self.doc)
            edit(graph, graph["statements"][0])
            del graph["checksum"]
            graph["checksum"] = m.digest(graph)
            with self.assertRaises(m.Invalid):
                m.reverse(graph)

    def test_cli_serialization_and_metrics(self):
        raw = b"# comment\n" + m.dump(self.doc)
        check = run_cli("check", raw)
        self.assertEqual(check.returncode, 0)
        self.assertEqual(json.loads(check.stdout), {
            "facts": 1, "fields": len(self.fact), "sources": 2,
            "semantic_equal": True, "byte_equal": False,
        })
        wire = run_cli("forward", raw)
        back = run_cli("reverse", wire.stdout)
        self.assertEqual((wire.returncode, back.returncode), (0, 0))
        self.assertEqual(back.stdout, m.dump(self.doc))

    def test_cli_failure_no_payload(self):
        for mode, data in (("check", b"marker: ["), ("reverse", b"format: marker"),
                           ("forward", b"entity: marker"), ("check", b"x: !!bool marker")):
            result = run_cli(mode, data)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, b"")
            self.assertNotIn(b"marker", result.stderr)


    def test_bad_maps(self):
        for payload in (b'!!map []', b'!!map ""'):
            with self.assertRaises(m.Invalid):
                m.load(b"extra: " + payload)

    def test_next_line_and_alias(self):
        self.fact["claim"] = "A\x85B"
        self.fact["status"] = "documented"
        self.cycle()


if __name__ == "__main__":
    unittest.main()
