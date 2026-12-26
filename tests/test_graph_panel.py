"""Exercise the offline viewer (fact links, search, keyboard, wording) without the network."""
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
                for ext in (".md", ".ru.md"):
                    self.assertTrue((ROOT / "docs/facts" / (node["id"] + ext)).is_file())
                self.assertTrue((ROOT / "brain/facts" / (node["id"] + ".yaml")).is_file())

    def test_weak_links_are_not_called_hypotheses(self):
        """ADR-0019 D4: a hypothesis is an entry of the registry, a weak link is a suggested link."""
        names = ["README.md", "README.ru.md", "CITATION.cff", "llms.txt", "docs/graph/README.md", "docs/graph/README.ru.md", "docs/graph/memory-map.html", "graph/README.md"]
        figures = [p for kind in ("link-map", "memory-overview", "howbuilt", "hero-banner") for p in (ROOT / "docs/assets/visuals").glob(kind + "*.svg")]
        self.assertTrue(figures)
        weak = re.compile(r"\d+ (hypothes|гипотез)|links(,| and| \+)\s+hypothes|weak links?\W+(are )?hypothes|слабые связи\W+гипотез|[Hh]ypotheses \(weak|гипотез[^.]{0,3}: \d", re.I)
        for path in [ROOT / n for n in names] + figures:
            text = re.sub(r"<[^>]*>", " ", re.sub(r'id="graph-data">.*?</script>', "", path.read_text(), flags=re.S))
            self.assertIsNone(weak.search(text), path.name)

    @unittest.skipUnless(shutil.which("node"), "Node required to render the JavaScript panel")
    def test_links_in_both_languages(self):
        source = VIEWER.read_text()
        labels = source[source.index("  const S = {"):source.index("  let lang = ")]
        panel = source[source.index("  function stGlyph("):source.index("  function focus(")]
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
        for start, ext, label in [(0, ".md", "Fact cards and citation limits"), (2, ".ru.md", "Карточки и условия цитирования")]:
            empty, populated = results[start:start + 2]
            self.assertNotIn("href=", empty)
            self.assertIn(f'href="../facts/example{ext}">{label}</a>', populated)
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

    @unittest.skipUnless(shutil.which("node"), "Node required for keyboard navigation")
    def test_filtered_keyboard_selection(self):
        source = VIEWER.read_text()
        keyboard = source[source.index("  // keyboard path:"):source.index("  // phone mode")]
        setup = """
const qtxt=n=>n.id;
let lang='en', selected=null, opened=null;
let active="graph", label="Graph";
const handlers={}, el={addEventListener:(type,cb)=>{handlers[type]=cb},
  setAttribute:(k,v)=>{label=v},getAttribute:()=>label,focus(){active="graph"},value:""};
const panel={addEventListener:(type,cb)=>{handlers.panel=cb},focus(){handlers.blur();active="panel"}};
const live={}, query={value:"",focus(){active="search"}};
const document={getElementById:id=>({panel,klive:live,q:query}[id]||el)};
const S={en:{facts:'facts'},ru:{facts:'факты'}},reduce=true;
const focus=id=>{opened=id},short=n=>n.id;
const deg=['alpha','bravo','charlie'].map((id,i)=>({id,size:3-i,name:id,label_en:id,label_ru:id,facts:{open:1,refuted:0,stated:0,proven:0}}));
const nodes=deg.map(n=>({id:()=>n.id,style:()=>'element',data:key=>key==='n'?n:n[key],select:()=>{selected=n.id},addClass(){},removeClass(){}}));
nodes.removeClass=()=>{};
const cy={nodes:()=>nodes,getElementById:id=>nodes.find(n=>n.id()===id),$:()=>({unselect(){selected=null}}),center(){}};

"""
        actions = """
const key=k=>handlers.keydown({key:k,preventDefault(){}});
const assert = require("node:assert/strict");
const row = (test, actual, expected) => assert.equal(actual, expected, test);
key('ArrowLeft');key('Enter');row('start_backwards',opened,'charlie');
assert.equal(active,"panel");
assert.equal(label,"Graph");
assert.equal(live.textContent,"");
handlers.panel({key:"Escape",preventDefault(){}});
assert.equal(active,"graph");
row('selection_after_esc',selected,null);
query.value='bravo';key('ArrowDown');key('Enter');row('filter_enter',opened,'bravo');
key('Escape');query.value='missing';key('ArrowDown');key('Enter');row('no_results',opened,null);
key('Escape');query.value='';key('ArrowDown');handlers.blur();opened=null;key('Enter');row('blur_then_enter',opened,null);
key('Escape');key('ArrowDown');lang='ru';key('Enter');row('locale_change',opened,'alpha');
el.hidden=true;
handlers.panel({key:"Escape",preventDefault(){}});
assert.equal(active,"search");
assert.equal(opened,null);
"""
        subprocess.run(["node", "-"], input=setup + keyboard + actions, text=True, check=True)

    @unittest.skipUnless(shutil.which("node"), "Node required for the bundled graph library")
    def test_hypothesis_toggle_updates_panel_and_highlights(self):
        source = VIEWER.read_text()
        labels = source[source.index("  const S = {"):source.index("  let lang = ")]
        panel = source[source.index("  function stGlyph("):source.index("  function relabel()")]
        toggle = source[source.index("  document.getElementById('weak').onclick"):source.index("  const reduce =")]
        setup = """
const assert = require('node:assert/strict');
const cytoscape = require('./graph/libs/cytoscape.min.js');
const nodes = ['center', 'mixed', 'weakOnly'].map(id => ({data: {id, n: {
  id, facts: {proven: 0, stated: 0, open: 0, refuted: 0}
}}}));
const edges = [['center', 'weakOnly', 1], ['mixed', 'center', 1], ['center', 'mixed', 0]]
  .map(([source, target, weak]) => ({data: {source, target, weak}}));
const cy = cytoscape({headless: true, styleEnabled: true, elements: [...nodes, ...edges]});
const cyEl = {hidden: false}, reduce = true;
let cameraSize = 0;
cy.fit = elements => { cameraSize = elements.nodes().length; };
const output = {}, button = {pressed:'true', getAttribute(){return this.pressed},
  setAttribute(key,value){this.pressed=value}, classList:{toggle(){}}};
const document = {getElementById: id=>id==='weak'?button:output, querySelectorAll:()=>[]};
const declutter=()=>{}, nm=n=>n.id, short=nm, lang='en';
"""
        steps = """
try {
  cy.getElementById('center').select();
  focus('center', false);
  for (const shown of [true, false, true]) {
    assert.equal(cameraSize, shown ? 3 : 2);
    assert.equal(output.innerHTML.includes('weakOnly'), shown);
    assert.equal(cy.getElementById('weakOnly').hasClass('hl'), shown);
    assert.equal(output.innerHTML.includes('suggested link'), shown);
    assert.equal(cy.getElementById('mixed').hasClass('hl'), true);
    assert.equal(output.innerHTML.split('data-id="mixed"').length, 2);
    button.onclick();
  }
} finally { cy.destroy(); }
"""
        subprocess.run(["node", "-"], cwd=ROOT, input=setup + labels + panel + toggle + steps,
                       text=True, check=True, timeout=15)
