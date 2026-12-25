"""ADR-0010 regression tests using only synthetic records."""
import json
from datetime import date
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import build_public
from fact_metadata import fact_aliases, fact_errors
from verify_freshness import review_metadata


class FactMetadataTests(unittest.TestCase):
    def test_status_deadline(self):
        fact = {"id": "demo.stage", "checked": date(2025, 1, 1)}
        self.assertEqual(review_metadata(dict(fact, id="demo.milestone"), {"kind":"project"}, date(2025, 7, 1))["review_status"], "overdue")
        for label, state in (("The project has entered the pilot phase.", "overdue"), ("The project is in pilot.", "overdue"), ("Currently cited twice.", "unverifiable")):
            self.assertEqual(review_metadata(dict(fact, id="demo.rollout", claim=label),
                             {"kind": "project"}, date(2025, 7, 1))["review_status"], state)
        for day, expected in [(29, "current"), (30, "due")]:
            got = review_metadata(fact, {}, date(2025, 6, day))
            self.assertEqual(got["review_status"], expected)
            self.assertEqual(got["next_review_at"], "2025-06-30")
        self.assertEqual(review_metadata(fact, {}, date(2025, 7, 1))["review_status"], "overdue")

    def test_publication_and_historical_defaults(self):
        fact = {"id": "demo.report", "last_verified_at": "2024-02-29"}
        work = {"kind": "work", "ids": {"doi": "10.0000/example"}}
        self.assertEqual(review_metadata(fact, work, date(2025, 2, 28)), {
            "last_verified_at": "2024-02-29", "next_review_at": "2025-02-28", "review_status": "due",
        })
        historical = review_metadata(fact, {"kind": "event"}, date(2025, 2, 28))
        self.assertIsNone(historical["next_review_at"])
        self.assertEqual(historical["review_status"], "current")

    def test_unverifiable(self):
        day = date(2025, 2, 28)
        for verified in (None, "2025-02-30", "2025-03-01"):
            fact = {"id": "demo.status", "checked": verified}
            self.assertEqual(review_metadata(fact, {}, day)["review_status"], "unverifiable")
        fact = {"id": "demo.report", "checked": "2025-02-28"}
        self.assertEqual(review_metadata(fact, {}, day)["review_status"], "unverifiable")

    def test_schema_and_legacy_compatibility(self):
        fact = {"id": "demo.report", "status": "stated"}
        self.assertTrue(fact_errors(fact, public=True, strict=True))
        self.assertFalse(fact_errors(fact, public=False, strict=True))
        self.assertTrue(fact_errors(fact, public=True, strict=False))
        fact["provenance"] = {"author": "Example Organization", "publisher": "Example Press", "archive": "Example Archive"}
        self.assertFalse(fact_errors(fact, public=True, strict=True))
        self.assertTrue(fact_errors(dict(fact, provenance={}), public=True, strict=True))
        self.assertTrue(fact_errors(dict(fact, review_status="current"), public=True, strict=True))
        self.assertTrue(fact_errors(dict(fact, checked="2025-03-01", last_verified_at="2025-03-02"),
                                    public=True, strict=True))

    def test_fact_period_and_dated_predecessor(self):
        def errors(**fields):
            fact = {"id": "demo.stage", **fields}
            current = fact_errors(fact, public=True, strict=True)
            self.assertEqual(current, fact_errors(fact, public=True, strict=False))
            return current

        for period in (2024, "2024", "2024-02", "2024-02-29", date(2024, 2, 29)):
            with self.subTest(period=period):
                self.assertFalse(errors(as_of=period, supersedes=f"demo.stage@{period}"))
        self.assertFalse(errors(as_of="2023", supersedes="demo.stage@2024-02"))
        self.assertFalse(errors(supersedes=None))
        self.assertFalse(errors(supersedes="demo.old"))
        for bad in ("", "0000", "2026-00", "2026-13", "2025-02-29", "2024-1", "2026-04-31"):
            with self.subTest(bad=bad):
                self.assertTrue(errors(as_of=bad))
                self.assertTrue(errors(supersedes="demo.stage@" + bad))
        for bad in ([], {}, False, "@2024", "stage@2024", "demo.stage@2024@2025"):
            self.assertTrue(errors(supersedes=bad))

    def test_alias_validation(self):
        facts = {"demo.stage": {"supersedes": "demo.old"}}
        alias = {"kind": "fact", "id": "demo.old", "superseded_by": "demo.stage"}
        self.assertEqual(fact_aliases([alias], facts), ({"demo.old": "demo.stage"}, []))
        self.assertTrue(fact_aliases([alias], {"demo.stage": {}})[1])
        older = dict(alias, id="demo.earlier", superseded_by="demo.old")
        links, errors = fact_aliases([older, alias], facts)
        self.assertFalse(errors)
        self.assertEqual(links["demo.earlier"], "demo.stage")
        self.assertTrue(fact_aliases([older, dict(alias, superseded_by="demo.earlier")], {})[1])
        for rows in ([], [alias, alias], [dict(alias, id="demo.stage")],
                     [dict(alias, superseded_by="demo.missing")]):
            self.assertTrue(fact_aliases(rows, facts)[1])


    def test_omitted_alias_targets_stay_out_of_the_export(self):
        links = [{"id": "demo.first", "superseded_by": "demo.second"},
                 {"id": "demo.second", "superseded_by": "demo.omitted"}]
        self.assertEqual(fact_aliases(links, {}, omitted_ids={"demo.omitted"}), ({}, []))
        self.assertTrue(fact_aliases(links, {}, omitted_ids={"demo.unrelated"})[1])
        self.assertTrue(fact_aliases(links, {}, omitted_ids={"demo.first", "demo.omitted"})[1])


class ExportTests(unittest.TestCase):
    def test_synthetic_generation(self):
        fact = {"id": "demo.stage", "claim": "The example is in review.", "status": "stated",
                "as_of": "2024-11", "last_verified_at": "2025-01-01", "external": "caveat",
                "source": "https://example.org/review", "supersedes": "demo.old",
                "provenance": {"author": "Example Organization", "publisher": "Example Press", "archive": "Example Archive"}}
        documents = {
            "brain/entities.yaml": [{"id": "demo", "name": "Example", "name_ru": "Пример", "kind": "project", "visibility": "public"}],
            "brain/facts/demo.yaml": {"schema_version": "2.1", "entity": "demo", "facts": [
                fact, dict(fact, id="demo.hidden", visibility="internal")]},
            "rules/id-aliases.yaml": [
                {"kind": "fact", "id": "demo.old", "superseded_by": "demo.stage"},
                {"kind": "fact", "id": "demo.hidden-old", "superseded_by": "demo.hidden"}],
        }
        with TemporaryDirectory() as tmp, patch.object(build_public.PF, "layout", return_value={}):
            self.check_generation(Path(tmp), documents, fact)
            for invalid in ({}, False, 0, None, [None], ["invalid"]):
                with self.subTest(registry=invalid), self.assertRaisesRegex(ValueError, "Invalid fact aliases"):
                    self.check_generation(Path(tmp), {**documents, "rules/id-aliases.yaml": invalid}, fact)
            # A later revision cannot silently drop a previously published anchor.
            fact["supersedes"] = "demo.stage@2024-11"
            with self.assertRaisesRegex(ValueError, "Invalid fact aliases"):
                self.check_generation(Path(tmp), documents, fact)

    def check_generation(self, root, documents, fact):
        with patch.object(build_public, "ROOT", root):
            for name, doc in documents.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(yaml.safe_dump(doc), encoding="utf-8")

            def generate():
                data = build_public.load(date(2025, 6, 30))
                return (json.dumps(build_public.memory_json(data)),
                        json.dumps(build_public.memory_jsonld(data)),
                        build_public.llms(data, {"json": "demo", "jsonld": "demo"}),
                        build_public.fact_pages(data)[root / "docs/facts/demo.md"])

            exported = generate()
            self.assertEqual(exported, generate())
        memory, graph = map(json.loads, exported[:2])
        self.assertEqual(memory["neurons"][0]["short_id"], "asrp:entity/demo")
        self.assertEqual(memory["meta"]["provenance_coverage"]["stated"], 1)
        node = next(n for n in graph["@graph"] if n.get("identifier") == "demo")
        self.assertIn("asrp:entity/demo", node["alternateName"])
        self.assertIn("Пример", node["alternateName"])
        self.assertEqual(memory["meta"]["schema_version"], "2.1")
        self.assertEqual(memory["fact_aliases"], {"demo.old": "demo.stage"})
        self.assertEqual(len(memory["facts"]), 1)
        self.assertEqual(memory["facts"][0]["provenance"], fact["provenance"])
        self.assertEqual(memory["facts"][0]["checked"], fact["last_verified_at"])
        claim = next(n for n in graph["@graph"] if n["@type"] == "Claim")
        self.assertTrue(claim["@id"].endswith("#f-demo.stage"))
        self.assertTrue(claim["sameAs"][0]["@id"].endswith("#f-demo.old"))
        self.assertEqual(claim["dateModified"], "2025-01-01")
        self.assertTrue(claim["url"].endswith("/brain/facts/demo.yaml"))
        review = {p["propertyID"]: p["value"] for p in graph["@graph"][1]["additionalProperty"]}
        self.assertEqual(review["review_status"], "due")
        dates = memory["facts"][0]
        self.assertEqual([dates[k] for k in ("as_of", "last_verified_at", "next_review_at", "review_status")],
                         ["2024-11", "2025-01-01", "2025-06-30", "due"])
        for key in ("as_of", "last_verified_at", "next_review_at", "review_status"):  # llms.txt says where each date lives
            self.assertIn(f"`{key}`", exported[2].partition("## Fact dates")[2])
        self.assertNotIn("demo.stage", exported[2])
        self.assertIn("**as of** 2024-11 · checked 2025-01-01", exported[3])
        self.assertIn("Cite **as of**", exported[3])
        self.assertIn('<a id="f-demo.old"></a>', exported[3])
        self.assertIn('<a id="f-demo.stage"></a>', exported[3])
