import contextlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "tools/verify-freshness.py"
spec = importlib.util.spec_from_file_location("freshness_cli", SCRIPT)
cli = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cli)


class IdentifierTests(unittest.TestCase):
    def call_cli(self, text, *, offline=False, status=302):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "identifiers.md"
            path.write_text(text)
            args = [str(SCRIPT), "--file", str(path)] + (["--offline"] if offline else [])
            with patch("sys.argv", args), patch.object(cli, "fetch", return_value=(status, b"")) as fetch:
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    cli.main()
                return out.getvalue(), fetch

    def test_keep_first_spelling_and_line(self):
        text = "Test\n10.33140/IIMJ.02.01.06.\n10.33140/iimj.02.01.06\n"
        out, fetch = self.call_cli(text, offline=True)
        fetch.assert_not_called()
        self.assertIn("10.33140/IIMJ.02.01.06  (line 2)", out)
        self.assertNotIn("10.33140/iimj", out)
        _, fetch = self.call_cli(text)
        self.assertEqual(fetch.call_count, 1)

    def test_osf_preprints_and_registrations(self):
        self.assertEqual(cli.classify_doi("10.17605/OSF.IO/JGUBD"), "datacite")
        for suffix in ("mgpxn", "yq5wt", "trbq5"):
            self.assertEqual(cli.classify_doi("10.31219/osf.io/" + suffix), "doi.org")
        out, fetch = self.call_cli("10.31219/OSF.IO/TRBQ5", status=404)
        self.assertIn("KNOWN-DEAD [doi.org", out)
        self.assertEqual(fetch.call_count, 1)
        with self.assertRaises(SystemExit) as fail:
            self.call_cli("10.31219/OSF.IO/OTHER", status=404)
        self.assertEqual(fail.exception.code, 1)

    def test_other_prefixes_keep_existing_classification(self):
        for prefix in ("10.99999", "10.66082"):
            self.assertEqual(cli.classify_doi(prefix + "/OSF.IO/EXAMPLE"), "datacite")
        self.assertEqual(cli.classify_doi("10.66082/example"), "crossref_selfpub")
