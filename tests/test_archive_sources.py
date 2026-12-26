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


class FakeNet(A.Net):
    """Answers instead of requests. An answer is a status code, or a dict with body/http/next."""

    def __init__(self, answers, robots=True, wayback=()):
        self.answers, self.rule, self.wayback, self.asked = answers, robots, list(wayback), []

    def hop(self, url):
        self.asked.append(url)
        a = self.answers.get(url, 404)
        a = {"http": a or None} if isinstance(a, int) else a
        return {"http": 200, "next": None, "media_type": "text/html", "body": b"", **a}

    def allowed(self, url):
        return self.rule(url) if callable(self.rule) else self.rule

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

    def test_plain(self):
        self.assertEqual(A.plain("https://example.org:81/q;jsessionid=1?p=1&utm_source=x&PHPSESSID=2"), "https://example.org:81/q?p=1")
        self.assertIsNone(A.plain("https://example.org/u/jane%40example.com"))

    def test_bad_address(self):
        for u in ("https://u:p" + "@example.org/", "https://example.org/?token=1", "https://example.org/?a=1&session_id=2", "https://example.org/jane%40example.com",
                  "https://example.org/p;jsessionid=AA", "https://example.org/?X-Amz-Signature=1", "https://example.org/?PHPSESSID=1",
                  "https://example.org/?access_key=1", "https://example.org/?accessKey=1", "https://osf.io/abcde/?view_only=1",
                  "http://[x", "http://{a,b}/x"):
            self.assertTrue(A.bad_address(u), u)
            self.facts(u)
            if "{" not in u and "[" not in u:
                self.assertIn("may not be published", str(A.check(self.root)[0]), u)
        self.assertIsNone(A.bad_address("https://example.org/?p=40532"))


class States(Base):
    def test_page_live_changed_moved(self):
        r = self.go(PAGE, None, {PAGE: {"body": html(LONG)}})
        self.assertEqual((r["state"], r["checks"][0]["text_recipe"]), ("live", "t1"))
        r = self.go(PAGE, r, {PAGE: {"body": html(LONG, "<meta name=x content=2>")}})
        self.assertEqual(r["state"], "live")
        self.assertEqual(self.go(PAGE, r, {PAGE: {"body": html(LONG + "New words.")}})["state"], "changed")
        for code, to, state in ((301, "https://example.org/new", "moved"), (302, "https://example.org/new", "live"), (308, "http://www.example.org/a/", "live")):
            r2 = self.go(PAGE, r, {PAGE: {"http": code, "next": to + "?PHPSESSID=1"}, to + "?PHPSESSID=1": {"body": html(LONG)}})
            self.assertEqual((r2["state"], r2["checks"][-1]["final_url"]), (state, to))

    def test_query_address_and_odd_hosts(self):
        u = "https://example.org/?p=1"
        r = self.go(u, None, {u: {"http": 301, "next": "http://example.org/?p=1"}, "http://example.org/?p=1": {"body": html(LONG)}})
        self.assertEqual((r["state"], r["checks"][0]["final_url"]), ("live", "http://example.org/?p=1"))
        for to in ("https://www.researchgate.net./x", "http://{www.researchgate.net,a}/x"):
            net = FakeNet({PAGE: {"http": 302, "next": to}, to: {"body": html(LONG)}})
            self.assertIn(A.visit(PAGE, self.sites, net, "x")[0], ("skipped", "failed"))
            self.assertNotIn(to, net.asked)

    def test_rules_of_every_site_on_the_way(self):
        rg, habr = "https://www.researchgate.net/publication/1", "https://habr.com/ru/articles/1/"
        net = FakeNet({PAGE: {"http": 302, "next": rg}, rg: {"body": html(LONG)}})
        self.assertEqual(A.visit(PAGE, self.sites, net, "x")[0], "skipped")
        self.assertNotIn(rg, net.asked)
        r = self.go(PAGE, None, {PAGE: {"http": 302, "next": habr}, habr: {"body": html(LONG)}})
        self.assertEqual((r["state"], r["checks"][0]["text_sha256"], r["checks"][0]["bytes"]), ("live", None, None))
        other = "https://other.example/x"
        net = FakeNet({PAGE: {"http": 302, "next": other}, other: {"body": html(LONG)}}, robots=lambda u: "other" not in u)
        self.assertEqual(A.visit(PAGE, self.sites, net, "x")[0], "skipped")
        self.assertNotIn(other, net.asked)
        self.assertEqual(self.go(PAGE, None, {}, robots=None)["pending"], "retry")

    def test_robots_file(self):
        class Net(FakeNet):
            allowed = A.Net.allowed
        for answer, want in (({"body": b"User-agent: *\nDisallow: /", "media_type": "text/plain"}, False), (404, True), (503, None), (0, None)):
            net = Net({"https://example.org/robots.txt": answer})
            net.sites, net.robots = self.sites, {}
            self.assertEqual(net.allowed(PAGE), want)

    def test_refusal_ends_the_wait_for_confirmation(self):
        r = self.go(PAGE, self.go(PAGE, None, {}), {})
        self.assertEqual(r["pending"], "confirm_gone")
        r = self.go(PAGE, r, {PAGE: 403})
        self.assertNotIn("pending", r)
        with self.assertRaises(ValueError):
            A.confirm_gone(r)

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
        ra = "https://doi.org/doiRA/10.1/x"
        self.assertEqual(self.go(DOI, r, {ra: {"body": b'[{"status": "DOI does not exist"}]'}})["pending"], "confirm_gone")
        self.assertEqual(self.go(DOI, r, {})["pending"], "retry")
        self.assertEqual(self.go(DOI, None, {ra: {"body": b'[{"RA": "mEDRA"}]'}})["state"], "not_checked")

    def test_only_names_of_people(self):
        m = {**CROSSREF["message"], "author": [{"given": "A", "family": "B"}, {"name": "CEO, Some Company, Berlin"}]}
        self.assertEqual(A._crossref({"message": m})["authors"], ["A B"])
        self.assertEqual(A._crossref({"message": {**m, "author": [*m["author"], {"name": "BACON Collaboration"}]}})["authors"], ["A B", "BACON Collaboration"])
        self.assertEqual(A._crossref({"message": {**m, "author": [{"name": "Some Consortium"}]}})["authors"], ["Some Consortium"])
        self.assertEqual(A._osf({"data": {"type": "users", "id": "m9h6g", "attributes": {"full_name": "A B", "date_registered": "2020-01-01"}}}),
                         {"type": "users", "id": "m9h6g"})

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

    def test_missing_record_is_an_error(self):
        self.facts(PAGE)
        err, _ = A.check(self.root)
        self.assertIn("1 cited addresses without a record", err[0])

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
                    {"checks": []}, {"checks": [{"taken": "x"}]},
                    {"checks": [1]}, {"checks": 5}, {"quote": {**q, "text": 5}}, {"quote": "x"}, {"state": "gone"}, {"wayback": "x"}, {"pending": "x"}, {"via": ["crossref"]}):
            with self.subTest(bad):
                self.assertTrue(self.saved(**bad)[0])

    def test_record_is_only_what_the_registry_gave(self):
        self.facts(DOI)
        r = self.go(DOI, None, {"https://api.crossref.org/works/10.1/x": {"body": json.dumps(CROSSREF).encode()}})

        def errors(record=None, **check):
            A.save({DOI: {**r, "record": {**r["record"], **(record or {})}, "checks": [{**r["checks"][0], **check}]}}, self.root)
            return A.check(self.root)[0]
        self.assertEqual(errors(), [])
        for bad in ({"Abstract": "x"}, {"claimant_address": "x"}, {"email": "x"}, {"title": {"abstract": "x"}}):
            rec = {**r["record"], **bad}  # with its own hash: only the list of kept fields can refuse it
            self.assertIn("is not kept for this registry", str(errors(bad, text_sha256=A.fields_hash(rec))), bad)
        self.assertIn("does not match its hash", str(errors({"title": "Other"})))
        for bad in ({"fields": "home: 1 Street"}, {"bytes": "+7"}, {"http": 404}, {"final_url": "https://example.org/?token=1"}, {"media_type": "a b"}):
            self.assertTrue(errors(**bad), bad)

    def test_site_rules_hold_in_the_file(self):
        rg = "https://www.researchgate.net/publication/1"
        self.facts(rg)
        r = {**self.go(PAGE, None, {PAGE: {"body": html(LONG)}}), "url": rg}
        A.save({rg: r}, self.root)
        self.assertTrue(any("no_fetch" in e for e in A.check(self.root)[0]))


class Reader(Base):
    def test_notes(self):
        r = self.go(PAGE, None, {PAGE: {"body": html(LONG)}})
        self.assertIsNone(A.reader_note(r))
        gone = self.go(PAGE, self.go(PAGE, r, {}), {})
        self.assertIn("SHA-256 of the text we saw: " + r["checks"][0]["text_sha256"], A.reader_note(A.confirm_gone(gone)))
        note = A.reader_note(A.confirm_gone({**gone, "wayback": [20240101000000, 20250921015906]}))
        self.assertIn("archived capture of 2025-09-21: https://web.archive.org/web/20250921015906/" + PAGE, note)
        self.assertIn("not checked automatically (last visit", A.reader_note(self.go(PAGE, r, {PAGE: 403})))
        self.assertEqual(A.reader_note(A.new_record("https://www.researchgate.net/publication/1")), "not checked automatically")

        self.assertEqual(A.reader_note(self.go(PAGE, None, {})), "not yet checked")
        self.assertIn("of the record we saw", A.reader_note({"class": "doi", "state": "gone", "checked": "2026-12-24", "checks": r["checks"]}))

    def test_russian_notes_keep_the_source_evidence(self):
        relocated = "https://example.org/new"
        digest = "f" * 64
        record = {"class": "page", "url": PAGE, "checked": "2026-12-24",
                  "checks": [{"final_url": relocated, "text_sha256": digest}]}
        self.assertIn(relocated, A.reader_note(dict(record, state="moved"), ru=True))
        self.assertIn(record["checked"], A.reader_note(dict(record, state="changed"), ru=True))
        self.assertIn(digest, A.reader_note(dict(record, state="gone"), ru=True))
        gone = dict(record, state="gone_with_capture", wayback=[20240101000000, 20250921015906])
        self.assertIn(f"https://web.archive.org/web/20250921015906/{PAGE}", A.reader_note(gone, ru=True))

    def test_of_fact(self):
        recs = {PAGE: {"url": PAGE}, DOI: {"url": DOI}}
        self.assertEqual(A.of_fact({"source": PAGE + "#p2", "also": [DOI, "sources/x.md:1", PAGE]}, recs), [recs[PAGE], recs[DOI]])


if __name__ == "__main__":
    unittest.main()
