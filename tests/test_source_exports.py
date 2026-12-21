import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import source_links


class SourceExports(unittest.TestCase):
    def test_pinned_source_in_three_exports(self):
        link = "https://example.org/blob/committed/source.md#L2"
        with TemporaryDirectory() as temp, patch.object(source_links, "Links") as resolver:
            root = Path(temp)
            data = root / "docs/data"
            data.mkdir(parents=True)
            card = root / "docs/facts/demo.md"
            card.parent.mkdir()
            citations = {"demo.a": ("demo", "sources/test/source.md:2")}
            check = resolver.return_value.check
            check.return_value = (link, "")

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
            check.return_value = (None, "not in line cache")
            self.assertIn("missing public line cache", errors()[0])
            check.return_value = (None, "not public or no pinned commit")
            self.assertEqual(errors(url="closed", ref="closed", body="closed"), [])
