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
