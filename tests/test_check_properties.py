import csv, shutil, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_properties  # noqa: E402


class PropertiesCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for d in ("brain", "rules"):
            shutil.copytree(ROOT / d, self.tmp / d, ignore=shutil.ignore_patterns("evidence-events.jsonl", "usage"))
        self.rows = list(csv.reader(open(self.tmp / "brain/properties.tsv"), delimiter="\t"))
        self.H = self.rows[0]

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self):
        with open(self.tmp / "brain/properties.tsv", "w", newline="") as fh:
            csv.writer(fh, delimiter="\t", lineterminator="\n").writerows(self.rows)

    def bad(self, col, val, row=1):
        self.rows[row][self.H.index(col)] = val
        self.write()
        return check_properties.check(self.tmp)

    def test_clean(self):
        self.assertEqual(check_properties.check(self.tmp), [])

    def test_bad_rows(self):
        for col, val in (("schema_type", "publication"), ("property", "price"), ("property", "doi"), ("basis", "claim_only"),
                         ("visibility", "memory_only"), ("fact_id", "no.such.fact"), ("value_state", "maybe"),
                         ("source", "closed ASRP materials"), ("role", "inventor"), ("value", "$" + "5,000")):
            with self.subTest(col=col, val=val):
                self.tearDown()
                self.setUp()
                self.assertTrue(self.bad(col, val), (col, val))

    def test_header(self):
        self.rows[0][0] = "id"
        self.write()
        self.assertTrue(check_properties.check(self.tmp))


if __name__ == "__main__":
    unittest.main()
