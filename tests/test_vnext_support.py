"""Verdict sidecars brain/vnext-support are retired (ADR-0014, ADR-0021). Isolated temp tree; the memory files are not opened."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import vnext_support as vs


class T(unittest.TestCase):
    def test_any_sidecar_is_an_error_whatever_the_flag(self):
        for flag in ("v2", "vnext", None):
            with self.subTest(flag=flag), tempfile.TemporaryDirectory() as d:
                root = Path(d)
                if flag:
                    (root / "rules").mkdir()
                    (root / "rules/vnext-switch.yaml").write_text(f"canonical: {flag}\n")
                (root / "brain/vnext-support/sub").mkdir(parents=True)
                for name in ("late.yaml", "notes.txt", "sub/deep.yaml"):
                    (root / "brain/vnext-support" / name).write_text("not even yaml: [\n")
                e, w = vs.check(root)
                self.assertEqual((len(e), w), (3, []), e)
                self.assertTrue(e[0].startswith("brain/vnext-support/late.yaml:"), e)
                self.assertTrue(all("tools/vnext_judge.py" in m for m in e), e)

    def test_missing_or_empty_directory_is_clean(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.assertEqual(vs.check(root), ([], []))
            (root / "brain/vnext-support").mkdir(parents=True)
            self.assertEqual(vs.check(root), ([], []))


if __name__ == "__main__":
    unittest.main()
