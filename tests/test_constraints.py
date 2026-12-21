import unittest
from copy import deepcopy

from tools import check_constraints as c


class ConstraintTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original, cls.rules = c.load()

    def setUp(self):
        self.facts = deepcopy(self.original)

    def verify(self):
        return c.check(self.facts, self.rules)

    def change(self, key, before, after):
        f = self.facts[key]
        self.assertIn(before, f["claim"])
        f["claim"] = f["claim"].replace(before, after, 1)

    def test_snapshot_and_partial_dates(self):
        self.facts[c.TOTAL]["checked"] = "2026-12-21"
        self.assertEqual(self.verify(), [])

    def test_future(self):
        self.facts[c.TOTAL]["checked"] = "2026-12-20"
        self.assertTrue(self.verify())

    def test_withdrawal_before_filing(self):
        self.change(c.WITHDRAWN, "2026-05-12", "2026-02-12")
        self.assertTrue(self.verify())

    def test_wrong_identity_same_count(self):
        self.change(c.FILINGS, "2025/1095.1", "2025/9999.1")
        self.assertTrue(self.verify())

    def test_partition(self):
        self.change(c.GROUPS, "engineering stack 6", "engineering stack 5")
        self.assertTrue(self.verify())

    def test_omitted_modules_still_count(self):
        self.change("lucid-dreams.public-catalog-entry-2026-12-21", "10 modules", "8 modules")
        self.assertTrue(self.verify())

    def test_missing_card(self):
        del self.facts["ai-agents.public-catalog-entry-2026-12-21"]
        self.assertTrue(self.verify())

    def test_extractor_drift_blocks(self):
        self.change(c.TOTAL, "describes", "lists")
        with self.assertRaisesRegex(ValueError, "extraction"):
            self.verify()

    def test_july_delta(self):
        self.change("tarot.catalogue-card-2026-07-09", "25 lessons", "24 lessons")
        self.assertTrue(self.verify())

    def test_public_vs_total(self):
        self.facts["research-hub.registry-5-public-studies"]["value"] += 1
        self.assertTrue(self.verify())
