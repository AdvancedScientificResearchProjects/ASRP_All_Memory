import io
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import check as C  # noqa: E402


def run_schema(strong, weak=None, open_dups=None):
    real_ld, real_open = C.ld, C.OPEN_STRONG_DUPS

    def ld(p):
        s = str(p)
        if s.endswith("brain/links/strong.yaml"):
            return strong
        if weak is not None and s.endswith("brain/links/weak.yaml"):
            return weak
        return real_ld(p)

    C.ld = ld
    C.OPEN_STRONG_DUPS = set(open_dups or ())
    try:
        with mock.patch("sys.stdout", new_callable=io.StringIO) as out:
            C.schema()
        return out.getvalue()
    finally:
        C.ld, C.OPEN_STRONG_DUPS = real_ld, real_open


L = {"from": "gms", "type": "part_of", "to": "consciousness-dreams", "source": "closed ASRP materials", "status": "stated"}
W = {"from": "gms", "kind": "lineage", "to": "consciousness-dreams", "why": "x"}
KEY = "gms|part_of|consciousness-dreams"


class StrongDuplicates(unittest.TestCase):
    def test_strong_duplicate_is_error(self):
        out = run_schema([L, dict(L)])
        self.assertIn(f"  ERROR brain/links/strong: duplicate link {KEY}", out)

    def test_listed_strong_duplicate_is_warning(self):
        out = run_schema([L, dict(L)], open_dups={KEY})
        self.assertIn(f"brain/links/strong: duplicate link {KEY}", out)
        self.assertIn(f"  warn  brain/links/strong: duplicate link {KEY}", out)
        self.assertNotIn(f"  ERROR brain/links/strong: duplicate link {KEY}", out)

    def test_weak_duplicate_is_warning(self):
        out = run_schema([L], weak=[W, dict(W)])
        self.assertIn("  warn  brain/links/weak: duplicate link gms|lineage|consciousness-dreams", out)

    def test_stale_open_entry_warns(self):
        out = run_schema([L], open_dups={KEY})
        self.assertIn(f"OPEN_STRONG_DUPS lists {KEY}, which is no longer duplicated", out)


if __name__ == "__main__":
    unittest.main()
