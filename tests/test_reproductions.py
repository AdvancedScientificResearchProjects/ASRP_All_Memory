"""Check the frozen inputs and result tables without network access."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1] / "tools/reproductions"


class Tables(unittest.TestCase):
    def test_numeric_snapshots(self):
        for study in ("aggregate", "agro", "yeast", "qtdsa"):
            directory = ROOT / study
            with self.subTest(study=study), tempfile.TemporaryDirectory() as temp:
                run = [sys.executable, "-B", str(directory / "reproduce.py")]
                if study == "qtdsa":
                    self.assertEqual(subprocess.check_output(run), (directory / "results.tsv").read_bytes())
                else:
                    subprocess.run(run + ["--out", temp], check=True)
                    self.assertTrue((Path(temp) / "results.tsv").exists())
                    for path in Path(temp).glob("*.tsv"):
                        self.assertEqual(path.read_bytes(), (directory / path.name).read_bytes(), path.name)
                for test in directory.glob("test_*.py"):
                    subprocess.run([sys.executable, "-B", str(test)], check=True)

    def test_wrong_row(self):
        from tools.reproduction_links import checked
        record = dict(code="tools/reproductions/agro/reproduce.py", result="results.tsv:38",
                      metric="coherence.p", verdict="does_not")
        checked(dict(id="control", reproduction=record))
        for change in [dict(result="results.tsv:39"), dict(verdict="reproduces")]:
            with self.assertRaisesRegex(ValueError, "Wrong result"):
                checked(dict(id="control", reproduction=record | change))

    def test_comparison_link(self):
        from tools.reproduction_links import checked
        record = dict(code="tools/reproductions/yeast/reproduce.py", result="mix.tsv:4",
                      metric="ABC/19", comparison_metric="ABC/0", verdict="depends_on_choice")
        _, _, link = checked(dict(id="pair", reproduction=record))
        self.assertTrue(link.endswith("mix.tsv#L2-L4"))
        for other in ("ABC/19", "missing"):
            with self.assertRaisesRegex(ValueError, "comparison"):
                checked(dict(id="pair", reproduction=dict(record, comparison_metric=other)))
