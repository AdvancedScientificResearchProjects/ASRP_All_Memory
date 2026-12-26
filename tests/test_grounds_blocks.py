# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""tools/grounds_blocks.py on the small repositories of test_grounds.py. Offline."""
import contextlib
import io
import json
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tests")]
import grounds as G  # noqa: E402
import grounds_blocks as B  # noqa: E402
import test_grounds as T  # noqa: E402
import test_grounds_state as X  # noqa: E402

KEY = "g-0123456789ab"
PLANTED = (f"See {T.SECRET} and f-the-hidden-result, private/brain/x.md, sources/commerce-hub/deals.yaml, "
           f"ext/Secret_Repo/a.md, https://github.com/{G.ORG}/ASRP_Commerce_Hub/blob/main/a.md, ASRP_Commerce_Hub, "
           f"asrp:Secret_Repo/a.md#f-q, memory:z.hidden, asrp:fact/z.hidden, [f:z.hidden], lab:(private finding), "
           f"[deal](../private/deal.md), {KEY}, g-abcabcabcabc <!-- {T.SECRET} -->")
NEEDLES = ("the-hidden-result", "secret-study", "z.hidden", "commerce", "private/", "secret_repo", "private finding",
           "private/deal", KEY, "g-abcabcabcabc", "f-not-there", "deep-closed-name")


class Runs:
    def run_(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = B.main([*args, "--base", str(self.w.t), "--memory", str(self.w.t / "ASRP_All_Memory"), "--offline"])
        return rc, out.getvalue()

    def pages(self, repo, *more):
        return self.run_("pages", str(self.w.t / repo), *more)

    def page(self, repo, lang="en"):
        return (self.w.t / repo / B.PAGES[lang]).read_text(encoding="utf-8")

    def written(self, repo):
        rc, out = self.pages(repo)
        self.assertEqual(rc, 0, out)
        return self.page(repo), self.page(repo, "ru")

    def commit_pages(self, repo):
        T.git(self.w.t / repo, "add", *B.PAGES.values())
        T.git(self.w.t / repo, "commit", "-q", "-m", "pages")
        T.git(self.w.t / repo, "update-ref", "refs/remotes/origin/main", "HEAD")

    def journal_marks(self):
        return self.w.files["Journal"]["knowledge/grounds.yaml"]["marks"]

    def finding(self, repo="Study", n=0):
        return self.w.files[repo]["knowledge/findings.yaml"]["findings"][n]


class Base(Runs, T.Case):
    pass


class Pages(Base):
    def test_both_directions_in_both_languages(self):
        en, ru = self.written("Hub")
        base = f"https://github.com/{G.ORG}"
        for part in ("**English | [Русский](GROUNDS.ru.md)**", "## Rests on", "## Is cited by", "**Main.** — [`c-main`]",
                     f"{base}/Hub/blob/main/knowledge/claims.yaml#L", "*relies on* · **not checked**: Gemini picked 11 of 19.",
                     f"[`study:f-data`]({base}/Study/blob/main/knowledge/findings.yaml#L",
                     "*is contradicted by* · **not checked**: The order is robust."):
            self.assertIn(part, en)
        for part in ("**[English](GROUNDS.md) | Русский**", "## Опирается на", "## На это ссылаются", "**Главное.**",
                     "*опирается на* · **не проверено**: ру Gemini picked 11 of 19.", "*этому противоречит*"):
            self.assertIn(part, ru)
        self.assertTrue(en.startswith("<!-- asrp-grounds:begin sha256:"))
        self.assertTrue(en.endswith("<!-- asrp-grounds:end -->\n"))
        self.assertNotIn("2026", en)            # no date: the same inputs give the same page
        self.assertEqual(self.written("Hub"), (en, ru))

    def test_a_refuted_statement_is_named_refuted(self):
        fact = next(f for f in self.w.files["ASRP_All_Memory"]["brain/facts/a.yaml"]["facts"] if f["id"] == "a.refuted")
        fact.update(say_en="Not 5 but 3; see private/brain/x.md.", say_ru="Не 5, а 3.")
        self.w.grounds("Hub", "hub", statements=[self.w.field(
            self.w.rel("memory:a.refuted", "cites"), self.w.rel("memory:a.open", "cites"))])
        self.w.commit("ASRP_All_Memory")
        en, ru = self.written("Hub")
        self.assertIn("**REFUTED statement:** Wrong. **What holds:** Not 5 but 3", en)
        self.assertIn("**ОПРОВЕРГНУТОЕ утверждение:** ", ru)
        self.assertIn("**Как на самом деле:** Не 5, а 3.", ru)
        self.assertNotIn("private/", en)
        self.assertEqual(en.count("REFUTED"), 1)        # an open question is not a refuted one

    def test_a_wrong_record_of_a_hub_is_named_in_both_directions(self):
        self.finding()["record_status"] = "refuted"
        self.w.commit("Study")
        wrong = "**Wrong record (this does not disprove the claim):**"
        self.assertIn(f"{wrong} Gemini picked 11 of 19. —", self.written("Hub")[0])
        self.assertIn(f"{wrong} **Gemini picked 11 of 19.** —", self.written("Study")[0])

    def test_sentence_links_to_where_it_stands(self):
        self.w.grounds("Journal", "journal", marks=self.journal_marks(), statements=[
            {"id": "s-k", "at": "KEEP_en.md", "kind": "claim", "basis": "own", "text": {"en": "Protected original"},
             "grounds": [self.w.rel("study:f-data")]}])
        en, ru = self.written("Journal")
        self.assertIn("**Protected original** — [`s-k`]", en)
        self.assertIn(f"https://github.com/{G.ORG}/Journal/blob/main/KEEP_en.md)", en)
        self.assertIn("### KEEP\\_en.md", en)

    def test_states(self):
        rel = self.w.rel
        self.w.grounds("Hub", "hub", statements=[self.w.field(
            rel("study:f-data"), rel("study:f-guide"), rel("memory:a.data"), rel("memory:a.refuted"),
            rel("memory:a.open", "cites"), {"rel": "relies_on", "target": "closed", "key": KEY},
            {"rel": "cites", "target": "study:f-not-there"})])
        self.finding(n=0)["claim_en"] = "Gemini picked 12 of 19."
        self.finding(n=1)["claim_ru"] = "другое"
        self.w.commit("Study")
        en, ru = self.written("Hub")
        for part in ("**recheck**: Gemini picked 12", "**translation**: Guide only.", "**ok**: Data say so.",
                     "**recheck** (the target is weak): **REFUTED statement:** Wrong.", "**ok** (the target is unsettled): Unknown.",
                     "*relies on* · **closed**: closed ASRP materials", "*mentions* · **broken**: target not shown"):
            self.assertIn(part, en)
        for part in ("**перепроверить**", "**сверить перевод**: другое", "**закрыто**: закрытые материалы ASRP",
                     "**не разрешается**: цель не показывается"):
            self.assertIn(part, ru)
        self.assertNotIn("f-not-there", en + ru)

    def test_whose_document_a_grounded_statement_reaches(self):
        rel, ev = self.w.rel, self.w.files["ASRP_All_Memory"]["brain/evidence.yaml"]
        own, ours, out = "ASRP's own data or document", "article by ASRP authors in an outside journal", "external document or registry record"
        for targets, declared, label, count in (
                (["study:f-data"], [], own, own),
                (["study:f-out"], [], out, out),
                (["study:f-out"], [{"root": "doi:10.1000/x", "doi": "10.1000/x"}], ours, ours),
                (["study:f-out"], [{"root": "doi:10.1000/x", "corner": "study", "path": "guide/G.md"}], ours, ours),
                (["study:f-out"], [{"root": "doc:osf-y", "doi": "10.1000/x"}], own, own),      # a deposit of ours is no journal article
                (["study:f-out", "study:f-data"], [], f"{own}; {out}", own)):                  # all are shown, the closest to ASRP is counted
            with self.subTest(targets=targets, declared=declared):
                ev["roots"][:] = ev["roots"][:2] + declared
                self.w.commit("ASRP_All_Memory")
                self.w.grounds("Hub", "hub", statements=[self.w.field(*map(rel, targets))])
                en, ru = self.written("Hub")
                self.assertRegex(en, rf"\*\* — \[`s-n`\]\([^)]*\) · grounded in: {label}\n")
                self.assertIn(f"Grounded statements: 1, including those with links only inside this repository. Each is counted once, by the root closest to ASRP: {count} — 1.\n", en)
                self.assertIn("Обоснованных утверждений: 1, ", ru)
                self.assertIn(" · обосновано: ", ru)

    def test_outside_sources_without_a_doi_are_external(self):
        for extra, root in (({"ids": {"url": "https://www.example.org/report"}}, "url:"), ({}, "src:")):
            with self.subTest(root=root):
                src = self.w.files["Study"]["knowledge/sources.yaml"]["sources"][1]
                src.pop("ids", None)
                src.update(extra)
                self.w.commit("Study")
                g = self.w.graph()
                self.assertTrue(any(r.startswith(root) for r in g.roots("hub:c-main", "study:f-out")), g.roots("hub:c-main", "study:f-out"))
                self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("study:f-out"))])
                self.assertIn("grounded in: external document or registry record\n", self.written("Hub")[0])

    def test_a_mention_is_no_ground(self):
        rel = self.w.rel
        self.w.grounds("Hub", "hub", statements=[self.w.field(rel("study:f-data"), rel("study:f-out", "cites"))])
        self.assertIn("grounded in: ASRP's own data or document\n", self.written("Hub")[0])

    def test_the_count_covers_every_grounded_statement(self):
        rel = self.w.rel
        two = [{**self.w.field(rel(t)), "id": i, "field": f} for i, t, f in (("s-1", "study:f-data", "n"), ("s-2", "study:f-out", "caveat_en"))]
        self.w.grounds("Hub", "hub", statements=two)
        self.assertIn("Grounded statements: 2, including", self.written("Hub")[0])
        self.assertIn("ASRP's own data or document — 1; external document or registry record — 1.\n", self.written("Hub")[0])

    def test_grounded_without_a_primary_document(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("press:f-news"))])       # its source is not known to be independent
        self.assertIn("grounded in: no public primary document\n", self.written("Hub")[0])

    def test_a_statement_that_is_not_grounded_gets_no_label(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("study:f-data"), basis="missing")])
        en, ru = self.written("Hub")
        self.assertNotIn("grounded in", en)
        self.assertNotIn("Grounded statements", en)
        self.assertNotIn("Обоснованных утверждений", ru)

    def test_grounded_on_closed_material_only(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field({"rel": "relies_on", "target": "closed", "key": KEY})])
        en, ru = self.written("Hub")
        self.assertIn("grounded in: no public primary document\n", en)
        self.assertIn("no public primary document — 1.", en)
        self.assertIn("обосновано: публичного первичного документа нет\n", ru)

    def test_open_dispute_marks_nothing_here(self):
        self.w.files["ASRP_All_Memory"]["brain/conflicts.yaml"] = {"entries": [
            {"id": "P1", "status": "open", "sides": [{"label": "A", "statement": "study:f-data"}]}]}
        self.w.commit("ASRP_All_Memory")
        self.assertNotIn("unsettled)", self.written("Hub")[0])

    def test_missing_translation_is_marked(self):
        self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("memory:a.data"))])
        en, ru = self.written("Hub")
        self.assertIn("*(перевода нет; английский текст)* Data say so.", ru)
        self.assertIn("**5** — [`s-n`]", ru)    # a number needs no translation
        self.finding()["claim_en"] = None
        self.w.commit("Study")
        self.assertIn("*(no English text; Russian original)* ру Gemini", self.written("Hub")[0])

    def test_markdown_and_html_of_a_statement_are_inert(self):
        self.finding()["claim_en"] = ("a | b [c](https://e.org/x_y) <!-- claim:x --> <script>x</script> <!-- /claim:x --> "
                                      "`*bold*` # [d] <!-- asrp-grounds:end --> https://e.org/a_b")
        self.w.commit("Study")
        en, _ = self.written("Hub")
        self.assertIn("a \\| b c &lt;script&gt;x&lt;/script&gt; bold \\# \\[d\\] https://e.org/a_b", en)
        self.assertEqual((en.count("<!--"), en.count("<script")), (2, 0))
        self.assertEqual(B.escape("- x"), "\\- x")
        self.assertEqual(B.escape("2026. x"), "2026\\. x")
        self.assertEqual(G.fragments(en), ({}, []))
        self.assertEqual(self.w.check("Hub")[0], [])

    def test_no_links_no_pages(self):
        rc, out = self.pages("Press")
        self.assertEqual((rc, (self.w.t / "Press/GROUNDS.md").exists()), (0, False), out)
        self.assertEqual(self.pages("Press", "--check")[0], 0)


class Check(Base):
    def test_check_writes_nothing_and_names_the_difference(self):
        rc, out = self.pages("Hub", "--check")
        self.assertEqual((rc, (self.w.t / "Hub/GROUNDS.md").exists()), (1, False), out)
        self.written("Hub")
        self.assertEqual(self.pages("Hub", "--check")[0], 1, "written but not committed")
        self.commit_pages("Hub")
        self.assertEqual(self.pages("Hub", "--check")[0], 0)
        p = self.w.t / "Hub/GROUNDS.md"
        p.write_text(self.page("Hub").replace("Main.", "Edited."))
        self.commit_pages("Hub")
        rc, out = self.pages("Hub", "--check")
        self.assertEqual(rc, 1)
        self.assertIn("GROUNDS.md: edited by hand", out)
        self.assertIn("GROUNDS.ru.md: current", out)
        self.assertIn("Edited.", self.page("Hub"))
        self.written("Hub")
        self.commit_pages("Hub")
        self.finding()["claim_en"] = "Changed."
        self.w.commit("Study")
        self.assertIn("GROUNDS.md: out of date", self.pages("Hub", "--check")[1])

    def test_text_around_the_block_stays(self):
        self.written("Hub")
        p = self.w.t / "Hub/GROUNDS.md"
        p.write_text("Before.\n" + p.read_text() + "After.\n")
        en, _ = self.written("Hub")
        self.assertTrue(en.startswith("Before.\n<!--") and en.endswith("-->\nAfter.\n"))

    def test_a_file_without_markers_is_never_overwritten(self):
        p = self.w.t / "Hub/GROUNDS.ru.md"
        for text in ("Handmade.\n", "<!-- asrp-grounds:begin sha256:x -->\nno end\n"):
            p.write_text(text)
            rc, out = self.pages("Hub")
            self.assertEqual((rc, p.read_text(), (p.parent / "GROUNDS.md").exists()), (2, text, False), out)

    def test_symlink_is_not_followed(self):
        os.symlink("data/card.yaml", self.w.t / "Hub/GROUNDS.md")
        before = (self.w.t / "Hub/data/card.yaml").read_text()
        self.assertEqual(self.pages("Hub")[0], 2)
        self.assertEqual((self.w.t / "Hub/data/card.yaml").read_text(), before)

    def test_unreadable_input_writes_nothing(self):
        self.w.files["Journal"]["knowledge/documents.yaml"] = f"a: [{T.SECRET}\n"
        self.w.commit("Journal")
        rc, out = self.pages("Hub")
        self.assertEqual((rc, (self.w.t / "Hub/GROUNDS.md").exists()), (2, False))
        self.assertIn("NOT CHECKED, cannot be read: journal", out)
        self.assertNotIn("hidden", out)

    def test_unlisted_repository(self):
        self.w.files["ASRP_All_Memory"]["rules/public-repos.yaml"]["public"].remove("Hub")
        self.w.commit("ASRP_All_Memory")
        rc, out = self.pages("Hub")
        self.assertEqual((rc, (self.w.t / "Hub/GROUNDS.md").exists()), (2, False), out)


class CitedBy(Base):
    def data(self):
        d = self.w.t / "out"
        rc, out = self.run_("cited-by", "--out", str(d))
        self.assertEqual(rc, 0, out)
        return {f.stem: f.read_text(encoding="utf-8") for f in d.glob("*.json")}

    def test_one_file_per_corner(self):
        (self.w.t / "out").mkdir()
        (self.w.t / "out/gone.json").write_text(json.dumps({"generated_by": B.SIGN}))
        (self.w.t / "out/kept.json").write_text("{}")
        files = self.data()
        self.assertEqual(set(files), {"memory", "study", "hub", "journal", "press", "kept"})
        hub = json.loads(files["hub"])["statements"]["c-main"]
        self.assertEqual([(r["by"], r["rel"], r["state"], r["path"]) for r in hub["cited_by"]],
                         [("journal:f-robust", "contradicts", "not checked", "knowledge/findings.yaml")])
        self.assertIn("/Hub/blob/main/knowledge/claims.yaml#L", hub["url"])
        self.assertEqual(set(json.loads(files["study"])["statements"]), {"f-data", "f-out"})
        self.assertEqual(json.loads(files["journal"])["statements"], {}, "own links are no back reference")
        self.assertEqual(self.data(), files)


class Closed(Base):
    def test_nothing_closed_reaches_any_output(self):
        m = self.w.files["ASRP_All_Memory"]
        m["private/brain/closed-grounds.yaml"] = {"keys": {KEY: {"corner": "hub", "subject": "s-n", "address": [
            T.SECRET, "lab/notes.md#deep-closed-name"]}}}
        self.w.commit("ASRP_All_Memory")
        self.finding()["claim_en"] = PLANTED + " deep-closed-name"
        self.finding()["claim_ru"] = PLANTED
        self.w.commit("Study")
        claim = self.w.files["Hub"]["knowledge/claims.yaml"]["claims"][0]
        claim["claim_en"], claim["claim_ru"] = "Main. " + PLANTED, PLANTED
        claim["members"].append({"finding": T.SECRET, "relation": "qualifies"})
        self.w.grounds("Hub", "hub", statements=[self.w.field(
            {"rel": "relies_on", "target": "closed", "key": KEY, "note_en": T.SECRET},
            {"rel": "cites", "target": T.SECRET}, {"rel": "qualifies", "target": "lab:(private finding)"},
            {"rel": "cites", "target": "study:f-not-there"}, {"rel": "relies_on", "target": "memory:z.hidden"}, note_en=T.SECRET)])
        links = self.w.files["Journal"]["knowledge/documents.yaml"]["documents"][0]["links_research"]
        links += [{"target": T.SECRET, "relation": "explains"}, {"target": "hub:c-main", "relation": "supports", "finding": T.SECRET}]
        self.w.commit("Journal")
        outputs = []
        for repo in ("Hub", "Study", "Journal"):
            rc, out = self.pages(repo)
            self.assertEqual(rc, 0, out)
            outputs += [out, self.page(repo), self.page(repo, "ru"), self.pages(repo, "--check")[1]]
        rc, out = self.run_("cited-by", "--out", str(self.w.t / "out"))
        self.assertEqual(rc, 0, out)
        outputs += [out, *(f.read_text(encoding="utf-8") for f in (self.w.t / "out").glob("*.json"))]
        for text in outputs:
            low = text.replace("\\", "").lower()
            for needle in NEEDLES:
                self.assertNotIn(needle.lower(), low)
        self.assertIn("closed ASRP materials", self.page("Hub"))
        self.assertIn("закрытые материалы ASRP", self.page("Hub", "ru"))
        self.assertIn("**broken**: target not shown", self.page("Hub"))

    def test_the_name_of_a_public_neuron_is_not_closed(self):
        m = self.w.files["ASRP_All_Memory"]
        m["brain/facts/open-neuron.yaml"] = {"entity": "open-neuron", "visibility": "public", "facts": [
            {"id": "open-neuron.one", "claim": "Open.", "status": "stated", "source": "sources/study/data/t.csv:1"}]}
        m["brain/facts/shut-neuron.yaml"] = {"entity": "shut-neuron", "visibility": "internal", "facts": [
            {"id": "shut-neuron.one", "claim": "Shut.", "status": "stated", "source": "https://example.org/h"}]}
        for address, rc in (("open-neuron", 0), ("findings.yaml", 2)):        # the second is no neuron and stands in the links of the page
            with self.subTest(address=address):
                m["private/brain/closed-grounds.yaml"] = {"keys": {KEY: {"corner": "hub", "subject": "x", "address": address}}}
                self.w.commit("ASRP_All_Memory")
                self.w.grounds("Hub", "hub", statements=[self.w.field(self.w.rel("memory:open-neuron.one"))])
                self.assertEqual(self.pages("Hub")[0], rc)
        self.assertIn("brain/facts/open-neuron.yaml", self.page("Hub"))
        cfg = self.w.cfg()
        m["private/brain/closed-grounds.yaml"]["keys"][KEY]["address"] = ["shut-neuron", "open-neuron#f-hidden-id"]
        self.w.commit("ASRP_All_Memory")
        deny = B.Mask(cfg, self.w.graph()).deny
        self.assertEqual(set(deny), {KEY, "shut-neuron", "open-neuron#f-hidden-id", "f-hidden-id"})

    def test_an_error_message_is_not_printed(self):
        p = self.w.t / "ASRP_All_Memory/private/brain/closed-grounds.yaml"
        p.parent.mkdir(parents=True)
        p.write_text(f"keys: [{T.SECRET}\n")
        rc, out = self.pages("Hub")
        self.assertEqual((rc, (self.w.t / "Hub/GROUNDS.md").exists()), (2, False), out)
        self.assertNotIn("hidden", out)


class Accepted(Runs, X.Case):
    """With an accepted state in memory."""

    def test_state_and_marks_come_from_the_accepted_state(self):
        self.assertIn("**ok**: Gemini", self.written("Hub")[0])
        self.w.finding(record_status="refuted")
        self.w.refresh()
        self.w.finding(record_status="stated")   # the live graph looks fine again, the recheck is still open
        en, ru = self.written("Hub")
        self.assertNotIn("**ok**: Gemini", en)
        self.assertIn(f"recheck open: [`ge-000001`](https://github.com/{G.ORG}/ASRP_All_Memory/blob/main/brain/grounds-events.jsonl#L1)): Gemini", en)
        self.assertIn("перепроверка открыта", ru)
        en, ru = self.written("Press")
        self.assertIn("> **Mark:** the record of the ground was wrong", en)
        self.assertIn("> **Пометка:** запись основания была неверной", ru)
        self.assertEqual(en.count("**Mark:**"), 1, "not the neighbour")
        self.assertEqual(self.run_("cited-by", "--out", str(self.w.t / "out"))[0], 0)
        row = json.loads((self.w.t / "out/study.json").read_text())["statements"]["f-data"]["cited_by"]
        self.assertEqual([(r["state"], r.get("open")) for r in row if r["by"] == "hub:s-n"], [("recheck", ["ge-000001"])])

    def test_a_new_public_ground_beside_a_closed_one_is_shown(self):
        self.w.hub(self.w.field({"rel": "relies_on", "target": "closed", "key": KEY}))
        self.w.refresh()
        self.w.hub(self.w.field(self.w.rel("study:f-data")))
        en, _ = self.written("Hub")
        part = en[en.index("s-n`]"):en.index("### knowledge/claims.yaml")]
        self.assertIn("**ok**: Gemini", part)
        self.assertNotIn("**closed**", part)
        self.assertIn("hub:s-n", self.written("Study")[0])
        self.w.hub(self.w.field({"rel": "relies_on", "target": "closed", "key": KEY[:-1] + "c"}, self.w.rel("study:f-data")))
        en, _ = self.written("Hub")             # the closed one got another key
        part = en[en.index("s-n`]"):en.index("### knowledge/claims.yaml")]
        self.assertEqual((part.count("**ok**: Gemini"), part.count("**closed**")), (1, 1))

    def test_a_ground_that_was_refuted_after_the_state(self):
        self.w.finding(record_status="refuted")             # no refresh here and in the next three
        self.assertIn("**recheck** (the target is weak): **Wrong record (this does not disprove the claim):** Gemini", self.written("Hub")[0])

    def test_a_ground_whose_level_fell_after_the_state(self):
        self.w.finding(evidence_level="E0")
        self.assertIn("**recheck**: Gemini", self.written("Hub")[0])

    def test_a_ground_that_was_reworded_after_the_state(self):
        self.w.finding(claim_en="Gemini picked 12 of 19.")
        en, ru = self.written("Hub")
        self.assertIn("**recheck**: Gemini picked 12", en)
        self.assertIn("**перепроверить**", ru)
        self.w.finding(claim_en="Gemini picked 11 of 19.", claim_ru="другое")
        self.assertIn("**translation**: Gemini", self.written("Hub")[0])
        self.assertEqual(self.run_("cited-by", "--out", str(self.w.t / "out"))[0], 0)
        row = json.loads((self.w.t / "out/study.json").read_text())["statements"]["f-data"]["cited_by"]
        self.assertEqual([r["state"] for r in row if r["by"] == "hub:s-n"], ["translation"])

    def test_an_own_ground_that_changed_after_the_state_is_listed(self):
        self.w.hub({**self.w.field(self.w.rel("hub:c-main")), "id": "s-own"})
        self.w.refresh()
        self.assertNotIn("s-own", self.written("Hub")[0])
        self.w.files["Hub"]["knowledge/claims.yaml"]["claims"][0]["claim_en"] = "Reworded."
        self.w.commit("Hub")
        en, _ = self.written("Hub")
        self.assertIn("s-own", en)
        self.assertIn("**recheck**: Reworded.", en)

    def test_a_repository_that_is_not_public_any_more_is_closed_on_the_page(self):
        self.w.hub(self.w.field(self.w.rel("study:f-data"), {"rel": "relies_on", "target": "journal:d-not-there"}))
        self.w.files[X.MEM]["rules/public-repos.yaml"]["public"].remove("Study")     # it stays in rules/repos.yaml
        self.w.commit(X.MEM)
        self.w.refresh()
        en, _ = self.written("Hub")
        part = en[en.index("s-n`]"):en.index("### knowledge/claims.yaml")]
        self.assertEqual((part.count("**closed**: closed ASRP materials"), part.count("**broken**")), (1, 1), part)
        self.assertNotIn("f-data", en)

    def test_retired_ground_names_its_replacement(self):
        fs = self.w.files["Study"]["knowledge/findings.yaml"]["findings"]
        fs.append({**fs.pop(0), "id": "f-new", "claim_en": "The new words."})
        self.w.grounds("Study", "study", retired=[{"id": "f-data", "at": "2026-12-24", "reason": "r", "replaced_by": "f-new"}])
        en, ru = self.written("Hub")
        self.assertIn("**recheck**: retired, replaced by: The new words. — [`study:f-new`]", en)
        self.assertIn("выведено из обращения, замена:", ru)

    def test_a_replaced_fact_names_its_replacement(self):
        m = self.w.files[X.MEM]
        self.w.hub(self.w.field(self.w.rel("memory:a.data")))
        self.w.refresh()
        m["brain/facts/a.yaml"]["facts"][0].update(id="a.new", claim="The new words.")
        m["brain/facts/a.yaml"]["facts"][-1]["derived_from"] = ["a.new"]
        for rows in ([("a.data", "a.new")], [("a.data", "a.mid"), ("a.mid", "a.new")]):
            m["rules/id-aliases.yaml"] = [{"kind": "fact", "id": i, "superseded_by": by} for i, by in rows]
            self.w.commit(X.MEM)
            self.assertIn("**recheck**: retired, replaced by: The new words. — [`memory:a.new`]", self.written("Hub")[0])
            self.w.refresh()
            self.assertEqual((self.w.edge("hub:s-n")["state"], self.w.state()["retired"]), ("recheck", {"memory:a.data": "memory:a.new"}))
            self.assertIn("**recheck**: retired, replaced by: The new words.", self.written("Hub")[0], "the same with the new state")
        m["rules/id-aliases.yaml"] = [{"kind": "fact", "id": "a.data"}]
        self.w.commit(X.MEM)
        self.assertIn("**broken**: retired, without a replacement", self.written("Hub")[0])

    def test_a_replacement_that_was_replaced_names_the_last_one(self):
        fs = self.w.files["Study"]["knowledge/findings.yaml"]["findings"]
        fs.append({**fs.pop(0), "id": "f-new", "claim_en": "The new words."})
        gone = lambda i, by: {"id": i, "at": "2026-12-24", "reason": "r", "replaced_by": by}
        self.w.grounds("Study", "study", retired=[gone("f-data", "f-mid"), gone("f-mid", "f-new")])
        self.assertIn("**recheck**: retired, replaced by: The new words. — [`study:f-new`]", self.written("Hub")[0])
        self.w.grounds("Study", "study", retired=[gone("f-data", "f-mid"), gone("f-mid", "f-data")])
        self.assertIn("**broken**: retired, without a replacement", self.written("Hub")[0])

    def test_links_inside_a_repository_are_counted(self):
        self.w.hub(self.w.field(self.w.rel("study:f-data")), {**self.w.field(self.w.rel("hub:c-main")), "id": "s-own"})
        self.w.refresh()
        en, _ = self.written("Hub")
        self.assertIn("Links between records of this repository: 1.", en)
        self.assertNotIn("s-own", en)
        self.w.files["Hub"]["knowledge/claims.yaml"]["claims"][0]["claim_en"] = "Reworded."
        self.w.commit("Hub")
        self.w.refresh()
        self.assertIn("s-own", self.written("Hub")[0], "one that needs a recheck is listed")

    def test_size_of_a_page(self):
        self.w.finding(claim_en="Long words. " * 100, claim_ru="Длинный текст. " * 100)
        self.written("Hub")
        full = max((self.w.t / "Hub" / n).stat().st_size for n in B.PAGES.values())
        with X.mock.patch.object(B, "SIZE", full - 400):
            self.written("Hub")
            self.assertLess(max((self.w.t / "Hub" / n).stat().st_size for n in B.PAGES.values()), full - 100)
        with X.mock.patch.object(B, "SIZE", 10):
            self.assertEqual(self.pages("Hub")[0], 2)


if __name__ == "__main__":
    unittest.main()
