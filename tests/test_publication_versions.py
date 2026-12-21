from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build_public import related_osf_record


class PublicationVersions(unittest.TestCase):
    def test_excludes_unverified_links(self):
        fact = dict(status="stated", external="caveat", claim="OSF 10.31219/osf.io/yq5wt",
                    also=["https://api.osf.io/v2/preprints/yq5wt/"])
        self.assertIn("OSF preprint", related_osf_record(fact, "en"))
        for change in (dict(status="refuted"), dict(external="no"), dict(also=[]),
                       dict(claim="10.31219/osf.io/yq5wtother"), dict(claim="10.17605/OSF.IO/P9KHU")):
            self.assertFalse(related_osf_record(dict(fact, **change), "en"))

    def test_related_records(self):
        for filename, preprint, registration in (("README.md", "OSF preprint", "OSF registration"),
                                                   ("README.ru.md", "Препринт OSF", "Регистрация OSF")):
            rows = (ROOT / "publications" / filename).read_text().splitlines()
            for article, version, label in (("10.33140/IIMJ.02.01.06", "10.31219/osf.io/mgpxn", preprint),
                                             ("10.33140/JIBF.03.01.03", "10.31219/osf.io/yq5wt", preprint),
                                             ("10.58372/2835-6276.1206", "10.17605/OSF.IO/JGUBD", registration)):
                row, = [line for line in rows if f"(https://doi.org/{article})" in line]
                self.assertIn(f"{label} · [{version}](https://doi.org/{version})", row)
                if label == preprint:
                    self.assertIn("version link unverified" if filename == "README.md"
                                  else "связь версий не подтверждена", row)
                for invalid in ("trbq5", "p9khu"):
                    self.assertNotIn(invalid, row.lower())
