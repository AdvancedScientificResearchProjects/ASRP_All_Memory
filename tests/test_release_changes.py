"""ADR-0019 D5, D7: list of changes, feed, corrections page, and the reader test that blocks a release only."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import fact_versions as fv  # noqa: E402
import release_diff as rd  # noqa: E402
import release_gate as rg  # noqa: E402

V = "2026.12.1"
A, B = "a" * 40, "b" * 40


def fact(i="e.one", say="Old.", **extra):
    return {"id": i, "claim": "Raw " + say, "status": "stated", "external": "ok", "say_en": say, "say_ru": say,
            "source": "x.md:1", "checked": "2026-01-01"} | extra


def pair(old, new):
    return rd.compare({"e.one": old} if old else {}, {"e.one": new} if new else {}, {})


def doc(*entries, **extra):
    return {"version": V, "previous": "2026.12", "from": A, "to": B, "counted": {"source_changed": 0, "metadata": 0},
            "entries": list(entries)} | extra


def result(**extra):
    return {"version": V, "candidate": A, "question_set": "c" * 64, "models": {"readers": "m1", "grader": "m2"},
            "counts": {"harm": {"new": 0}, "points": 120}, "verdict": "passed", "roles": {"grader": "evidence_reviewer"}} | extra


EXCEPTION = {"approved_by": "owner", "reason": "Health.", "scope": "corrections"}


class Classes(unittest.TestCase):
    def test_script_classes(self):
        for change, expected in [(dict(status="refuted"), "refuted"), (dict(status="open"), "weakened"),
                                 (dict(status="proven"), "strengthened"), (dict(value=8), "value_fixed"),
                                 (dict(value=None, say_en="New."), None),
                                 (dict(say_en="New."), None), (dict(claim="Raw new."), None)]:
            rows, _, _ = pair(fact(value=7), fact(value=7) | change)
            self.assertEqual(rows[0]["class"], expected, change)
        self.assertEqual(pair(None, fact())[0][0]["class"], "added")
        self.assertIsNone(pair(fact(status="refuted"), fact())[0][0]["class"])

    def test_source_and_metadata_are_only_counted(self):
        self.assertEqual(pair(fact(), fact(source="y.md:2")), ([], {"source_changed": 1, "metadata": 0}, []))
        self.assertEqual(pair(fact(), fact(checked="2026-02-02")), ([], {"source_changed": 0, "metadata": 1}, []))

    def test_retired_and_gone(self):
        rows, _, gone = rd.compare({"e.one": fact(), "e.x": fact("e.x")}, {"e.two": fact("e.two")}, {"e.one": "e.two"})
        self.assertIn({"id": "e.one", "class": "retired", "by": "script", "successor": "e.two"}, rows)
        self.assertEqual(gone, ["e.x"])
        rows, _, gone = rd.compare({"a.1": fact("a.1")}, {"c.1": fact("c.1")}, {"a.1": "b.1", "b.1": "c.1"})
        self.assertEqual((rows[0]["successor"], gone), ("c.1", []))
        self.assertNotIn("e.x", str(rows))

    def test_wording_closed_now_or_before_is_not_repeated(self):
        for old, new in [(fact(), fact(say="New.", external="no")), (fact(external="no"), fact(say="New."))]:
            row = pair(old, new)[0][0]
            self.assertNotIn("Old.", str(row))
            self.assertNotIn("Raw", str(row))
        self.assertTrue(pair(fact(), fact(say="New.", external="no"))[0][0]["new_en"].startswith("Not for outside use"))

    def test_a_wording_that_stands_in_one_language_is_not_an_old_one(self):
        row = pair(fact(say_ru="Не лекарство."), fact(say="New.", say_ru="Не  лекарство."))[0][0]
        self.assertEqual((row["old_en"], "old_ru" in row), ("Old.", False))
        row = pair(fact(status="refuted", say_en="Contradicted: no cure."), fact(status="refuted", say_en="No cure.", say_ru="Новое."))[0][0]
        self.assertIn("old_en", row)  # a different case is a different wording
        row = pair(fact(status="refuted", say_en="Contradicted: no cure."), fact(status="refuted", say_en="no cure.", say_ru="Новое."))[0][0]
        self.assertNotIn("old_en", row)  # the page shows the same text for both
        same = {"say_en": "Contradicted: no cure.", "say_ru": "Опровергнуто: не лекарство."}
        row = pair(fact(status="refuted", **same), fact(status="open", **same))[0][0]
        self.assertFalse({"old_en", "old_ru"} & set(row))  # what the tool writes must pass its own check

    def test_a_withheld_wording_does_not_come_back(self):
        first = pair(fact(), fact(say="New."))[0]
        first[0].update({"class": "weakened", "by": "editor", "reason_en": "Why.", "reason_ru": "Почему.", "withheld": True})
        for say, reason in (("New.", "Why."), ("Newer.", None)):
            now = {"e.one": fact(say=say)}
            e = rd.merge(pair(fact(), now["e.one"])[0], first, now)[0]
            self.assertEqual((e["withheld"], "old_en" in e, "old_ru" in e, e.get("reason_en")), (True, False, False, reason))
        self.assertNotIn("withheld", rd.redacted(e, now["e.one"]))

    def test_editor_work_survives_only_while_wordings_stand(self):
        first = pair(fact(), fact(say="New."))[0]
        first[0].update({"class": "weakened", "by": "editor", "reason_en": "Why.", "reason_ru": "Почему."})
        moved = fact(say="New.", source="x.md:2")  # a moved source line changes no wording
        same = rd.merge(pair(fact(), moved)[0], first, {"e.one": moved})[0]
        self.assertEqual((same["class"], same["by"], same["reason_en"]), ("weakened", "editor", "Why."))
        other = rd.merge(pair(fact(), fact(say="Newer."))[0], first, {})[0]
        self.assertEqual((other["class"], other.get("reason_en")), (None, None))


class Rules(unittest.TestCase):
    def errors(self, row, ready=True):
        return rd.document_errors(V, doc(row), ready)

    def test_ready_list_needs_class_and_reason(self):
        row = pair(fact(), fact(say="New."))[0][0]
        self.assertEqual(self.errors(row, ready=False), [])
        self.assertIn("no class", str(self.errors(row)))
        self.assertIn("needs reason", str(self.errors(row | {"class": "weakened"})))
        self.assertEqual(self.errors(row | {"class": "weakened", "by": "editor", "reason_en": "a", "reason_ru": "б"}), [])
        self.assertEqual(self.errors(row | {"class": "clarified", "by": "editor"}), [])

    def test_class_refuted_follows_the_status(self):
        row = pair(fact(), fact(say="New."))[0][0]
        self.assertIn("refuted", str(self.errors(row | {"class": "refuted", "reason_en": "a", "reason_ru": "б"})))
        self.assertEqual(self.errors(pair(None, fact(status="refuted"))[0][0]), [])

    def test_restricted_entry(self):
        row = pair(fact(), fact(external="no", status="refuted"))[0][0]
        self.assertEqual(self.errors(row), [])
        for extra in ({"old_en": "Old."}, {"reason_en": "It said so."}):
            self.assertIn("allows neither", str(self.errors(row | extra)))
        self.assertIn("restricted wording", str(self.errors(row | {"new_en": "Bare statement."})))

    def test_withheld_entry_keeps_its_reason_only(self):
        row = pair(fact(), fact(say="New."))[0][0] | {"class": "weakened", "by": "editor", "reason_en": "Why.", "reason_ru": "Почему.", "withheld": True}
        self.assertIn("withheld", str(self.errors(row)))
        for k in ("old_en", "old_ru"):
            row.pop(k)
        self.assertEqual(self.errors(row), [])
        self.assertIn("withheld", str(self.errors(row | {"withheld": "yes"})))
        self.assertIn("stands", str(self.errors(row | {"old_ru": row["new_ru"]})))

    def test_works_of_others(self):
        row = pair(fact(), fact(say="Now.", status="refuted"))[0][0] | {"reason_en": "a", "reason_ru": "б"}
        word = {"word": "not_confirmed", "source": "https://example.org", "date": "2026-12-01"}
        self.assertIn("not repeated", str(self.errors(row | {"others": word})))
        now = {"e.one": fact(say="Now.", status="refuted")}
        clean = rd.merge(pair(fact(), now["e.one"])[0], [row | {"others": word}], now)[0]
        self.assertEqual(clean["new_en"], "Not confirmed: Now.")
        self.assertIn("refuted is a word", str(self.errors(clean | {"new_en": row["new_en"]})))
        shown = rd.public_entry(clean)
        self.assertEqual((shown["class"], "status" in shown), ("about_others", False))
        self.assertIn("not allowed", str(self.errors(clean | {"others": word | {"sides": "Fraud by X."}})))
        self.assertIn("others", str(self.errors(clean | {"others": {"word": ["x"]}})))
        self.assertEqual(self.errors(clean | {"others": word}), [])
        self.assertIn("source and date", str(self.errors(clean | {"others": {"word": "retracted"}})))
        self.assertIn("both sides", str(self.errors(clean | {"others": word | {"word": "disputed"}})))
        self.assertIn("others", str(self.errors(clean | {"others": {"word": "fake"}})))
        for bad in ("This is a fake.", "Это ложь."):
            self.assertIn("not allowed", str(self.errors(clean | {"reason_en": bad})))

    def test_closed_fact_about_others_shows_the_word_only(self):
        now = {"e.one": fact(status="refuted", external="no")}
        row = rd.merge(pair(fact(), now["e.one"])[0], [pair(fact(), now["e.one"])[0][0] | {"others": {"word": "not_verified"}}], now)[0]
        self.assertEqual(self.errors(row), [])
        self.assertEqual(row["new_en"], "Not for outside use. ASRP could not verify: Old.")
        self.assertIn("only the word", str(self.errors(row | {"others": {"word": "disputed", "sides": "A and B."}})))

    def test_banned_word_after_a_link(self):
        row = pair(fact(), fact(say="New."))[0][0]
        for bad in (dict(sides="https://x.org fraud by Y"), dict(date="fake")):
            o = {"word": "disputed", "source": "https://x.org/fraud", "date": "2026", "sides": "A and B."} | bad
            self.assertEqual("others: word not allowed" in str(self.errors(row | {"others": o})), True)

    def test_a_cleaned_wording_does_not_come_back(self):
        now = {"e.one": fact(say="Newer.")}
        first = [rd.redacted(pair(fact(), fact(say="New."))[0][0], fact(say="New."))]
        for earlier, clean in ((first, ()), ([], {"e.one"})):
            e = rd.merge(pair(fact(), now["e.one"])[0], earlier, now, clean)[0]
            self.assertEqual((e["redacted"], e["new_en"], "old_en" in e), (True, "Newer.", False))

    def test_a_retired_entry_keeps_nothing_of_the_editor(self):
        rows = rd.compare({"a.1": fact("a.1")}, {"b.1": fact("b.1")}, {"a.1": "b.1"})[0]
        last = [rows[0] | {"others": {"word": "not_verified"}}]
        self.assertEqual(rd.merge([dict(rows[0])], last, {}), rows[:1])

    def test_line_breaks_cannot_carry_markup(self):
        row = pair(fact(), fact(say="New."))[0][0] | {"class": "weakened", "by": "editor", "reason_ru": "б"}
        self.assertIn("one line", str(self.errors(row | {"reason_en": "a\n## Injected"})))

    def test_malformed_documents_are_errors_not_crashes(self):
        for bad in (None, [], {}, {"entries": 1}, {1: 2, "entries": []}, doc(5), doc({"id": "e.one", 7: 8, "class": ["x"]})):
            self.assertTrue(rd.document_errors(V, bad, True), bad)


class Tree(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.changelog("2026.12")

    def put(self, path, data):
        p = self.root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")

    def changelog(self, *versions):
        self.put("changelog.yaml", [{"version": v, "date": "2026-12-19", "en": ["Text."], "ru": ["Текст."]} for v in versions])


    def facts(self, *facts):
        self.put("brain/facts/e.yaml", {"entity": "e", "visibility": "public", "facts": list(facts)})


class Files(Tree):
    def release(self, *rows, **extra):
        self.changelog(V, "2026.12")
        self.facts(fact(say="Now.", status="refuted"), fact("e.two", "Fresh."))
        self.put(f"brain/changes/{V}.yaml", doc(*rows, **extra))

    def test_a_fact_closed_or_removed_later_is_cleaned_from_old_lists(self):
        row = pair(fact(), fact(say="Now.", status="refuted"))[0][0] | {"reason_en": "Why.", "reason_ru": "Почему."}
        self.release(row, rd.compare({}, {"e.two": fact("e.two", "Fresh.")}, {})[0][0])
        self.assertEqual(rd.check(self.root)[0], [])
        self.facts(fact(say="Now.", status="refuted", external="no"))
        errs = str(rd.check(self.root)[0])
        self.assertIn("e.one: the fact is closed", errs)
        self.assertIn("e.two: the fact is not public", errs)
        clean = rd.redact(rd.load(self.root)[V], rd.tree_facts(self.root), {})
        self.put(f"brain/changes/{V}.yaml", clean)
        self.assertEqual(rd.check(self.root)[0], [])
        out = "".join(rd.data_files(self.root).values())
        for gone in ("Old.", "Why.", "Fresh.", "e.two"):
            self.assertNotIn(gone, out)

    def test_unreadable_list(self):
        self.changelog(V, "2026.12")
        path = self.root / f"brain/changes/{V}.yaml"
        path.parent.mkdir(parents=True)
        path.write_text("entries: [\n")
        self.assertTrue(rd.check(self.root)[0])
        self.put(f"brain/eval/{V}.yaml", result())
        self.assertEqual(rg.check_results(self.root), [])  # the gate reads the result; the broken list is an error of the list check
        with self.assertRaises(SystemExit):
            rd.data_files(self.root)

    def test_draft_warns_and_named_release_must_have_a_list(self):
        self.facts(fact(say="New."))
        self.put(f"brain/changes/{V}.yaml", doc(pair(fact(), fact(say="New."))[0][0]))
        errs, warns = rd.check(self.root)
        self.assertEqual((errs, len(warns)), ([], 1))
        self.assertEqual(list(rd.data_files(self.root)), ["docs/data/feed.json"])  # a draft is not exported
        self.changelog(V, "2026.12")
        self.assertIn("no class", str(rd.check(self.root)[0]))
        (self.root / f"brain/changes/{V}.yaml").unlink()
        self.assertIn(f"{V} has no", str(rd.check(self.root)[0]))

    def test_export_feed_and_page(self):
        refuted = pair(fact(), fact(say="Now.", status="refuted"))[0][0] | {"reason_en": "Table 1.", "reason_ru": "Таблица 1."}
        new = rd.compare({}, {"e.two": fact("e.two", "Fresh.")}, {})[0][0]
        self.release(new, refuted)
        self.assertEqual(rd.check(self.root)[0], [])
        files = rd.data_files(self.root)
        listed = json.loads(files[f"docs/data/changes/{V}.json"])
        self.assertEqual([e["class"] for e in listed["entries"]], ["refuted", "added"])
        self.assertNotIn("key", listed["entries"][0])
        items = json.loads(files["docs/data/feed.json"])["items"]
        self.assertEqual([i["id"] for i in items], [f"asrp-memory:{V}", "asrp-memory:2026.12"])
        self.assertTrue(items[0]["content_text"].startswith("Refuted: Original claim refuted. Correction"))
        for ru, was in ((False, "Was: ~~Old\\.~~"), (True, "Было: ~~Old\\.~~")):
            page = rd.corrections_page(self.root, lambda en, r: r if ru else en, "../")
            self.assertIn(was.replace("\\.", "."), page)
            self.assertNotIn("e.two", page)

    def test_page_says_that_an_old_wording_is_withheld(self):
        row = pair(fact(), fact(say="Now.", status="refuted"))[0][0] | {"reason_en": "Table 1.", "reason_ru": "Таблица 1.", "withheld": True}
        row.pop("old_en"), row.pop("old_ru")
        self.release(row)
        self.assertEqual(rd.check(self.root)[0], [])
        page = rd.corrections_page(self.root, lambda en, r: en, "../")
        self.assertIn("Was: " + rd.WITHHELD[0], page)
        self.assertNotIn("~~", page)

    def test_failed_test_is_said_in_feed_and_page(self):
        self.release(pair(None, fact())[0][0], scope="corrections")
        self.put(f"brain/eval/{V}.yaml", result(verdict="failed", exception=EXCEPTION))
        self.assertIn("did not pass", rd.data_files(self.root)["docs/data/feed.json"])
        self.assertIn("did not pass", rd.corrections_page(self.root, lambda en, _: en, "../"))


class Gate(Tree):
    def test_result_format(self):
        self.assertEqual(rg.result_errors(V, result(), "full"), [])
        for bad in [dict(candidate="abc"), dict(question_set="x"), dict(models={"readers": "m"}), dict(counts={"note": "text"}),
                    dict(counts={}), dict(verdict="ok"), dict(version="2026.12.2"), dict(extra=1), dict(roles={})]:
            self.assertTrue(rg.result_errors(V, result(**bad), "full"), bad)

    def test_exception_only_for_corrections_by_the_owner(self):
        failed = result(verdict="failed")
        self.assertIn("test failed", str(rg.result_errors(V, failed, "corrections")))
        self.assertEqual(rg.result_errors(V, failed | {"exception": EXCEPTION}, "corrections"), [])
        self.assertTrue(rg.result_errors(V, failed | {"exception": EXCEPTION}, "full"))
        self.assertTrue(rg.result_errors(V, failed | {"exception": EXCEPTION | {"approved_by": "agent"}}, "corrections"))
        self.assertTrue(rg.result_errors(V, result(exception=EXCEPTION), "corrections"))

    def test_every_release_needs_a_result_except_the_one_in_work(self):
        self.assertEqual(rg.check_results(self.root), [])  # 2026.12 is exempt by name
        self.changelog(V, "2026.12")
        self.assertIn("no reader test result", str(rg.check_results(self.root)))
        self.assertEqual(rg.check_results(self.root, into=V), [])
        self.assertTrue(rg.check_results(self.root, into="2026.12.2"))
        self.put(f"brain/eval/{V}.yaml", result())
        self.assertEqual(rg.check_results(self.root), [])

    def test_result_pr_adds_one_file_for_its_base(self):
        path = f"brain/eval/{V}.yaml"
        self.assertEqual(rg.check_pull(self.root, V, A, [("M", "START.md")]), [])
        self.put(path, result())
        self.assertEqual(rg.check_pull(self.root, V, A, [("A", path)]), [])
        self.assertIn("base commit", str(rg.check_pull(self.root, V, B, [("A", path)])))
        self.assertIn("nothing else", str(rg.check_pull(self.root, V, A, [("A", path), ("M", "START.md")])))
        self.assertIn("new test", str(rg.check_pull(self.root, V, A, [("M", "START.md")])))
        self.assertIn("never edited", str(rg.check_pull(self.root, V, A, [("M", path)])))
        notice = [("A", path), ("M", "views/corrections.md"), ("M", "docs/data/feed.json")]
        self.assertIn("nothing else", str(rg.check_pull(self.root, V, A, notice)))
        self.put(path, result(verdict="failed", exception=EXCEPTION))
        self.assertEqual(rg.check_pull(self.root, V, A, notice), [])
        (self.root / path).write_text("- a\n")
        self.assertIn("does not parse", str(rg.check_pull(self.root, V, A, [("A", path)])))


class GateInCi(Tree):
    """The same rules on a real merge commit, as GitHub checks it out."""

    def git(self, *args):
        env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
        return subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@localhost", *args],
                              env=env, check=True, capture_output=True, text=True).stdout.strip()

    def candidate(self, **extra):
        self.facts(fact())
        self.git("init", "-q", "-b", "main")
        self.git("add", "-A")
        self.git("commit", "-qm", "previous release")
        old = self.git("rev-parse", "HEAD")
        self.facts(fact(status="refuted"))
        row = pair(fact(), fact(status="refuted"))[0][0] | {"reason_en": "Why.", "reason_ru": "Почему."}
        self.changelog(V, "2026.12")
        self.put(f"brain/changes/{V}.yaml", doc(row, **{"from": old}, **extra))
        self.git("add", "-A")
        self.git("commit", "-qm", "candidate")
        return self.git("rev-parse", "HEAD")

    def merge(self, change, into=f"release/{V}", **extra):
        base = self.candidate(**extra)
        self.git("switch", "-qc", "pr")
        change(base)
        self.git("add", "-A")
        self.git("commit", "-qm", "pr")
        self.git("switch", "-q", "main")
        self.git("merge", "-q", "--no-ff", "-m", "merge", "pr")
        return rg.check(self.root, {"GITHUB_BASE_REF": into})

    def test_result_for_the_candidate_passes(self):
        self.assertEqual(self.merge(lambda base: self.put(f"brain/eval/{V}.yaml", result(candidate=base))), [])

    def test_result_for_another_commit_fails(self):
        self.assertIn("base commit", str(self.merge(lambda base: self.put(f"brain/eval/{V}.yaml", result()))))

    def test_result_with_an_edit_fails(self):
        def change(base):
            self.put(f"brain/eval/{V}.yaml", result(candidate=base))
            self.put("extra.yaml", {"a": 1})
        self.assertIn("nothing else", str(self.merge(change)))

    def test_ordinary_pr_to_main_is_not_blocked(self):
        self.assertEqual(rg.check(self.root, {"GITHUB_BASE_REF": "main"}), [])

    def test_incomplete_list_fails_on_the_release_branch(self):
        def change(_):
            self.facts(fact(status="refuted"), fact("e.new", "Unlisted."))
        self.assertIn("e.new: changed, not listed", str(self.merge(change)))

    def test_exception_changes_the_generated_notice_with_it(self):
        def change(base):
            self.put(f"brain/eval/{V}.yaml", result(candidate=base, verdict="failed", exception=EXCEPTION))
            p = self.root / "docs/data/feed.json"
            p.parent.mkdir(parents=True)
            p.write_text(rd.data_files(self.root)["docs/data/feed.json"], encoding="utf-8")
        self.assertEqual(self.merge(change, scope="corrections"), [])

    def test_into_main_the_candidate_must_be_real(self):
        self.assertEqual(self.merge(lambda base: self.put(f"brain/eval/{V}.yaml", result(candidate=base)), into="main"), [])

    def test_into_main_an_invented_candidate_fails(self):
        self.assertIn("not available", str(self.merge(lambda _: self.put(f"brain/eval/{V}.yaml", result()), into="main")))

    def merge_back(self, closed, clean):
        """The release goes into main, where the listed fact was changed after the test."""
        def change(base):
            self.put(f"brain/eval/{V}.yaml", result(candidate=base))
            self.facts(closed)
            if clean:
                ids = clean if isinstance(clean, tuple) else ()
                self.put(f"brain/changes/{V}.yaml", rd.redact(rd.load(self.root)[V], rd.tree_facts(self.root), {}, ids))
        return self.merge(change, into="main") + rd.check(self.root)[0]

    def test_into_main_a_fact_closed_after_the_test(self):
        self.assertIn("run python3", str(self.merge_back(fact(status="refuted", external="no"), False)))

    def test_into_main_the_cleaned_list_passes(self):
        self.assertEqual(self.merge_back(fact(status="refuted", external="no"), True), [])

    def test_into_main_a_list_without_a_removed_fact_passes(self):
        self.assertEqual(self.merge_back(fact("e.other"), True), [])

    def test_into_main_a_wording_cleaned_by_hand_passes(self):
        self.assertEqual(self.merge_back(fact(say="Redacted.", status="refuted"), ("e.one",)), [])
        out = "".join(rd.data_files(self.root).values())
        self.assertNotIn("Old.", out)
        self.assertIn("Redacted.", out)

    def test_into_main_an_edited_list_fails(self):
        def change(base):
            self.put(f"brain/eval/{V}.yaml", result(candidate=base))
            d = rd.load(self.root)[V]
            d["entries"][0]["reason_en"] = "Other."
            self.put(f"brain/changes/{V}.yaml", d)
        self.assertIn("e.one: edited", str(self.merge(change, into="main")))

    def test_publishing_needs_a_valid_result(self):
        out = self.root / "written"
        for n, bad in enumerate((dict(verdict="failed"), dict(verdict="x", counts={}), dict(candidate=f"--output={out}"))):
            with self.subTest(bad=bad):
                if n:
                    self.setUp()
                self.merge(lambda base: self.put(f"brain/eval/{V}.yaml", result(**{"candidate": base} | bad)))
                self.assertTrue(rg.check_head(self.root, V, "HEAD"))
                self.assertFalse(out.exists())

    def test_publishing_with_an_exception_checks_the_generated_files(self):
        self.merge(lambda base: self.put(f"brain/eval/{V}.yaml", result(candidate=base, verdict="failed", exception=EXCEPTION)), scope="corrections")
        errs = rg.check_head(self.root, V, "HEAD", built=lambda _: ["stale"])
        self.assertIn("stale", errs)
        self.assertIn("feed.json", str(errs))

    def test_commit_to_publish(self):
        self.merge(lambda base: self.put(f"brain/eval/{V}.yaml", result(candidate=base)))
        self.assertEqual(rg.check_head(self.root, V, "HEAD"), [])
        self.put("late.yaml", {"a": 1})  # pushed directly, no CI
        self.git("add", "-A")
        self.git("commit", "-qm", "late")
        self.assertIn("late.yaml", str(rg.check_head(self.root, V, "HEAD")))
        self.assertIn("check out", str(rg.check_head(self.root, V, "HEAD~1")))
        self.put("late.yaml", {"a": 2})
        self.assertIn("clean working tree", str(rg.check_head(self.root, V, "HEAD")))

    def test_bad_release_branch_name(self):
        self.assertIn("expected release/", str(rg.check(self.root, {"GITHUB_BASE_REF": "release/next"})))


class Verify(Tree):
    def test_list_against_git_and_tree(self):
        git = lambda *a: GateInCi.git(self, *a)
        self.put("brain/facts/e.yaml", {"entity": "e", "visibility": "public", "facts": [fact(), fact("e.two", "Two.")]})
        git("init", "-q", "-b", "main"), git("add", "-A"), git("commit", "-qm", "old")
        old = git("rev-parse", "HEAD")
        now = [fact(say="New."), fact("e.two", "Two.", checked="2026-02-02")]
        self.put("brain/facts/e.yaml", {"entity": "e", "visibility": "public", "facts": now})
        rows, counted, _ = rd.compare({"e.one": fact(), "e.two": fact("e.two", "Two.")}, {f["id"]: f for f in now}, {})
        with fv.Repo(self.root, old) as repo:
            self.put(f"brain/changes/{V}.yaml", doc(*rows, counted=counted, **{"from": old}))
            self.assertEqual(rd.verify(repo, self.root, V), [])
            self.assertIn("e.two: differs", str(rd.verify(repo, self.root, V, only_listed=True)))
            for forged in ({"old_en": "Invented."}, {"external": "caveat"}, {"source": "z.md:1"}):
                self.put(f"brain/changes/{V}.yaml", doc(rows[0] | forged, counted=counted, **{"from": old}))
                self.assertIn("differs", str(rd.verify(repo, self.root, V)), forged)
            self.put(f"brain/changes/{V}.yaml", doc(counted=counted, **{"from": old}))
            self.assertIn("e.one: changed, not listed", str(rd.verify(repo, self.root, V)))
            self.put(f"brain/changes/{V}.yaml", doc(rows[0] | {"key": "x"}, counted=counted, **{"from": old}))
            self.assertIn("differs from what the facts give", str(rd.verify(repo, self.root, V)))


class ThisRepository(unittest.TestCase):
    def test_citation_names_the_latest_release(self):
        latest = max(yaml.safe_load((ROOT / "changelog.yaml").read_text()), key=lambda r: rd.order_key(r["version"]))
        cff = yaml.safe_load((ROOT / "CITATION.cff").read_text())
        self.assertEqual((cff["version"], str(cff["date-released"])), (str(latest["version"]), str(latest["date"])))

    def test_lists_and_results_are_valid(self):
        self.assertEqual((rd.check(ROOT)[0], rg.check_results(ROOT, os.environ.get("GITHUB_BASE_REF", "").removeprefix("release/"))), ([], []))


if __name__ == "__main__":
    unittest.main()
