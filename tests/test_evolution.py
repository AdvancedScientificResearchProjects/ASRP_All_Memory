from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.evolution import journal, replay, validate


def row(n=1, event="documented", **extra):
    return dict(id=str(n), claim="a", revision="v1", event=event, date=f"2026-01-{n:02}",
                recorded=f"2026-02-{n:02}", by="editor", source="record",
                link="https://example.org/doc", external="caveat", **extra)


def fold(*events, at="2026-02-14", access="ok"):
    return replay(list(events), at, access)


class HistoryTest(unittest.TestCase):
    def setUp(self):
        self.review = row(2, "reviewed", availability="available", support="supports",
                          valid_from="2026-01-01", review_due="2026-02-15", preferred=True)

    def test_as_known(self):
        self.assertEqual(fold(row(), self.review, at="2026-02-01")["support"], "unknown")
        self.assertEqual(fold(row(), self.review)["rank"], "preferred")
        self.assertEqual(fold(row(), self.review, at="2026-02-15")["freshness"], "due")
        self.assertEqual(fold(row(), self.review, at="2026-02-16")["rank"], "normal")

    def test_policy_first(self):
        for gate in ["no", "embargo", "legal_review", "unknown", "not_applicable"]:
            self.assertIsNone(fold(row(), self.review, access=gate)["rank"])
        for patch in [dict(support="partial"), dict(availability="pointer_off"), dict(preferred=False)]:
            self.assertEqual(fold(row(), self.review | patch)["rank"], "normal")

    def test_retraction(self):
        old = [row(), self.review]
        state = fold(*old, row(3, "retracted", target="2"))
        self.assertEqual((state["support"], state["rank"]), ("unknown", "deprecated"))
        self.assertEqual(len(old), 2)

    def test_correction(self):
        corrected = row(3, "corrected", target="2", availability="available", support="partial")
        self.assertEqual(fold(row(), self.review, corrected)["support"], "partial")
        with self.assertRaises(ValueError):
            fold(row(), corrected)

    def test_revisions(self):
        new = row(3, "revised", target="2") | {"revision": "v2"}
        self.assertEqual(fold(row(), self.review, new)["support"], "unknown")

    def test_review_is_not_replication(self):
        result = fold(row(kinds=["plan", "prediction"]), row(2, "peer_reviewed"))
        self.assertEqual((result["kind"], result["evidence"]), ("mixed", "E1"))
        self.assertNotIn("independent_replication", result["events"])
        self.assertEqual(fold(row(), row(2, "reproduction_failed"))["evidence"], "E2f")

    def test_append(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "journal"
            path.write_bytes(b"{}\n")
            with self.assertRaisesRegex(ValueError, "append-only"):
                journal(path, b"previous\n")
        for bad in [[row(), row()], [row(2), row()], [row() | {"rank": "preferred"}]]:
            with self.assertRaises(ValueError):
                validate(bad)
