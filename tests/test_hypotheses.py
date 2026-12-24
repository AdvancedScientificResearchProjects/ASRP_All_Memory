"""ADR-0019 D4: hypothesis registry."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import hypotheses as hy  # noqa: E402

CARDS = {"plasma": {lang: {"title": "Plasma", "prediction": "It holds."} for lang in ("en", "ru")}}
two = lambda s: {"en": s, "ru": s + " ru"}


def row(card="plasma", **extra):
    return {"about": "world", "posed": "after_data", "prediction_sha": hy.prediction_sha(CARDS[card]),
            "criterion": {o: two(o) for o in hy.OUTCOMES}, "resolves_when": two("An independent table is public.")} | extra


REG = {"url": "https://osf.io/abcde", "date": "2026-01-01", "data_collection_start": "2026-02-01"}


def predicted(key, r):
    return {"id": key + "p", "claim": "hypothesis." + key, "event": "predicted", "recorded": "2026-01-01", "date": "2026-01-01",
            "by": "author", "revision": hy.revision(r), "prediction_sha": r["prediction_sha"]}


def event(key, kind, **extra):
    return {"id": key + kind, "claim": "hypothesis." + key, "event": kind, "recorded": "2026-01-02", "date": "2026-01-02", "by": "checker"} | extra


class Registry(unittest.TestCase):
    def errors(self, r, rows=None, cards=CARDS, **more):
        registry = {"plasma.1": r, **more}
        rows = [predicted(k, v) for k, v in registry.items()] if rows is None else rows
        return str(hy.check_rows(registry, cards, rows, {"e.one"}))

    def test_valid(self):
        self.assertEqual(self.errors(row(studies=["e.one"], publications=["10.1/x"])), "[]")

    def test_rules_cover_every_result(self):
        self.assertIn("criterion", self.errors(row(criterion={"came_true": two("a"), "failed": two("b")})))
        self.assertIn("must differ", self.errors(row(criterion={o: two("same") for o in hy.OUTCOMES})))

    def test_condition_is_never_a_date(self):
        self.assertIn("not a date", self.errors(row(resolves_when=two("After 2027-05-01."))))

    def test_before_data_needs_an_outside_registration(self):
        self.assertEqual(self.errors(row(posed="before_data", registration=REG)), "[]")
        for bad in (None, REG | {"date": "2026-02-01"}, *(REG | {"url": u} for u in ("https://github.com/x/y/commit/1", "https://www.GitHub.com/x", "https://gist.github.com/x", "https://x.github.io/y", "http://osf.io/x")), REG | {"date": "soon"}):
            self.assertIn("before_data needs", self.errors(row(posed="before_data", registration=bad)), bad)
        self.assertIn("belongs to before_data", self.errors(row(registration=REG)))

    def test_frozen(self):
        r = row()
        self.assertIn("after it was frozen", self.errors(row(resolves_when=two("Other.")), [predicted("plasma.1", r)]))
        self.assertIn("no event", self.errors(r, []))
        cards = {"plasma": {lang: {"title": "P", "prediction": "New text."} for lang in ("en", "ru")}}
        self.assertIn("add plasma.2", self.errors(r, cards=cards))

    def test_later_number_needs_the_old_one_replaced(self):
        r = row()
        rows = [predicted("plasma.1", r), predicted("plasma.2", r)]
        self.assertIn("mark it superseded", self.errors(r, rows, **{"plasma.2": r}))
        self.assertEqual(self.errors(r, [*rows, event("plasma.1", "superseded")], **{"plasma.2": r}), "[]")

    def test_unknown_card_and_missing_card(self):
        self.assertIn("agenda card", str(hy.check_rows({"other.1": row()}, CARDS, [], set())))
        self.assertIn("no hypothesis", str(hy.check_rows({}, CARDS, [], set())))

    def test_registration_and_health_are_frozen(self):
        r = row(posed="before_data", registration=REG, health=True)
        for change in (dict(registration=REG | {"url": "https://osf.io/other"}), dict(health=False)):
            self.assertIn("after it was frozen", self.errors(r | change, [predicted("plasma.1", r)]))

    def test_who_decides(self):
        r = row(health=True)
        done = lambda **x: [predicted("plasma.1", r), event("plasma.1", "resolved", outcome="failed", **x)]
        self.assertIn("needs approved_by", self.errors(r, done()))
        self.assertIn("did not write", self.errors(r, done(by="Author", approved_by="owner")))
        self.assertEqual(self.errors(r, done(approved_by="owner")), "[]")

    def test_corrected_outcome_opens_again(self):
        r = row()
        rows = [predicted("plasma.1", r), event("plasma.1", "resolved", outcome="failed")]
        self.assertEqual(hy.states(rows)["plasma.1"]["state"], "failed")
        rows.append(event("plasma.1", "corrected", target="plasma.1resolved"))
        self.assertEqual(hy.states(rows)["plasma.1"]["state"], "open")


class Share(unittest.TestCase):
    def count(self, *outcomes, **extra):
        registry = {f"plasma.{i}": row(posed="before_data", registration=REG, **extra) for i, _ in enumerate(outcomes, 1)}
        return hy.share(registry, {k: {"state": o} for k, o in zip(registry, outcomes)})

    def test_percentage_only_from_ten_and_undetermined_stays_in_the_denominator(self):
        nine = ["came_true"] * 5 + ["failed"] * 4
        self.assertIsNone(self.count(*nine, "open")["percent"])
        self.assertEqual(self.count(*nine, "undetermined")["percent"], 50)

    def test_checks_of_records_and_replaced_ones_are_out(self):
        self.assertEqual(self.count("failed", about="record")["total"], 0)
        self.assertEqual((self.count("replaced", "open")["replaced"], self.count("replaced")["percent"]), (1, None))
        registry = {"plasma.1": row()}
        self.assertEqual(hy.share(registry, {"plasma.1": {"state": "came_true"}})["total"], 0)

    def test_page(self):
        r = row()
        for ru, expected in ((False, "No prediction was fixed before the data"), (True, "Ни одно предсказание")):
            text = hy.page({"plasma.1": r}, CARDS, [predicted("plasma.1", r)], ["2025-12-01", "2026-03-01"],
                           lambda en, r_: r_ if ru else en, "../")
            self.assertIn(expected, text)
            self.assertIn("в выпусках: 1" if ru else "open in 1 releases", text)
            self.assertNotIn("%", text)


class ThisRepository(unittest.TestCase):
    def test_registry_is_valid(self):
        self.assertEqual(hy.check(ROOT), [])


if __name__ == "__main__":
    unittest.main()
