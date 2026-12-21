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
