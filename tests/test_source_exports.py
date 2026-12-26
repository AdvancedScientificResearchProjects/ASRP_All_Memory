import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import build_public
import source_links


class SourceExports(unittest.TestCase):
    def test_public_citation_matches_github_repository_case_insensitively(self):
        url = ("https://github.com/AdvancedScientificResearchProjects/"
               "ASRP_ecosystem_marketing/blob/d22a2c86451815960ce5183c91a6d600b5b1e29b/graph/MONEY_FLOW.md#L23")
        self.assertEqual(build_public.public_cite(url), url.replace("ASRP_ecosystem_marketing", "ASRP_Ecosystem_Marketing"))
        self.assertEqual(build_public.public_cite(url.replace("ASRP_ecosystem_marketing", "closed-demo")), build_public.CLOSED)

    def test_public_repository_case_preserves_the_pinned_path(self):
        prefix = f"https://github.com/{source_links.ORG}"
        for name in ("ASRP_Ecosystem_Marketing", "ASRP_ecosystem_marketing"):
            with self.subTest(repository=name):
                url = f"{prefix}/{name}/blob/{'a' * 40}/docs/LEGAL_ENTITIES.md#L94"
                canonical_url = url.replace(f"/{name}/", "/ASRP_Ecosystem_Marketing/")
                self.assertEqual(build_public.source_label(url), canonical_url)
                self.assertEqual(build_public.also_source_rows({"also": [url]}),
                                 [f"- **Also / Также:** <{canonical_url}>"])
        self.assertTrue(build_public.public_cite("tools/import_corners.py:117-127").endswith("#L117-L127"))

    def test_unverified_public_also_warns_without_showing_closed_addresses(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "rules").mkdir()
            (root / "rules/public-repos.yaml").write_text("public: [PublicRepo]\n")
            sha = "a" * 40
            (root / source_links.PINS).write_text(f"pins: {{PublicRepo: {sha}}}\n")
            (root / source_links.LINES).write_text(f"files:\n  PublicRepo@{sha}:\n    File.md: {{n: 3, blank: '2'}}\n")
            resolver = source_links.Links(root)
            fact = {"id": "demo.fact", "also": [
                "ext/publicrepo/File.md:1", "ext/publicrepo/File.md:2",
                "ext/PublicRepo/File.md:4", "ext/ClosedRepo/File.md:2",
            ]}
            self.assertEqual(resolver.url(fact["also"][0]),
                             f"https://github.com/{source_links.ORG}/PublicRepo/blob/{sha}/File.md#L1")
            self.assertEqual(list(resolver.also_warnings(fact)), [
                "demo.fact.also[1]: public citation not verified: cited line(s) blank",
                "demo.fact.also[2]: public citation not verified: line beyond EOF (4 > 3)",
            ])

    def test_fact_cards_link_additional_public_sources_in_order(self):
        examples = {
            "pub-banchenko-business-model.nep-reports-2024-07-29": [
                "https://ideas.repec.org/p/osf/osfxxx/3k7tn.html",
                "https://nep.repec.org/nep-mac/2024-07-29",
                "https://nep.repec.org/nep-pay/2024-07-29",
            ],
            "banchenko-tarot-book-2018.kartaslov-usage-examples": [
                "https://kartaslov.ru/",
                "https://kartaslov.ru/",
            ],
        }
        data = build_public.load()
        data["facts"] = [fact for fact in data["facts"] if fact["id"] in examples]
        cards = build_public.fact_pages(data)
        for fid, expected in examples.items():
            with self.subTest(fact=fid):
                entity = fid.split(".", 1)[0]
                card = cards[build_public.ROOT / "docs" / "facts" / f"{entity}.md"]
                label = "- **Also / Также:** "
                sources, = [line.removeprefix(label).split(" · ")
                            for line in card.splitlines() if line.startswith(label)]
                self.assertEqual(len(sources), len(expected))
                for link, address in zip(sources, expected):
                    self.assertTrue(link.startswith(f"<{address}"), link)
                self.assertEqual(len(set(sources)), len(expected))
                self.assertLess(card.index("- **Source:**"), card.index(label))
                card_ru = cards[build_public.ROOT / "docs" / "facts" / f"{entity}.ru.md"]
                label_ru = "- **Также:** "
                self.assertIn(label_ru + " · ".join(sources), card_ru)
                self.assertLess(card_ru.index("- **Источник:**"), card_ru.index(label_ru))

    def test_additional_sources_hide_closed_addresses_and_fold_after_five(self):
        closed = "https://raw.githubusercontent.com/AdvancedScientificResearchProjects/private-example/main/notes.md"
        public = [f"https://example.org/{i}" for i in range(6)]
        rows = build_public.also_source_rows({"also": [closed, *public, "closed ASRP materials"]})
        self.assertNotIn(closed, "\n".join(rows))
        self.assertEqual(rows[0], "- **Also / Также:** " + " · ".join(f"<{url}>" for url in public[:5]))
        self.assertIn("  <summary>Show 1 more / Ещё 1</summary>", rows)
        self.assertIn(f"  - <{public[5]}>", rows)
        self.assertEqual(build_public.also_source_rows({"also": [closed, "private/demo.md:7"]}), [])
        rows_ru = build_public.also_source_rows({"also": [closed, *public, "closed ASRP materials"]}, ru=True)
        self.assertEqual(rows_ru[0], "- **Также:** " + " · ".join(f"<{url}>" for url in public[:5]))
        self.assertIn("  <summary>Ещё 1</summary>", rows_ru)
        self.assertIn(f"  - <{public[5]}>", rows_ru)
        self.assertNotIn(closed, "\n".join(rows_ru))

    def test_pinned_source_in_three_exports(self):
        link = "https://example.org/blob/committed/source.md#L2"
        with TemporaryDirectory() as temp, patch.object(source_links, "Links") as resolver:
            root = Path(temp)
            data = root / "docs/data"
            data.mkdir(parents=True)
            card = root / "docs/facts/demo.md"
            card.parent.mkdir()
            citations = {"demo.a": ("demo", "sources/test/source.md:2")}
            resolve = resolver.return_value.url
            resolve.return_value = link

            def errors(url=link, ref=link, body=link, duplicate=False):
                rows = [{"id": "demo.a", "source_url": url}] * (2 if duplicate else 1)
                graph = [{"@type": "Claim", "identifier": "demo.a", "citation": ref}]
                (data / "memory.json").write_text(json.dumps({"facts": rows}))
                (data / "memory.jsonld").write_text(json.dumps({"@graph": graph}))
                card.write_text(f"### `demo.a`\n\n- **Source:** {body}\n\n### `demo.b`\n\n- **Source:** {link}\n")
                return list(source_links.export_errors(root, citations))

            self.assertEqual(errors(), [])
            for field in ("url", "ref", "body"):
                for wrong in ("closed", link + "0"):
                    self.assertEqual(len(errors(**{field: wrong})), 1)
            self.assertEqual(len(errors(duplicate=True)), 1)
            resolve.return_value = None
            for value in (link, "closed"):
                self.assertIn("cannot be verified", errors(url=value, ref=value, body=value)[0])
            resolve.return_value = link
            self.assertEqual(errors(), [])
            (data / "memory.json").write_text('{"facts":[]}')
            self.assertEqual(len(list(source_links.export_errors(root, citations))), 1)
