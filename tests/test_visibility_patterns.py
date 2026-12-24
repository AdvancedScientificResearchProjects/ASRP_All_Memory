"""Leak patterns of check_visibility: obfuscated contacts, messengers, bare IIN, money forms, scheme-less GitHub links,
private/ inside URLs, and the id-shape skip. Positive fixtures are built from parts so the tree scan does not hit them."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_visibility as cv
from closed_sources import Closed

from test_visibility_vnext import ROW, errs  # noqa: E402

J = "".join
ORG = "AdvancedScientificResearchProjects"

POS = {
    "email": [J(["jane.doe", "\uff20", "example.com"]), J(["jane.doe", " @ ", "example.com"])],
    "email-obf": [J(["jane.doe ", "[at]", " example ", "[dot]", " com"]), J(["jane.doe", "(at)", "example.com"]),
                  J(["jane at example ", "dot", " com"])],
    "phone-spaced": [J(["8 701 ", "123 4567"]), J(["8 701 ", "123 45 67"]), J(["8-701-", "123-45-67"]), J(["701-", "123-45-67"]),
                     J(["+1.415.", "555.0100"]), J(["8701", "1234567"])],
    "phone": [J(["+7 701 ", "123 45 67"]), J(["+380 44 ", "123 45 67"]), J(["+1 415 ", "555 0100"]), J(["+1-415-", "555-0100"])],
    "messenger": [J(["t.me/", "some_user"]), J(["https://wa.me/", "77011234567"]), J(["telegram.me/", "x_user"]), J(["tg://", "resolve?domain=x"]), J(["signal.me/", "#p/abc"]), J(["viber://", "chat?number=1"])],
    "iin-bare": [J(["900101", "300123"]), J(["see 850", "512", "4", "00123 here"])],
    "amount-code-first": [J(["USD", " 1,500"]), J(["KZT", " 2 000 000"]), J(["EUR", "1500"]), J(["GBP", " 2k"]), J(["USD", " 1.5M"]), J(["usd", " 1500"]), J(["USD", " 2 bn"])],
    "amount-after-sign": [J(["1 500 ", "\u20ac"]), J(["1.5M", "$"]), J(["3000 ", "\u20bd"])],
    "amount": [J(["$", "1.5k"]), J(["\u20bd", "500"]), J(["2000", "usd"])],
}
# legitimate public text that must stay clean
NEG = [
    "DOI 10.1234/abc.2020.123456789012 and doi:10.5281/zenodo.1234567",
    "pages 123-456, 2020-2023, ISBN 978-3-16-148410-0, ORCID 0000-0002-1825-0097",
    "released 2026-12-24 in 3 days; version 1.2.3; sha 0123456789ab",
    "Total 12345678 rows, id 20261224101010, port 8080",
    "USD 500 payable on acceptance; market of USD 21.61 million in 2020",
    "contact info" + "@asrp.tech or the team at the lab",
    "we meet at 10 and look at example dot",
    "the t.met tool, format.me/x, chat.me/x",
    "Version 8 1 2 3, call 911",
    "100% of 5 items, cost in tokens",
    J(["300 ", "\u20ac"]) + " fee", J(["EUR", " 300"]), J(["USD", " 21.61 million in 2020"]), "TikTok @asrp.tech and x @ y.T",
    "a @ b matmul, 87 011 234 567 rows",
]


class Patterns(unittest.TestCase):
    def kinds(self, text, amount_ok=False):
        return {k for k, _ in cv.leaks_in(text, amount_ok)}

    def test_positive(self):
        for kind, cases in POS.items():
            for c in cases:
                self.assertIn(kind, self.kinds(c), (kind, c))

    def test_negative(self):
        for c in NEG:
            self.assertEqual(cv.leaks_in(c), [], c)

    def test_amount_public_exempts_all_amount_forms(self):
        for kind in ("amount", "amount-code-first", "amount-after-sign"):
            for c in POS[kind]:
                self.assertFalse([k for k, _ in cv.leaks_in(c, True) if k.startswith("amount")], c)

    def test_id_shape_still_scanned(self):
        for field, val in (("id", "e.1500" + "usd"), ("statement", "iin-" + "900101" + "300123"), ("entity", "x.2000" + "eur")):
            row = dict(ROW)
            row[field] = val
            e = errs(support=[row])
            self.assertTrue(any(f":{field}: " in x and x.startswith("V4") for x in e), (field, e))
        self.assertEqual(errs(support=[dict(ROW, statement="e.one-1500")]), [])

    def test_copy_statement_id(self):
        import yaml
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "brain/vnext").mkdir(parents=True)
            (root / "brain/entities.yaml").write_text("[]\n")
            st = {"id": "e.1500" + "usd", "assertion": {"claim": "ok"}}
            (root / "brain/vnext/e.yaml").write_text(yaml.safe_dump({"format": "f", "sources": {}, "statements": [st]}))
            e, _ = cv.check(root)
            self.assertTrue(any("brain/vnext/e.yaml" in x and ":id: amount" in x for x in e), e)

    def test_clean_ids_pass_journal(self):
        self.assertEqual(errs(journal=[{"id": "e.one#t1", "slot": "source", "note": "ok"}]), [])


class JournalNote(unittest.TestCase):
    def hit(self, note):
        return bool(cv.JOURNAL_NOTE.search(note))

    def test_strict_note_rule(self):
        for n in ("name" + " @ " + "host.com", "x at host.com", "1 5" + "00 u" + "sd", "usd " + "5", "2" + " million " + "eur", "3 dollars",
                  "8701" + "1234567", "call 12345" + "6789", "name" + "@x"):
            self.assertTrue(self.hit(n), n)
        for n in ("brain/vnext-support/a.yaml:12", "Checked against the page.", "section 3.2, p. 14", "see doc at the site", "2026-12-22"):
            self.assertFalse(self.hit(n), n)

    def test_note_rule_only_for_journal_notes(self):
        j = errs(journal=[{"id": "e.one", "note": "price 3 " + "euros"}])
        self.assertTrue(any("journal note" in x for x in j), j)
        s = errs(support=[dict(ROW, note="price 3 " + "euros")])
        self.assertFalse(any("journal note" in x for x in s), s)


class ClosedTree(unittest.TestCase):
    def v4(self, note):
        e = errs(support=[dict(ROW, note=note)])
        return [x for x in e if "closed source tree" in x]

    def test_private_inside_paths_and_urls(self):
        for n in ("see ./private/brain/x.yaml", "see /private/brain/x.yaml",
                  "https://github.com/" + ORG + "/ASRP_All_Memory/blob/x/private/brain/x.yaml", "(private/brain/x.yaml)"):
            self.assertTrue(self.v4(n), n)
        for n in ("a deprivate/ path", "private key discussion", "the privateer/ ship"):
            self.assertFalse(self.v4(n), n)

    def test_closed_sources_after_slash(self):
        self.assertTrue(self.v4("blob/x/sources/legal/contracts/a.pdf"))

    def test_v7_private_after_dot_slash(self):
        c = Closed(Path(__file__).resolve().parents[1])
        for u in ("see ./private/x.yaml", "see https://example.org/a/private/x.yaml"):
            self.assertTrue(c.refs(u), u)
        for u in ("deprivate/x", "a-private/x"):
            self.assertFalse(c.refs(u), u)

    def test_github_forms_without_scheme(self):
        c = Closed(Path(__file__).resolve().parents[1])
        for u in ("github.com/" + ORG + "/ASRP_Closed_Repo", "www.github.com/" + ORG + "/ASRP_Closed_Repo",
                  "raw.githubusercontent.com/" + ORG + "/ASRP_Closed_Repo/main/x.md",
                  "https://raw.githubusercontent.com/" + ORG + "/ASRP_Closed_Repo/main/x.md",
                  "api.github.com/repos/" + ORG + "/ASRP_Closed_Repo/contents/x", "codeload.github.com/" + ORG + "/ASRP_Closed_Repo/zip/main",
                  ORG.lower() + ".github.io/ASRP_Closed_Repo/"):
            self.assertTrue(c.refs(u), u)
        for u in ("github.com/" + ORG + "/ASRP_All_Memory", ORG + ".github.io/ASRP_All_Memory", "https://github.com/other-org/repo", "notgithub.com/" + ORG + "/ASRP_Closed_Repo"):
            self.assertFalse(c.refs(u), u)


if __name__ == "__main__":
    unittest.main()
