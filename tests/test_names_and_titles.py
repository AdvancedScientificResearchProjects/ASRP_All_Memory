"""Names and job titles the generators cut out of longer texts."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import build_public as b  # noqa: E402
import linkmap  # noqa: E402


class Names(unittest.TestCase):
    def test_a_name_is_never_cut_inside_a_bracket(self):
        e = {"id": "x", "name": "Aspy (record name: Adventure-Heart), Findings, 2020"}
        self.assertEqual(b.short_name(e), e["name"])
        self.assertEqual(linkmap.short_name(e, "en", 10 ** 6, 14), e["name"])
        self.assertEqual(b.short_name({"id": "x", "name": "Two words (a note: more)"}), "Two words")

    def test_index_state_is_russian_only_on_russian_pages(self):
        self.assertEqual([b.state_of({"status": "dormant"}, lang) for lang in ("en", "ru")], ["`dormant`", "затихло"])


class JobTitle(unittest.TestCase):
    def title(self, say):
        return b.job_title({"fact": {"say_en": say}})

    def test_only_the_role_of_a_role_fact(self):
        self.assertEqual(self.title("Ann Example is the Founder & CEO of ASRP."), "Founder & CEO")
        self.assertEqual(self.title("Ann Example is co-founder and CTO of ASRP."), "co-founder and CTO")
        self.assertEqual(self.title("Ann Example is the Founder of ASRP and its Chief Engineer (CE)."), "Founder and Chief Engineer (CE)")
        self.assertIsNone(self.title("Ann Example is named in the team table."))
        self.assertIsNone(b.job_title({"fact": None}))


if __name__ == "__main__":
    unittest.main()
