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
try:
    import check_knowledge as ck  # noqa: E402
except ModuleNotFoundError as error:
    if error.name != "jsonschema":
        raise
    ck = None  # CI has only pyyaml
import hypotheses as hy  # noqa: E402
import strength as st  # noqa: E402

two = lambda s: {"en": s, "ru": s + " ru"}
at = lambda value, **extra: {"value": value, "source": "guide/M.md:1"} | extra


def row(**extra):
    return {"outcome": two("Growth"), "claims": ["e.one"], "design": at("rct"), "control": at("yes"), "randomised": at("yes"),
            "blinding": at("both"), "sample": at(19, unit="donors", planned="no"), "registration": at("none"),
            "primary_outcome": at("not_registered"), "interests": at("independent")} | extra


EVIDENCE = {"families": {"field": {"series": ["plasma"], "entities": ["e"]}}}


def step(domain, change):
    return {"domain": domain, "change": change, "reason": "Why.", "source": "x.md:1"}


def event(n, claim, kind, revision="a", **extra):
    return {"id": f"{kind}{n}", "claim": claim, "event": kind, "date": "2026-01-01", "recorded": "2026-01-01", "by": "a", "source": "x.md:1",
            "link": "https://x.org", "revision": revision, "external": "ok"} | extra


def rated(grade, n=1, steps=(), **extra):
    return event(n, "strength.plasma.growth", "rated", st.digest(row()["outcome"]), strength=grade,
                 raters=[{"by": by, "strength": grade, "steps": list(steps)} for by in ("a", "b")]) | extra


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
    REPEAT = event(1, "e.one", "independent_replication")

    def errors(self, rows, r=None):
        st.evolution.validate(rows)
        return str(st.errors(EVIDENCE | {"features": {"plasma/growth": r or row()}}, rows, {"e.one"}))

    def test_without_an_independent_repeat_at_most_moderate(self):
        self.assertEqual(self.errors([rated("moderate")]), "[]")
        self.assertIn("ceiling moderate give moderate", self.errors([rated("high")]))
        self.assertEqual(self.errors([self.REPEAT, rated("high")]), "[]")
        self.assertIn("ceiling moderate", self.errors([self.REPEAT | {"claim": "e.two"}, rated("high")]))

    def test_a_repeat_that_does_not_stand(self):
        on = lambda kind, **x: event(2, "e.one", kind, **x)
        for rows in ([self.REPEAT, on("corrected", target=self.REPEAT["id"])], [self.REPEAT, on("retracted", target=self.REPEAT["id"])],
                     [self.REPEAT, on("replication_failed")], [self.REPEAT, on("refuted")], [self.REPEAT, on("superseded", target=self.REPEAT["id"])],
                     [self.REPEAT | {"support": "not_supported", "availability": "available"}]):
            self.assertIn("ceiling moderate", self.errors([*rows, rated("high")]), rows)

    def test_own_system_without_control_or_with_broken_blinding(self):
        own = dict(interests=at("authors_test_own_system"), design=at("nonrandomised-experiment"))
        self.assertEqual(self.errors([rated("low")], row(**own)), "[]")
        for bad in (dict(control=at(False)), dict(control=at("not_reported")), dict(blinding=at("broken"))):
            self.assertIn("ceiling very_low", self.errors([rated("low")], row(**own, **bad)))
            self.assertEqual(self.errors([rated("very_low")], row(**own, **bad)), "[]")

    def test_steps_lead_to_the_grade(self):
        self.assertEqual(self.errors([rated("low", steps=[step("imprecision", -2)])]), "[]")
        self.assertIn("give low", self.errors([rated("very_low", steps=[step("imprecision", -2)])]))
        cohort = row(design=at("cohort"))
        self.assertIn("give low", self.errors([rated("moderate")], cohort))
        self.assertEqual(self.errors([rated("moderate", steps=[step("large_effect", 1)])], cohort), "[]")
        for bad in ([step("imprecision", 1)], [step("large_effect", 1), step("imprecision", -1)], [step("imprecision", -1)] * 2,
                    [step("mood", -1)], [step("imprecision", -3)], [step("imprecision", -1) | {"reason": " "}]):
            with self.assertRaises(ValueError):
                self.errors([rated("low", steps=bad)])

    def test_no_grade(self):
        for grade in ("not_rated", "not_applicable"):
            self.assertEqual(self.errors([rated(grade)]), "[]")
            self.assertIn("takes no steps", self.errors([rated(grade, steps=[step("imprecision", -1)])]))

    def test_cancelled_rating_does_not_count(self):
        self.assertEqual(self.errors([rated("high"), event(2, "strength.plasma.growth", "corrected", rated("high")["revision"], target="rated1")]), "[]")

    def test_a_new_definition_needs_a_new_rating(self):
        r = row(outcome=two("Mass"))
        new = event(2, "strength.plasma.growth", "revised", st.digest(r["outcome"]), target="rated1")
        self.assertIn("new rating", self.errors([rated("moderate"), new], r))
        self.assertEqual(self.errors([rated("moderate"), new, rated("moderate", 3, revision=st.digest(r["outcome"]))], r), "[]")

    def test_a_broken_journal_is_an_error(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "brain").mkdir()
            (Path(d) / "brain/evidence.yaml").write_text("families: {}\n")
            (Path(d) / "brain/evidence-events.jsonl").write_text("{}\n")
            self.assertEqual(len(st.check(d)), 1)

    def test_links(self):
        self.assertIn("definition", self.errors([rated("low", revision="0" * 64)]))
        self.assertIn("not a public fact", self.errors([], row(claims=["e.gone"])))
        both = {"plasma/growth": row(), "plasma/other": row()}
        self.assertIn("two outcomes", str(st.errors(EVIDENCE | {"features": both}, [], {"e.one"})))
        self.assertIn("unknown series", str(st.errors(EVIDENCE | {"features": {"mars/growth": row()}}, [], {"e.one"})))
        self.assertIn("has no features", str(st.errors(EVIDENCE, [rated("low")], set())))


@unittest.skipUnless(ck, "jsonschema is not installed (CI has only pyyaml)")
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
