import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import import_corners as IC  # noqa: E402
import source_links as SL  # noqa: E402


def rec(cid):
    return f"- id: {cid}\n  claim_en: x {cid}\n  claim_ru: y\n  members:\n  - finding: a:f1\n    relation: same\n  - finding: b:f1\n    relation: supports\n"


PUB = "claims:\n" + rec("c-one") + rec("c-two")      # c-one line 2, c-two line 10
HUB = "claims:\n" + rec("c-two") + rec("c-one")      # hub order differs
LOC = "https://github.com/o/Closed/blob/" + "0" * 40 + "/knowledge/claims.yaml#L9"


def run(hub_ids, public=PUB, existing_facts=None, loc=LOC, private=None):
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "knowledge"
        d.mkdir()
        (d / "claims.yaml").write_text("claims:\n" + "".join(rec(i) for i in hub_ids))
        with mock.patch.object(IC, "closed_locator", return_value=loc), mock.patch("sys.stdout", new_callable=io.StringIO) as out:
            facts, _ = IC.claims_import(Path(t), {"a": "ent-a", "b": "ent-b"}, public_text=public, existing={},
                                        existing_facts=existing_facts, private_facts=private)
    return facts, out.getvalue()


class KcFacts(unittest.TestCase):
    def test_public_claim_cites_its_public_line(self):
        facts, _ = run(["c-two", "c-one"])
        self.assertEqual({f["id"]: f["source"] for f in facts},
                         {"research-hub.kc-two": SL.HUB_CLAIMS + ":10", "research-hub.kc-one": SL.HUB_CLAIMS + ":2"})

    def test_same_line_existing_fact_is_kept_byte_for_byte(self):
        old = run(["c-one"])[0][0]
        old = {**old, "as_of": "2020-01-01", "checked": "2020-01-01"}
        facts, _ = run(["c-one"], existing_facts={old["id"]: old})
        self.assertIs(facts[0], old)

    def test_claim_on_another_public_line_is_repointed(self):
        old = {**run(["c-one"])[0][0], "source": SL.HUB_CLAIMS + ":6"}
        facts, _ = run(["c-one"], existing_facts={old["id"]: old})
        self.assertEqual(facts[0]["source"], SL.HUB_CLAIMS + ":2")

    def test_closed_only_claim_has_no_public_fact_and_goes_private(self):
        priv = []
        facts, _ = run(["c-one", "c-closed"], private=priv)
        self.assertEqual([f["id"] for f in facts], ["research-hub.kc-one"])
        self.assertEqual([(f["id"], f["source"]) for f in priv], [("research-hub.kc-closed", LOC)])

    def test_closed_only_claim_without_locator_is_skipped_with_warning(self):
        priv = []
        facts, out = run(["c-closed"], loc=None, private=priv)
        self.assertEqual((facts, priv), ([], []))
        self.assertIn("no public fact research-hub.kc-closed", out)

    def test_no_public_text_leaves_existing_facts_and_writes_none_new(self):
        old = run(["c-one"])[0][0]
        facts, _ = run(["c-one", "c-new"], public=None, existing_facts={old["id"]: old})
        self.assertEqual(facts, [old])


class KcChecker(unittest.TestCase):
    TEXT = PUB

    def test_right_id_passes(self):
        self.assertIsNone(SL.kc_source_error("research-hub.kc-two", SL.HUB_CLAIMS + ":10", self.TEXT))

    def test_wrong_id_is_flagged(self):
        self.assertIn("does not hold", SL.kc_source_error("research-hub.kc-two", SL.HUB_CLAIMS + ":2", self.TEXT))
        self.assertIn("does not hold", SL.kc_source_error("research-hub.kc-two", SL.HUB_CLAIMS + ":3", self.TEXT))

    def test_past_eof_is_flagged_with_and_without_text(self):
        self.assertIn("past the end", SL.kc_source_error("research-hub.kc-two", SL.HUB_CLAIMS + ":99", self.TEXT))
        self.assertIn("past the end", SL.kc_source_error("research-hub.kc-two", SL.HUB_CLAIMS + ":99", None, 21))
        self.assertIsNone(SL.kc_source_error("research-hub.kc-two", SL.HUB_CLAIMS + ":10", None, 21))   # no text: EOF only

    def test_schema_flags_past_eof_kc_source(self):
        import check as C
        fact = {"id": "research-hub.kc-x", "claim": "c", "status": "stated", "source": SL.HUB_CLAIMS + ":99999", "external": "no",
                "as_of": "2026-01-01", "checked": "2026-01-01"}
        real = C.ld
        C.ld = lambda p: {"entity": "research-hub", "facts": [fact]} if str(p).endswith("brain/facts/research-hub.yaml") else real(p)
        try:
            with mock.patch("sys.stdout", new_callable=io.StringIO) as out:
                rc = C.schema()
            err = [e for e in out.getvalue().splitlines() if "kc-x" in e and "past the end" in e]
        finally:
            C.ld = real
        self.assertEqual((rc, len(err)), (1, 1))


if __name__ == "__main__":
    unittest.main()


class PrivateWrite(unittest.TestCase):
    def fact(self, loc, **kw):
        return {"id": "research-hub.kc-x", "claim": "c", "source": loc, **kw}

    def test_new_private_file_is_internal(self):
        with tempfile.TemporaryDirectory() as t:
            pf = Path(t) / "b/facts/research-hub.yaml"
            IC.write_private_facts(pf, [self.fact(LOC)])
            d = IC.yaml.safe_load(pf.read_text())
        self.assertEqual((d["entity"], d["visibility"], len(d["facts"])), ("research-hub", "internal", 1))

    def test_existing_private_fact_is_merged_or_kept(self):
        with tempfile.TemporaryDirectory() as t:
            pf = Path(t) / "research-hub.yaml"
            IC.write_private_facts(pf, [self.fact(LOC, manual="keep", claim="old")])
            IC.write_private_facts(pf, [self.fact(LOC)])                       # same range: kept as is
            self.assertEqual(IC.yaml.safe_load(pf.read_text())["facts"][0]["claim"], "old")
            IC.write_private_facts(pf, [self.fact(LOC.replace("#L9", "#L20"))])   # range changed: merged
            f = IC.yaml.safe_load(pf.read_text())["facts"]
        self.assertEqual((len(f), f[0]["manual"], f[0]["claim"], f[0]["source"].endswith("#L20")), (1, "keep", "c", True))


class KcCheckOffline(unittest.TestCase):
    def schema(self, text, n_lines):
        import check as C
        fact = {"id": "research-hub.kc-x", "claim": "c", "status": "stated", "source": SL.HUB_CLAIMS + ":5", "external": "no",
                "as_of": "2026-01-01", "checked": "2026-01-01"}
        real = C.ld
        C.ld = lambda p: {"entity": "research-hub", "facts": [fact]} if str(p).endswith("brain/facts/research-hub.yaml") else real(p)
        RealLinks = SL.Links

        def links(root=None):
            L = RealLinks(root) if root else RealLinks()
            L.mods, L.sha = {"sources/research-hub": "x"}, {"sources/research-hub": "y"}
            L.files = {**L.files, "x@y": {"knowledge/claims.yaml": n_lines}} if n_lines else L.files
            return L
        try:
            with mock.patch.object(SL, "kc_public_text", return_value=text), mock.patch.object(SL, "Links", links), \
                    mock.patch("sys.stdout", new_callable=io.StringIO) as out:
                C.schema()
        finally:
            C.ld = real
        return [l for l in out.getvalue().splitlines() if "kc-x" in l]

    def test_no_text_no_count_warns_not_errors(self):
        got = self.schema(None, None)
        self.assertTrue(any("not checked" in l for l in got), got)
        self.assertFalse(any("past the end" in l or "does not hold" in l for l in got))

    def test_count_alone_checks_eof(self):
        self.assertTrue(any("past the end" in l for l in self.schema(None, 3)))

    def test_gh_failure_is_none_not_an_exception(self):
        with mock.patch.object(SL, "public_hub_claims_text", side_effect=FileNotFoundError("gh")):
            self.assertIsNone(SL.kc_public_text(Path("/nonexistent")))
