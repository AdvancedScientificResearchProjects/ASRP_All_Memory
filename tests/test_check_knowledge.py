import contextlib
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
try:
    import check_knowledge as ck
except ModuleNotFoundError as e:
    if e.name != "jsonschema":
        raise
    ck = None


@unittest.skipUnless(ck, "jsonschema is not installed (CI has only pyyaml)")
class Selftest(unittest.TestCase):
    def test_the_fixtures_pass_and_fail_as_written(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = ck.selftest()
        self.assertEqual(rc, 0, out.getvalue())


if __name__ == "__main__":
    unittest.main()
