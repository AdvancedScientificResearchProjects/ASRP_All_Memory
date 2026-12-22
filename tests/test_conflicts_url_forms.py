"""Regression tests for registry link checks (ADR-0016 D3): tools/conflicts_index.py urls/odd_hosts/canonical.

`flagged(s)` mirrors tools/check.py check_links: an error is raised for an odd host, or for a GitHub-family token that is not canonical.
"""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import conflicts_index as ci

SHA = "a" * 40
GOOD = f"https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/{SHA}/brain/facts/ai-agents.yaml#L4"
GH = re.compile(r"(?i)github|jsdelivr|ASRP_All_Memory")


def flagged(s):
    if ci.odd_hosts(s):
        return True
    for u in ci.urls(s):
        if GH.search(u) and not ci.canonical(u):
            return True
    return False


class Canonical(unittest.TestCase):
    def test_clean_permalink(self):
        self.assertFalse(flagged(GOOD))
        self.assertFalse(flagged(f"see [x]({GOOD}), and more"))
        self.assertFalse(flagged(f"({GOOD})."))
        self.assertEqual(ci.canonical(GOOD)[1:], ("blob", SHA, "brain/facts/ai-agents.yaml", "L4"))
        self.assertFalse(flagged(GOOD.replace("#L4", "#L4-L9")))
        self.assertFalse(flagged(GOOD.replace("/blob/", "/tree/").replace("/ai-agents.yaml#L4", "")))


class Paths(unittest.TestCase):
    def test_bad_paths(self):
        base = f"https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/{SHA}/"
        for p in ["brain/facts/ai%2Dagents.yaml", "brain%2Ffacts/ai-agents.yaml", "docs/%2e%2e/brain/facts/ai-agents.yaml",
                  "docs/%2E%2E/brain/facts/ai-agents.yaml", "brain/facts/ai-agénts.yaml", "brain/facts/ai-аgents.yaml",
                  "brain/../brain/facts/ai-agents.yaml", "brain/./facts/ai-agents.yaml", "brain//facts/ai-agents.yaml"]:
            with self.subTest(p=p):
                self.assertTrue(flagged(base + p + "#L4"))

    def test_query_and_column_anchor(self):
        self.assertTrue(flagged(GOOD.replace("#L4", "?plain=1#L4")))
        self.assertTrue(flagged(GOOD.replace("#L4", "#L4C2")))

    def test_short_sha(self):
        self.assertTrue(flagged(GOOD.replace(SHA, "a" * 39)))


class GfmTail(unittest.TestCase):
    def test_tail_after_terminator(self):
        tail = "/../brain/facts/ai-agents.yaml#L4"
        for ch in ["'", '"', ",", ")", ";", "]", "`", ">"]:
            with self.subTest(ch=ch):
                s = f"https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/{SHA}/README.md{ch}{tail}"
                self.assertTrue(flagged(s))
                self.assertFalse(flagged(GOOD))


class Hosts(unittest.TestCase):
    HOSTS = ["git\u200bhub.com", "github\u200b.com", "git\u00adhub.com", "github\u3002com", "github%E3%80%82com",
             "git%E2%80%8Bhub.com", "git\ufe0fhub.com", "git\u034fhub.com", "git\u180bhub.com", "git\u3164hub.com",
             "git%EF%B8%8Fhub.com", "github\uff61com"]

    def test_odd_hosts(self):
        path = f"/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/{SHA}/brain/facts/ai-agents.yaml#L4"
        for h in self.HOSTS:
            with self.subTest(host=h):
                self.assertTrue(flagged("https://" + h + path))

    def test_fullwidth_host_is_the_canonical_host(self):
        # NFKC maps a fullwidth host to plain github.com, so the link is read as (and equals) the canonical permalink.
        full = GOOD.replace("github.com", "ｇｉｔｈｕｂ.com")
        self.assertEqual(ci.urls(full)[-1], GOOD)
        self.assertEqual(ci.canonical(ci.urls(full)[-1]), ci.canonical(GOOD))

    def test_odd_host_in_raw_html(self):
        s = f'<a href="https://git\ufe0fhub.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/{SHA}/README.md">x</a>'
        self.assertTrue(flagged(s))

    def test_plain_host_not_odd(self):
        self.assertEqual(ci.odd_hosts(GOOD), [])


class Mirrors(unittest.TestCase):
    def test_mirrors(self):
        org = "AdvancedScientificResearchProjects"
        for u in [f"https://github.dev/{org}/ASRP_All_Memory/blob/{SHA}/README.md",
                  f"https://cdn.jsdelivr.net/gh/{org}/ASRP_All_Memory@{SHA}/README.md",
                  f"https://raw.githubusercontent.com/{org}/ASRP_All_Memory/{SHA}/README.md",
                  f"https://www.github.com/{org}/ASRP_All_Memory/blob/{SHA}/README.md",
                  f"http://github.com/{org}/ASRP_All_Memory/blob/{SHA}/README.md"]:
            with self.subTest(u=u):
                self.assertTrue(flagged(u))

    def test_bare_path_into_memory(self):
        self.assertTrue(flagged("see ASRP_All_Memory/blob/main/README.md"))


class Backslash(unittest.TestCase):
    def test_backslash(self):
        org = "AdvancedScientificResearchProjects"
        for s in [f"https://github.com\\{org}\\ASRP_All_Memory\\blob\\{SHA}\\README.md",
                  f"https:\\\\github.com\\{org}\\ASRP_All_Memory\\blob\\{SHA}\\README.md",
                  f'<a href="ASRP_All_Memory\\blob\\{SHA}\\README.md">x</a>',
                  GOOD.replace("brain/facts", "brain\\facts")]:
            with self.subTest(s=s):
                self.assertTrue(flagged(s))

    def test_canonical_rejects_backslash(self):
        self.assertIsNone(ci.canonical(GOOD.replace("brain/facts", "brain\\facts")))


class Entities(unittest.TestCase):
    def test_html_entities_in_github_token(self):
        org = "AdvancedScientificResearchProjects"
        for dot in ["&period;", "&#46;", "&#x2e;"]:
            with self.subTest(dot=dot):
                self.assertTrue(flagged(f"https://github{dot}com/{org}/ASRP_All_Memory/blob/{SHA}/README.md"))

    @unittest.expectedFailure
    def test_lowbar_entity_not_caught_by_canonical(self):
        # &lowbar; -> '_' : both readings look canonical here; check.py rejects it later (no index entry for the permalink).
        org = "AdvancedScientificResearchProjects"
        self.assertTrue(flagged(f"https://github.com/{org}/ASRP_All_Memory/blob/{SHA}/brain/facts/ai&lowbar;agents.yaml#L4"))

    def test_lowbar_entity_gives_distinct_unindexed_key(self):
        org = "AdvancedScientificResearchProjects"
        keys = ci.memory_keys([f"https://github.com/{org}/ASRP_All_Memory/blob/{SHA}/brain/facts/ai&lowbar;agents.yaml#L4"])
        self.assertTrue(keys)
        self.assertNotIn(f"{SHA}:brain/facts/ai-agents.yaml#L4", keys)
        self.assertTrue(flagged(f"https://github.com/{org}/ASRP_All_Memory/blob/{SHA}/README.md&period;/&period;/brain"))


if __name__ == "__main__":
    unittest.main()
