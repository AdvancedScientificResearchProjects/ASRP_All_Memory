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
    def test_every_copyright_number_form_is_found(self):
        rx = dict(cli.NON_DOI)["copyright"]
        self.assertEqual(rx.findall("TXu002114560 and VAu001586295"), ["TXu002114560", "VAu001586295"])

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

    def test_registry_outages_are_inconclusive(self):
        for registry in ("ror", "orcid", "copyright", "doi.org"):
            for status in (None, 403, 429, 503, 404):
                with self.subTest(registry=registry, status=status):
                    with patch.object(cli, "fetch", return_value=(status, b"")):
                        state, _ = cli.check(registry, "example")
                    self.assertEqual(state, "DEAD" if status == 404 else "ERROR")

    def test_response_format_and_incomplete_transfer(self):
        for registry in ("ror", "orcid", "copyright"):
            valid = {"copyright": b"%PDF-1.4", "ror": b'{"id":"https://ror.org/example"}',
                     "orcid": b'{"path":"/example/person"}'}[registry]
            for body in (valid, b"", b"<html>", b'{"error":"unavailable"}',
                         b'{"message":"Service unavailable"}', b'{"path":"/other/person","id":"https://ror.org/other"}'):
                with patch.object(cli, "fetch", return_value=(200, body)):
                    state, _ = cli.check(registry, "example")
                self.assertEqual(state, "ALIVE" if body == valid else "ERROR")
        with patch.object(cli.subprocess, "run") as run:
            run.return_value.returncode = 28
            run.return_value.stdout = b"%PDF200"
            self.assertEqual(cli.check("copyright", "example")[0], "ERROR")

    def test_unavailable_registry_has_no_green_summary(self):
        out, _ = self.call_cli("10.99999/example", status=429)
        self.assertIn("::warning::", out)
        self.assertIn("ERROR = 1", out)
        self.assertNotIn("✅", out)

    def test_unavailable_curl_is_not_a_dead_id(self):
        with patch.object(cli.subprocess, "run", side_effect=FileNotFoundError):
            self.assertEqual(cli.check("doi.org", "example")[0], "ERROR")
