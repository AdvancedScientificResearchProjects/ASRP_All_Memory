# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""tools/grounds.py on small made-up repositories (ADR-0018). Offline; every repository is built in a temporary folder."""
import contextlib
import copy
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import grounds as G  # noqa: E402

ENV = {**os.environ, **{f"GIT_{w}_{k}": v for w in ("AUTHOR", "COMMITTER") for k, v in (("NAME", "t"), ("EMAIL", "t"))},
       "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
SECRET = "secret-study:f-the-hidden-result"


def git(d, *a):
    return subprocess.run(["git", "-C", str(d), *a], check=True, capture_output=True, text=True, env=ENV).stdout.strip()


def finding(i, en, loc, source="own", **kw):
    return {"id": i, "claim_en": en, "claim_ru": "ру " + en, "record_status": "stated", "evidence_level": "E1",
            "evidence": [{"source": source, "locator": loc, "quote": "qqq", "relation": "supports"}], **kw}


def corner(key, **files):
    return {f"knowledge/{n}.yaml": {"standard": "asrp-knowledge/1.2", "corner": key, **d} for n, d in files.items()}


class World:
    """memory + study (primary data) + hub (claims) + journal (article with marks)."""

    def __init__(self, tmp):
        self.t = Path(tmp)
        self.files = {
            "ASRP_All_Memory": {
                "rules/repos.yaml": {"closed_ids": "warn", "corners": [
                    {"key": "study", "repo": "Study", "kind": "study", "mounts": ["sources/study"]},
                    {"key": "hub", "repo": "Hub", "kind": "hub", "mounts": ["ext/Hub"]},
                    {"key": "journal", "repo": "Journal", "kind": "journal", "mounts": ["sources/journal"]},
                    {"key": "press", "repo": "Press", "kind": "channel"}]},
                "rules/public-repos.yaml": {"public": ["Study", "Hub", "Journal", "Press"]},
                "brain/evidence.yaml": {"families": {"x": {"series": ["one"]}}, "roots": [
                    {"root": "series:one", "corner": "study", "path": "data/"},
                    {"root": "doc:spec", "corner": "study", "path": "archive/spec.md", "pin_required": True}]},
                "brain/conflicts.yaml": {"entries": []},
                "brain/facts/a.yaml": {"entity": "a", "visibility": "public", "facts": [
                    {"id": "a.data", "claim": "Data say so.", "status": "stated", "source": "sources/study/data/t.csv:1"},
                    {"id": "a.refuted", "claim": "Wrong.", "status": "refuted", "source": "sources/study/data/t.csv:2"},
                    {"id": "a.card", "claim": "Card says 5.", "status": "stated", "source": "ext/Hub/data/card.yaml:1"},
                    {"id": "a.open", "claim": "Unknown.", "status": "open", "source": "https://example.org/x"},
                    {"id": "a.child", "claim": "Child.", "status": "stated", "source": None, "derived_from": ["a.data"]}]},
                "brain/facts/z.yaml": {"entity": "z", "visibility": "internal", "facts": [
                    {"id": "z.hidden", "claim": "Hidden fact.", "status": "stated", "source": "https://example.org/h"}]},
            },
            "Study": {"data/t.csv": "1\n", "data/README.md": "# readme\n", "guide/G.md": "guide\n", "archive/spec.md": "spec\n",
                      **corner("study", sources={"sources": [{"id": "own", "kind": "own-publication", "publisher_affiliation": "asrp-affiliated"},
                                                             {"id": "out", "kind": "article", "publisher_affiliation": "independent", "retracted": "no", "title": "T", "ids": {"doi": "10.1000/x"}}]},
                               findings={"findings": [finding("f-data", "Gemini picked 11 of 19.", "data/t.csv:1"), finding("f-guide", "Guide only.", "guide/G.md:1"),
                                                      finding("f-readme", "Readme only.", "data/README.md:1"), finding("f-out", "Outside.", "guide/G.md:1", "out"),
                                                      finding("f-spec", "Planned.", "archive/spec.md:1")]})},
            "Hub": {"data/card.yaml": {"n": 5, "caveat_en": "All of it is a hypothesis. More.", "caveat_ru": "Всё это гипотеза. Ещё.",
                                       "studies": [{"slug": "s-a", "summary_en": "Alpha."}, {"slug": "s-b", "summary_en": "Beta."}], "planned_en": ["One.", "Two."]},
                    **corner("hub", claims={"claims": [{"id": "c-main", "claim_en": "Main.", "claim_ru": "Главное.", "members": [
                        {"finding": "study:f-data", "relation": "supports"}, {"finding": "study:f-out", "relation": "same"}]}]})},
            "Journal": {"doc/content.en.md": "# T\n\nThe order is robust.<!-- /claim:f-robust --> Next *sentence* here.\n",
                        "doc/content.ru.md": "# T\n\nПорядок устойчив.<!-- /claim:f-robust --> Далее.\n",
                        "KEEP_en.md": "Protected original text.\n", "KEEP_ru.md": "Защищённый оригинал.\n",
                        **corner("journal", findings={"findings": [finding("f-robust", "The order is robust.", "doc/content.en.md:3")]},
                                 documents={"documents": [{"id": "d-art", "path": "doc", "thesis_en": "Thesis.", "thesis_ru": "Тезис.", "links_research": [
                                     {"target": "hub:c-main", "relation": "disputed_by", "finding": "f-robust", "strength": "direct"}]}]})},
            "Press": corner("press", findings={"findings": [finding("f-news", "Filed on 1 May.", "x.md:1", "o")]}, sources={"sources": [{"id": "o", "kind": "article", "ids": {"doi": "10.1000/y"}}]}),
        }
        for r in self.files:
            (self.t / r).mkdir(parents=True)
            git(self.t / r, "init", "-q", "-b", "main")
            self.commit(r)
        self.grounds("Hub", "hub")
        self.grounds("Journal", "journal", marks=[{"id": "f-robust", "at": "doc/content.en.md",
                                                   "sha": {"en": G.h1("The order is robust."), "ru": G.h1("Порядок устойчив.")}}])

    def commit(self, repo, main=True):
        d = self.t / repo
        for p, c in self.files[repo].items():
            (d / p).parent.mkdir(parents=True, exist_ok=True)
            (d / p).write_text(c if isinstance(c, str) else yaml.safe_dump(c, allow_unicode=True, sort_keys=False), encoding="utf-8")
        for p in git(d, "ls-files").splitlines():
            if p not in self.files[repo] and (d / p).is_file() and not (d / p).is_symlink():
                (d / p).unlink()
        git(d, "add", "-A")
        git(d, "commit", "-q", "--allow-empty", "-m", "c")
        if main:
            git(d, "update-ref", "refs/remotes/origin/main", "HEAD")
        return git(d, "rev-parse", "HEAD")

    def grounds(self, repo, key, main=True, **kw):
        self.files[repo]["knowledge/grounds.yaml"] = {"standard": "asrp-knowledge/1.4", "corner": key, "enforce": "warn", "marks": [],
                                                      "statements": [], "edges": [], "retired": [], **kw}
        return self.commit(repo, main)

    def cfg(self):
        return G.Config(self.t / "ASRP_All_Memory")

    def inputs(self):
        return G.Inputs(self.t, self.t / "cache", offline=True)

    def check(self, repo):
        e, w, f, s, n, _ = G.check(self.cfg(), self.inputs(), self.t / repo)
        return e, w, f, s, n

    def graph(self):
        return G.build(self.cfg(), self.inputs())

    def pin(self, target):
        g = self.graph()
        k = G.address(g.cfg, "", target)
        return {"commit": g.read[k.split(":", 1)[0]], "sha": g.nodes[k].sha}

    def rel(self, target, rel="relies_on", pin=True, **kw):
        return {"rel": rel, "target": target, **({"pin": self.pin(target)} if pin else {}), "checked": {"by": "agent:x", "at": "2026-12-24", "verdict": "holds"}, **kw}

    def field(self, *grounds, basis="grounded", **kw):
        return {"id": "s-n", "at": "data/card.yaml", "field": "n", "kind": "number", "basis": basis, "grounds": list(grounds), **kw}


class Case(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        t = tempfile.TemporaryDirectory()
        cls.addClassCleanup(t.cleanup)
        cls.template = World(Path(t.name) / "w")

    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.w = copy.deepcopy(self.template)
        self.w.t = Path(t.name) / "w"
        shutil.copytree(self.template.t, self.w.t, symlinks=True)

    def has(self, rows, *parts):
        self.assertTrue(any(all(p in r for p in parts) for r in rows), (parts, rows))

    def clean(self, repo):
        e, *_ = self.w.check(repo)
        self.assertEqual(e, [])


class Marks(Case):
    def test_baseline_has_no_errors(self):
        for r in ("Hub", "Journal"):
            self.clean(r)

    def test_sentence_changed_record_not(self):
        f = self.w.files["Journal"]
        f["doc/content.en.md"] = f["doc/content.en.md"].replace("is robust", "is not robust")
        self.w.commit("Journal")
        self.has(self.w.check("Journal")[0], "K32", "f-robust", "en")

    def test_russian_mark_lost(self):
        f = self.w.files["Journal"]
        f["doc/content.ru.md"] = f["doc/content.ru.md"].replace("<!-- /claim:f-robust -->", "")
        self.w.commit("Journal")
        self.has(self.w.check("Journal")[0], "K26", "content.ru.md", "missing")

    def test_mark_first_in_block_unclosed_undeclared_repeated(self):
        f = self.w.files["Journal"]
        base = f["doc/content.en.md"]
        for text, want in (("\n<!-- claim:x -->Bold<!-- /claim:x -->\n", "first in its block"), ("\na <!-- claim:y -->b\n", "not closed"),
                           ("\na <!-- claim:z -->b<!-- /claim:z -->\n", "not declared"), ("\nb<!-- /claim:f-robust -->\n", "repeated")):
            f["doc/content.en.md"] = base + text
            self.w.commit("Journal")
            self.has(self.w.check("Journal")[0], "K26", want)

    def test_one_language_only(self):
        f = self.w.files["Journal"]
        f["R.md"] = "Начало. <!-- claim:f-robust -->Порядок устойчив.<!-- /claim:f-robust -->\n"
        m = {"id": "f-robust", "at": "R.md", "sha": {"en": None, "ru": G.h1("Порядок устойчив.")}}
        f["doc/content.en.md"], f["doc/content.ru.md"] = "# T\n\nx\n\nqqq\n", "# T\n"
        self.w.grounds("Journal", "journal", marks=[m])
        self.clean("Journal")
        m["sha"]["ru"] = G.h1("Другое.")
        self.w.grounds("Journal", "journal", marks=[m])
        self.has(self.w.check("Journal")[0], "K32", "ru")
        m["sha"] = {"en": None, "ru": None}
        self.w.grounds("Journal", "journal", marks=[m])
        self.has(self.w.check("Journal")[0], "K26", "no hash")

    def test_language_cannot_be_lost_silently(self):
        f = self.w.files["Journal"]
        ru = f.pop("doc/content.ru.md")
        self.w.commit("Journal")
        self.has(self.w.check("Journal")[0], "K26", "content.ru.md does not exist")
        f["doc/content.ru.md"] = ru
        m = f["knowledge/grounds.yaml"]["marks"][0]
        for lang in ("en", "ru"):
            self.w.grounds("Journal", "journal", marks=[{**m, "sha": {**m["sha"], lang: None}}])
            self.has(self.w.check("Journal")[0], "K26", f"sha.{lang} is null")
        f["A_en.md"], f["A_ru.md"] = "x\n\nThe order is robust.<!-- /claim:f-robust -->\n", "x\n\nИначе.<!-- /claim:f-robust -->\n"
        self.w.grounds("Journal", "journal", marks=[m, {**m, "at": "A_en.md"}])
        self.has(self.w.check("Journal")[0], "K32", "A_en.md", "ru sentence")

    def test_declared_id_in_an_undeclared_file(self):
        self.w.files["Journal"]["README.md"] = "x\n\nThe order is refuted.<!-- /claim:f-robust -->\n"
        self.w.commit("Journal")
        self.has(self.w.check("Journal")[0], "K32", "README.md", "f-robust differs")
        self.assertTrue(G._copy("{{N}} studies in **{{F}}** families", "14 studies in 8 families"))
        self.assertFalse(G._copy("{{N}} studies in {{F}} families", "14 studies in no family"))
        self.assertFalse(G._copy("We have {{N}} items.", "We have refuted it. There are no items."))
        self.assertFalse(G._copy("We have {{N}} items.", "We have refuted all of it and there are no items."))
        for v in ("0.05", "7.3%", "1.4.0", "asrp.science", "24 December 2026"):
            self.assertTrue(G._copy("Value {{N}} here.", f"Value {v} here."), v)
        self.w.files["Journal"]["README.md"] = "x\n\nThe order is robust.<!-- /claim:f-robust -->\n"
        self.w.commit("Journal")
        self.clean("Journal")

    def test_example_in_code_is_not_a_mark(self):
        self.w.files["Journal"]["AGENTS.md"] = "Write `<!-- claim:id -->`.\n\n```\n<!-- claim:id2 -->\n```\n"
        self.w.commit("Journal")
        self.clean("Journal")

    def test_fragment_boundaries(self):
        fr = lambda t: G.fragments(t)[0]
        self.assertEqual(fr("a\n\n- One **two**.<!-- /claim:x --> three")["x"], "One **two**.")
        self.assertEqual(fr("- first\n- One.<!-- /claim:x -->")["x"], "One.")
        self.assertEqual(fr("Zero. <!-- claim:x,y -->One.<!-- /claim:x,y -->"), {"x": "One.", "y": "One."})
        self.assertEqual(fr("<!-- excerpt a -->\nq<!-- /claim:x -->\n<!-- /excerpt -->"), {})

    def test_normalisation(self):
        self.assertEqual(G.h1("a  **b** <!-- x -->`c`"), G.h1("a b c"))
        self.assertNotEqual(G.h1("[a](https://doi.org/10.1/x)"), G.h1("[a](https://doi.org/10.1/y)"))
        self.assertNotEqual(G.h1(5), G.h1("5"))


class Fields(Case):
    def st(self, **kw):
        self.w.grounds("Hub", "hub", statements=[{"id": "s-n", "at": "data/card.yaml", "kind": "claim", "basis": "own", **kw}])
        return self.w.check("Hub")[0]

    def test_selectors(self):
        for f in ("n", "studies[s-b].summary_en", "planned_en[1]", ["caveat_en", "caveat_ru"]):
            self.assertEqual(self.st(field=f), [], f)
        for f in ("nope", "studies[s-c].summary_en", "planned_en[2]", "studies.summary_en", ["caveat_en", "nope"]):
            self.has(self.st(field=f), "K26", "does not exist")
        self.assertEqual(G.select({"l": [{"id": "a", "v": 1}, {"id": "a", "v": 2}]}, "l[a].v"), None, "an ambiguous id selects nothing")

    def test_text_part(self):
        f = ["caveat_en", "caveat_ru"]
        self.assertEqual(self.st(field=f, text={"en": "All of it is a hypothesis.", "ru": "Всё это гипотеза."}), [])
        self.assertEqual(self.w.graph().nodes["hub:s-n"].sha["en"], G.h1("All of it is a hypothesis."))
        self.has(self.st(field=f, text={"en": "All of it is proven."}), "K26", "text.en")

    def test_protected_markdown(self):
        s = {"id": "s-k", "at": "KEEP_en.md", "kind": "claim", "basis": "own", "text": {"en": "Protected original", "ru": "Защищённый"}}
        m = self.w.files["Journal"]["knowledge/grounds.yaml"]["marks"]
        self.w.grounds("Journal", "journal", marks=m, statements=[s])
        self.clean("Journal")
        self.w.grounds("Journal", "journal", marks=m, statements=[{**s, "text": {"en": "Protected copy"}}])
        self.has(self.w.check("Journal")[0], "K26", "text.en")


class Pins(Case):
    def test_reworded_target_is_a_recheck_and_only_there(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("study:f-data"))])
        self.assertEqual(self.w.check("Hub")[2], [])
        f = self.w.files["Study"]["knowledge/findings.yaml"]["findings"][0]
        f["claim_en"] = "Gemini picked 12 of 19."
        self.w.commit("Study")
        e, _, finds, *_ = self.w.check("Hub")
        self.assertEqual((e, len(finds)), ([], 1))
        self.has(finds, "s-n", "changed since the pin")

    def test_russian_only_and_date_only(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("study:f-data"))])
        f = self.w.files["Study"]["knowledge/findings.yaml"]["findings"][0]
        f["checked"] = "2026-12-24"
        self.w.commit("Study")
        self.assertEqual(self.w.check("Hub")[2], [])
        f["claim_ru"] = "другое"
        self.w.commit("Study")
        e, warn, finds, *_ = self.w.check("Hub")
        self.assertEqual((e, finds), ([], []))
        self.has(warn, "only the Russian text")

    def test_false_pin(self):
        bad = self.w.rel("study:f-data")
        bad["pin"] = {**bad["pin"], "sha": {"en": G.h1("Something else."), "ru": bad["pin"]["sha"]["ru"]}}
        self.w.grounds("Hub", "hub", statements=[self.w.field(bad)])
        self.has(self.w.check("Hub")[0], "K29", "not the text of the target")
        bad["pin"] = {**bad["pin"], "commit": "0" * 40}
        self.w.grounds("Hub", "hub", statements=[self.w.field(bad)])
        self.has(self.w.check("Hub")[3], "K29", "not checked")

    def test_enforce_error_needs_pins(self):
        s = [self.w.field(self.w.rel("study:f-data", pin=False))]
        self.w.grounds("Hub", "hub", statements=s)
        self.assertEqual(self.w.check("Hub")[0], [])
        self.w.grounds("Hub", "hub", statements=s, enforce="error")
        self.has(self.w.check("Hub")[0], "K29", "no pin")

    def test_specification_root_needs_a_pin(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("study:f-spec", pin=False))])
        self.has(self.w.check("Hub")[0], "K29", "doc:spec")

    def test_link_in_two_places_and_ids(self):
        m = self.w.files["Journal"]["knowledge/grounds.yaml"]["marks"]
        link = [{"id": "f-robust", "grounds": [self.w.rel("hub:c-main", "contradicts")]}]
        self.w.grounds("Journal", "journal", marks=m, edges=link)
        self.has(self.w.check("Journal")[0], "K28")
        s = {"id": "s-n", "at": "data/card.yaml", "field": "n", "kind": "number", "basis": "own"}
        self.w.grounds("Hub", "hub", statements=[s, s])
        self.has(self.w.check("Hub")[0], "K27", "twice")
        self.w.grounds("Hub", "hub", statements=[s], retired=[{"id": "s-n", "at": "2026-12-24", "reason": "r"}])
        self.has(self.w.check("Hub")[0], "K27", "used again")
        self.w.grounds("Hub", "hub", retired=[{"id": a, "at": "2026-12-24", "reason": "r", "replaced_by": b} for a, b in (("s-a", "s-b"), ("s-b", "s-a"))])
        self.has(self.w.check("Hub")[0], "K27", "cycle")


class Standing(Case):
    def test_weak_ground_is_a_finding_not_an_error(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("memory:a.refuted"))])
        e, _, finds, _, n = self.w.check("Hub")
        self.assertEqual(e, [])
        self.has(finds, "weak ground", "a.refuted")
        self.assertEqual(n.get("verified", 0), 0)

    def test_contradicting_a_refuted_fact_raises_nothing(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("asrp:fact/a.refuted", "contradicts"), basis="own")])
        e, w, finds, *_ = self.w.check("Hub")
        self.assertEqual((e, finds), ([], []))

    def test_claim_unsettled_by_one_weak_member_weak_by_all(self):
        fs = self.w.files["Study"]["knowledge/findings.yaml"]["findings"]
        fs[0]["record_status"] = "refuted"
        self.w.commit("Study")
        self.assertEqual(self.w.graph().standing("hub:c-main"), "unsettled")
        self.w.files["Study"]["knowledge/sources.yaml"]["sources"][1]["retracted"] = "yes"
        self.w.commit("Study")
        self.assertEqual(self.w.graph().standing("hub:c-main"), "weak")

    def test_registry(self):
        g = self.w.graph()
        sides = lambda **kw: [{"label": "A", "statement": "hub:c-main"}, {"label": "B", "statement": "journal:f-robust", **kw}]
        def run(status, s):
            h = copy.copy(g)
            h.disputed, h.losing, h._standing = set(), set(), None
            G.add_registry(h, [{"id": "P1", "status": status, "sides": s}])
            return h.standing("hub:c-main"), h.standing("journal:f-robust")
        self.assertEqual(run("open", sides()), ("unsettled", "unsettled"))
        self.assertEqual(run("resolved:A", sides()), ("sound", "weak"))
        self.assertEqual(run("resolved:B", sides()), ("weak", "sound"))
        self.assertEqual(run("resolved:A", [{**x, "label": "BA"[i]} for i, x in enumerate(sides())]), ("weak", "sound"), "swapped sides")
        self.assertEqual(run("resolved:A+B", sides()), ("sound", "sound"))
        self.assertEqual(run("open", [sides()[0], {"label": "B", "withheld": True}]), ("sound", "sound"), "a hidden side derives nothing")

    def test_announcement_of_that_statement_only(self):
        g = self.w.graph()
        for k in ("t:post", "t:other"):
            g.add(G.Node(k, k), "t")
        g.edges += [G.Edge("t:post", "announces", "hub:c-main"), G.Edge("t:other", "announces", "study:f-guide")]
        self.assertEqual(g.flagged("study:f-data"), {"t:post"})
        g.edges.append(G.Edge("study:f-data", "relies_on", "hub:c-main"))     # a cycle ends
        self.assertEqual(g.flagged("study:f-data"), {"t:post"})


class Origin(Case):
    def ground(self, target):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel(target))])
        return self.w.check("Hub")

    def test_reaches_a_root(self):
        for t in ("study:f-data", "study:f-out", "memory:a.data", "memory:a.child"):
            e, _, _, _, n = self.ground(t)
            self.assertEqual((e, n.get("verified")), ([], 1), t)

    def test_only_a_sound_ground_is_verified(self):
        facts = self.w.files["ASRP_All_Memory"]["brain/facts/a.yaml"]["facts"]
        facts.append({"id": "a.asked", "claim": "Asked.", "status": "open", "source": "sources/journal/x.md:1", "derived_from": ["series:one"]})
        self.w.commit("ASRP_All_Memory")
        e, _, _, _, n = self.ground("memory:a.asked")
        self.assertEqual((self.w.graph().standing("memory:a.asked"), e, n.get("verified", 0)), ("unsettled", [], 0))

    def test_key_written_twice(self):
        self.ground("study:f-data")
        f = self.w.t / "Hub/knowledge/grounds.yaml"
        f.write_text(f.read_text() + "statements: []\n")
        self.has(G.check(self.w.cfg(), self.w.inputs(), self.w.t / "Hub", worktree=True)[0], "K1", "written twice")

    def test_changed_text_that_exists_only_in_russian(self):
        g = G.Graph(self.w.cfg())
        pin = lambda en, ru: {"commit": "0" * 40, "sha": {"en": G.h1(en), "ru": G.h1(ru)}}
        g.add(G.Node("hub:s-ru", None, "новый"), "hub")
        g.add(G.Node("hub:s-both", "same", "новый"), "hub")
        self.assertEqual(g.state(G.Edge("a", "relies_on", "hub:s-ru", pin(None, "старый"))), "recheck")
        self.assertEqual(g.state(G.Edge("a", "relies_on", "hub:s-ru", pin(None, "новый"))), "ok")
        self.assertEqual(g.state(G.Edge("a", "relies_on", "hub:s-both", pin("same", "старый"))), "translation")

    def test_circular_or_undeclared(self):
        for t in ("memory:a.card", "study:f-guide", "study:f-readme"):
            self.has(self.ground(t)[0], "K30", "s-n")

    def test_basis_missing_records_the_same_link_without_an_error(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("memory:a.card"), basis="missing")])
        self.clean("Hub")

    def test_cites_and_hypothesis_source_never_ground(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("study:f-data", "cites"))])
        self.has(self.w.check("Hub")[0], "K30", "no link supports")
        g = self.w.graph()
        g.add(G.Node("t:a", "a"), "t")
        g.edges.append(G.Edge("t:a", "derived_from", "study:f-data", idea=True))
        g.add(G.Node("t:b", "b"), "t")
        self.assertEqual(g.roots("t:b", "t:a"), set())

    def test_cycle_and_count_of_roots(self):
        g = G.Graph(self.w.cfg())
        for k in "abc":
            g.add(G.Node(k, k), "t")
        g.add(G.Node("r1", "r", outside=frozenset({"series:one"})), "t")
        g.edges += [G.Edge("a", "relies_on", "b"), G.Edge("b", "relies_on", "a")]
        self.assertEqual((g.roots("a", "b"), g.roots("b", "a")), (set(), set()))
        g.edges.append(G.Edge("b", "relies_on", "r1"))
        self.assertEqual(g.roots("a", "b"), {"series:one"})

    def test_own_deposits_are_not_outside(self):
        c = self.w.cfg()
        for r in ("https://doi.org/10.66082/asrp-2026-003", "https://doi.org/10.17605/OSF.IO/ABCDE", "https://osf.io/abcde", "https://asrp.science/x",
                  f"https://github.com/{G.ORG}/Hub/blob/main/x.md"):
            self.assertIsNone(c.outside(r), r)
        self.assertEqual(c.outside("https://doi.org/10.1000/ABC."), "doi:10.1000/abc")

    def test_registry_record_of_our_article_is_not_outside(self):
        c = self.w.cfg()
        for r in ("https://api.crossref.org/works/10.66082/asrp-2026-003", "https://api.datacite.org/dois/10.17605/osf.io/abcde",
                  "https://api.crossref.org/prefixes/10.66082", "doi:10.31219/osf.io/abcde", "https://doi.org/10.31219/osf.io/abcde"):
            self.assertIsNone(c.outside(r), r)
        self.assertEqual(c.outside("https://api.crossref.org/works/10.1000/abc"), c.outside("https://doi.org/10.1000/abc"))
        for tail in ("", ":1", ":1-3", ":p1", ":p1-3", ":p1-p3"):
            self.assertEqual(c.place("sources/study/a.pdf" + tail), ("study", "a.pdf"), tail)
        c.never = {"press.example"}
        self.assertIsNone(c.outside("https://www.press.example/a"))

    def test_work_and_its_file_are_one_node(self):
        self.w.files["ASRP_All_Memory"]["brain/evidence.yaml"]["roots"].append({"root": "doi:10.1000/x", "doi": "10.1000/x"})
        self.w.commit("ASRP_All_Memory")
        self.assertEqual(self.ground("study:f-out")[0], [])
        f = self.w.files["Study"]
        f["knowledge/sources.yaml"]["sources"][1]["publisher_affiliation"] = "author-affiliated"
        self.w.commit("Study")
        self.assertEqual(self.ground("study:f-out")[0], [], "declared, read from another file")
        self.w.grounds("Study", "study", statements=[{"id": "s-g", "at": "guide/G.md", "text": {"en": "guide"}, "kind": "claim", "basis": "grounded",
                                                      "grounds": [{"rel": "relies_on", "target": "f-out"}]}])
        self.has(self.w.check("Study")[0], "K30", "s-g")

    def test_declared_registration_with_a_doi_cannot_ground_its_own_text(self):
        self.w.files["ASRP_All_Memory"]["brain/evidence.yaml"]["roots"].append({"root": "doc:osf-x", "doi": "10.17605/osf.io/x"})
        self.w.commit("ASRP_All_Memory")
        f = self.w.files["Study"]
        f["knowledge/sources.yaml"]["sources"][1].update(ids={"doi": "10.17605/osf.io/x"}, publisher_affiliation="asrp-affiliated")
        self.w.grounds("Study", "study", statements=[{"id": "s-g", "at": "guide/G.md", "text": {"en": "guide"}, "kind": "claim", "basis": "grounded",
                                                      "grounds": [{"rel": "relies_on", "target": "f-out"}]}])
        self.has(self.w.check("Study")[0], "K30", "s-g")
        self.assertEqual(self.ground("study:f-out")[0], [])

    def test_mark_in_a_data_folder_adds_no_origin(self):
        f = self.w.files["Study"]
        f["data/notes.md"] = "x\n\nGuide only.<!-- /claim:f-guide -->\n"
        self.w.grounds("Study", "study", marks=[{"id": "f-guide", "at": "data/notes.md", "sha": {"en": G.h1("Guide only."), "ru": None}}])
        self.has(self.ground("study:f-guide")[0], "K30", "s-n")

    def test_locator_with_a_page(self):
        self.w.files["Study"]["knowledge/findings.yaml"]["findings"][0]["evidence"][0]["locator"] = "data/t.csv:p2"
        self.w.commit("Study")
        self.assertEqual(self.ground("study:f-data")[0], [])

    def test_evidence_that_undermines_is_not_an_origin(self):
        self.w.files["Study"]["knowledge/findings.yaml"]["findings"][0]["evidence"][0]["relation"] = "undermines"
        self.w.commit("Study")
        self.has(self.ground("study:f-data")[0], "K30", "s-n")

    def test_only_an_independent_source_is_outside(self):
        for who in ("author-affiliated", "unknown", None):
            self.w.files["Study"]["knowledge/sources.yaml"]["sources"][1]["publisher_affiliation"] = who
            self.w.commit("Study")
            self.has(self.ground("study:f-out")[0], "K30", "s-n")

    def test_fact_taken_from_the_same_file_with_a_series_behind_it(self):
        facts = self.w.files["ASRP_All_Memory"]["brain/facts/a.yaml"]["facts"]
        facts.append({"id": "a.copy", "claim": "Card.", "status": "stated", "source": "ext/Hub/data/card.yaml:1", "derived_from": ["series:one"]})
        facts.append({"id": "a.series", "claim": "Series.", "status": "stated", "source": "sources/journal/x.md:1", "derived_from": ["series:one"]})
        self.w.commit("ASRP_All_Memory")
        self.has(self.ground("memory:a.copy")[0], "K30", "s-n")
        self.assertEqual(self.ground("memory:a.series")[0], [])

    def test_own_imprint_cannot_be_declared(self):
        self.w.files["ASRP_All_Memory"]["brain/evidence.yaml"]["roots"].append({"root": "doi:x", "doi": "10.66082/asrp-2026-001"})
        self.w.commit("ASRP_All_Memory")
        self.has(G.memory_part(self.w.t / "ASRP_All_Memory")[0], "never a root")

    def test_date_from_a_channel(self):
        self.w.files["Hub"]["data/card.yaml"]["filed_date"] = "2026-05-01"
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("press:f-news"), field="filed_date")])
        self.has(self.w.check("Hub")[0], "K33")


class Closed(Case):
    def closed(self, k="g-0123456789ab", **kw):
        return {"rel": "relies_on", "target": "closed", "key": k, **kw}

    def test_closed_ground_is_a_finding(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.closed())])
        e, w, finds, _, n = self.w.check("Hub")
        self.assertEqual((e, n.get("verified", 0)), ([], 0))
        self.has(finds, "closed ground")
        self.has(w, "K30", "closed grounds only")

    def test_key_rules(self):
        for g, want in (([self.closed(), self.closed()], "belongs to one link"), ([self.closed("x")], "key: g-"), ([self.closed(pin=self.w.pin("study:f-data"))], "no pin"),
                        ([{"rel": "relies_on", "target": "study:f-data", "key": "g-0123456789ab"}], "only for a closed")):
            self.w.grounds("Hub", "hub", statements=[self.w.field(*g)])
            self.has(self.w.check("Hub")[0], want)

    def test_closed_id_is_never_printed(self):
        self.w.files["Journal"]["knowledge/documents.yaml"]["documents"][0]["links_research"].append({"target": SECRET, "relation": "explains"})
        self.w.files["Journal"]["note.md"] = f"See {SECRET} and x:(private finding).\nAlso x:(closed ASRP materials).\n"
        self.w.grounds("Hub", "hub", statements=[self.w.field({"rel": "relies_on", "target": SECRET}, {"rel": "cites", "target": "study:f-not-there"})])
        self.w.commit("Journal")
        for repo in ("Hub", "Journal"):
            out = json.dumps(self.w.check(repo))
            self.assertNotIn("the-hidden-result", out)
            self.assertNotIn("secret-study", out)
            self.assertNotIn("f-not-there", out)
        self.has(self.w.check("Journal")[1], "K31", "note.md:1")
        self.has(self.w.check("Journal")[1], "K31", "note.md:2")
        self.has(self.w.check("Hub")[0], "K29", "broken")
        self.w.files["ASRP_All_Memory"]["rules/repos.yaml"]["closed_ids"] = "error"
        self.w.commit("ASRP_All_Memory")
        self.has(self.w.check("Journal")[0], "K31")

    def test_closed_id_in_marks_and_ids(self):
        j = self.w.files["Journal"]
        marks = j["knowledge/grounds.yaml"]["marks"]
        j["note.md"] = f"a <!-- claim:{SECRET} -->b<!-- /claim:{SECRET} -->\n\n c <!-- claim:{SECRET} -->d\n"
        self.w.commit("Journal")
        r = self.w.check("Journal")
        self.assertNotIn("hidden", json.dumps(r))
        self.has(r[0], "K26", "note.md", "not declared")
        self.has(r[1], "K31", "note.md")
        for kw in ({"marks": [{**marks[0], "id": SECRET}]}, {"marks": marks, "edges": [{"id": SECRET}]}, {"marks": marks, "retired": [{"id": SECRET, "at": "x", "reason": "r"}]}):
            self.w.grounds("Journal", "journal", **kw)
            r = self.w.check("Journal")
            self.assertNotIn("hidden", json.dumps(r))
            self.has(r[0], "K1", "local kebab-case id")

    def test_unknown_corner_or_repository_as_a_target(self):
        for t in ("studdy:f-data", "asrp:Closed_Repo/x#f-the-hidden-result"):
            self.w.grounds("Hub", "hub", statements=[self.w.field({"rel": "relies_on", "target": t})])
            r = self.w.check("Hub")
            self.has(r[0], "K29", "corner of a target is unknown")
            self.assertNotIn("studdy", json.dumps(r))
            self.assertNotIn("hidden", json.dumps(r))
        self.w.files["Hub"]["n.md"] = "See asrp:Closed_Repo/x#f-the-hidden-result\n"
        self.w.commit("Hub")
        self.has(self.w.check("Hub")[1], "K31", "n.md:1")

    def test_key_used_twice_across_files(self):
        j = self.w.files["Journal"]
        for _ in range(2):
            j["knowledge/documents.yaml"]["documents"][0]["links_research"].append({"target": "closed", "key": "g-0123456789ab", "relation": "explains"})
        self.w.commit("Journal")
        self.has(self.w.check("Journal")[0], "K29", "one link")

    def test_only_ordinary_public_files_are_read(self):
        d = self.w.t / "Hub"
        (d / "private").mkdir()
        (d / "private/x.md").write_text(SECRET)
        os.symlink("private/x.md", d / "link.md")
        git(d, "add", "-A", "-f")
        git(d, "update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},module")
        git(d, "commit", "-q", "-m", "c")
        for t in (G.Tree(d), G.Tree(d, worktree=True)):
            self.assertFalse({"private/x.md", "link.md", "module"} & t.files)
            self.assertIsNone(t.read("private/x.md"))
        self.assertNotIn("memory:z.hidden", self.w.graph().nodes)

    def test_unlisted_repository_is_not_opened(self):
        m = self.w.files["ASRP_All_Memory"]
        m["rules/public-repos.yaml"]["public"].remove("Study")
        self.w.commit("ASRP_All_Memory")
        g = self.w.graph()
        self.assertFalse([k for k in g.nodes if k.startswith("study:")])
        self.has(G.memory_part(self.w.t / "ASRP_All_Memory")[0], "not in rules/public-repos.yaml")

    def test_closed_module_addresses(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.closed())])
        cfg, tree = self.w.cfg(), G.Tree(self.w.t / "Hub")
        self.assertIsNone(G.closed_keys(cfg, "hub", tree))
        p = self.w.t / "ASRP_All_Memory/private/brain/closed-grounds.yaml"
        p.parent.mkdir(parents=True)
        p.write_text("keys: {}\n")
        self.assertEqual(len(G.closed_keys(cfg, "hub", tree)), 1)
        p.write_text(f"keys:\n  g-0123456789ab: {{corner: hub, subject: s-n, address: '{SECRET}'}}\n")
        self.assertEqual(G.closed_keys(cfg, "hub", tree), [])
        self.assertEqual(G.memory_part(self.w.t / "ASRP_All_Memory")[0], [])
        p.write_text(f"keys:\n  g-0123456789ab: {{corner: hub, subject: s-n, address: ['{SECRET}', '{SECRET}-2']}}\n")
        self.assertEqual(G.memory_part(self.w.t / "ASRP_All_Memory")[0], [])
        p.write_text(f"keys:\n  bad: {{address: '{SECRET}'}}\n")
        out = G.memory_part(self.w.t / "ASRP_All_Memory")[0]
        self.assertTrue(out)
        self.assertNotIn("hidden", str(out))


    def test_closed_repository_under_check(self):
        m = self.w.files["ASRP_All_Memory"]
        m["rules/repos.yaml"]["corners"] = [c for c in m["rules/repos.yaml"]["corners"] if c["key"] != "hub"]
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("study:f-data"), {"rel": "cites", "target": SECRET})])
        self.w.commit("ASRP_All_Memory")
        with self.assertRaises(G.NotChecked):
            self.w.check("Hub")
        cfg = G.Config(self.w.t / "ASRP_All_Memory", ("hub", self.w.t / "Hub"))
        e, w, *_ = G.check(cfg, self.w.inputs(), self.w.t / "Hub")
        self.assertEqual((e, [x for x in w if "K31" in x]), ([], []))


    def test_closed_module_facts_only_with_closed(self):
        fact = {"id": "h.one", "claim": "Hidden text.", "status": "stated", "source": "sources/study/data/t.csv:1"}
        self.w.commit("ASRP_All_Memory")
        d = self.w.t / "ASRP_All_Memory/private"
        (d / "brain/facts").mkdir(parents=True)
        (d / "brain/facts/h.yaml").write_text(yaml.safe_dump({"entity": "h", "visibility": "internal", "facts": [fact]}))
        git(d, "init", "-q")
        git(d, "add", "-A")
        git(d, "commit", "-q", "-m", "c")
        pin = lambda text: {"commit": git(d, "rev-parse", "HEAD"), "sha": {"en": G.h1(text), "ru": None}}
        cfg = lambda: G.Config(self.w.t / "ASRP_All_Memory", ("hub", self.w.t / "Hub"))
        run = lambda c: G.check(c, self.w.inputs(), self.w.t / "Hub")
        link = self.w.rel("memory:a.data", "cites")
        self.w.grounds("Hub", "hub", statements=[self.w.field({**link, "rel": "relies_on", "target": "memory:h.one", "pin": pin("Hidden text.")})])
        e, _, finds, skipped, n, _ = run(cfg())
        self.assertEqual((e, finds, skipped, n.get("verified")), ([], [], [], 1))
        out = json.dumps(run(self.w.cfg())[:4])                 # an ordinary check never opens the closed module
        self.assertIn("broken", out)
        self.assertNotIn("h.one", out)
        self.assertNotIn("Hidden", out)
        self.assertNotIn("memory:h.one", self.w.graph().nodes)
        self.w.grounds("Hub", "hub", statements=[self.w.field({**link, "target": "memory:h.one", "pin": pin("Other.")}, basis="missing")])
        self.has(run(cfg())[0], "K29", "not the text of the target")
        shutil.rmtree(d)
        e, _, _, skipped, *_ = run(cfg())
        self.assertFalse([x for x in e if "K29" in x], e)
        self.assertTrue(skipped)


class Impact(Case):
    def test_change_of_a_cited_record_is_reported(self):
        f = self.w.files["Study"]["knowledge/findings.yaml"]["findings"]
        f[0]["claim_en"] = "Changed."
        self.w.commit("Study", main=False)
        self.has(self.w.check("Study")[1], "C2", "changes the text of study:f-data", "hub:c-main")
        f[0]["claim_en"], f[0]["record_status"] = "Gemini picked 11 of 19.", "refuted"
        self.w.commit("Study", main=False)
        self.has(self.w.check("Study")[1], "C2", "weakens study:f-data")
        del f[0]
        self.w.commit("Study", main=False)
        self.has(self.w.check("Study")[1], "C2", "removes study:f-data")

    def test_missing_input_is_not_checked(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("study:f-data"))])
        (self.w.t / "Study").rename(self.w.t / "gone")
        e, _, finds, skipped, n = self.w.check("Hub")
        self.assertEqual((e, finds, n.get("verified", 0)), ([], [], 0))
        self.has(skipped, "study")
        self.has(skipped, "K30", "could not be read")

    def test_unreadable_is_not_a_pass(self):
        run = lambda: G.main(["check", str(self.w.t / "Hub"), "--base", str(self.w.t), "--memory", str(self.w.t / "ASRP_All_Memory"), "--offline"])
        link = self.w.rel("study:f-data")
        with contextlib.redirect_stdout(io.StringIO()) as o:
            self.w.grounds("Hub", "hub", statements=[self.w.field({**link, "pin": {**link["pin"], "commit": "0" * 40}})])
            self.assertEqual(run(), 2)
            self.assertEqual(self.w.check("Hub")[4].get("verified", 0), 0)
            self.w.grounds("Hub", "hub", statements=[self.w.field(link)])
            self.assertEqual(run(), 0)
            f = self.w.files["Study"]
            f["knowledge/sources.yaml"], keep = "a: [\n", f["knowledge/sources.yaml"]
            self.w.commit("Study")
            self.assertEqual(run(), 2)
            f["knowledge/sources.yaml"] = keep
        self.assertIn("NOT CHECKED: 0 errors", o.getvalue())

    def test_retired_target_is_a_recheck(self):
        s = {"id": "s-old", "at": "guide/G.md", "text": {"en": "guide"}, "kind": "claim", "basis": "own"}
        self.w.grounds("Study", "study", statements=[s])
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("study:s-old"), basis="missing")])
        self.clean("Hub")
        self.w.grounds("Study", "study", statements=[{**s, "id": "s-new"}], retired=[{"id": "s-old", "at": "2026-12-24", "reason": "r", "replaced_by": "s-new"}])
        e, _, finds, *_ = self.w.check("Hub")
        self.assertEqual(e, [])
        self.has(finds, "recheck", "replaced by s-new")
        g = self.w.files["Hub"]["knowledge/grounds.yaml"]
        g["statements"][0]["basis"] = "grounded"
        self.w.grounds("Hub", "hub", statements=g["statements"])
        e, warn, *_ = self.w.check("Hub")
        self.assertEqual(e, [], "a rename elsewhere does not block")
        self.has(warn, "K30", "retired")
        gone = self.w.files["Study"]["knowledge/grounds.yaml"]["retired"][0]
        self.w.grounds("Study", "study", retired=[{k: v for k, v in gone.items() if k != "replaced_by"}])
        self.has(self.w.check("Hub")[0], "K30", "s-n")

    def test_replaced_fact_is_a_recheck(self):
        m = self.w.files["ASRP_All_Memory"]
        fact = m["brain/facts/a.yaml"]["facts"][0]
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("memory:a.data"))])
        self.clean("Hub")
        fact["id"] = "a.new"
        m["brain/facts/a.yaml"]["facts"][-1]["derived_from"] = ["a.new"]
        row = lambda i, by: {"kind": "fact", "id": i, **({"superseded_by": by} if by else {})}
        for rows in ([row("a.data", "a.new")], [row("a.data", "a.mid"), row("a.mid", "a.new")]):
            m["rules/id-aliases.yaml"] = [{"id": "a.data", "folded_into": "b", "kind": "channel"}, *rows]
            self.w.commit("ASRP_All_Memory")
            e, warn, finds, *_ = self.w.check("Hub")
            self.assertEqual(e, [], "a renamed fact does not block")
            self.has(finds, "recheck", "memory:a.data was retired and replaced by memory:a.new")
            self.has(warn, "K30", "retired")
        m["rules/id-aliases.yaml"] = [row("a.data", None)]
        self.w.commit("ASRP_All_Memory")
        e, _, finds, *_ = self.w.check("Hub")
        self.assertEqual([x for x in finds if x.endswith("memory:a.data was retired")], finds)
        self.assertEqual(len(finds), 1)
        self.assertFalse([x for x in e if x.startswith("K29")])
        self.has(e, "K30", "s-n")
        m["rules/id-aliases.yaml"] = [row("a.data", "z.hidden")]
        self.w.commit("ASRP_All_Memory")
        e, warn, finds, *_ = self.w.check("Hub")
        self.assertNotIn("z.hidden", str((e, warn, finds)), "a fact that is not public is not named")

    def test_malformed_grounds_of_another_corner(self):
        self.w.grounds("Study", "study", marks={"a": 1})
        for basis in ("missing", "grounded"):
            self.w.grounds("Hub", "hub", statements=[self.w.field({"rel": "relies_on", "target": "study:s-any"}, basis=basis)])
            e, _, _, skipped, _ = self.w.check("Hub")
            self.assertEqual(e, [], basis)
            self.has(skipped, "K29", "could not be read")

    def test_malformed_forms_do_not_crash(self):
        ok = self.w.files["Hub"]["knowledge/claims.yaml"]
        ok["claims"][0]["members"][0]["pin"] = "abc"
        self.w.grounds("Hub", "hub", marks={"a": 1})
        self.has(self.w.check("Hub")[0], "K1", "must be a list")
        self.w.grounds("Hub", "hub", statements=[{"id": "s-n", "at": 5, "kind": "claim", "basis": "own"}])
        self.has(self.w.check("Hub")[0], "K1", "`at` has a wrong value")

    def test_command_line(self):
        def run(*a):
            with contextlib.redirect_stdout(io.StringIO()) as o:
                rc = G.main([*a, "--base", str(self.w.t), "--memory", str(self.w.t / "ASRP_All_Memory"), "--offline"])
            return int(rc), o.getvalue()
        rc, out = run("check", str(self.w.t / "Hub"))
        self.assertEqual(rc, 0, out)
        self.assertIn("OK: 0 errors", out)
        rc, out = run("pin", "study:f-data")
        self.assertIn(G.h1("Gemini picked 11 of 19."), out)
        (self.w.t / "empty").mkdir()
        rc, out = run("check", str(self.w.t / "empty"))
        self.assertEqual(rc, 2)
        self.assertNotIn("OK", out)


class Format(Case):
    BAD = [{"standard": "asrp-knowledge/1.2"}, {"enforce": "maybe"}, {"extra": 1}, {"marks": [{"id": "x", "at": "a.md"}]}, {"marks": [{"id": "x", "at": "a.md", "sha": {"en": "abc"}}]},
           {"statements": [{"id": "x", "at": "a.md", "kind": "claim", "basis": "own"}]}, {"statements": [{"id": "s-x", "at": "a.md", "kind": "poem", "basis": "own"}]},
           {"statements": [{"id": "s-x", "at": "a.yaml", "kind": "claim", "basis": "own", "text": {"en": "x"}}]},
           {"edges": [{"id": "f-x", "grounds": [{"rel": "explains", "target": "a:b"}]}]}, {"edges": [{"id": "f-x", "grounds": [{"rel": "cites", "target": "closed"}]}]},
           {"edges": [{"id": "f-x", "grounds": [{"rel": "cites", "target": "a:b", "pin": {"commit": "1", "sha": {"en": None}}}]}]}, {"retired": [{"id": "x"}]}, {"marks": None}, {"retired": [{"id": "x", "at": "soon", "reason": "r"}]}, {"edges": [{"id": "a:b"}]},
           {"statements": [{"id": "s-x", "at": "a.md", "kind": "claim", "basis": "own", "text": {"en": ""}}]},
           {"statements": [{"id": "s-x", "at": "a.md", "kind": "claim", "basis": "own", "text": {"en": None, "ru": None}}]},
           {"edges": [{"id": "f-x", "grounds": [{"rel": "cites", "target": "a:b", "checked": {"by": 1, "at": "2026-12-24", "verdict": "holds"}}]}]}]

    def test_shape_and_json_schema_agree(self):
        ok = {"standard": "asrp-knowledge/1.4", "corner": "hub", "statements": [self.w.field(self.w.rel("study:f-data")), {"id": "s-t", "at": "a.md", "kind": "claim", "basis": "own", "text": {"en": "x"}}]}
        self.assertEqual(G.shape(ok, "hub"), [])
        self.assertEqual(G.shape(yaml.safe_load(yaml.safe_dump(ok).replace("'2026-12-24'", "2026-12-24")), "hub"), [], "a date without quotes")
        for b in self.BAD:
            self.assertTrue(G.shape({**ok, **b}, "hub"), b)
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed (CI has only pyyaml)")
        v = jsonschema.Draft202012Validator(json.loads((ROOT / "rules/knowledge/grounds.schema.json").read_text(encoding="utf-8")))
        self.assertEqual([e.message for e in v.iter_errors(ok)], [])
        for b in self.BAD:
            self.assertTrue(list(v.iter_errors({**ok, **b})), b)

    def test_relations_of_the_schemas_are_all_mapped(self):
        s = lambda n: json.loads((ROOT / f"rules/knowledge/{n}.schema.json").read_text(encoding="utf-8"))
        d = s("documents")["$defs"]["document"]["properties"]
        rel = lambda x: set(x["items"]["properties"]["relation"]["enum"])
        for table, field in ((G.RESTS, d["rests_on"]), (G.RESEARCH, d["links_research"]), (G.INTERNAL, d["links_internal"]), (G.OTHER, d["links_other_hubs"]),
                             (G.CODE, d["links_code"]), (G.MEMBER, s("claims")["properties"]["claims"]["items"]["properties"]["members"]),
                             (G.RESTS, s("argument")["properties"]["premises"]["items"]["properties"]["rests_on"])):
            self.assertEqual(set(table), rel(field))

    def test_closed_target_pattern_is_anchored(self):
        s = lambda n: json.loads((ROOT / f"rules/knowledge/{n}.schema.json").read_text(encoding="utf-8"))
        for pat in (s("claims")["properties"]["claims"]["items"]["properties"]["members"]["items"]["properties"]["finding"]["pattern"],
                    s("documents")["$defs"]["document"]["properties"]["links_research"]["items"]["properties"]["target"]["pattern"]):
            for ok in ("study:f-data", "closed"):
                self.assertTrue(re.search(pat, ok), (pat, ok))
            for bad in ("study:f-data and more", "study:f-data ", "not closed"):
                self.assertFalse(re.search(pat, bad), (pat, bad))

    def test_memory_part_of_this_repository(self):
        self.assertEqual(G.memory_part(ROOT)[0], [])


if __name__ == "__main__":
    unittest.main()
