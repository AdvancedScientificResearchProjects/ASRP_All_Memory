"""Exercise the offline viewer's fact links without loading Cytoscape or the network."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[1]
VIEWER = ROOT / "docs/graph/memory-map.html"


class GraphPanelTests(unittest.TestCase):
    def test_public_fact_targets(self):
        match = re.search(r'id="graph-data">(.*?)</script>', VIEWER.read_text(), re.S)
        nodes = json.loads(match.group(1))["nodes"]
        self.assertTrue(nodes)
        for node in nodes:
            if sum(node["facts"].values()):
                self.assertTrue((ROOT / "docs/facts" / (node["id"] + ".md")).is_file())
                self.assertTrue((ROOT / "brain/facts" / (node["id"] + ".yaml")).is_file())

    @unittest.skipUnless(shutil.which("node"), "Node required to render the JavaScript panel")
    def test_links_in_both_languages(self):
        source = VIEWER.read_text()
        labels = source[source.index("  const S = {"):source.index("  let lang = 'en'")]
        panel = source[source.index("  function stGlyph("):source.index("  function focus(id)")]
        harness = """
const target = {};
const document = {getElementById: () => target, querySelectorAll: () => []};
const nm = n => n.id;
const n = {id: 'example', facts: {proven: 0, stated: 0, open: 0, refuted: 0}};
const cy = {getElementById: () => ({data: () => n, connectedEdges: () => []})};
let lang;
for (lang of ['en', 'ru']) {
  for (n.facts.open of [0, 1]) {
    show(n.id);
    console.log(JSON.stringify(target.innerHTML));
  }
}
"""
        output = subprocess.check_output(["node", "-"], input=labels + panel + harness, text=True)
        results = [json.loads(line) for line in output.splitlines()]
        self.assertEqual(len(results), 4)
        for start, label in [(0, "Fact cards and citation limits"), (2, "Карточки и условия цитирования")]:
            empty, populated = results[start:start + 2]
            self.assertNotIn("href=", empty)
            self.assertIn(f'href="../facts/example.md">{label}</a>', populated)
            self.assertIn('href="../../brain/facts/example.yaml"', populated)

    @unittest.skipUnless(shutil.which("node"), "Node required for offline search")
    def test_search_uses_ids_and_localized_labels_before_substrings(self):
        source = VIEWER.read_text()
        fields = source[source.index("  const qtxt ="):source.index("  function declutter()")]
        search = source[source.index("  function searchHits("):source.index("  // phone mode")]
        self.assertIn("const rows = searchHits(q).slice(0, 60);", source)
        harness = """
const assert = require("node:assert/strict");
const cy = {getElementById: id => id};
const deg = [
  {id: "long-example", name: "Mixed", label_en: "Multi", label_ru: "Разное"},
  {id: "example", name: "Entry", label_en: "One", label_ru: "Mixed"},
];
let lang = "en";
assert.equal(bestHit(" EXAMPLE "), "example");
assert.equal(searchHits("EXAMPLE")[0].id, "example");
assert.equal(bestHit("mixed"), "long-example");
assert.equal(bestHit("on"), "long-example");
assert.equal(bestHit("  "), null);
assert.equal(bestHit("missing"), null);
assert.deepEqual(searchHits(""), deg);
lang = "ru";
assert.equal(bestHit("mixed"), "example");
assert.equal(searchHits("mixed")[0].id, "example");
assert.equal(bestHit("РАЗНОЕ"), "long-example");
"""
        subprocess.run(["node", "-"], input=fields + search + harness, text=True, check=True)
