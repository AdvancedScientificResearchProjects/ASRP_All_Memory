import io
import re
import os
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check  # noqa: E402


class CiPlanTest(unittest.TestCase):
    ALL = ["tests", "page_drift", "conflicts_index"]

    def test_actions_runs_everything_for_schema(self):
        self.assertEqual(check.ci_plan(["--schema"], {"GITHUB_ACTIONS": "true"}), self.ALL)

    def test_local_default_runs_nothing(self):
        self.assertEqual(check.ci_plan(["--schema"], {}), [])

    def test_local_with_tests_flag_runs_tests_only(self):
        self.assertEqual(check.ci_plan(["--schema", "--with-tests"], {}), ["tests"])

    def test_recursion_guard_wins_over_actions_and_flag(self):
        env = {"GITHUB_ACTIONS": "true", "ASRP_CHECK_IN_PYTEST": "1"}
        self.assertEqual(check.ci_plan(["--schema", "--with-tests"], env), [])

    def test_guard_needs_value_1(self):
        self.assertEqual(check.ci_plan(["--schema"], {"GITHUB_ACTIONS": "true", "ASRP_CHECK_IN_PYTEST": "0"}), self.ALL)

    def test_other_modes_never_run_extras(self):
        self.assertEqual(check.ci_plan(["--cites"], {"GITHUB_ACTIONS": "true"}), [])
        self.assertEqual(check.ci_plan(["pages/company.md"], {"GITHUB_ACTIONS": "true"}), [])


class CiExtrasTest(unittest.TestCase):
    def run_extras(self, env, shallow=True, base_ok=False, tests_rc=0, conflicts_rc=0):
        calls = []

        def fake_run(cmd, env=None, timeout=None):
            calls.append(cmd)
            out = ""
            rc = 0
            if cmd[:3] == ["git", "rev-parse", "--is-shallow-repository"]:
                out = "true" if shallow else "false"
            elif cmd[:2] == ["git", "rev-parse"]:
                rc = 0 if base_ok else 1
            elif cmd[:2] == ["git", "fetch"]:
                rc = 1
            elif cmd[-1] == "--check":
                rc = conflicts_rc
            return mock.Mock(returncode=rc, stdout=out, stderr="")

        buf = io.StringIO()
        with mock.patch.object(check, "_run", fake_run), \
                mock.patch.object(check.subprocess, "run", return_value=mock.Mock(returncode=tests_rc)) as sp, \
                redirect_stdout(buf):
            errs = check.ci_extras(["--schema"], env)
        return errs, buf.getvalue(), calls, sp

    def test_shallow_without_history_skips_both_and_still_runs_tests(self):
        errs, out, _, sp = self.run_extras({"GITHUB_ACTIONS": "true", "GITHUB_BASE_REF": "main"})
        self.assertEqual(errs, [])
        self.assertIn("page_drift skipped: no base history (shallow checkout)", out)
        self.assertIn("conflicts_index skipped: no base history (shallow checkout)", out)
        self.assertEqual(sp.call_args.kwargs["env"]["ASRP_CHECK_IN_PYTEST"], "1")

    def test_the_full_suite_does_not_repeat_its_own_modules(self):
        _, _, _, sp = self.run_extras({"GITHUB_ACTIONS": "true"})
        self.assertEqual(sp.call_args.kwargs["env"][check.IN_SUITE], "1")
        for value, runs in (("1", 0), ("0", 1), (None, 1)):  # a plain `check.py --schema` runs them, and a failure counts
            env = {k: v for k, v in os.environ.items() if k != check.IN_SUITE} | ({check.IN_SUITE: value} if value else {})
            with mock.patch.dict(check.os.environ, env, clear=True), \
                    mock.patch.object(check.subprocess, "run", return_value=mock.Mock(returncode=1)) as sp:
                self.assertEqual(check.nested_tests("test_evolution.py"), runs)
                self.assertEqual(sp.call_count, runs)

    def test_nested_modules_belong_to_the_full_suite(self):
        src = (check.ROOT / "tools/check.py").read_text(encoding="utf-8")
        patterns = re.findall(r'nested_tests\("([^"]+)"\)', src)
        self.assertEqual(len(patterns), len(re.findall(r"(?<!def )nested_tests\((?!\))", src)))  # every call has a plain pattern
        self.assertTrue(patterns)
        for pat in patterns:
            self.assertTrue(list((check.ROOT / "tests").glob(pat)), pat)

    def test_push_event_has_its_own_page_drift_message(self):
        _, out, _, _ = self.run_extras({"GITHUB_ACTIONS": "true"})
        self.assertIn("page_drift skipped: no PR base (GITHUB_BASE_REF unset)", out)
        self.assertNotIn("page_drift skipped: no base history", out)
        self.assertIn("::group::unit tests", out)

    def test_test_timeout_is_an_error(self):
        with mock.patch.object(check.subprocess, "run", side_effect=check.subprocess.TimeoutExpired("x", 1)), \
                mock.patch.object(check, "_run", return_value=mock.Mock(returncode=0, stdout="false", stderr="")), \
                redirect_stdout(io.StringIO()):
            errs = check.ci_extras(["--schema", "--with-tests"], {})
        self.assertEqual(len(errs), 1)
        self.assertIn("timed out", errs[0])

    def test_failing_tests_are_an_error(self):
        errs, _, _, _ = self.run_extras({"GITHUB_ACTIONS": "true"}, tests_rc=1)
        self.assertEqual(len(errs), 1)

    def test_conflicts_index_failure_on_full_history_is_an_error(self):
        errs, out, _, _ = self.run_extras({"GITHUB_ACTIONS": "true"}, shallow=False, conflicts_rc=1)
        self.assertEqual(len(errs), 1)
        self.assertIn("conflicts_index --check: FAILED", out)

    def test_page_drift_runs_in_warning_mode_when_base_is_available(self):
        errs, out, calls, _ = self.run_extras({"GITHUB_ACTIONS": "true", "GITHUB_BASE_REF": "main"}, shallow=False, base_ok=True)
        self.assertEqual(errs, [])
        self.assertTrue(any(c[-2:] == ["tools/page_drift.py", "origin/main"] for c in calls))
        self.assertIn("warning mode", out)

    def test_nothing_runs_without_plan(self):
        errs, out, calls, sp = self.run_extras({})
        self.assertEqual((errs, out, calls), ([], "", []))
        sp.assert_not_called()


class MainTest(unittest.TestCase):
    def test_nested_modules_run_exactly_once(self):
        for argv, env, nested in ((["--schema"], {}, True), (["--schema", "--with-tests"], {}, False),
                                  (["--schema"], {"GITHUB_ACTIONS": "true"}, False),
                                  (["--schema"], {"GITHUB_ACTIONS": "true", "ASRP_CHECK_IN_PYTEST": "1"}, True)):
            with self.subTest(argv=argv, env=env), mock.patch.dict(os.environ, env, clear=True), \
                    mock.patch.object(check, "schema", return_value=0) as sc, mock.patch.object(check, "ci_extras", return_value=[]):
                check.main(argv)
                self.assertEqual(sc.call_args.kwargs, {"nested": nested})

    def main(self, argv, schema_rc=0, extras=()):
        with mock.patch.object(check, "schema", return_value=schema_rc), \
                mock.patch.object(check, "ci_extras", return_value=list(extras)), redirect_stdout(io.StringIO()):
            return check.main(argv)

    def test_exit_codes(self):
        self.assertEqual(self.main(["--schema"]), 0)
        self.assertEqual(self.main(["--schema"], schema_rc=1), 1)
        self.assertEqual(self.main(["--schema"], extras=["tests failed"]), 1)

    def test_unknown_flag_after_schema_is_rejected(self):
        err = io.StringIO()
        with mock.patch.object(check, "schema") as sc, mock.patch("sys.stderr", err):
            self.assertEqual(check.main(["--schema", "--with-test"]), 2)
        sc.assert_not_called()


if __name__ == "__main__":
    unittest.main()
