# SPDX-License-Identifier: MIT
import json
import unittest
from unittest.mock import Mock
from copy import deepcopy

from tools import evidence_map as em
from tools import gen_views


class EvidenceTest(unittest.TestCase):
    def setUp(self):
        self.config = {
            "families": {"pilot": {"entities": ["pilot"], "series": ["run"],
                                   "en": "Pilot", "ru": "Пилот", "note_en": "", "note_ru": ""}},
            "documents": {"index": "pilot"}, "external_repeats": [], "press_commit": "a" * 40,
            "press": [{"document": "summary", "line": 5, "relation": "retelling",
                       "derived_from": ["pilot.paper"], "independent_sources": 0}]}
        self.entities = {"pilot": {"kind": "work", "visibility": "public"}}
        base = {"_e": "pilot", "status": "proven", "external": "caveat",
                "source": "https://doi.org/10.1000/pilot", "say_en": "sentinel", "say_ru": "sentinel"}
        self.rows = [
            dict(base, id="pilot.paper", derived_from=["doi:10.1000/pilot"], independent_sources=0),
            dict(base, id="pilot.result", derived_from=["series:run"], independent_sources=1),
            dict(base, id="pilot.review", derived_from=["pilot.result", "series:run"], independent_sources=1),
        ]
        self.cards = {("pilot", x["id"]) for x in self.rows}

    def collect(self):
        return em.collect(self.config, self.entities, self.rows, self.cards)

    def test_data_reuse_and_retelling(self):
        groups = self.collect()
        _, items, roots, repeats, press = groups[0]
        self.assertEqual((len(items), roots, repeats, len(press)), (3, {"run"}, set(), 1))
        for ru in (False, True):
            summary, trace = em.render(self.config, groups, ru, lambda x: x["id"])
            self.assertIn("| 3 | 1 | 0 | 1 |", summary[-1])
            self.assertNotIn("sentinel", str(trace))
            self.assertIn("#L5", trace[-1])

    def test_invalid_edges_and_counts_fail_closed(self):
        for parents, count in [([], 0), (["pilot.missing"], 1), (["series:other"], 1),
                               (["pilot.review"], 1), (["pilot.result"] * 2, 1),
                               (["series:run"], True), (["series:run"], 2),
                               (["doi:10.1000/other"], 0), (["doc:unknown"], 0)]:
            with self.subTest(parents=parents, count=count), self.assertRaises(ValueError):
                self.rows[-1].update(derived_from=parents, independent_sources=count)
                self.collect()

    def test_cycles_and_incomplete_pairs(self):
        self.rows[1]["derived_from"] = ["pilot.review"]
        with self.assertRaisesRegex(ValueError, "cycle"):
            self.collect()
        for name in em.FIELDS:
            row = self.rows[0].copy()
            del row[name]
            with self.assertRaises(ValueError):
                em.validate_fields(row)

    def test_restricted_records_never_contribute(self):
        for change in ({"external": "no"}, {"status": "refuted"}, {"visibility": "internal"},
                       {"say_ru": ""}, {"source": "closed ASRP materials"}, {"source": "sources/unknown/file"},
                       {"source": "sources/research-hub/../file"}, {"amount_public": True}):
            with self.subTest(change=change):
                candidate = dict(self.rows[0], **change)
                with self.assertRaisesRegex(ValueError, "public selection"):
                    em.collect(self.config, self.entities, [candidate, *self.rows[1:]], self.cards)
        for entity in ({"visibility": "internal"}, {"kind": "person"}):
            with self.assertRaises(ValueError):
                em.collect(self.config, {"pilot": dict(self.entities["pilot"], **entity)}, self.rows, self.cards)
        self.cards.remove(("pilot", "pilot.result"))
        with self.assertRaisesRegex(ValueError, "public selection"):
            self.collect()

    def test_reprint_needs_public_parent_and_zero_data(self):
        item = self.config["press"][0]
        for change in ({"derived_from": ["pilot.unknown"]}, {"independent_sources": 1},
                       {"document": "../other"}, {"relation": "confirmed"}):
            config = deepcopy(self.config)
            config["press"][0] = dict(item, **change)
            with self.assertRaises(ValueError):
                em.collect(config, self.entities, self.rows, self.cards)

    def test_text_and_reanalysis_are_not_replication(self):
        self.rows[-1]["claim"] = "independently replicated"
        self.assertEqual(gen_views._rung(self.rows[-1]), "documented")
        for text in ("The publisher dates the dataset 24 March 2023.", "The same 101 photographs, measured again.", "The result was replicated."):
            self.assertEqual(gen_views._rung(dict(self.rows[-1], claim=text, say_en=text)), "documented", text)
        self.config["external_repeats"] = [{"original": "pilot.result", "repeat": "pilot.review"}]
        with self.assertRaisesRegex(ValueError, "invalid repeat"):
            self.collect()
        self.rows[-1]["derived_from"] = ["series:second"]
        self.config["families"]["pilot"]["series"].append("second")
        self.assertEqual(self.collect()[0][3], {"second"})
        replicated = {r["original"] for r in self.config["external_repeats"]}
        self.assertEqual(gen_views._rung(self.rows[1], replicated), "replicated")
        self.assertNotEqual(gen_views._rung(self.rows[0], replicated), "replicated")
        self.assertEqual(gen_views._rung(dict(self.rows[1], status="open"), replicated), "open")

    def test_stale_export_blocks_standalone_views(self):
        path = Mock()
        path.read_text.return_value = json.dumps({"facts": self.rows})
        em.check_export(self.rows, path)
        self.rows[1]["independent_sources"] = 0
        with self.assertRaisesRegex(ValueError, "stale export"):
            em.check_export(self.rows, path)

    def test_public_outputs_share_one_graph(self):
        entities, facts = gen_views.load()
        config = em.load()
        groups = em.collect(config, entities, facts, gen_views.PUBLIC)
        expected = {x["id"]: {k: x[k] for k in em.FIELDS} for _, items, *_ in groups for x in items}
        data = json.loads((em.ROOT / "docs/data/memory.json").read_text())
        self.assertEqual(expected, {x["id"]: {k: x[k] for k in em.FIELDS} for x in data["facts"]
                                    if any(k in x for k in em.FIELDS)})
        for ru in (False, True):
            out = gen_views.V / "ru" if ru else gen_views.V
            summary, details = em.render(config, groups, ru, lambda x: gen_views.card(x, out))
            page = (out / "evidence-map.md").read_text()
            brief = (out / "briefs/evidence.md").read_text()
            self.assertIn("\n".join(summary), page)
            self.assertIn("\n".join(summary), brief)
            self.assertIn("\n".join(details), page)
            self.assertIn("(briefs/evidence.md#arithmetic-checks)", page)
            anchor = '<a id="arithmetic-checks"></a>'
            self.assertEqual(brief.count(anchor), 1)
            before, after = brief.split(anchor)
            self.assertIn("(../evidence-map.md)", before)
            self.assertIn("(../evidence-map.md)", after)
            self.assertNotIn("closed ASRP materials", page)
            self.assertNotIn("external: no", page)
