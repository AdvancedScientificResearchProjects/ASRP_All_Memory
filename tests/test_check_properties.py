import csv, shutil, sys, tempfile, unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_properties  # noqa: E402


class PropertiesCheck(unittest.TestCase):
    """One copy of the tree for the class. Tests change only the two tables: each case starts from the committed ones, and the facts
    are parsed once."""

    @classmethod
    def setUpClass(cls):
        t = tempfile.TemporaryDirectory()
        cls.addClassCleanup(t.cleanup)
        cls.tmp = Path(t.name)
        for d in ("brain", "rules"):
            shutil.copytree(ROOT / d, cls.tmp / d, ignore=shutil.ignore_patterns("evidence-events.jsonl", "usage"))
        cls.enterClassContext(mock.patch.object(check_properties, "load_facts", return_value=check_properties.load_facts(cls.tmp)))

    def setUp(self):
        for name in ("properties.tsv", "completeness.tsv"):
            shutil.copyfile(ROOT / "brain" / name, self.tmp / "brain" / name)
        self.rows = list(csv.reader(open(self.tmp / "brain/properties.tsv"), delimiter="\t"))
        self.H = self.rows[0]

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
        for col, val, says in (("schema_type", "publication", "schema_type 'publication' not in"), ("property", "price", "money property"),
                               ("property", "doi", "property 'doi' is not allowed"), ("basis", "claim_only", "claim_only never goes out"),
                               ("visibility", "memory_only", "visibility 'memory_only'"), ("fact_id", "no.such.fact", "does not exist"),
                               ("value_state", "maybe", "value_state 'maybe' not in"), ("source", "closed ASRP materials", "not a public sources/"),
                               ("role", "inventor", "role 'inventor'"), ("value", "$" + "5,000", "currency amount")):
            with self.subTest(col=col, val=val):
                self.setUp()
                self.assertIn(says, " ".join(self.bad(col, val)))

    def row_of(self, **kw):
        for n, r in enumerate(self.rows[1:], 1):
            x = dict(zip(self.H, r))
            if all(x[k] == v for k, v in kw.items()):
                return n
        raise KeyError(kw)

    def test_more_bad_rows(self):
        mc = dict(property="module_count", entity="ai-agents")
        cases = [
            ("span drift", "value", "99", mc, "is not the claim span"),
            ("as_of", "as_of", "2026-12-20", mc, "differs from the fact"),
            ("as_of invalid", "as_of", "2026-13-45", mc, "is not a valid date"),
            ("source", "source", "ext/ASRP_Courses_Catalog/data/courses/tarot.yaml:6", mc, "source differs from the source of"),
            ("schema_type vs kind", "schema_type", "application", mc, "row says application"),
            ("cyrillic value", "value", "\u043f\u044f\u0442\u044c", mc, "non-ASCII letters"),
            ("cyrillic scope", "scope", "\u043a\u0430\u0442\u0430\u043b\u043e\u0433", mc, "non-ASCII letters"),
            ("cyrillic group", "group", "\u0430", mc, "non-ASCII letters"),
            ("value with explicit_missing", "value_state", "explicit_missing", mc, "value must be empty"),
            ("tenge", "value", "500 tenge", mc, "currency amount"),
            ("tenge ru", "value", "500 \u0442\u0435\u043d\u0433\u0435", mc, "currency amount"),
            ("unit", "unit", "kg", mc, "unit 'kg' for module_count"),
            ("precision on a count", "date_precision", "day", mc, "date_precision without a date"),
            ("subject not application", "subject_entity", "tarot", mc, "is not a public"),
        ]
        for name, col, val, sel, says in cases:
            with self.subTest(name):
                self.setUp()
                self.rows[self.row_of(**sel)][self.H.index(col)] = val
                self.write()
                self.assertIn(says, " ".join(check_properties.check(self.tmp)))

    def test_subject_row_is_published(self):
        n = self.row_of(property="application_id")
        self.assertEqual(self.rows[n][self.H.index("subject_entity")], "gfs-patent")
        self.rows[n][self.H.index("subject_entity")] = "drift-patent"  # value is not in the fact for that subject
        self.rows[n][self.H.index("value")] = "2025/0000.1"
        self.write()
        self.assertTrue(check_properties.check(self.tmp))

    def comp(self, edit):
        p = self.tmp / "brain/completeness.tsv"
        rows = list(csv.reader(open(p), delimiter="\t"))
        rows = edit(rows)
        with open(p, "w", newline="") as fh:
            csv.writer(fh, delimiter="\t", lineterminator="\n").writerows(rows)
        return check_properties.check(self.tmp)

    def test_completeness_entity_set(self):
        def find(rows, e, p):
            return next(r for r in rows if r[0] == "entity_property" and r[2] == e and r[3] == p)
        def ghost(rows):
            r = list(find(rows, "tarot", "course_stage")); r[2] = "ghost-course"
            return rows + [r]
        def wrong(rows):
            r = list(find(rows, "tarot", "course_stage")); r[1], r[2], r[3] = "study", "gfs-patent", "study_stage"
            return rows + [r]
        def dropped(rows):
            return [r for r in rows if not (r[0] == "entity_property" and r[2] == "tarot")]
        def dup(rows):
            return rows + [list(find(rows, "tarot", "course_stage"))]
        for name, fn in (("ghost", ghost), ("wrong type", wrong), ("dropped", dropped), ("duplicate", dup)):
            with self.subTest(name):
                self.setUp()
                self.assertTrue(self.comp(fn), name)

    def test_header(self):
        self.rows[0][0] = "id"
        self.write()
        self.assertTrue(check_properties.check(self.tmp))


if __name__ == "__main__":
    unittest.main()
