"""Regression tests for four conflicting answers from the public reading routes."""
import json
from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


def fact(key):
    doc = yaml.safe_load((ROOT / "brain/facts" / (key.split(".")[0] + ".yaml")).read_text())
    return next(x for x in doc["facts"] if x["id"] == key)


class RouteEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = [(ROOT / "publications" / filename).read_text().splitlines()
                     for filename in ("README.md", "README.ru.md")]
        graph = json.loads((ROOT / "docs/data/memory.jsonld").read_text())["@graph"]
        cls.nodes = {n["identifier"][0]: n for n in graph if isinstance(n.get("identifier"), list)}

    def test_presentation_is_attributed(self):
        row, = [line for line in (ROOT / "pages/chronology.md").read_text().splitlines()
                if line.startswith("| 2025-09-11 |")]
        self.assertIn("| stated |", row)
        report = fact("press-2025-09-17-habr-gfs-hackathon.what")
        self.assertEqual(report["independent_sources"], 0)
        for key in ("public-claims.gfs-presented-hackathon-2025", "theta-hackathon-berlin.gfs-presented-2025-09-11"):
            self.assertIn(f"[f:{key}]", row)
            record = fact(key)
            self.assertEqual((record["status"], record["external"]), ("stated", "caveat"))
            self.assertEqual(record["source"], "https://habr.com/ru/articles/947040/")
            self.assertEqual(record["source"], report["source"])
            for lang in ("en", "ru"):
                self.assertIn("ASRP", record["say_" + lang])

    def test_website_evidence_is_attributed_in_both_languages(self):
        timeline = (ROOT / "views/ru/timeline.md").read_text().splitlines()
        for key in ("asrp-tech.events-page-gfs-hackathon-demonstration", "asrp-tech.site-events-2025-2026"):
            record = fact(key)
            self.assertEqual(record["status"], "proven")
            self.assertIn("events page", record["say_en"])
            self.assertIn("странице событий asrp.tech", record["say_ru"])
            row, = [line for line in timeline if f"[`{key}`]" in line]
            self.assertIn(record["say_ru"], row)

    def test_drift_number_is_an_application_identifier(self):
        record = fact("drift-patent.application-number")
        number = "KZ 2026/0347.1"
        self.assertIn(number, record["claim"])
        self.assertTrue(record["source"].endswith("kz-2026-0347-1.md:9"))
        for rows in self.index:
            row, = [line for line in rows if line.startswith("| ▲") and "ASRP.drift" in line]
            self.assertIn(number, row)
            self.assertIn("[f:drift-patent.application-number]", row)
        node = self.nodes["drift-patent"]
        self.assertEqual(node["additionalType"], "patent application")
        self.assertEqual(node["identifier"][1]["value"], number)

    def test_journal_is_separate_from_title(self):
        venue = "Journal of Investment, Banking and Finance"
        for rows, label in zip(self.index, ("Journal", "Журнал")):
            row, = [line for line in rows if "doi.org/10.33140/JIBF.03.01.03" in line]
            self.assertIn("GMS", row)
            self.assertIn("GFS", row)
            self.assertIn(f"{label}: {venue}", row)
        self.assertEqual(self.nodes["pub-gms-gfs-whitepaper"]["isPartOf"], {"@type": "Periodical", "name": venue})

    def test_byline_in_published_order(self):
        for key in ("pub-grivtsova-stress.doi", "pub-grivtsova-stress.published-2024"):
            record = fact(key)
            names = record["provenance"]["author"].split(", ")
            self.assertEqual([name.split()[-1] for name in names],
                             ["Banchenko", "Grivtsova", "Kapustin", "Savelev", "Reshetnyak"])
            self.assertTrue(any(url.endswith("grivtsova-stress-diagnostics.pdf:p1") for url in record["also"]))
