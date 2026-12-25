import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import import_corners as IC  # noqa: E402

LINKS = [{"from": "a", "type": "supports", "to": "b", "origin": "hub-claims:x"},
         {"from": "a", "type": "contradicts", "to": "c", "origin": "hub-claims:x"}]
HAND = [{"from": "h", "type": "cites", "to": "i"}]
FACTS = [{"id": "e.k-one", "claim": "x"}, {"id": "e.kc-two", "claim": "y"}]


def dump(x):
    return yaml.safe_dump(x, allow_unicode=True, sort_keys=False, width=120)


def write(path, text):
    path.write_text(text, encoding="utf-8")
    return path


class PutBlock(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())

    def test_a_block_after_an_emptied_fact_list_stays_valid_yaml(self):
        for mark in (IC.MARK, IC.CONTENT_MARK):
            p = write(self.d / "e.yaml", "entity: e\nfacts: []\n" + mark)
            IC.put_block(p, mark, FACTS)
            self.assertEqual(yaml.safe_load(p.read_text()), {"entity": "e", "facts": FACTS})

    def test_a_result_that_does_not_parse_is_never_written(self):
        p = write(self.d / "e.yaml", text := "entity: e\nfacts: {}\n" + IC.MARK)
        with self.assertRaises(yaml.YAMLError):
            IC.put_block(p, IC.MARK, FACTS)
        self.assertEqual(p.read_text(), text)

    def test_marked_file_is_idempotent_and_keeps_hand_records(self):
        text = (dump([{"from": "z", "type": "cites", "to": "y"}]) + IC.LINK_MARK + dump(LINKS)
                + IC.BLOCK_END + dump(HAND))
        p = write(self.d / "strong.yaml", text)
        IC.put_block(p, IC.LINK_MARK, LINKS)
        self.assertEqual(p.read_text(), text)
        IC.put_block(p, IC.LINK_MARK, LINKS)
        self.assertEqual(p.read_text(), text)
        data = yaml.safe_load(p.read_text())
        self.assertEqual(len(data), 4)

    def test_marked_file_replaces_block(self):
        p = write(self.d / "s.yaml", IC.LINK_MARK + dump(LINKS) + IC.BLOCK_END + dump(HAND))
        IC.put_block(p, IC.LINK_MARK, LINKS[:1])
        self.assertEqual(yaml.safe_load(p.read_text()), LINKS[:1] + HAND)

    def test_missing_marker_new_records_appended_once(self):
        p = write(self.d / "s.yaml", dump(HAND))
        IC.put_block(p, IC.LINK_MARK, LINKS)
        IC.put_block(p, IC.LINK_MARK, LINKS)   # now marked: no second copy
        self.assertEqual(yaml.safe_load(p.read_text()), HAND + LINKS)

    def test_missing_marker_with_existing_generated_links_refuses(self):
        text = dump(HAND + LINKS)
        p = write(self.d / "s.yaml", text)
        with self.assertRaises(SystemExit) as cm:
            IC.put_block(p, IC.LINK_MARK, LINKS)
        self.assertIn("marker is missing", str(cm.exception))
        self.assertEqual(p.read_text(), text)

    def test_missing_marker_with_existing_facts_refuses(self):
        text = "entity: e\nfacts:\n" + dump(FACTS)
        with self.assertRaises(SystemExit):
            IC.refuse_duplicates(text, FACTS, "f")
        IC.refuse_duplicates("entity: e\nfacts:\n- id: e.other\n  claim: z\n", FACTS, "f")   # no clash: fine


class RealFiles(unittest.TestCase):
    """The real data files: block boundaries, hand-kept records survive, an import of the same records changes nothing."""

    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        self.plan = {}
        for f in (ROOT / "brain/facts").glob("*.yaml"):
            t = f.read_text(encoding="utf-8")
            if IC.MARK not in t:
                continue
            i = t.index(IC.MARK) + len(IC.MARK)
            n = IC.BLOCK_RE.search(t, i)
            items = yaml.safe_load(t[i:n.start() if n else len(t)])
            cp = self.d / f.name
            cp.write_text(t, encoding="utf-8")
            self.plan[cp] = (f.stem, items)

    def test_block_holds_only_generated_facts(self):
        for cp, (ent, items) in self.plan.items():
            for x in items:
                self.assertTrue(str(x.get("origin", "")).startswith(("corner:", "hub-claim")), (cp.name, x["id"]))
            allf = yaml.safe_load(cp.read_text(encoding="utf-8"))["facts"]
            gen = {x["id"] for x in items}
            for x in allf:   # every generated-looking fact is inside the block
                if str(x.get("origin", "")).startswith("corner:"):
                    self.assertIn(x["id"], gen, (cp.name, x["id"]))

    def test_facts_path_keeps_hand_kept_and_is_byte_identical(self):
        before = {cp: cp.read_text(encoding="utf-8") for cp in self.plan}
        IC.check_blocks(self.plan, self.d / "none.yaml", None)
        IC.write_blocks(self.plan)
        self.assertEqual({cp: cp.read_text(encoding="utf-8") for cp in self.plan}, before)
        hub = yaml.safe_load((self.d / "research-hub.yaml").read_text(encoding="utf-8"))["facts"]
        for k in ("14-studies", "8-families", "5-public-studies", "10-dois"):
            self.assertIn(f"research-hub.registry-{k}", {x["id"] for x in hub})

    def test_facts_path_replaces_generated_and_keeps_registry(self):
        cp = self.d / "research-hub.yaml"
        ent, items = self.plan[cp]
        gen = {x["id"] for x in items}
        hand = [x for x in yaml.safe_load(cp.read_text(encoding="utf-8"))["facts"] if x["id"] not in gen]
        self.assertGreaterEqual(len([x for x in hand if x["id"].startswith("research-hub.registry-")]), 4)
        IC.write_blocks({cp: (ent, items[:3])})
        after = yaml.safe_load(cp.read_text(encoding="utf-8"))["facts"]
        self.assertEqual([x["id"] for x in after if x["id"] in gen], [x["id"] for x in items[:3]])
        self.assertEqual([x for x in after if x["id"] not in gen], hand)   # hand-kept facts: all there, unchanged

    def test_links_block_covers_all_hub_claims_links_and_is_byte_identical(self):
        src = ROOT / "brain/links/strong.yaml"
        t = src.read_text(encoding="utf-8")
        i = t.index(IC.LINK_MARK) + len(IC.LINK_MARK)
        n = IC.BLOCK_RE.search(t, i)
        block = yaml.safe_load(t[i:n.start()])
        allm = [l for l in yaml.safe_load(t) if str(l.get("origin", "")).startswith("hub-claims:")]
        self.assertEqual(block, allm)
        cp = self.d / "strong.yaml"
        cp.write_text(t, encoding="utf-8")
        IC.put_block(cp, IC.LINK_MARK, block)
        self.assertEqual(cp.read_text(encoding="utf-8"), t)
        self.assertEqual(sum(l.get("source") == "closed ASRP materials" for l in yaml.safe_load(t)), 235)  # 252 before 7 science-documents links got public sources, 245 before 11 more (#247), 234 before blood plasma contradicts saccharomyces lost its last public hub claim (#275)

    def test_no_partial_write_when_one_file_lacks_marker(self):
        bad = self.d / "bad.yaml"
        bad.write_text("entity: e\nfacts:\n- id: e.k-one\n  claim: x\n", encoding="utf-8")
        cp = self.d / "research-hub.yaml"
        before = cp.read_text(encoding="utf-8")
        plan = {cp: (cp.stem, self.plan[cp][1][:1]), bad: ("e", [{"id": "e.k-one", "claim": "y"}])}
        with self.assertRaises(SystemExit):
            IC.check_blocks(plan, self.d / "none.yaml", None)
        self.assertEqual(cp.read_text(encoding="utf-8"), before)

    def test_empty_block_keeps_both_markers(self):
        p = self.d / "s.yaml"
        p.write_text(IC.LINK_MARK + dump(LINKS) + IC.BLOCK_END + dump(HAND), encoding="utf-8")
        IC.put_block(p, IC.LINK_MARK, [])
        self.assertEqual(p.read_text(encoding="utf-8"), IC.LINK_MARK + IC.BLOCK_END + dump(HAND))
        IC.put_block(p, IC.LINK_MARK, LINKS)
        self.assertEqual(yaml.safe_load(p.read_text()), LINKS + HAND)


class MissingInput(unittest.TestCase):
    def test_no_hub_claims_file_leaves_links_untouched(self):
        d = Path(tempfile.mkdtemp())
        old = {"research-hub.kc-x": {"id": "research-hub.kc-x"}}
        facts, links = IC.claims_import(d, {}, public_text="- id: c-x\n", existing_facts=old)
        self.assertIsNone(links)
        self.assertEqual(facts, list(old.values()))

    def test_kc_facts_no_public_text_keeps_old(self):
        old = {"research-hub.kc-x": {"id": "research-hub.kc-x"}}
        self.assertEqual(IC.kc_facts([], None, old), list(old.values()))

    def test_kc_facts_public_text_without_public_claims_drops_stale(self):
        old = {"research-hub.kc-x": {"id": "research-hub.kc-x"}}
        self.assertEqual(IC.kc_facts([], [], old), [])
        new = [{"id": "research-hub.kc-y"}]
        self.assertEqual(IC.kc_facts(new, [{"from": "a"}], old), new)


def rec(frm, typ, to, day="2026-12-09"):
    return {"from": frm, "type": typ, "to": to, "source": "s", "status": "stated", "origin": f"agent:{day}", "note": "n"}


class PerCornerBlocks(unittest.TestCase):
    """Content-corner link blocks: one marker pair per corner, a run rewrites only its own corner."""

    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        self.ent_slug = {"media-documents": "media-documents", "asrp-press": "press"}
        self.A = [rec("media-documents", "part_of", "asrp-media"), rec("r", "qualifies", "media-documents")]
        self.P = [rec("asrp-press", "describes", "asrp"), rec("r", "undermines", "asrp-press")]
        self.HAND = [rec("x", "built_on", "y"), rec("media-documents", "cites", "asrp-press")]

    def legacy(self):
        text = dump(self.A[:1]) + dump(self.HAND[:1]) + dump(self.P[:1]) + dump(self.A[1:]) + dump(self.P[1:]) \
            + dump(self.HAND[1:])
        write(self.d / "strong.yaml", text)
        write(self.d / "weak.yaml", "")
        return text

    def test_adoption_moves_records_byte_identical_and_leaves_unattributed(self):
        old = self.legacy()
        rep = IC.adopt_legacy(self.d, self.ent_slug)
        new = (self.d / "strong.yaml").read_text()
        self.assertEqual(sorted(l for l in old.splitlines()), sorted(l for l in new.splitlines() if not l.startswith("#")))
        self.assertEqual(rep["strong"]["media-documents"], 2)
        self.assertEqual(rep["strong"]["press"], 2)
        self.assertEqual(rep["strong"]["left"], ["x built_on y", "media-documents cites asrp-press"])
        self.assertEqual(new.count(IC.BLOCK_END), 2)
        self.assertIn(IC.link_mark("press"), new)
        # the two left records stay above the blocks
        self.assertLess(new.index("built_on"), new.index(IC.link_mark("media-documents")))
        self.assertLess(new.index("cites"), new.index(IC.link_mark("media-documents")))

    def test_per_corner_rewrite_touches_only_its_block_and_is_idempotent(self):
        self.legacy()
        IC.adopt_legacy(self.d, self.ent_slug)
        p = self.d / "strong.yaml"
        before = p.read_text()
        IC.put_block(p, IC.link_mark("press"), self.P, end=True)
        self.assertEqual(p.read_text(), before)   # same items: byte-identical
        one = [rec("asrp-press", "describes", "asrp")]
        IC.put_block(p, IC.link_mark("press"), one, end=True)
        after = p.read_text()
        self.assertIn(IC.link_mark("media-documents") + dump(self.A), after)   # untouched block
        self.assertIn(dump(self.HAND[:1]), after)                              # hand-written record untouched
        self.assertNotIn("undermines", after)
        IC.put_block(p, IC.link_mark("press"), one, end=True)
        self.assertEqual(p.read_text(), after)
        self.assertEqual(after.count(IC.BLOCK_END), 2)

    def test_new_block_gets_both_markers(self):
        p = write(self.d / "s.yaml", dump(self.HAND))
        IC.put_block(p, IC.link_mark("press"), self.P, end=True)
        t = p.read_text()
        self.assertTrue(t.endswith(IC.BLOCK_END))
        IC.put_block(p, IC.link_mark("press"), self.P, end=True)
        self.assertEqual(p.read_text(), t)

    def test_missing_marker_with_legacy_records_is_an_error(self):
        text = self.legacy()
        with self.assertRaises(SystemExit) as cm:
            IC.check_block(self.d / "strong.yaml", IC.link_mark("press"), self.P)
        self.assertIn("marker is missing", str(cm.exception))
        self.assertEqual((self.d / "strong.yaml").read_text(), text)

    def test_adopt_legacy_refuses_when_blocks_exist(self):
        self.legacy()
        IC.adopt_legacy(self.d, self.ent_slug)
        text = (self.d / "strong.yaml").read_text()
        with self.assertRaises(SystemExit) as cm:
            IC.adopt_legacy(self.d, self.ent_slug)
        self.assertIn("one-time", str(cm.exception))
        self.assertEqual((self.d / "strong.yaml").read_text(), text)


class ContentCorner(unittest.TestCase):
    def test_a_closed_member_is_never_a_link(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            k = root / "knowledge"
            (k / "documents").mkdir(parents=True)
            write(k / "documents/a.yaml", "document: {id: a}\n")
            write(k / "manifest.yaml", "counts: {}\n")
            write(k / "sources.yaml", "sources: []\n")
            members = [{"finding": f, "relation": "supports"} for f in
                       ("closed", "some-corner:(closed ASRP materials)", "press:f-own", "uap:f-other")]
            write(k / "claims.yaml", dump({"claims": [{"id": "c-one", "claim_en": "One.", "claim_ru": "Одно.", "members": members,
                                                     "verification": {"semantic": "pass", "verified_by": "x"}}]}))
            with contextlib.redirect_stdout(io.StringIO()):
                got = IC.content_corner("press", root)
            self.assertEqual(got["research"], [("c-one", "uap", "supports", "uap:f-other")])


if __name__ == "__main__":
    unittest.main()
