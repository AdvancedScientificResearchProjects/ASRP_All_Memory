"""tools/archive_sources.py: addresses, comparison, states, validation (ADR-0020 D1–D4). No network."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import archive_sources as A
import check_visibility as cv

PAGE = "https://example.org/a"
DOI = "https://doi.org/10.1/x"
LONG = "The study reports one result. " * 20
html = lambda text, extra="": f"<html><head><title>t</title>{extra}</head><body><nav>menu</nav><article>{text}</article><script>{id(text)}</script></body></html>".encode()
CROSSREF = {"message": {"title": ["A <i>title</i>"], "author": [{"given": "A", "family": "B"}], "issued": {"date-parts": [[2020, 7]]}, "DOI": "10.1/X",
                        "type": "journal-article", "abstract": "secret abstract", "is-referenced-by-count": 5}}


class FakeNet:
    def __init__(self, answers, robots=True, wayback=()):
        self.answers, self.robots, self.wayback, self.asked = answers, robots, list(wayback), []

    def get(self, url):
        self.asked.append(url)
        a = self.answers.get(url, 404)
        if isinstance(a, int):
            return {"http": a or None, "final_url": url, "permanent": False, "media_type": "text/html", "body": b""}
        return {"http": 200, "final_url": url, "permanent": False, "media_type": "text/html", "body": b"", **a}

    def allowed(self, url):
        return self.robots

    def captures(self, url):
        return self.wayback


class Base(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        for x in ("brain/facts", "brain/links", "pages", "rules", "private/brain/facts"):
            (self.root / x).mkdir(parents=True)
        (self.root / "brain/entities.yaml").write_text("[]\n")
        (self.root / A.SITES).write_text((A.ROOT / A.SITES).read_text())
        self.sites = A.Sites(self.root)
        self.hour = 0

    def facts(self, *sources, **kw):
        (self.root / "brain/facts/e.yaml").write_text(yaml.safe_dump({"facts": [{"id": f"e.{n}", "source": s, **kw} for n, s in enumerate(sources)]}))

    def go(self, url, rec, answers, **kw):
        self.hour += 1
        return A.apply(rec or A.new_record(url), *A.visit(url, self.sites, FakeNet(answers, **kw), f"2026-12-{self.hour:02d}T10:00:00Z"))


class Addresses(Base):
    def test_rule(self):
        self.facts("https://example.org/a#part", "https://asrp.tech/en", "https://github.com/AdvancedScientificResearchProjects/x",
                   also=["https://doi.org/10.1/(x)", "sources/x.md:1"], claim="see (https://example.org/b), or https://exam.org/abc...def.")
        (self.root / "private/brain/facts/p.yaml").write_text("facts: [{id: p.x, source: 'https://closed.example/x'}]\n")
        self.assertEqual(sorted(A.addresses(self.root)), ["https://doi.org/10.1/(x)", PAGE, "https://example.org/b"])

    def test_bad_address(self):
        for u in ("https://u:p@example.org/", "https://example.org/?token=1", "https://example.org/?a=1&session_id=2", "https://example.org/jane%40example.com"):
            self.assertTrue(A.bad_address(u), u)
            self.facts(u)
            self.assertTrue(A.check(self.root)[0], u)
        self.assertIsNone(A.bad_address("https://example.org/?p=40532"))


class States(Base):
    def test_page_live_changed_moved(self):
        r = self.go(PAGE, None, {PAGE: {"body": html(LONG)}})
        self.assertEqual((r["state"], r["checks"][0]["text_recipe"]), ("live", "t1"))
        r = self.go(PAGE, r, {PAGE: {"body": html(LONG, "<meta name=x content=2>")}})
        self.assertEqual(r["state"], "live")
        self.assertEqual(self.go(PAGE, r, {PAGE: {"body": html(LONG + "New words.")}})["state"], "changed")
        self.assertEqual(self.go(PAGE, r, {PAGE: {"body": html(LONG), "final_url": "https://example.org/new", "permanent": True}})["state"], "moved")
        self.assertEqual(self.go(PAGE, r, {PAGE: {"body": html(LONG), "final_url": "http://www.example.org/a/", "permanent": True}})["state"], "live")

    def test_empty_shell_has_no_hash(self):
        r = self.go(PAGE, None, {PAGE: {"body": html("Loading")}})
        self.assertEqual((r["state"], r["checks"][0]["text_sha256"]), ("live", None))

    def test_one_failure_is_never_gone(self):
        r = self.go(PAGE, None, {PAGE: {"body": html(LONG)}})
        r = self.go(PAGE, r, {PAGE: 404})
        self.assertEqual((r["state"], r["pending"]), ("live", "retry"))
        with self.assertRaises(ValueError):
            A.confirm_gone(r)
        same_run = A.apply(r, *A.visit(PAGE, self.sites, FakeNet({}), r["checks"][-1]["taken"]))
        self.assertEqual(same_run["pending"], "retry")
        r = self.go(PAGE, r, {PAGE: 0})
        self.assertEqual((r["state"], r["pending"]), ("live", "confirm_gone"))
        self.assertEqual(A.confirm_gone(r)["state"], "gone")
        self.assertEqual(A.confirm_gone({**r, "wayback": [20250101000000]})["state"], "gone_with_capture")
        back = self.go(PAGE, r, {PAGE: {"body": html(LONG)}})
        self.assertEqual((back["state"], "pending" in back), ("live", False))

    def test_refused(self):
        self.assertEqual(self.go(PAGE, None, {PAGE: 403})["state"], "refused")

    def test_robots_and_no_fetch_and_open_only(self):
        r = self.go(PAGE, None, {PAGE: {"body": html(LONG)}}, robots=False)
        self.assertEqual((r["state"], r["checks"]), ("not_checked", []))
        rg, net = "https://www.researchgate.net/publication/1", FakeNet({})
        self.assertEqual(A.visit(rg, self.sites, net, "x"), ("skipped", None, {}))
        self.assertEqual(net.asked, [])
        habr = "https://habr.com/ru/articles/1/"
        r = self.go(habr, None, {habr: {"body": html(LONG)}})
        self.assertEqual((r["state"], r["checks"][0]["text_sha256"], r["checks"][0]["bytes"]), ("live", None, None))

    def test_doi_asks_the_registry(self):
        api = "https://api.crossref.org/works/10.1/x"
        body = lambda **kw: {"body": json.dumps({"message": {**CROSSREF["message"], **kw}}).encode()}
        r = self.go(DOI, None, {api: body()})
        self.assertEqual((r["state"], r["via"], r["record"]["title"], r["record"]["published"]), ("live", "crossref", "A title", "2020-07"))
        self.assertNotIn("abstract", json.dumps(r))
        self.assertEqual(self.go(DOI, r, {api: body(**{"is-referenced-by-count": 9})})["state"], "live")
        c = self.go(DOI, r, {api: body(**{"updated-by": [{"type": "retraction", "DOI": "10.1/r"}]})})
        self.assertEqual((c["state"], c["record"]["notices"]), ("changed", ["retraction 10.1/r"]))
        self.assertEqual(self.go(DOI, r, {api: 503})["pending"], "retry")
        self.assertEqual(self.go(DOI, r, {})["pending"], "confirm_gone")  # neither registry knows it

    def test_copyright_answer_without_home_address(self):
        u = "https://publicrecords.copyright.gov/detailed-record/30414706"
        hit = {"control_number": "30414706", "registration_number": "TXu1", "title_concatenated": "T.", "registration_date": "2018-08-27",
               "claimants_list": [{"claimant_full_name": "A B,", "claimant_dates": "1980-", "claimant_address": "Address: 1 Some street"}]}
        api = A.REGISTRY["copyright"]("30414706")[0][1]
        r = self.go(u, None, {api: {"body": json.dumps({"data": [{"hit": hit}]}).encode()}})
        self.assertEqual(r["record"], {"number": "TXu1", "title": "T.", "date": "2018-08-27", "claimants": ["A B"]})
        self.assertNotIn("street", json.dumps(r))
        self.assertEqual(self.go(u, None, {api: {"body": b'{"data": []}'}})["pending"], "confirm_gone")


class File(Base):
    def saved(self, **change):
        r = self.go(PAGE, None, {PAGE: {"body": html(LONG)}})
        r.update(change)
        A.save({PAGE: r}, self.root)
        extra = {k: v for k, v in change.items() if k not in A.KEYS}
        if extra:  # save() never writes an unknown key
            p = self.root / A.FILE
            p.write_text(yaml.safe_dump([{**yaml.safe_load(p.read_text())[0], **extra}]))
        return A.check(self.root)

    def test_missing_record_warns(self):
        self.facts(PAGE)
        err, warn = A.check(self.root)
        self.assertEqual(err, [])
        self.assertIn("1 cited addresses without a record", warn[0])

    def test_written_file_is_valid_and_public(self):
        self.facts(PAGE)
        self.assertEqual(self.saved(), ([], []))
        (self.root / "rules/public-sources.yaml").write_text("public: []\n")
        self.assertEqual([e for e in cv.check(self.root)[0] if "source-archive" in e], [])

    def test_bad_records(self):
        self.facts(PAGE)
        q = {"text": "One. Two.", "author": "A", "title": "T", "accessed": "2026-12-24"}
        self.assertEqual(self.saved(quote=q)[0], [])
        for bad in ({"state": "dead"}, {"class": "doi"}, {"copy": "kept"}, {"quote": {**q, "text": "One. Two. Three."}}, {"quote": {**q, "author": ""}},
                    {"quote": {**q, "text": "word " * 51}}, {"state": "gone_with_capture"}, {"checked": "2020-01-01"}, {"wayback": [2025]},
                    {"record": {"abstract": "x"}, "via": "crossref"}, {"checks": []}, {"checks": [{"taken": "x"}]}):
            with self.subTest(bad):
                self.assertTrue(self.saved(**bad)[0])

    def test_site_rules_hold_in_the_file(self):
        rg = "https://www.researchgate.net/publication/1"
        self.facts(rg)
        r = {**self.go(PAGE, None, {PAGE: {"body": html(LONG)}}), "url": rg}
        A.save({rg: r}, self.root)
        self.assertTrue(any("no_fetch" in e for e in A.check(self.root)[0]))


if __name__ == "__main__":
    unittest.main()
