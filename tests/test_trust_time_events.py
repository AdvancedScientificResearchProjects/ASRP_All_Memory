"""ADR-0019 step 1: valid time in replay, and the events rated / predicted / resolved."""
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check  # noqa: E402
import evolution  # noqa: E402
from evolution import lost_periods, replay, validate  # noqa: E402

V1, V2 = "a" * 64, "b" * 64


def row(n, event, claim="a", revision=V1, **extra):
    return dict(id=str(n), claim=claim, revision=revision, event=event, date=f"2026-01-{n:02}",
                recorded=f"2026-02-{n:02}", by="editor", source="record", link="https://example.org/doc",
                external="caveat", **extra)


def rated(n, *grades, strength=None, **extra):
    return row(n, "rated", "strength.plasma.channel", strength=strength or grades[0],
               raters=[{"by": f"r{i}", "strength": g} for i, g in enumerate(grades)], **extra)


def hyp(n, event, **extra):
    return row(n, event, "hypothesis.plasma.1", **extra)


PREDICTED = hyp(1, "predicted", prediction_sha=V2)


class ValidTime(unittest.TestCase):
    EVENTS = [row(1, "documented"), row(2, "reviewed", valid_from="2025-05-12", until="2025-12-31",
                                        support="supports", availability="available")]

    def life(self, at, about=None):
        return replay(self.EVENTS, at, "ok", about)["life"]

    def test_about_decides_life(self):
        for about, expected in [("2025-05-11", "future"), ("2025-05-12", "current"),
                                ("2025-12-31", "current"), ("2026-01-01", "expired")]:
            self.assertEqual(self.life("2026-02-02", about), expected)

    def test_at_still_cuts_by_record_time(self):
        self.assertEqual(self.life("2026-02-01", "2025-06-01"), "unknown")

    def test_freshness_stays_on_at(self):
        events = [self.EVENTS[0], self.EVENTS[1] | {"review_due": "2026-03-01"}]
        self.assertEqual(replay(events, "2026-02-02", "ok", "2027-01-01")["freshness"], "fresh")

    def test_without_about_the_day_of_at_counts(self):
        # Expired on `at`: the answer of the version before ADR-0019, written out.
        got = replay(self.EVENTS, "2026-02-14", "ok")
        self.assertEqual((got["life"], got["rank"], got["support"], got["evidence"], got["freshness"]),
                         ("expired", "deprecated", "supports", "E1", "unknown"))

    def test_about_changes_life_only(self):
        events = [self.EVENTS[0], self.EVENTS[1] | {"preferred": True, "review_due": "2027-01-01"}]
        now, past = (replay(events, "2026-02-14", "ok", about) for about in (None, "2025-06-01"))
        self.assertEqual((now["life"], past["life"], past["rank"]), ("expired", "current", "deprecated"))
        self.assertEqual(now | {"life": ""}, past | {"life": ""})

    def test_bad_about(self):
        with self.assertRaises(ValueError):
            self.life("2026-02-02", "2026-02")

    def test_lost_period(self):
        new = row(3, "revised", revision=V2, target="2")
        self.assertEqual(lost_periods(self.EVENTS), [])
        self.assertIn("until, valid_from", lost_periods([*self.EVENTS, new])[0])
        self.assertTrue(lost_periods([*self.EVENTS, new, row(4, "revised", revision="c" * 64, target="3")]))
        kept = new | {"valid_from": "2025-05-12", "until": "2025-12-31"}
        self.assertEqual(lost_periods([*self.EVENTS, kept]), [])
        later = row(4, "reviewed", revision=V2, valid_from="2025-05-12", until="2025-12-31")
        self.assertEqual(lost_periods([*self.EVENTS, new, later]), [])

    def test_check_warns(self):
        warn = []
        with mock.patch.object(evolution, "lost_periods", return_value=["x: lost"]):
            self.assertEqual(check.evidence_events_check(warn), [])
        self.assertEqual(warn, ["evidence-events: x: lost"])
        with mock.patch.object(evolution, "journal", side_effect=ValueError("bad")):
            self.assertEqual(check.evidence_events_check([]), ["evidence-events: bad"])


class Subjects(unittest.TestCase):
    def bad(self, *events, reason=""):
        with self.assertRaisesRegex(ValueError, reason):
            validate(list(events))

    def test_rating(self):
        validate([rated(1, "low", "very_low", strength="very_low")])
        validate([rated(1, "not_rated", "not_rated")])
        self.bad(rated(1, "low", "very_low", strength="low"), reason="lowest")
        self.bad(rated(1, "low", "not_rated"), reason="lowest")
        for grades in [("low", "not_rated"), ("not_rated", "not_applicable")]:
            self.bad(rated(1, *grades) | {"strength": None}, reason="lowest")
        self.bad(rated(1, "low", "low") | {"raters": [{"by": b, "strength": "low"} for b in ("ann", "Ann")]}, reason="differ")
        self.bad(rated(1, "low"), reason="raters")
        self.bad(rated(1, "low", "low") | {"raters": [{"by": "r", "strength": "low"}] * 2}, reason="differ")
        self.bad(rated(1, "great", "great"), reason="raters")

    def test_new_outcome_definition(self):
        new = row(2, "revised", "strength.plasma.channel", V2, target="1")
        validate([rated(1, "low", "low"), new, rated(3, "low", "low") | {"revision": V2}])
        self.bad(rated(1, "low", "low"), rated(3, "low", "low") | {"revision": V2}, reason="missing revision")

    def test_rating_can_be_corrected(self):
        fix = row(2, "corrected", "strength.plasma.channel", target="1")
        validate([rated(1, "low", "low"), fix, rated(3, "very_low", "very_low")])

    def test_a_changed_rating_changes_no_other_axis(self):
        # ADR-0019 D2: the rating falls, every axis stays; a fact cannot carry a rating at all.
        axes = ("support", "evidence", "life", "freshness", "external", "rank", "kind")
        high, low = rated(1, "high", "high"), rated(2, "very_low", "very_low")
        before, after = replay([high], "2026-02-14", "ok"), replay([high, low], "2026-02-14", "ok")
        self.assertEqual([before[a] for a in axes], [after[a] for a in axes])
        self.assertEqual((after["support"], after["evidence"], after["rank"]), ("unknown", "unknown", "normal"))
        self.assertNotIn("strength", after)
        for extra in [dict(support="supports"), dict(availability="available"), dict(preferred=True),
                      dict(until="2026-01-01"), dict(historical=True), dict(registered_before_data=True)]:
            self.bad(high | extra, reason="does not belong")

    def test_hypothesis(self):
        done = hyp(2, "resolved", outcome="failed")
        validate([PREDICTED, done])
        validate([PREDICTED, done, hyp(3, "corrected", target="2"), hyp(4, "resolved", outcome="undetermined")])
        validate([PREDICTED, hyp(2, "superseded", target="1")])
        early = hyp(4, "resolved", outcome="came_true") | {"date": "2026-01-02"}
        validate([PREDICTED, done, hyp(3, "corrected", target="2"), early])  # the right outcome keeps its real date
        self.bad(done, reason="start with")
        self.bad(PREDICTED, hyp(2, "predicted", prediction_sha=V2), reason="new hypothesis")
        self.bad(PREDICTED, hyp(2, "resolved", outcome="maybe"), reason="outcome")
        self.bad(PREDICTED, done, hyp(3, "resolved", outcome="came_true"), reason="already decided")
        self.bad(PREDICTED, done, hyp(3, "superseded", target="1"), reason="already decided")
        self.bad(PREDICTED, hyp(2, "superseded", target="1"), hyp(3, "resolved", outcome="failed"), reason="already")
        self.bad(PREDICTED, hyp(2, "corrected", target="1"), reason="only a rating")
        self.bad(PREDICTED | {"date": "2026-01-20", "recorded": "2026-02-01"}, done, reason="before its predecessor")
        self.bad(PREDICTED, hyp(2, "superseded", target=["1"]), reason="target")

    def test_subject_and_fields(self):
        self.bad(row(1, "rated", strength="low", raters=[]), reason="own kind")
        self.bad(row(1, "documented", "strength.plasma.channel"), reason="does not fit")
        self.bad(hyp(1, "predicted", prediction_sha=V2) | {"claim": "hypothesis.plasma.0"}, reason="does not fit")
        self.bad(row(1, "documented", strength="low"), reason="own fields")
        self.bad(hyp(1, "predicted"), reason="own fields")
        self.bad(PREDICTED | {"revision": "v1"}, reason="sha256")


if __name__ == "__main__":
    unittest.main()
