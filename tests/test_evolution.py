import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.evolution import journal, replay, validate, record_dates


def row(n=1, event="documented", **extra):
    return dict(id=str(n), claim="a", revision="v1", event=event, date=f"2026-01-{n:02}",
                recorded=f"2026-02-{n:02}", by="editor", source="record",
                link="https://example.org/doc", external="caveat", **extra)


def fold(*events, at="2026-02-14", access="ok"):
    return replay(list(events), at, access)


class HistoryTest(unittest.TestCase):
    def setUp(self):
        self.review = row(2, "reviewed", availability="available", support="supports",
                          valid_from="2026-01-01", review_due="2026-02-15", preferred=True)

    def test_as_known(self):
        self.assertEqual(fold(row(), self.review, at="2026-02-01")["support"], "unknown")
        self.assertEqual(fold(row(), self.review)["rank"], "preferred")
        self.assertEqual(fold(row(), self.review, at="2026-02-15")["freshness"], "due")
        self.assertEqual(fold(row(), self.review, at="2026-02-16")["rank"], "normal")

    def test_policy_first(self):
        for gate in ["no", "embargo", "legal_review", "unknown", "not_applicable"]:
            self.assertIsNone(fold(row(), self.review, access=gate)["rank"])
        for patch in [dict(support="partial"), dict(availability="pointer_off"), dict(preferred=False)]:
            self.assertEqual(fold(row(), self.review | patch)["rank"], "normal")

    def test_another_source_cannot_extend_an_editorial_choice(self):
        later = self.review | row(3, "reviewed") | {
            "source": "second", "link": "https://example.org/second", "preferred": False,
        }
        for due, expected in [(None, "normal"), ("2026-02-13", "normal"),
                              ("2026-02-14", "normal"), ("2026-02-15", "preferred")]:
            selected = self.review.copy()
            if due:
                selected["review_due"] = due
            else:
                del selected["review_due"]
            with self.subTest(review_due=due):
                state = fold(row(), selected, later)
                self.assertEqual(state["freshness"], "fresh")
                self.assertEqual(state["rank"], expected)
                renewed = later | {"preferred": True}
                self.assertEqual(fold(row(), selected, renewed)["rank"], "preferred")

    def test_retraction(self):
        old = [row(), self.review]
        state = fold(*old, row(3, "retracted", target="2"))
        self.assertEqual((state["support"], state["rank"]), ("unknown", "deprecated"))
        self.assertEqual(len(old), 2)

    def test_correction(self):
        corrected = row(3, "corrected", target="2", availability="available", support="partial")
        self.assertEqual(fold(row(), self.review, corrected)["support"], "partial")
        with self.assertRaises(ValueError):
            fold(row(), corrected)

    def test_cancelled_correction_or_retraction_takes_out_nothing(self):
        for kind in ("corrected", "retracted"):
            wrong = [row(), self.review, row(3, "refuted"), row(4, kind, target="3")]
            self.assertNotEqual(fold(*wrong)["support"], "refuted")
            state = fold(*wrong, row(5, "corrected", target="4"))
            self.assertEqual((state["support"], state["rank"]), ("refuted", "deprecated"), kind)
        back = [row(), self.review, row(3, "retracted", target="2"), row(4, "corrected", target="3")]
        self.assertEqual(fold(*back)["support"], "supports")
        again = fold(*back, row(5, "corrected", target="2"))        # the target is active again, so it can be corrected
        self.assertEqual(again["support"], "unknown")
        with self.assertRaises(ValueError):
            fold(*back, row(5, "corrected", target="3"))            # that one is not

    def test_repeated_key_in_the_journal(self):
        with TemporaryDirectory() as d:
            p = Path(d) / "j"
            line = json.dumps(row(support="not_supported"))
            p.write_text(line + "\n")
            self.assertEqual(len(journal(p)), 1)
            p.write_text(line[:-1] + ', "support": "supports"}\n')
            with self.assertRaises(ValueError):
                journal(p)

    def test_revisions(self):
        new = row(3, "revised", target="2") | {"revision": "v2"}
        self.assertEqual(fold(row(), self.review, new)["support"], "unknown")

    def test_review_is_not_replication(self):
        result = fold(row(kinds=["plan", "prediction"]), row(2, "peer_reviewed"))
        self.assertEqual((result["kind"], result["evidence"]), ("mixed", "E1"))
        self.assertNotIn("independent_replication", result["events"])
        self.assertEqual(fold(row(), row(2, "reproduction_failed"))["evidence"], "E2f")

    def test_append(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "journal"
            path.write_bytes(b"{}\n")
            with self.assertRaisesRegex(ValueError, "append-only"):
                journal(path, b"previous\n")
        for bad in [[row(), row()], [row(2), row()], [row() | {"rank": "preferred"}]]:
            with self.assertRaises(ValueError):
                validate(bad)

    def test_prior_restriction_is_binding(self):
        self.assertIsNone(fold(row() | {"external": "no"}, self.review)["rank"])

    def test_latest_assessment_wins(self):
        for patch in [{"availability": "unavailable"}, {"availability": "pointer_off"},
                      {"preferred": False}]:
            latest = self.review | row(3, "reviewed") | patch
            self.assertNotEqual(fold(row(), self.review, latest)["rank"], "preferred")

    def test_registration_order(self):
        for first, second, expected in [("preregistered", "data_published", "E3"),
                                        ("data_published", "preregistered", "E2r")]:
            state = fold(row(1, first, registered_before_data=True),
                         row(2, second, registered_before_data=True), row(3, "reproduced_by_memory"))
            self.assertEqual(state["evidence"], expected)

    def test_new_revision_needs_transition(self):
        with self.assertRaisesRegex(ValueError, "missing revision"):
            fold(row(), self.review, row(3, "refuted") | {"revision": "v2"})

    def test_all_registration_permutations(self):
        from itertools import permutations
        order = ("preregistered", "data_published", "reproduced_by_memory")
        for scenario in permutations(order):
            with self.subTest(scenario=scenario):
                events = [row(i, event, registered_before_data=True)
                          for i, event in enumerate(scenario, start=1)]
                self.assertEqual(fold(*events)["evidence"] == "E3", scenario == order)

class EvidenceDates(unittest.TestCase):
    def test_date_meanings_and_precision(self):
        for ru in (False, True):
            for as_of in ("2024", "2024-07", "2024-07-04"):
                text = record_dates(dict(as_of=as_of, checked="2026-11-20"), "2026-12-21",
                                    lambda en, translated: translated if ru else en)
                self.assertEqual(text.split(" · "), [
                    ("Дата факта" if ru else "Fact as of") + " (`as_of`) " + as_of,
                    ("Сверка с источником" if ru else "Source checked") + " 2026-11-20",
                    ("Срез журнала" if ru else "Journal cutoff") + " 2026-12-21"])

    def test_no_substitution_or_invalid_dates(self):
        en = lambda text, _: text
        text = record_dates({}, "2026-12-21", en)
        self.assertEqual(text.count("—"), 2)
        self.assertIn("Source checked 2024-02-29", record_dates(
            {"last_verified_at": "2024-02-29"}, "2026-12-21", en))
        for invalid in ("2023-02-29", "2024-13", "2026 an annotation"):
            with self.assertRaises(ValueError):
                record_dates({"as_of": invalid}, "2026-12-21", en)
