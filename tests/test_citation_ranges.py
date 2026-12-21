import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check


class CitationRanges(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.facts = self.root / "brain/facts/demo.yaml"
        self.facts.parent.mkdir(parents=True)
        self.local = self.root / "demo.md"
        self.local.write_text("a\nb\nc")
        self.enterContext(patch.object(check, "ROOT", self.root))
        self.enterContext(patch.object(check, "CLOSED_MAP", self.root / "absent/map.yaml"))

    def run_case(self, source, also=()):
        row = {"id": "demo.x", "source": source, "also": list(also)}
        self.facts.write_text(yaml.safe_dump({"facts": [row]}))
        with redirect_stdout(io.StringIO()) as output:
            rc = check.cites()
        return rc, output.getvalue()

    def test_pinned_bounds_cover_secondary_citations(self):
        with patch.object(check, "pinned_lines", return_value=3), patch.object(check, "resolve") as fallback:
            for suffix in ("1-3", "3", "2-2", "3:8"):
                self.assertEqual(self.run_case("sources/demo/a:" + suffix)[0], 0)
            for suffix in ("1-4", "2-1", "0", "1-", "4"):
                with self.subTest(suffix=suffix):
                    result, _ = self.run_case("sources/demo/a:1", ["sources/demo/b:" + suffix])
                    self.assertEqual(result, 1)
            fallback.assert_not_called()

    def test_local_range_includes_unterminated_final_line(self):
        with patch.object(check, "pinned_lines", return_value=None), patch.object(check, "resolve", return_value=self.local):
            for folder in ("ext", "sources"):
                self.assertEqual(self.run_case(folder + "/demo/a:1-3")[0], 0)
                self.assertEqual(self.run_case(folder + "/demo/a:1-4")[0], 1)

    def test_local_directory_is_not_a_file(self):
        with patch.object(check, "resolve", return_value=self.root):
            self.assertEqual(self.run_case("ext/demo/folder:1-3")[0], 1)

    def test_pinned_tree_is_not_a_text_blob(self):
        repo = self.root / "sources/demo"
        repo.mkdir(parents=True)

        def git(*args):
            return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()

        git("init", "-q")
        (repo / "folder").mkdir()
        (repo / "folder/a.md").write_text("a\nb")
        git("add", "folder/a.md")
        tree = git("write-tree")
        commit = git("-c", "user.name=ASRP Triage Agent", "-c", "user.email=info@asrp.tech",
                     "commit-tree", tree, "-m", "Synthetic citation fixture")
        with patch.object(check, "_gitlinks", side_effect=lambda r, c: {} if c else {"sources/demo": commit}):
            self.assertEqual(self.run_case("sources/demo/folder:1")[0], 1)
            self.assertEqual(self.run_case("sources/demo/folder/a.md:1-2")[0], 0)
            self.assertEqual(self.run_case("sources/demo/folder/a.md:1-3")[0], 1)

    def test_unknown_and_missing_are_distinct(self):
        with patch.object(check, "pinned_lines", return_value=None), patch.object(check, "resolve", return_value=None):
            rc, msg = self.run_case("sources/demo/a:1-4")
            self.assertEqual(rc, 0)
            self.assertIn("1 not resolvable", msg)
        with patch.object(check, "pinned_lines", return_value=False), patch.object(check, "resolve") as fallback:
            self.assertEqual(self.run_case("sources/demo/a:1-2")[0], 1)
            fallback.assert_not_called()

    def test_pdf_page_and_web_link_are_not_line_ranges(self):
        with patch.object(check, "pinned_lines") as pin, patch.object(check, "resolve", return_value=self.local):
            rc, msg = self.run_case("sources/demo/a.pdf:p40", ["https://example.org:443/a"])
            self.assertEqual(rc, 0)
            self.assertIn("1 ok", msg)
            pin.assert_not_called()
