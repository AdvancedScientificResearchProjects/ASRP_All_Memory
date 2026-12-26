import json
import os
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
sys.path.insert(0, str(ROOT / "tests"))
import schema_fixture  # noqa: E402

def rec(cid, rels):
    return f"- id: {cid}\n  claim_en: x\n  claim_ru: x\n  members:\n" + "".join(
        f"  - finding: {c}:f1\n    relation: {r}\n" for c, r in rels)


MEM = [("a", "same"), ("b", "supports"), ("c", "same")]
PUB = "claims:\n" + rec("c-one", MEM) + rec("c-two", MEM)   # c-one: lines 2-11, c-two: 12-21
LOC = "https://github.com/o/Closed/blob/" + "0" * 40 + "/knowledge/claims.yaml#L9"
KEY = ("ent-a", "supports", "ent-b")


def run_import(hub_ids, public=PUB, existing=None):
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "knowledge"
        d.mkdir()
        (d / "claims.yaml").write_text("claims:\n" + "".join(rec(i, MEM[:2]) for i in hub_ids))
        closed = {}
        with mock.patch.object(IC, "closed_locator", return_value=LOC):
            _, links = IC.claims_import(Path(t), {"a": "ent-a", "b": "ent-b"}, public_text=public, closed=closed, existing=existing)
    return links, closed


class ImporterMask(unittest.TestCase):
    def test_closed_only_claim_is_masked_and_located(self):
        links, closed = run_import(["c-secret"])   # not in the public registry at all
        self.assertEqual(links[0]["source"], "closed ASRP materials")
        self.assertEqual(closed, {"strong:ent-a|supports|ent-b": {"source": LOC}})

    def test_public_claim_on_another_line_is_repointed_not_masked(self):
        links, closed = run_import(["c-secret", "c-two"])   # hub line differs from the public line; first claim is closed
        self.assertEqual(links[0]["source"], "sources/research-hub/knowledge/claims.yaml:12-19")   # id line .. last a/b relation
        self.assertEqual(closed, {})

    def test_public_claim_cites_its_public_range(self):
        links, _ = run_import(["c-one"])
        self.assertEqual(links[0]["source"], "sources/research-hub/knowledge/claims.yaml:2-9")

    def test_settled_links_are_kept_on_rerun(self):
        pub_link = {"from": "ent-a", "type": "supports", "to": "ent-b", "source": "sources/research-hub/knowledge/claims.yaml:2-11",
                    "status": "stated", "origin": "hub-claims:x", "note": "hand-made, kept"}
        masked = {**pub_link, "source": "closed ASRP materials", "note": "masked by hand"}
        for old in (pub_link, masked):
            links, closed = run_import(["c-one"], existing={KEY: old})   # c-one is public: an existing mask is still never unmasked
            self.assertEqual(links, [old])
            self.assertEqual(closed, {})

    def test_the_147_style_links_are_unchanged(self):
        # public claim at another hub line: an existing public range that holds a linked claim stays byte-identical
        old = {"from": "ent-a", "type": "supports", "to": "ent-b", "source": "sources/research-hub/knowledge/claims.yaml:12-21",
               "status": "stated", "origin": "hub-claims:2026-12-07", "note": "agree on 2 hub claim(s): c-secret, c-two"}
        links, _ = run_import(["c-secret", "c-two"], existing={KEY: old})
        self.assertEqual(links, [old])

    def test_without_public_text_nothing_is_decided(self):
        links, closed = run_import(["c-one"], public=None)
        self.assertIsNone(links)
        self.assertEqual(closed, {})
        with tempfile.TemporaryDirectory() as t:   # no submodule, no gitlink, so no gh fallback either
            self.assertIsNone(SL.public_hub_claims_text(Path(t)))


    def test_note_names_only_public_claim_ids(self):
        links, _ = run_import(["c-secret", "c-two"])
        self.assertEqual(links[0]["note"], "agree on 2 hub claim(s): c-two, closed ASRP materials")
        links, _ = run_import(["c-secret"])
        self.assertEqual(links[0]["note"], "agree on 1 hub claim(s): closed ASRP materials")


class ClosedIds(unittest.TestCase):
    """The id of a closed hub claim or private-study finding is a descriptive sentence: a closed reference (V7)."""

    def closed(self, t, extra="hub_claims: [c-open]\nclosed_corners: [secret-study]\n"):
        (Path(t) / "rules").mkdir()
        (Path(t) / "rules/public-sources.yaml").write_text("public: []\n" + extra)
        return CS.Closed(Path(t))

    def test_closed_ids_are_references_and_public_ids_are_not(self):
        with tempfile.TemporaryDirectory() as t:
            refs = self.closed(t).refs
            self.assertEqual(refs("same as research-hub:c-shut-verdict, research-hub:c-open."), ["research-hub:c-shut-verdict"])
            self.assertEqual(refs("agree on 3 hub claim(s): c-shut-verdict, c-open, c-other …"), ["c-shut-verdict", "c-other"])
            self.assertEqual(refs("supports: secret-study:f-no-effect, open-study:f-x"), ["secret-study:f-no-effect"])
            self.assertEqual(refs("asrp.research-hub:c-shut"), ["asrp.research-hub:c-shut"])
            self.assertEqual(refs("agree on 2 hub claim(s): closed ASRP materials, c-shut"), ["c-shut"])
            self.assertEqual(refs("secret-study:f-p3-…-c6-no-effect"), ["secret-study:f-p3-…-c6-no-effect"])

    def test_other_ids_are_left_alone(self):
        with tempfile.TemporaryDirectory() as t:
            refs = self.closed(t).refs
            for s in ("from passing hub claim(s): c-own-claim", "Hub claim media-documents:c-own-claim", "corner:secret-study:p-2"):
                self.assertEqual(refs(s), [])

    def test_without_the_lists_nothing_changes(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(self.closed(t, "").refs("research-hub:c-shut-verdict secret-study:f-x"), [])

    def test_list_of_closed_ids_becomes_one_mask(self):
        with tempfile.TemporaryDirectory() as t, mock.patch.object(MC, "closed_refs", self.closed(t).refs):
            self.assertEqual(MC.mask_str("agree on 3 hub claim(s): c-shut, c-shut-verdict, c-open"),
                             "agree on 3 hub claim(s): closed ASRP materials, c-open")
            self.assertEqual(MC.mask_str("same: research-hub:c-shut, research-hub:c-shut-verdict; secret-study:f-a, secret-study:f-b x"),
                             "same: research-hub:(closed ASRP materials); secret-study:(closed ASRP materials) x")


class Ranges(unittest.TestCase):
    def test_claim_ranges_trim_trailing_blanks(self):
        r = SL.claim_ranges("claims:\n- id: c-x\n  a: 1\n\n\n- id: 'c-y'\n  a: 2\n\n")
        self.assertEqual(r, {"c-x": (2, 3), "c-y": (6, 7)})

    def test_link_range_ends_at_last_member_relation_of_the_corners(self):
        self.assertEqual(SL.link_range(PUB, "c-one", {"a", "b"}), (2, 9))
        self.assertEqual(SL.link_range(PUB, "c-one", {"a", "c"}), (2, 11))

    def run_git(self, d, *a):
        subprocess.run(["git", "-C", str(d), *a], check=True, capture_output=True,
                       env={**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull})

    def hub_clone(self, t, origin="https://github.com/o/Closed.git", push=True):
        d = Path(t) / "hub"
        (d / "knowledge").mkdir(parents=True)
        (d / "knowledge/claims.yaml").write_text("claims:\n" + rec("c-x", MEM) + "\n\n" + rec("c-y", MEM))
        self.run_git(d, "init", "-q")
        self.run_git(d, "add", "-A")
        self.run_git(d, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x")
        self.run_git(d, "remote", "add", "origin", origin)
        if push:
            self.run_git(d, "update-ref", "refs/remotes/origin/main", "HEAD")
        root = Path(t) / "root"
        (root / "rules").mkdir(parents=True)
        (root / "rules/public-repos.yaml").write_text("public: [ASRP_Research_Hub]\n")
        return d, root

    def loc(self, **kw):
        with tempfile.TemporaryDirectory() as t:
            d, root = self.hub_clone(t, **{k: v for k, v in kw.items() if k != "dirty"})
            if kw.get("dirty"):
                (d / "knowledge/claims.yaml").write_text("changed\n")
            sha = subprocess.run(["git", "-C", str(d), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
            return IC.closed_locator(d, d / "knowledge/claims.yaml", "c-x", root), sha

    def test_locator_range_and_trailing_blank_trim(self):
        got, sha = self.loc()
        self.assertEqual(got, f"https://github.com/o/Closed/blob/{sha}/knowledge/claims.yaml#L2-L11")   # c-x is 2-11; the 2 blanks are cut

    def test_locator_refused_for_public_dirty_or_unpushed(self):
        self.assertIsNone(self.loc(origin="https://github.com/o/ASRP_Research_Hub.git")[0])
        self.assertIsNone(self.loc(dirty=True)[0])
        self.assertIsNone(self.loc(push=False)[0])
        self.assertIsNone(self.loc(origin="/some/local/path")[0])


class MaskTool(unittest.TestCase):
    def test_mapped_masked_source_stays_but_other_fields_are_masked(self):
        with tempfile.TemporaryDirectory() as t:
            tp = Path(t)
            (tp / "brain/links").mkdir(parents=True)
            (tp / "brain/facts").mkdir()
            link = {"from": "a", "type": "supports", "to": "b", "source": "closed ASRP materials",
                    "note": "see ext/Closed_Repo/README.md:1"}
            (tp / "brain/links/strong.yaml").write_text(yaml.safe_dump([link]))
            (tp / "brain/links/weak.yaml").write_text("[]\n")
            cmap = tp / "private/brain/closed-sources.yaml"
            loc = "https://github.com/o/r/blob/1/f#L1"
            CS.write_map({"facts": {}, "links": {"strong:a|supports|b": {"source": loc}}}, cmap)
            with mock.patch.object(MC, "ROOT", tp), mock.patch.object(MC, "MAP", cmap), \
                    mock.patch.object(sys, "argv", ["mask", "--write"]):
                MC.main()
            out = yaml.safe_load((tp / "brain/links/strong.yaml").read_text())
            self.assertEqual(out, [{**link, "note": "see closed ASRP materials"}])
            self.assertEqual(CS.read_map(cmap)["links"]["strong:a|supports|b"],
                             {"source": loc, "note": "see ext/Closed_Repo/README.md:1"})

    def test_a_rewrite_keeps_the_markers_of_generated_blocks(self):
        with tempfile.TemporaryDirectory() as t:
            tp = Path(t)
            for d in ("brain/links", "brain/facts", "private/brain/facts"):
                (tp / d).mkdir(parents=True)
            shut = "see ext/Closed_Repo/README.md:1"
            (tp / "brain/facts/e.yaml").write_text(
                f"entity: e\nvisibility: public\nfacts:\n- id: e.a\n  claim: {shut}\n{IC.MARK}- id: e.move\n  claim: {shut}\n"
                f"- id: e.b\n  claim: open\n{IC.BLOCK_END}- id: e.c\n  claim: open\n")
            (tp / "brain/links/strong.yaml").write_text(
                f"- {{from: a, type: supports, to: b, note: {shut}}}\n{IC.LINK_MARK}- {{from: c, type: supports, to: d}}\n{IC.BLOCK_END}")
            (tp / "brain/links/weak.yaml").write_text("[]\n")
            (tp / "dec.yaml").write_text("- {id: e.a, decision: keep}\n- {id: e.move, decision: move}\n")
            cmap = tp / "private/brain/closed-sources.yaml"
            CS.write_map({"facts": {}, "links": {}}, cmap)
            with mock.patch.object(MC, "ROOT", tp), mock.patch.object(MC, "MAP", cmap), \
                    mock.patch.object(sys, "argv", ["mask", "--write", "--decisions", str(tp / "dec.yaml")]):
                MC.main()
            self.assertEqual((tp / "brain/facts/e.yaml").read_text(),
                             "entity: e\nvisibility: public\nfacts:\n- id: e.a\n  claim: see closed ASRP materials\n"
                             f"{IC.MARK}- id: e.b\n  claim: open\n{IC.BLOCK_END}- id: e.c\n  claim: open\n")
            self.assertEqual((tp / "brain/links/strong.yaml").read_text(),
                             "- from: a\n  type: supports\n  to: b\n  note: see closed ASRP materials\n"
                             f"{IC.LINK_MARK}- from: c\n  type: supports\n  to: d\n{IC.BLOCK_END}")


class Checker(unittest.TestCase):
    def test_past_eof_hub_locator_is_an_error_and_masked_is_not(self):
        base = {"from": "asrp-art", "type": "supports", "to": "asrp-drift", "status": "stated"}
        links = [{**base, "source": SL.HUB_CLAIMS + ":99999"}, {**base, "source": SL.HUB_CLAIMS + ":90-99999"}, {**base, "source": "closed ASRP materials"}]
        rc, out = schema_fixture.schema(lambda p: links if p.endswith("brain/links/strong.yaml") else None)
        err = [e for e in out.splitlines() if "past the end of the public" in e]
        self.assertEqual(rc, 1)
        self.assertEqual(len(err), 2)   # the start past EOF and the range end past EOF; the mask is fine


class RefreshGuard(unittest.TestCase):
    def test_refresh_reads_only_fact_sources_with_public_prefixes(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "docs/data").mkdir(parents=True)
            (Path(t) / "docs/data/memory.json").write_text(json.dumps({"facts": [
                {"source": "closed ASRP materials"}, {"source": "sources/a/b.md:1"}, {"source": "ext/R/x:2"}], "links": [
                {"source": "closed ASRP materials"}]}))
            self.assertEqual(RS.sources(Path(t)), ["sources/a/b.md:1", "ext/R/x:2"])

    def test_refresh_reads_additional_sources_of_exported_facts(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / "docs/data").mkdir(parents=True)
            (root / "brain/facts").mkdir(parents=True)
            (root / "rules").mkdir()
            (root / "docs/data/memory.json").write_text(json.dumps({"facts": [
                {"id": "demo.public", "source": "sources/public/main.md:1", "checked": "2026-12-26"}]}))
            (root / "rules/public-sources.yaml").write_text("public: [{path: sources/public}]\n")
            (root / "rules/public-repos.yaml").write_text("public: [AlsoRepo]\n")
            (root / "brain/facts/demo.yaml").write_text(yaml.safe_dump({"facts": [
                {"id": "demo.public", "also": ["sources/public/extra.md:2", "sources/closed/details.md:3",
                                               "ext/alsorepo/Guide.md:4"]},
                {"id": "demo.internal", "also": ["sources/public/internal.md:4"]},
            ]}))
            self.assertEqual(RS.sources(root), ["sources/public/main.md:1", "sources/public/extra.md:2",
                                                "ext/alsorepo/Guide.md:4"])
            facts = RS.citation_facts(root)
            self.assertEqual(RS.ext_citation_facts(facts, {"alsorepo": "AlsoRepo"}), {"AlsoRepo": [facts[0]]})
            self.assertEqual(facts[0]["checked"], "2026-12-26")


if __name__ == "__main__":
    unittest.main()
