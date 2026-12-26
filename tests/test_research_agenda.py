"""Standalone checks for the public agenda, also invoked by check.py --schema."""
import csv
import json
import math
from pathlib import Path
import re
import runpy
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs/preregistration"
PAGES = ROOT / "pages"
LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\n]+)\)")


def table(name):
    with (DOCS / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def numbers(s):
    """Compare signed values and inequality directions, preserving order."""
    return re.findall(r"[<>≤≥]?[+−-]?\d+(?:\.\d+)?%?", re.sub(r"(?<=\d),(?=\d)", ".", s))


def fact_ids(s):
    return re.findall(r"\[f:([^\]]+)\]", s)


def binomial(n, p):
    return [math.comb(n, k) * p**k * (1-p)**(n-k) for k in range(n+1)]


def last_in_tail(mass, alpha):
    total = 0
    for i, prob in enumerate(mass):
        total += prob
        if total > alpha:
            return i - 1
    raise ValueError("invalid tail budget")


class Agenda(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards = json.loads((ROOT / "tools/research_agenda.json").read_text())
        cls.sources = table("sources.tsv")
        cls.pages = sorted(PAGES.glob("research-agenda*.md")) + sorted(DOCS.glob("*.md"))

    def test_generated_files(self):
        render = runpy.run_path(str(ROOT / "tools/research_agenda.py"))["render"]
        expected = render(ROOT)
        self.assertEqual(set(expected), set(self.pages))
        for path, generated in expected.items():
            with self.subTest(file=path.name):
                self.assertEqual(path.read_text(), generated)

    def test_published_facts(self):
        # Validate the live status and the target. Line numbers describe the
        # pinned revision and may move on subsequent revisions of the source.
        for row in self.sources:
            fid = row["fact"]
            entity = fid.split(".", 1)[0]
            with self.subTest(fact=fid):
                self.assertRegex(entity, r"^[a-z0-9-]+$")
                rel, line = row["path:line"].rsplit(":", 1)
                self.assertEqual(rel, f"brain/facts/{entity}.yaml")
                self.assertGreater(int(line), 0)
                self.assertRegex(row["commit"], r"^[0-9a-f]{40}$")
                data = (ROOT / rel).read_text()
                self.assertRegex(data, r"(?m)^visibility: public$")
                block = data.split("- id: " + fid + "\n", 1)[1].split("\n- id: ", 1)[0]
                self.assertRegex(block, r"(?m)^  status: proven$")
                self.assertIn(row["external"], {"ok", "caveat"})
                self.assertIn("\n  external: " + row["external"] + "\n", block)

    def test_links_and_coverage(self):
        for path in self.pages:
            with self.subTest(file=path.name):
                text = path.read_text()
                links = LINK.findall(text)
                self.assertEqual(text.count("]("), len(links))
                refs = [label[2:] for label, _ in links if label.startswith("f:")]
                self.assertEqual(refs, fact_ids(text))
                if path.parent == PAGES:
                    self.assertEqual(set(refs), {row["fact"] for row in self.sources})
                    for line in text.splitlines():
                        if line.startswith("| ["):
                            self.assertIn("[f:", line)
                elif path.stem.split(".")[0] in self.cards:
                    key = path.stem.split(".")[0]
                    self.assertEqual(refs, [r["fact"] for r in self.sources if r["card"] == key])
                for label, href in links:
                    rel, _, anchor = href.partition("#")
                    target = (path.parent / rel).resolve()
                    if href.startswith("https://"):
                        self.assertRegex(href, r"^https://github\.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/2c3f55eefd551118d14ded48e92576b0fc0bb94f/tools/reproductions/(yeast|agro)/(reproduce\.py|(mix|sensitivity)\.tsv#L2-L4)$")
                        continue
                    if label in ("History", "История"):
                        ru = path.name.endswith(".ru.md")
                        folder = ROOT / ("views/ru/evolution" if ru else "views/evolution")
                        self.assertEqual(target.parent, folder)
                        self.assertIn(target.name, {f"agenda-{key}.md" for key in self.cards})
                        self.assertFalse(anchor)
                    elif label.startswith("f:"):
                        fid = label[2:]
                        self.assertEqual(anchor, fid)
                        ext = ".ru.md" if path.name.endswith(".ru.md") else ".md"
                        self.assertEqual(target, ROOT / "docs/facts" / (fid.split(".")[0] + ext))
                        self.assertIn(f'<a id="{fid}"></a>', target.read_text())
                    else:
                        self.assertFalse(anchor)
                        self.assertIn(target, self.pages + [DOCS / s for s in
                                      ("power.py", "power.tsv", "arithmetic.tsv", "sources.tsv")])
                    self.assertTrue(target.is_file(), href)

    def test_language_pairs(self):
        for path in self.pages:
            if path.name.endswith(".ru.md"):
                continue
            other = path.with_suffix(".ru.md")
            with self.subTest(file=path.name):
                en, ru = path.read_text(), other.read_text()
                self.assertIn(f"]({other.name})", en)
                self.assertIn(f"]({path.name})", ru)
                self.assertRegex(ru, "[А-Яа-я]")
                self.assertEqual(numbers(en), numbers(ru))
                self.assertEqual(fact_ids(en), fact_ids(ru))
                self.assertEqual(re.findall(r"LEVEL_[A-Z]", en), re.findall(r"LEVEL_[A-Z]", ru))
                targets = lambda s: [href.replace(".ru.md", ".md").replace("views/ru/evolution/", "views/evolution/") for _, href in LINK.findall(s)]
                self.assertEqual(targets(en), targets(ru))

    def test_navigation(self):
        for ext in (".md", ".ru.md"):
            agenda = PAGES / ("research-agenda" + ext)
            index = DOCS / ("README" + ext)
            for path in (ROOT / ("README" + ext), ROOT / "START.md"):
                self.assertIn(f"]({agenda.relative_to(ROOT)})", path.read_text())
            self.assertIn(f"]({index.relative_to(ROOT)})", (ROOT / ("README" + ext)).read_text())
            for card in self.cards:
                self.assertIn(f"](../docs/preregistration/{card}{ext})", agenda.read_text())
                self.assertIn(f"]({card}{ext})", index.read_text())
                self.assertIn(f"](../../pages/{agenda.name})", (DOCS / (card + ext)).read_text())
        self.assertIn("](pages/research-agenda.md)", (ROOT / "llms.txt").read_text())

    def test_reproducible_tables(self):
        for args, file in [([], "power.tsv"), (["--audit"], "arithmetic.tsv")]:
            actual = subprocess.check_output([sys.executable, "-IBS", str(DOCS / "power.py"), *args])
            self.assertEqual(actual, (DOCS / file).read_bytes())

    def test_aggregate_arithmetic(self):
        expected = {
            "density": [100*93/112, 100*194/223, 50*(131/95 + 63/128)],
            "morphology": [12.7 - 7.6],
            "plasma": [sum(binomial(19, 1/3)[11:])],
            "composition": [-100*20/310, 100*50/250],
            "radish": [10/10], "frames": [0.002, 52],
            "artifact": [-0.0958], "motifs": [4], "lucidity": [-14],
            "induction": [700/18], "percentages": [4.4],
        }
        observed = {}
        for row in table("arithmetic.tsv"):
            observed.setdefault(row["card"], []).append(float(row["value"]))
        self.assertEqual(observed, {k: [round(v, 8) for v in vs] for k, vs in expected.items()})
        for key, tokens in {"composition": ["−6.45%", "+20%"], "density": ["+83.04%", "+87.00%", "+93.56%"],
                            "frames": ["0.002372952", "0.002", "0.027639", "0.082916"],
                            "plasma": ["0.024072"], "radish": ["10/10"]}.items():
            self.assertTrue(all(t in (DOCS / (key + ".md")).read_text() for t in tokens), key)

    def test_power_and_minimum_n(self):
        # Independent expansion with binomial coefficients, including smaller n.
        rows = table("power.tsv")
        keys = [key for r in rows for key in r["cards"].split(",")]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(len(keys), 10)
        for row in rows:
            q, n = int(row["bound_pct"])/100, int(row["n"])
            alpha = 0.05 / (2*len(keys))
            self.assertEqual(float(row["tail_budget"]), alpha)
            for m in range(1, n+1):
                w = binomial(m, q)
                lo = last_in_tail(w, alpha)
                hi = m - last_in_tail(w[::-1], alpha)
                down = sum(binomial(m, q-.1)[:lo+1])
                up = sum(binomial(m, q+.1)[hi:])
                if min(down, up) >= .80:
                    break
            self.assertGreaterEqual(min(down, up), .80)
            self.assertEqual((m, lo, hi), (n, int(row["below_max"]), int(row["above_min"])))
            self.assertEqual((f"{down:.6f}", f"{up:.6f}"), (row["power_down"], row["power_up"]))
            for card in row["cards"].split(","):
                text = (DOCS / (card + ".md")).read_text()
                for token in (f"n = {n}", f"≤{lo}", f"≥{hi}", f"{down:.6f}", f"{up:.6f}"):
                    self.assertIn(token, text)


if __name__ == "__main__":
    unittest.main()
