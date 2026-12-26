"""tools/release.py: list of hashes and the refusals before a draft (ADR-0020 D6–D8). No network."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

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
        self.put("changelog.yaml", yaml.safe_dump([{"version": V}, {"version": "2026.12"}]))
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

    def test_notice_files_only_with_an_exception(self):
        for kw, ok in (({"verdict": "failed", "exception": {"reason": "x"}}, True), ({}, False)):
            self.first = git(self.root, "rev-parse", "HEAD")
            self.put("docs/data/feed.json", json.dumps(kw))
            commit = self.result(**kw)
            if ok:
                self.check(commit)
            else:
                self.refused("changed after the reader test", self.check, commit)

    def test_foreign_candidate(self):
        self.refused("not part of this release", self.check, self.result(candidate="1" * 40))

    def test_version_named_everywhere(self):
        self.assertEqual(R.check_version(self.root, V), "2026.12")
        self.put("CITATION.cff", 'version: "2026.12"\n')
        self.refused("CITATION.cff names 2026.12", R.check_version, self.root, V)

    def test_no_closed_module_no_release(self):
        self.refused("closed module", R.closed_module, self.root, self.root, self.first)

    def test_bad_version_and_full_folder(self):
        self.refused("YYYY.MM.N", R.prepare, "2026.12", self.dir / "out", self.root)
        self.refused("YYYY.MM.N", R.draft, "2026.12", self.dir / "out", self.root)
        self.refused("not an empty folder", R.prepare, V, self.root, self.root)

    def test_list_starts_at_the_previous_release(self):
        first = R.FIRST_COMMIT["2026.12"]
        ok = {"previous": "2026.12", "from": first}
        self.assertEqual(R.check_start(ok, "2026.12", None), {"version": "2026.12", "tag": None, "commit": first})
        self.assertEqual(R.check_start({"previous": V, "from": "2" * 40}, V, "2" * 40)["tag"], "memory-" + V)
        for doc, prev, tag in (({**ok, "from": self.first}, "2026.12", None), ({**ok, "previous": "2026.11"}, "2026.12", None), (None, "2026.12", None),
                               ({"previous": V, "from": "3" * 40}, V, "2" * 40)):
            self.refused("must start at release", R.check_start, doc, prev, tag)
        self.refused("has no tag", R.check_start, {"previous": V, "from": "2" * 40}, V, None)


    def test_newest_release_is_the_previous_one(self):
        R.check_newest([], "2026.12")
        R.check_newest(["memory-2026.12.9", "memory-2026.12.10", "memory-x"], "2026.12.10")
        self.refused("newest release is memory-2026.12.10", R.check_newest, ["memory-2026.12.9", "memory-2026.12.10"], "2026.12.9")

    def test_origin(self):
        for url, ok in ((f"https://github.com/{R.REPO}.git", True), ("git@" + f"github.com:{R.REPO}.git", True), (f"https://github.com/{R.REPO}_x", False),
                        (f"https://example.org/github.com/{R.REPO}", False)):
            git(self.root, "config", "remote.origin.url", url)
            if ok:
                R.check_origin(self.root)
            else:
                self.refused("is not", R.check_origin, self.root)


class Build(Repo):
    """The clean copy, and what a refusal leaves behind."""

    def setUp(self):
        super().setUp()
        git(self.dir, "init", "-q", "--bare", "origin.git")
        git(self.root, "remote", "add", "origin", str(self.dir / "origin.git"))
        git(self.root, "push", "-q", "origin", f"main:refs/heads/release/{V}", "main")

    def test_only_what_is_on_github(self):
        git(self.root, "tag", "memory-2026.11.1")
        git(self.root, "branch", "release/2026.11.9")
        git(self.root, "update-ref", "refs/remotes/origin/release/2026.11.8", self.first)
        self.put("a.txt", "local\n")
        self.commit()
        tree = R.clean_copy(self.root, self.dir)
        self.assertEqual(git(tree, "for-each-ref", "--format=%(refname)").split(), ["refs/remotes/origin/main", f"refs/remotes/origin/release/{V}"])
        self.assertEqual(R.commit_of(tree, f"refs/remotes/origin/release/{V}"), self.first)

    def test_no_branch(self):
        with self.assertRaisesRegex(R.Refused, "no branch release/2026.12.2"):
            R.prepare("2026.12.2", self.dir / "out", self.root)

    def test_existing_tag(self):
        git(self.root, "push", "-q", "origin", f"main:refs/tags/memory-{V}")
        with self.assertRaisesRegex(R.Refused, "exists already"):
            R.prepare(V, self.dir / "out", self.root)

    def test_a_refusal_leaves_no_files(self):
        def build(version, out, repo):
            (out / "NOTES.md").write_text("x")
            raise R.Refused("late check")
        with mock.patch.object(R, "build", build), self.assertRaises(R.Refused):
            R.prepare(V, self.dir / "out", self.root)
        self.assertFalse((self.dir / "out").exists())

    def test_draft_uploads_only_a_fresh_build_that_the_owner_read(self):
        def build(version, out, repo):
            for n in (*R.UPLOADED, "OWNER-SUMMARY.md"):
                (out / n).write_text(n)
            return {"commit": self.first}
        calls = []
        gone = mock.Mock(returncode=1)
        with mock.patch.object(R, "build", build), mock.patch.object(R, "run", lambda c, cwd=None: calls.append([str(x) for x in c]) or ""), \
                mock.patch.object(R.subprocess, "run", return_value=gone):
            out = self.dir / "out"
            R.prepare(V, out, self.root)
            (out / "NOTES.md").write_text((out / "OWNER-SUMMARY.md").read_text())
            with self.assertRaisesRegex(R.Refused, "NOTES.md"):
                R.draft(V, out, self.root)
            self.assertEqual(calls, [])
            (out / "NOTES.md").write_text("NOTES.md")
            R.draft(V, out, self.root)
            gone.returncode = 0
            with self.assertRaisesRegex(R.Refused, "draft"):
                R.draft(V, out, self.root)
        self.assertEqual(len(calls), 1)
        self.assertIn("--draft", calls[0])
        self.assertFalse(any("OWNER" in x or str(out) in x for x in calls[0]))


class Verify(Repo):
    """`verify` on an invented published release; only the answers of `gh` and the address of the clone are replaced."""

    def setUp(self):
        super().setUp()
        self.assets = self.dir / "assets"
        self.assets.mkdir()
        (self.assets / "fact-versions.jsonl").write_text("{}\n")
        git(self.root, "tag", R.tag_of(V))

    def verify(self, head=None, **meta):
        head = head or git(self.root, "rev-parse", R.tag_of(V) + "^{commit}")
        doc = {"commit": head, "tag": R.tag_of(V), "version": V, "tree": git(self.root, "rev-parse", head + "^{tree}"), **meta}
        (self.assets / "RELEASE.json").write_text(json.dumps(doc))
        sums = R.blob_hashes(self.root, R.tracked(self.root, head)) | {n: R.file_hash(self.assets / n) for n in R.ATTACHED[1:]}
        (self.assets / "SHA256SUMS").write_text(R.sums_text(sums))
        real = R.run

        def run(cmd, cwd=None):
            if cmd[:3] == ["gh", "release", "view"]:
                return json.dumps({"isDraft": False, "isImmutable": True, "publishedAt": "x", "assets": [{"name": n} for n in R.ATTACHED]})
            if cmd[:3] == ["gh", "release", "download"]:
                for n in R.ATTACHED:
                    shutil.copyfile(self.assets / n, Path(cmd[-1]) / n)
            if cmd[0] == "gh":
                return ""
            return real([self.root.as_uri() if a == f"{R.GH}.git" else a for a in cmd], cwd)

        with mock.patch.object(R, "run", run), mock.patch("builtins.print"):
            return R.verify(V)

    def test_good_and_wrong_tree(self):
        self.assertEqual(self.verify(), [])
        self.assertIn("RELEASE.json names another tree", self.verify(tree="0" * 40))

    def test_attached_file_does_not_hide_a_tracked_one(self):
        self.put("fact-versions.jsonl", "another content\n")
        self.commit()
        git(self.root, "tag", "-f", R.tag_of(V))
        self.assertTrue(any("fact-versions.jsonl" in b for b in self.verify()))

    def test_branch_with_the_name_of_the_tag(self):
        released = git(self.root, "rev-parse", "HEAD")
        git(self.root, "branch", R.tag_of(V))
        self.put("a.txt", "moved\n")
        self.commit()
        git(self.root, "tag", "-f", R.tag_of(V))                # the tag was moved, the branch still shows the right files
        self.assertTrue(any("also a branch" in b for b in self.verify(released)))


class Texts(Repo):
    def test_disappeared_ids_only_in_the_owner_summary(self):
        self.put("brain/facts/e.yaml", yaml.safe_dump({"visibility": "public", "facts": [{"id": "e.a"}]}))
        gone = R.gone_ids(self.root, self.root, self.first)
        self.assertEqual(gone, ["e.b"])
        doc = {"entries": [{"id": "e.a", "class": "refuted", "new_en": "Not so.", "new_ru": "Не так."}]}
        res = {"verdict": "passed", "counts": {"total": 30}, "candidate": "c", "question_set": "q"}
        self.assertIn("e.b", R.owner_summary(V, "c", doc, res, gone, self.root))
        with self.assertRaises(R.Refused):
            R.notes(V, "c", self.root)
        self.put(f"docs/data/changes/{V}.json", "{}")
        self.put("docs/data/feed.json", json.dumps({"items": [{"id": f"asrp-memory:{V}", "content_text": "Refuted: Not *so* (e.a)\n1 more."}]}))
        text = R.notes(V, "c", self.root)
        self.assertIn("- Refuted: Not \\*so\\* (e.a)\n- 1 more.", text)
        self.assertNotIn("e.b", text + json.dumps(R.release_json(V, "c", "t", None, res, {})))

    def long_notes(self, corrected, weakened):
        lines = ["Refuted: Not so. (e.a)", *(f"Value corrected: {'v' * 200} (e.v-{n})" for n in range(corrected)),
                 *(f"Weakened: {'w' * 200} (e.w-{n})" for n in range(weakened)), "Clarified: 250.", "Not listed here."]
        self.put(f"docs/data/changes/{V}.json", "{}")
        self.put("docs/data/feed.json", json.dumps({"items": [{"id": f"asrp-memory:{V}", "content_text": "\n".join(lines)}]}))
        return R.notes(V, "c", self.root)

    def test_long_notes_lose_only_the_last_weakened_entries_and_say_so(self):
        text = self.long_notes(300, 700)
        shown = text.count("- Weakened: ")
        self.assertLess(len(text), 125_000)
        self.assertTrue(0 < shown < 700)
        self.assertEqual(text.count("- Value corrected: "), 300)
        self.assertIn(f"(e.w-{shown - 1})\n- Not shown here for length: {700 - shown} more weakened entries.", text)
        for kept in ("- Refuted: Not so. (e.a)", "- Clarified: 250.", "- Not listed here."):
            self.assertIn(kept, text)

    def test_all_weakened_entries_can_go(self):
        lines = ["- Refuted: a. (e.a)", "- Value corrected: b. (e.b)", "- Weakened: c. (e.c)", "- Weakened: d. (e.d)", "- Clarified: 1."]
        cut = R.shorten(lines, sum(len(line) + 1 for line in lines if "Weakened" not in line))
        self.assertEqual([*cut[:2], cut[3]], [*lines[:2], lines[4]])
        self.assertIn("2 more weakened entries", cut[2])

    def test_corrected_entries_are_never_dropped(self):
        with self.assertRaisesRegex(R.Refused, "refuted and corrected"):
            self.long_notes(700, 10)

    def test_short_notes_stay_whole(self):
        self.assertNotIn("Not shown here", self.long_notes(3, 3))


if __name__ == "__main__":
    unittest.main()
