"""Names and job titles the generators cut out of longer texts."""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import build_public as b  # noqa: E402
import current_state  # noqa: E402
import linkmap  # noqa: E402


class Names(unittest.TestCase):
    def test_a_name_is_never_cut_inside_a_bracket(self):
        e = {"id": "x", "name": "Aspy (record name: Adventure-Heart), Findings, 2020"}
        self.assertEqual(b.short_name(e), e["name"])
        self.assertEqual(linkmap.short_name(e, "en", 10 ** 6, 14), e["name"])
        self.assertEqual(b.short_name({"id": "x", "name": "Two words (a note: more)"}), "Two words")

    def test_index_state_is_a_word_in_the_language_of_the_page(self):
        self.assertEqual([b.state_of({"status": "dormant"}, lang) for lang in ("en", "ru")], ["dormant", "затихло"])
        D = b.load()
        for key in ("projects", "ideas", "flows"):
            pages = {lang: re.findall(r"^\| .*<br>(.+?) \| \d+ \|", b.index_page(D, key, lang), re.M) for lang in ("en", "ru")}
            self.assertTrue(pages["en"], key)
            words = {en: ru for en, ru in current_state.WORDS.values()}
            self.assertEqual([words.get(s) for s in pages["en"]], pages["ru"], key)


class Indexes(unittest.TestCase):
    def test_a_channel_named_like_the_journal_is_not_the_imprint(self):
        self.assertNotIn("imprint", b.short_name({"id": "x", "kind": "channel", "name": "TikTok @asrp.science"}))
        self.assertIn("imprint", b.short_name({"id": "x", "kind": "project", "name": "asrp.science"}))

    def test_the_projects_index_names_the_cards_of_works(self):
        page = "pages/projects/"
        E = {"w": {"id": "w", "kind": "work", "name": "A paper", "home": page + "w.md"},
             "r": {"id": "r", "kind": "work", "name": "A cited work", "home": None}, "p": {"id": "p", "kind": "project", "name": "P", "home": page + "p.md"}}
        text = b.other_works(E, page + "README.md", "en")[0]
        self.assertIn("1 page of kind", text)
        self.assertIn("[A paper](w.md)", text)
        self.assertNotIn("cited", text)

    def test_a_page_line_never_cites_a_fact_kept_inside(self):
        fact = {"id": "x.y", "_e": "x", "external": "no"}
        self.assertEqual(b.fref(fact, "README.md"), "")
        self.assertIn("[f:x.y]", b.fref({**fact, "external": "ok"}, "README.md"))
        with self.assertRaises(ValueError):
            b.fact_dates({"F": {"x.y": {**fact, "as_of": "2026-01-01"}}}, "pages/a.md", {"fact_dates": {"x.y": "Y"}})


class EvidenceDay(unittest.TestCase):
    def test_the_day_in_the_id_beats_the_day_of_the_last_check(self):
        """A dated count re-read after the running record keeps its own, earlier day, so the running record wins."""
        import evidence_chart
        fact = lambda i, claim, day: {"id": i, "neuron": "c", "claim": claim, "as_of": day}  # noqa: E731
        mem = {"neurons": [{"id": "c", "direction": None}],
               "facts": [fact("c.k-evidence-2026-12-12", "E0 10, E1 2", "2026-12-25"), fact("c.k-evidence", "E0 9, E1 1", "2026-12-24")]}
        self.assertEqual(evidence_chart.corner_levels(mem)[0]["fact"], "c.k-evidence")


class JobTitle(unittest.TestCase):
    def title(self, say):
        return b.job_title({"fact": {"say_en": say}})

    def test_only_the_role_of_a_role_fact(self):
        self.assertEqual(self.title("Ann Example is the Founder & CEO of ASRP."), "Founder & CEO")
        self.assertEqual(self.title("Ann Example is co-founder and CTO of ASRP."), "co-founder and CTO")
        self.assertEqual(self.title("Ann Example is the Founder of ASRP and its Chief Engineer (CE)."), "Founder and Chief Engineer (CE)")
        self.assertIsNone(self.title("Ann Example is named in the team table."))
        self.assertIsNone(b.job_title({"fact": None}))

    def test_the_export_prints_the_title_or_no_key(self):
        D = b.load()
        want = {p["id"]: b.job_title(p) for p in D["people"] if "external" not in p["type"]}
        got = {n["identifier"]: n["jobTitle"] for n in b.memory_jsonld(D)["@graph"] if "jobTitle" in n}
        self.assertTrue(got)
        self.assertEqual(got, {i: t for i, t in want.items() if t})


if __name__ == "__main__":
    unittest.main()
