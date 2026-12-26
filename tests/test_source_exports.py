import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import source_links
import build_public


class SourceExports(unittest.TestCase):
    def test_public_citation_matches_github_repository_case_insensitively(self):
        url = ("https://github.com/AdvancedScientificResearchProjects/"
               "ASRP_ecosystem_marketing/blob/d22a2c86451815960ce5183c91a6d600b5b1e29b/graph/MONEY_FLOW.md#L23")
        self.assertEqual(build_public.public_cite(url), url.replace("ASRP_ecosystem_marketing", "ASRP_Ecosystem_Marketing"))
        self.assertEqual(build_public.public_cite(url.replace("ASRP_ecosystem_marketing", "closed-demo")), build_public.CLOSED)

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
