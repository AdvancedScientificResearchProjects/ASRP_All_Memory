"""ADR-0014 step 5: comparison logic of tools/vnext_harness.py (the stand itself is local, not in CI)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import vnext_harness as h


def res(rc=0, out="x", files=None):
    return {"rc": rc, "out": out, "files": files or {}}


class Compare(unittest.TestCase):
    def test_identical(self):
        self.assertEqual(h.compare({"a": res()}, {"a": res()}), [("a", "identical")])

    def test_exit_code(self):
        self.assertIn("exit code 0 vs 1", h.compare({"a": res()}, {"a": res(rc=1)})[0][1])

    def test_stdout_first_line(self):
        r = h.compare({"a": res(out="1\n2\n3")}, {"a": res(out="1\n2\nX")})[0][1]
        self.assertIn("line 3", r)

    def test_files_first_differing(self):
        r = h.compare({"a": res(files={"b": "1", "c": "2"})}, {"a": res(files={"b": "1", "c": "9", "d": "1"})})[0][1]
        self.assertIn("2 file(s)", r)
        self.assertIn("first: c", r)

    def test_missing_consumer(self):
        self.assertEqual(h.compare({"a": res()}, {})[0][1], "not run on the emitted tree")


class Helpers(unittest.TestCase):
    def test_delta(self):
        self.assertEqual(h.delta({"a": "1", "b": "2", "c": "3"}, {"a": "1", "b": "9", "d": "4"}), {"b": "9", "d": "4", "c": None})

    def test_not_exercised_when_v2_side_fails(self):
        r = h.compare({"a": res(rc=1)}, {"a": res(rc=1)})[0][1]
        self.assertEqual(r, "identical (NOT EXERCISED: v2 exit 1)")

    def test_not_exercised_when_no_input(self):
        r = h.compare({"coverage": res(out="files=0 dirs=0")}, {"coverage": res(out="files=0 dirs=0")})[0][1]
        self.assertIn("NOT EXERCISED", r)

    def test_unittest_names_environment_errors(self):
        u = res(rc=1, out="ERROR: setUpClass (x.T)\nRan 3 tests")
        r = h.compare({"unittest": u}, {"unittest": dict(u)})[0][1]
        self.assertIn("failing on both sides: ['ERROR: setUpClass (x.T)']", r)

    def test_mask_timing(self):
        self.assertEqual(h.mask("Ran 8 tests in 0.562s"), "Ran 8 tests in <T>s")

    def test_failing_test_sets(self):
        r = h.compare({"u": res(out="FAIL: a\nFAIL: b")}, {"u": res(out="FAIL: a\nERROR: c")})[0][1]
        self.assertIn("only v2: ['FAIL: b']", r)
        self.assertIn("only emit: ['ERROR: c']", r)

    def test_mask(self):
        self.assertEqual(h.mask("see /t/x/a.py", Path("/t/x")), "see <ROOT>/a.py")

    def test_unittest_summary_drops_timing(self):
        t = "..\nFAIL: test_a (m.T)\nRan 5 tests in 1.234s\n\nFAILED (failures=1)"
        self.assertEqual(h.unittest_summary(t), "FAIL: test_a (m.T)\nRan 5 tests\nFAILED (failures=1)")

    def test_snapshot_keeps_facts_skips_git(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            for p in ("brain/facts/a.yaml", ".git/x", "pages/p.md"):
                (d / p).parent.mkdir(parents=True, exist_ok=True)
                (d / p).write_text("t")
            self.assertEqual(sorted(h.snapshot(d)), ["brain/facts/a.yaml", "pages/p.md"])


if __name__ == "__main__":
    unittest.main()
