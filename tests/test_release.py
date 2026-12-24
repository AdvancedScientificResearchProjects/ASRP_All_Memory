"""tools/release.py: list of hashes and the refusals before a draft (ADR-0020 D6–D8). No network."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import release as R

V = "2026.12.1"
ENV = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "info@asrp.tech",
       "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "info@asrp.tech"}


def git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


class Repo(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.dir = Path(d.name)
        self.root = self.dir / "r"
        self.root.mkdir()
        git(self.root, "init", "-q", "-b", "main")
        self.put("a.txt", "one\n")
        self.put("dir/имя файла.md", "two\n")
        self.put("changelog.yaml", yaml.safe_dump([{"version": V}]))
        self.put("CITATION.cff", f'version: "{V}"\n')
        self.put("brain/facts/e.yaml", yaml.safe_dump({"visibility": "public", "facts": [{"id": "e.a"}, {"id": "e.b"}]}))
        self.first = self.commit()

    def put(self, path, text):
        p = self.root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def commit(self):
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", "x")
        return git(self.root, "rev-parse", "HEAD")

    def result(self, **kw):
        self.put(f"brain/eval/{V}.yaml", yaml.safe_dump({"candidate": self.first, "verdict": "passed", "counts": {"total": 30}, "question_set": "0" * 64, **kw}))
        return self.commit()


class Sums(Repo):
    def test_shasum_accepts_the_list_and_sees_a_change(self):
        text = R.sums_text(R.blob_hashes(self.root, R.tracked(self.root, self.first)))
        (self.dir / "SHA256SUMS").write_text(text)
        self.assertEqual(len(R.parse_sums(text)), 5)
        tool = ["shasum", "-a", "256"] if shutil.which("shasum") else ["sha256sum"]
        check = lambda: subprocess.run([*tool, "-c", str(self.dir / "SHA256SUMS")], cwd=self.root, capture_output=True).returncode
        self.assertEqual(check(), 0)
        self.put("a.txt", "changed\n")
        self.assertNotEqual(check(), 0)

    def test_compare(self):
        self.assertEqual(R.compare({"a": "1"}, {"a": "1"}), [])
        self.assertEqual(len(R.compare({"a": "1", "b": "2"}, {"a": "9", "c": "3"})), 3)

    def test_link_and_malformed_list_refused(self):
        (self.root / "link").symlink_to("a.txt")
        with self.assertRaises(R.Refused):
            R.tracked(self.root, self.commit())
        for bad in ("abc  a\n", "0" * 64 + "  a\n" + "0" * 64 + "  a\n"):
            with self.assertRaises(R.Refused):
                R.parse_sums(bad)

    def test_submodule_is_left_to_the_commit(self):
        git(self.root, "update-index", "--add", "--cacheinfo", f"160000,{self.first},sources/x")
        git(self.root, "commit", "-qm", "x")
        self.assertNotIn("sources/x", dict(R.tracked(self.root, "HEAD")))


class Refusals(Repo):
    def refused(self, what, f, *a):
        with self.assertRaises(R.Refused) as c:
            f(*a)
        self.assertIn(what, str(c.exception))

    def check(self, commit):
        return R.check_result(self.root, self.root, V, commit)

    def test_result_for_this_candidate_only(self):
        self.refused("missing", self.check, self.first)
        self.assertEqual(self.check(self.result())["verdict"], "passed")
        self.put("a.txt", "after the test\n")
        self.refused("changed after the reader test", self.check, self.commit())

    def test_failed_test_needs_an_exception(self):
        self.refused("failed", self.check, self.result(verdict="failed"))
        self.assertTrue(self.check(self.result(verdict="failed", exception={"reason": "x"})))

    def test_foreign_candidate(self):
        self.refused("not part of this release", self.check, self.result(candidate="1" * 40))

    def test_version_named_everywhere(self):
        R.check_version(self.root, V)
        self.put("CITATION.cff", 'version: "2026.12"\n')
        self.refused("CITATION.cff names 2026.12", R.check_version, self.root, V)

    def test_no_closed_module_no_release(self):
        self.refused("closed module", R.closed_module, self.root, self.dir / "t", self.first)

    def test_unpushed_commit_and_bad_version(self):
        self.refused("not pushed", R.prepare, V, self.dir / "out", self.first, self.root)
        self.refused("YYYY.MM.N", R.prepare, "2026.12", self.dir / "out", self.first, self.root)

    def test_changed_after_prepare(self):
        out = self.dir / "out"
        out.mkdir()
        (out / "RELEASE.json").write_text(json.dumps({"version": V}))
        (out / "fact-versions.jsonl").write_text("{}\n")
        (out / "SHA256SUMS").write_text(R.sums_text({n: R.file_hash(out / n) for n in R.ATTACHED[1:]}))
        self.assertEqual(R.ready_to_upload(V, out)["version"], V)
        (out / "fact-versions.jsonl").write_text("{} \n")
        self.refused("changed after prepare", R.ready_to_upload, V, out)


class Texts(Repo):
    def test_disappeared_ids_only_in_the_owner_summary(self):
        self.put("brain/facts/e.yaml", yaml.safe_dump({"visibility": "public", "facts": [{"id": "e.a"}]}))
        gone = R.gone_ids(self.root, self.root, self.first)
        self.assertEqual(gone, ["e.b"])
        doc = {"entries": [{"id": "e.a", "class": "refuted", "new_en": "Not so.", "new_ru": "Не так."}]}
        res = {"verdict": "passed", "counts": {"total": 30}, "candidate": "c", "question_set": "q"}
        self.assertIn("e.b", R.owner_summary(V, "c", doc, res, gone, self.root))
        public = R.notes(V, "c", doc, res) + json.dumps(R.release_json(V, "c", "t", None, res, {}))
        self.assertIn("Not so.", public)
        self.assertNotIn("e.b", public)


if __name__ == "__main__":
    unittest.main()
