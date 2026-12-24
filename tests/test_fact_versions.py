"""ADR-0019 D1: versions of facts from git, and the question "what did memory say on day X"."""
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
from evolution import known  # noqa: E402


def fact(say="One.", **extra):
    return {"id": "e.one", "claim": "Raw " + say, "status": "stated", "external": "ok", "say_en": say, "say_ru": say,
            "source": "x.md:1", "checked": "2026-01-01"} | extra


class Clone(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q", "-b", "main")
        self.first = self.commit(1, fact())
        self.repo = fv.Repo(self.root, self.first)
        self.addCleanup(self.repo.__exit__, None, None, None)

    def git(self, *args, day=1):
        when = f"2026-01-{day:02}T23:30:00-02:00"  # 01:30 UTC of the next day
        env = {**os.environ, "GIT_AUTHOR_DATE": when, "GIT_COMMITTER_DATE": when, "GIT_CONFIG_GLOBAL": os.devnull,
               "GIT_CONFIG_SYSTEM": os.devnull}
        return subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@localhost", *args],
                              env=env, check=True, capture_output=True, text=True).stdout.strip()

    def commit(self, day, *facts, visibility="public"):
        path = self.root / "brain/facts/e.yaml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(yaml.safe_dump({"entity": "e", "visibility": visibility, "facts": list(facts)}, sort_keys=False))
        self.git("add", "-A", day=day)
        self.git("commit", "-q", "--allow-empty", "-m", "x", day=day)
        return self.git("rev-parse", "HEAD")

    def rows(self):
        return fv.export(self.repo, "main")


class Versions(Clone):
    def test_only_listed_fields_make_a_version(self):
        self.commit(2, fact(checked="2026-01-02"))
        last = self.commit(3, fact("Two."))
        rows = self.rows()
        self.assertEqual([r["recorded"] for r in rows], ["2026-01-02T01:30:00Z", "2026-01-04T01:30:00Z"])
        self.assertEqual((rows[1]["commit"], rows[1]["changed"]), (last, ["claim", "say_en", "say_ru"]))
        self.assertNotIn("Two.", str(rows))
        line = (self.root / rows[1]["path"]).read_text().splitlines()[rows[1]["line"] - 1]
        self.assertIn("id: e.one", line)

    def test_removed_and_back(self):
        self.commit(2)
        self.commit(3, fact())
        self.assertEqual([r["state"] for r in self.rows()], ["present", "absent", "present"])

    def test_facts_no_longer_public_are_left_out(self):
        self.commit(2, fact(), visibility="internal")
        self.assertEqual(self.rows(), [])

    def test_merge_time_counts_not_the_branch_commit(self):
        self.git("switch", "-qc", "work")
        self.commit(2, fact("Two."))
        self.git("switch", "-q", "main")
        self.git("merge", "-q", "--no-ff", "-m", "merge", "work", day=5)
        self.assertEqual(self.rows()[-1]["recorded"][:10], "2026-01-06")

    def test_a_release_branch_gives_the_earlier_time(self):
        self.git("switch", "-qc", "release/1")
        released = self.commit(2, fact("Two."))
        self.git("switch", "-q", "main")
        self.git("merge", "-q", "--no-ff", "-m", "merge", "release/1", day=5)
        self.assertEqual(self.rows()[-1]["recorded"][:10], "2026-01-06")  # a local branch was never published
        self.git("update-ref", "refs/remotes/origin/release/1", released)
        self.assertEqual((self.rows()[-1]["recorded"][:10], self.rows()[-1]["commit"]), ("2026-01-03", released))

    def test_a_release_without_the_fact_does_not_backdate_its_removal(self):
        self.git("switch", "-qc", "release/1")
        self.git("update-ref", "refs/remotes/origin/release/1", self.commit(2))
        self.git("switch", "-q", "main")
        self.commit(4)
        self.commit(5, fact())
        self.assertEqual([r["recorded"][:10] for r in self.rows() if r["state"] == "absent"], ["2026-01-05"])

    def test_a_file_that_is_no_mapping_is_a_problem(self):
        (self.root / "brain/facts/e.yaml").write_text("- a\n")
        self.git("commit", "-qam", "x")
        with self.assertRaises(fv.Problem):
            self.rows()

    def test_missing_history_is_an_error(self):
        with self.assertRaises(fv.Problem):
            with fv.Repo(self.root, "0" * 40) as repo:
                fv.export(repo, "main")


class Known(Clone):
    EVENT = dict(id="1", claim="e.one", revision="v", event="reviewed", date="2026-01-05", recorded="2026-01-05", by="x",
                 source="s", link="https://example.org/x", external="ok", valid_from="2025-05-12")

    def test_then_and_now(self):
        self.commit(3, fact("Two."))
        got = known(self.repo, "main", [self.EVENT], "e.one", "2026-01-03", "2025-06-01")
        self.assertEqual((got["then"]["say_en"], got["then"]["life"]), ("One.", "unknown"))
        self.assertEqual((got["now"]["say_en"], got["now"]["life"]), ("Two.", "current"))
        self.assertEqual(got["now"]["period_on_record_since"], "2026-01-05")

    def test_no_record(self):
        self.assertEqual(known(self.repo, "main", [], "e.one", "2026-01-01")["then"], "no public record on that day")
        self.assertEqual(known(self.repo, "main", [], "e.none", "2026-01-09")["now"], "no public record")

    def test_old_wording_of_a_restricted_fact_is_not_repeated(self):
        self.commit(3, fact("Two.", external="no"))
        got = known(self.repo, "main", [], "e.one", "2026-01-03")
        self.assertNotIn("One.", str(got))
        self.assertTrue(got["now"]["say_en"].startswith("Not for outside use"))

    def test_closing_without_a_new_wording_counts(self):
        self.commit(3, fact(external="no"))
        got = known(self.repo, "main", [], "e.one", "2026-01-03")
        self.assertTrue(got["then"]["say_en"].startswith("Not for outside use"))

    def test_wording_closed_or_withdrawn_in_between_is_not_repeated(self):
        for step in ([fact(external="no")], []):
            with self.subTest(step=step):
                self.setUp()
                self.commit(3, *step)
                self.commit(4, fact("Two."))
                got = known(self.repo, "main", [], "e.one", "2026-01-03")
                self.assertNotIn("One.", str(got))
                self.assertIn("not repeated", got["then"]["wording"])

    def test_wrong_wording_about_someone_else_is_not_repeated(self):
        self.commit(3, fact("Two."))
        path = self.root / "brain/changes/2026.12.1.yaml"
        path.parent.mkdir(parents=True)
        path.write_text(yaml.safe_dump({"entries": [{"id": "e.one", "others": {"word": "not_verified"}}]}))
        self.assertNotIn("One.", str(known(self.repo, "main", [], "e.one", "2026-01-03")))

    def test_withheld_wording_is_not_repeated(self):
        self.commit(3, fact("Two."))
        path = self.root / "brain/changes/2026.12.1.yaml"
        path.parent.mkdir(parents=True)
        for mark in ("withheld", "redacted"):
            path.write_text(yaml.safe_dump({"entries": [{"id": "e.one", mark: True}]}))
            self.assertNotIn("One.", str(known(self.repo, "main", [], "e.one", "2026-01-03")), mark)

    def test_refuted_fact_carries_its_verdict(self):
        self.commit(3, fact("Two.", status="refuted"))
        got = known(self.repo, "main", [], "e.one", "2026-01-09")
        self.assertTrue(got["now"]["say_en"].startswith("Original claim refuted. Correction"))


if __name__ == "__main__":
    unittest.main()
