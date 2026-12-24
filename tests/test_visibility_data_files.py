"""check_visibility scans every data file under brain/ and the files attached to a release (ADR-0020 D5)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_visibility as cv

CLOSED = "https://github.com/AdvancedScientificResearchProjects/" + "Some_Closed_Repo/blob/main/x.md"
MAIL = "jane.doe" + "@" + "example.com"
# one per file named in ADR-0020 D5, plus a name nobody has thought of yet
FILES = ["brain/source-archive.yaml", "brain/changes/2026.12.1.yaml", "brain/eval/questions.yaml", "brain/hypotheses.yaml",
         "brain/evidence.yaml", "brain/evidence-events.jsonl", "brain/some-new-file.yaml", "brain/eval/results/run.json",
         "brain/new.tsv", "brain/vnext-other.yaml"]
RELEASE = ["RELEASE.json", "SHA256SUMS", "fact-versions.jsonl"]


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    rec = {"url": value}
    path.write_text({".yaml": yaml.safe_dump([rec]), ".json": json.dumps([rec]), ".jsonl": json.dumps(rec) + "\n"}
                    .get(path.suffix, f"0123  {value}\n"))


class T(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        (self.root / "brain").mkdir()
        (self.root / "rules").mkdir()
        (self.root / "brain/entities.yaml").write_text("[]\n")
        (self.root / "rules/public-sources.yaml").write_text("public: []\n")
        (self.root / "rules/public-repos.yaml").write_text("public: [Open_Repo]\n")

    def errs(self):
        return cv.check(self.root)[0]

    def test_clean_files_pass(self):
        for f in FILES:
            write(self.root / f, "https://example.org/article")
        self.assertEqual(self.errs(), [])

    def test_planted_closed_address(self):
        for f in FILES:
            with self.subTest(f):
                write(self.root / f, CLOSED)
                self.assertTrue(any(e.startswith("V7 " + f) for e in self.errs()))
                (self.root / f).unlink()

    def test_planted_leak_and_private_path(self):
        for f in FILES:
            with self.subTest(f):
                write(self.root / f, MAIL)
                self.assertTrue(any(e.startswith("V4 " + f) and "email" in e for e in self.errs()))
                write(self.root / f, "private/brain/x.yaml")
                self.assertTrue(any(e.startswith("V4 " + f) and "closed source tree" in e for e in self.errs()))
                (self.root / f).unlink()

    def test_key_names_and_comments(self):
        p = self.root / "brain/source-archive.yaml"
        p.write_text(yaml.safe_dump([{MAIL: 1}]))
        self.assertTrue(any("email" in e for e in self.errs()))
        p.write_text(f"# {CLOSED}\n[]\n")
        self.assertTrue(any(e.startswith("V7") for e in self.errs()))

    def test_unscannable_is_an_error(self):
        for f, body in (("brain/eval/a.yaml", b"a: [\n"), ("brain/eval/b.bin", b"x"), ("brain/eval/c.json", b"{"),
                        ("brain/eval/d.tsv", b"\xff\xfe")):
            with self.subTest(f):
                p = self.root / f
                p.parent.mkdir(exist_ok=True)
                p.write_bytes(body)
                self.assertTrue(any(f in e and "cannot be scanned" in e for e in self.errs()))
                p.unlink()

    def test_release_files(self):
        for f in RELEASE:
            with self.subTest(f):
                p = self.root / "out" / f
                write(p, "docs/data/facts.json")
                self.assertEqual(cv.check_files([p], self.root), [])
                write(p, CLOSED)
                self.assertTrue(any(e.startswith("V7 " + f) for e in cv.check_files([p], self.root)))
                write(p, MAIL)
                self.assertTrue(any("email" in e for e in cv.check_files([p], self.root)))
        self.assertTrue(cv.check_files([self.root / "absent"], self.root))


if __name__ == "__main__":
    unittest.main()
