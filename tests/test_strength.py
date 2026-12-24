"""ADR-0019 D2, D3: features of a series, ceilings of the rating, rules K34 and K35 of standard 1.5."""
import copy
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_knowledge as ck  # noqa: E402
import hypotheses as hy  # noqa: E402
import strength as st  # noqa: E402

two = lambda s: {"en": s, "ru": s + " ru"}
at = lambda value, **extra: {"value": value, "source": "guide/M.md:1"} | extra


def row(**extra):
    return {"outcome": two("Growth"), "claims": ["e.one"], "design": at("rct"), "control": at("yes"), "randomised": at("yes"),
            "blinding": at("both"), "sample": at(19, unit="donors", planned="no"), "registration": at("none"),
            "primary_outcome": at("not_registered"), "interests": at("independent")} | extra


EVIDENCE = {"families": {"field": {"series": ["plasma"], "entities": ["e"]}}}


def rated(grade, n=1, **extra):
    return {"id": f"r{n}", "claim": "strength.plasma.growth", "event": "rated", "strength": grade,
            "revision": st.digest(row()["outcome"])} | extra


class Features(unittest.TestCase):
    def errors(self, r):
        return str(st.feature_errors({"plasma/growth": r}))

    def test_valid(self):
        self.assertEqual(self.errors(row()), "[]")
        self.assertEqual(self.errors(row(control=at(True), randomised=at(False), sample=at("not_reported", planned="not_reported"))), "[]")

    def test_closed_lists_source_and_unit(self):
        for bad, message in ((dict(design=at("trial")), "design"), (dict(control={"value": "yes"}), "needs a source"),
                             (dict(sample=at(19, planned="no")), "unit"), (dict(sample=at(True, unit="x", planned="no")), "whole number"),
                             (dict(sample=at(19, unit="donors")), "planned"), (dict(blinding=at(["none"])), "blinding"),
                             (dict(control=at("yes", note="x")), "unknown fields"), (dict(claims=[]), "claims"),
                             (dict(outcome={"en": "x"}), "outcome"), (dict(replication=at("yes")), "read from the journal")):
            self.assertIn(message, self.errors(row(**bad)), bad)
        for bad in (None, [], {"plasma": row()}, {"plasma/growth": None}):
            self.assertTrue(st.feature_errors(bad))

    def test_registration(self):
        reg = dict(url="https://osf.io/abcde", data_collection_start="2026-01-01")
        self.assertEqual(self.errors(row(registration=at("before_data", **reg))), "[]")
        self.assertEqual(self.errors(row(registration=at("after_data", **reg | {"data_collection_start": "not_reported"}))), "[]")
        self.assertIn("url and", self.errors(row(registration=at("before_data"))))
        self.assertIn("needs the date", self.errors(row(registration=at("before_data", **reg | {"data_collection_start": "not_reported"}))))


class Ceilings(unittest.TestCase):
    def errors(self, rows, r=None):
        return str(st.errors(EVIDENCE | {"features": {"plasma/growth": r or row()}}, rows, {"e.one"}))

    def test_without_an_independent_repeat_at_most_moderate(self):
        self.assertEqual(self.errors([rated("moderate")]), "[]")
        self.assertIn("ceiling is moderate", self.errors([rated("high")]))
        repeat = {"id": "x", "claim": "e.one", "event": "independent_replication"}
        self.assertEqual(self.errors([repeat, rated("high")]), "[]")
        self.assertIn("ceiling", self.errors([repeat | {"claim": "e.two"}, rated("high")]))
        self.assertIn("ceiling", self.errors([repeat, {"id": "y", "claim": "e.one", "event": "corrected", "target": "x"}, rated("high")]))

    def test_own_system_without_control_or_with_broken_blinding(self):
        own = dict(interests=at("authors_test_own_system"))
        self.assertEqual(self.errors([rated("low")], row(**own)), "[]")
        for bad in (dict(control=at(False)), dict(control=at("not_reported")), dict(blinding=at("broken"))):
            self.assertIn("ceiling is very_low", self.errors([rated("low")], row(**own, **bad)))
            self.assertEqual(self.errors([rated("very_low")], row(**own, **bad)), "[]")

    def test_no_grade_is_not_above_a_ceiling(self):
        for grade in ("not_rated", "not_applicable"):
            self.assertEqual(self.errors([rated(grade)]), "[]")

    def test_cancelled_rating_does_not_count(self):
        self.assertEqual(self.errors([rated("high"), {"id": "c", "claim": "strength.plasma.growth", "event": "corrected", "target": "r1",
                                                      "revision": rated("high")["revision"]}]), "[]")

    def test_links(self):
        self.assertIn("definition", self.errors([rated("low", revision="0" * 64)]))
        self.assertIn("not a public fact", self.errors([], row(claims=["e.gone"])))
        both = {"plasma/growth": row(), "plasma/other": row()}
        self.assertIn("two outcomes", str(st.errors(EVIDENCE | {"features": both}, [], {"e.one"})))
        self.assertIn("unknown series", str(st.errors(EVIDENCE | {"features": {"mars/growth": row()}}, [], {"e.one"})))
        self.assertIn("has no features", str(st.errors(EVIDENCE, [rated("low")], set())))


class Corner(unittest.TestCase):
    """The good fixture of the checker, raised to 1.5."""
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "good"
        shutil.copytree(ROOT / "tools/fixtures/knowledge/good", self.root)
        self.k = self.root / "knowledge"
        self.finding = yaml.safe_load((self.k / "findings.yaml").read_text())["findings"][0]["id"]

    def errors(self, features=None, prediction=None, standard="asrp-knowledge/1.5"):
        if features is not None:
            (self.k / "features.yaml").write_text(yaml.safe_dump({"standard": "asrp-knowledge/1.5", "corner": "demo-corner", "features": features}))
        doc = yaml.safe_load((self.k / "argument.yaml").read_text())
        doc["standard"] = standard
        if prediction is not None:
            doc["premises"][0]["prediction"] = prediction
        (self.k / "argument.yaml").write_text(yaml.safe_dump(doc, allow_unicode=True))
        return ck.check(self.root)["errors"]

    PREDICTION = {"posed": "after_data", "criterion": {o: two(o) for o in hy.OUTCOMES}, "resolves_when": two("A table is public.")}

    def test_a_corner_that_uses_neither_passes(self):
        for version in ("1.4", "1.5"):
            self.assertEqual(self.errors(standard="asrp-knowledge/" + version), [])

    def test_valid(self):
        self.assertEqual(self.errors({"main/growth": row(claims=[self.finding])}, self.PREDICTION), [])

    def test_k34(self):
        self.assertIn("K34", str(self.errors({"main/growth": row(claims=[self.finding], design=at("trial"))})))
        self.assertIn("not a finding", str(self.errors({"main/growth": row(claims=["f-none"])})))

    def test_k35(self):
        for change in (lambda p: p["criterion"].pop("undetermined"), lambda p: p.update(posed="before_data")):
            p = copy.deepcopy(self.PREDICTION)
            change(p)
            self.assertIn("K35", str(self.errors(prediction=p)))
        self.assertIn("needs standard", str(self.errors(prediction=self.PREDICTION, standard="asrp-knowledge/1.4")))


class ThisRepository(unittest.TestCase):
    def test_features_and_ratings_are_valid(self):
        self.assertEqual(st.check(ROOT), [])


if __name__ == "__main__":
    unittest.main()
