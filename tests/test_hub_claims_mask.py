import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import closed_sources as CS  # noqa: E402
import import_corners as IC  # noqa: E402
import mask_closed_sources as MC  # noqa: E402
import refresh_source_lines as RS  # noqa: E402
import source_links as SL  # noqa: E402

PUBLIC = "claims:\n- id: c-one\n  claim_en: x\n- id: c-two\n  claim_en: y\n"   # c-one at line 2, c-two at line 4
CLOSED = PUBLIC + "- id: c-secret\n  claim_en: z\n"                           # c-secret at line 6, not in the public file
MEMBERS = ("  members:\n  - {finding: 'a:f1', relation: same}\n  - {finding: 'b:f1', relation: same}\n")


def hub(tmp, ids):
    d = Path(tmp) / "knowledge"
    d.mkdir()
    text = "claims:\n" + "".join(f"- id: {i}\n  claim_en: x\n  claim_ru: x\n{MEMBERS}" for i in ids)
    (d / "claims.yaml").write_text(text)
    return Path(tmp), d / "claims.yaml"


class ImporterMask(unittest.TestCase):
    def run_import(self, ids, public_ids):
        with tempfile.TemporaryDirectory() as t1, tempfile.TemporaryDirectory() as t2:
            h, _ = hub(t1, ids)
            _, pub = hub(t2, public_ids)
            closed = {}
            with mock.patch.object(IC, "closed_locator", return_value="https://x/blob/" + "0" * 40 + "/knowledge/claims.yaml#L9"):
                _, links = IC.claims_import(h, {"a": "ent-a", "b": "ent-b"}, public_text=pub.read_text(), closed=closed)
        return links, closed

    def test_closed_only_claim_is_masked_and_located(self):
        links, closed = self.run_import(["c-secret"], ["c-one"])   # c-secret is only in the closed registry
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0]["source"], "closed ASRP materials")
        self.assertEqual(list(closed), ["strong:ent-a|supports|ent-b"])

    def test_closed_claim_first_in_registry_is_masked(self):
        links, closed = self.run_import(["c-secret", "c-one"], ["c-one"])   # the cited (first) claim sits on another public line
        self.assertEqual(links[0]["source"], "closed ASRP materials")
        links, closed = self.run_import(["c-one", "c-secret"], ["c-one"])   # the cited claim is public: unchanged
        self.assertEqual(links[0]["source"], "sources/research-hub/knowledge/claims.yaml:2")

    def test_public_claim_keeps_its_path(self):
        links, closed = self.run_import(["c-one", "c-two"], ["c-one", "c-two"])
        self.assertEqual(links[0]["source"], "sources/research-hub/knowledge/claims.yaml:2")
        self.assertEqual(closed, {})

    def test_cache_only_mode_masks_past_eof(self):
        with mock.patch.object(SL.Links, "check", return_value=(None, "line beyond EOF (9 > 4)")):
            self.assertFalse(SL.hub_claim_public("c-x", 9, ROOT / "nonexistent"))
        with mock.patch.object(SL.Links, "check", return_value=(None, "not in line cache")):
            self.assertTrue(SL.hub_claim_public("c-x", 9, ROOT / "nonexistent"))


class MaskTool(unittest.TestCase):
    def test_mapped_masked_link_is_never_unmasked(self):
        with tempfile.TemporaryDirectory() as t:
            tp = Path(t)
            (tp / "brain/links").mkdir(parents=True)
            (tp / "brain/facts").mkdir()
            link = {"from": "a", "type": "supports", "to": "b", "source": "closed ASRP materials",
                    "note": "see sources/research-hub/studies/x/knowledge/argument.yaml:3 and ext/Closed_Repo/README.md:1"}
            (tp / "brain/links/strong.yaml").write_text(yaml.safe_dump([link]))
            (tp / "brain/links/weak.yaml").write_text("[]\n")
            cmap = tp / "private/brain/closed-sources.yaml"
            CS.write_map({"facts": {}, "links": {"strong:a|supports|b": {"source": "https://github.com/o/r/blob/1/f#L1"}}}, cmap)
            before = cmap.read_text()
            with mock.patch.object(MC, "ROOT", tp), mock.patch.object(MC, "MAP", cmap), \
                    mock.patch.object(sys, "argv", ["mask", "--write"]):
                MC.main()
            self.assertEqual(yaml.safe_load((tp / "brain/links/strong.yaml").read_text()), [link])
            self.assertEqual(cmap.read_text(), before)


class Checker(unittest.TestCase):
    def test_past_eof_hub_locator_is_an_error_and_masked_is_not(self):
        import check as C
        base = {"from": "asrp-art", "type": "supports", "to": "asrp-drift", "status": "stated"}
        links = [{**base, "source": SL.HUB_CLAIMS + ":99999"}, {**base, "source": "closed ASRP materials"}]
        real = C.ld
        C.ld = lambda p: links if str(p).endswith("brain/links/strong.yaml") else real(p)
        try:
            with mock.patch("sys.stdout", new_callable=io.StringIO) as out:
                rc = C.schema()
            err = [e for e in out.getvalue().splitlines() if "past the end of the public" in e]
            self.assertEqual(rc, 1)
        finally:
            C.ld = real
        self.assertEqual(len(err), 1)
        self.assertIn(":99999", err[0])


class RefreshGuard(unittest.TestCase):
    def test_refresh_reads_only_fact_sources_with_public_prefixes(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "docs/data").mkdir(parents=True)
            (Path(t) / "docs/data/memory.json").write_text(json.dumps({"facts": [
                {"source": "closed ASRP materials"}, {"source": "sources/a/b.md:1"}, {"source": "ext/R/x:2"}], "links": [
                {"source": "closed ASRP materials"}]}))
            self.assertEqual(RS.sources(Path(t)), ["sources/a/b.md:1", "ext/R/x:2"])


if __name__ == "__main__":
    unittest.main()
