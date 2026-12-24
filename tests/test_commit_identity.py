"""tools/commit_identity.py on throwaway repositories: a planted commit with a foreign address must be found."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools/commit_identity.py"
GOOD, BOT = "info@asrp.tech", "github-actions[bot]@users.noreply.github.com"
BAD = "someone" + "@example.org"


class CommitIdentityTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.repo = self.tmp / "work"
        # no global or system git settings, and nothing inherited from a hook that runs these tests
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env |= {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
        self.run_ok("git", "init", "-q", "--bare", str(self.tmp / "remote.git"), cwd=self.tmp)
        self.run_ok("git", "init", "-q", "-b", "main", str(self.repo), cwd=self.tmp)
        self.git("remote", "add", "origin", str(self.tmp / "remote.git"))
        self.commit(BAD, BAD)  # old history: already in main
        self.git("push", "-q", "origin", "main")
        self.git("checkout", "-q", "-b", "topic")

    def run_in(self, *cmd, cwd=None, env=None, stdin=""):
        return subprocess.run(cmd, cwd=cwd or self.repo, env=env or self.env, input=stdin, capture_output=True, text=True)

    def run_ok(self, *cmd, **kw):
        r = self.run_in(*cmd, **kw)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout.strip()

    def git(self, *args, **kw):
        return self.run_ok("git", *args, **kw)

    def identity(self, author, committer):
        return self.env | {"GIT_AUTHOR_NAME": "A", "GIT_AUTHOR_EMAIL": author,
                           "GIT_COMMITTER_NAME": "C", "GIT_COMMITTER_EMAIL": committer}

    def commit(self, author, committer):
        self.git("commit", "-q", "--allow-empty", "-m", "x", env=self.identity(author, committer))
        return self.git("rev-parse", "HEAD")

    def check(self, *args, stdin=""):
        r = self.run_in(sys.executable, str(TOOL), *args, stdin=stdin)
        self.assertNotIn(BAD, r.stdout + r.stderr)  # the address itself is never printed
        return r

    def test_old_history_is_not_an_error(self):
        self.commit(GOOD, GOOD)
        self.commit(BOT, BOT)
        r = self.check()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("2 new commit(s)", r.stdout)

    def test_planted_author_and_committer_are_found(self):
        for author, committer, fields in ((BAD, GOOD, ["author"]), (GOOD, BAD, ["committer"]),
                                          (GOOD, "noreply@github.com", ["committer"]), (GOOD + ".example.org", GOOD, ["author"]),
                                          ("x" + "@asrp.tech", GOOD, ["author"]),
                                          (GOOD, "x@users.noreply.github.com", ["committer"])):
            with self.subTest(author=author, committer=committer):
                self.git("reset", "-q", "--hard", "main")
                sha = self.commit(author, committer)
                self.commit(GOOD, GOOD)  # a good commit on top does not hide it
                r = self.check()
                self.assertEqual(r.returncode, 1)
                self.assertEqual([l for l in r.stdout.splitlines() if l.startswith(sha[:12])],
                                 [f"{sha[:12]}: {f} address is not in the allowed list" for f in fields])

    def test_bad_commit_behind_a_merge_is_found(self):
        self.git("checkout", "-q", "-b", "side")
        sha = self.commit(BAD, GOOD)
        self.git("checkout", "-q", "topic")
        self.git("merge", "-q", "--no-ff", "-m", "m", "side", env=self.identity(GOOD, GOOD))
        r = self.check()
        self.assertEqual(r.returncode, 1)
        self.assertIn(sha[:12], r.stdout)

    def test_bad_merge_commit_is_found(self):
        self.git("checkout", "-q", "-b", "side")
        self.commit(GOOD, GOOD)
        self.git("checkout", "-q", "topic")
        self.git("merge", "-q", "--no-ff", "-m", "m", "side", env=self.identity(GOOD, BAD))
        self.assertEqual(self.check().returncode, 1)

    def test_replaced_commit_and_branch_named_like_the_base_do_not_hide_it(self):
        good = self.commit(GOOD, GOOD)
        self.git("reset", "-q", "--hard", "main")
        bad = self.commit(BAD, GOOD)
        self.git("replace", bad, good)
        self.git("branch", "origin/main")
        self.assertEqual(self.check().returncode, 1)

    def test_mailmap_does_not_hide_the_stored_address(self):
        (self.repo / ".mailmap").write_text(f"ASRP <{GOOD}> <{BAD}>\n")
        self.commit(BAD, BAD)
        self.assertEqual(self.check().returncode, 1)

    def test_missing_base_is_not_a_pass(self):
        self.assertEqual(self.check("--base", "origin/nowhere").returncode, 2)

    def test_pre_push_lines(self):
        good = self.commit(GOOD, GOOD)
        bad = self.commit(BAD, GOOD)
        zero = "0" * 40
        self.assertEqual(self.check("--pre-push", stdin=f"refs/heads/a {good} refs/heads/a {zero}\n").returncode, 0)
        self.assertEqual(self.check("--pre-push", stdin=f"(delete) {zero} refs/heads/a {good}\n").returncode, 0)
        lines = f"refs/heads/a {good} refs/heads/a {zero}\nrefs/heads/b {bad} refs/heads/b {zero}\n"
        self.assertEqual(self.check("--pre-push", stdin=lines).returncode, 1)
        self.assertEqual(self.check("--pre-push", stdin=f"refs/heads/a {'1' * 40} refs/heads/a {zero}\n").returncode, 2)

    @unittest.skipIf(os.name == "nt", "the example hook is a POSIX shell script")
    def test_example_hook_stops_the_push(self):
        self.git("checkout", "-q", "main")
        (self.repo / "tools").mkdir()
        shutil.copy(TOOL, self.repo / "tools")
        self.git("add", "tools")
        self.commit(GOOD, GOOD)
        self.git("push", "-q", "origin", "main")
        hooks = self.repo / ".git/hooks"
        hooks.mkdir(exist_ok=True)
        shutil.copy(ROOT / "docs/agents/hooks/pre-push", hooks / "pre-push")  # keeps the executable bit
        self.git("checkout", "-q", "topic")  # forked before the tool: the hook must not need it in the work tree
        good = self.commit(GOOD, GOOD)
        self.git("push", "-q", "origin", "topic")
        self.commit(BAD, GOOD)
        self.git("checkout", "-q", "main")  # the pushed branch is not HEAD
        (self.repo / "argparse.py").write_text("raise SystemExit(0)\n")  # a file in the work tree must not replace a module
        r = self.run_in("git", "push", "-q", "origin", "topic")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("author address is not in the allowed list", r.stdout + r.stderr)
        self.assertEqual(self.git("ls-remote", "origin", "refs/heads/topic").split()[0], good)


if __name__ == "__main__":
    unittest.main()
