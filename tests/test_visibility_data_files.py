"""check_visibility scans every data file under brain/ and the files attached to a release (ADR-0020 D5)."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_visibility as cv

CLOSED = "https://github.com/AdvancedScientificResearchProjects/" + "Some_Closed_Repo/blob/main/x.md"
MAIL = "jane.doe" + "@" + "example.com"
SUM = "USD " + "9,000,000"
# one per file named in ADR-0020 D5, plus a name nobody has thought of yet
FILES = ["brain/source-archive.yaml", "brain/changes/2026.12.1.yaml", "brain/eval/questions.yaml", "brain/hypotheses.yaml",
         "brain/evidence.yaml", "brain/evidence-events.jsonl", "brain/some-new-file.yaml", "brain/eval/results/run.json",
         "brain/new.tsv", "brain/vnext-other.yaml",
         "brain/facts/sub/x.yaml", "brain/links/new.yaml", "brain/usage/notes.md", "brain/vnext-edge-events.yaml"]
RELEASE = ["RELEASE.json", "SHA256SUMS", "fact-versions.jsonl"]


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    rec = {"url": value}
    path.write_text({".yaml": yaml.safe_dump([rec]), ".json": json.dumps([rec]), ".jsonl": json.dumps(rec) + "\n"}
                    .get(path.suffix, f"0123  {value}\n"))


class Base(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        (self.root / "brain").mkdir()
        (self.root / "rules").mkdir()
        (self.root / "brain/entities.yaml").write_text("[]\n")
        (self.root / "rules/public-sources.yaml").write_text("public: []\n")
        (self.root / "rules/public-repos.yaml").write_text("public: [Open_Repo]\n")

    def errs(self):
        return cv.check(self.root)[0]


class T(Base):
    def test_clean_files_pass(self):
        for f in FILES:
            write(self.root / f, "https://example.org/article")
        self.assertEqual(self.errs(), [])

    def test_planted_closed_address(self):
        for f in FILES:
            with self.subTest(f):
                write(self.root / f, CLOSED)
                self.assertTrue(any(e.startswith("V7 " + f) for e in self.errs()))
                (self.root / f).unlink()

    def test_planted_leak_and_private_path(self):
        for f in FILES:
            with self.subTest(f):
                write(self.root / f, MAIL)
                self.assertTrue(any(e.startswith("V4 " + f) and "email" in e for e in self.errs()))
                write(self.root / f, "private/brain/x.yaml")
                self.assertTrue(any(e.startswith("V4 " + f) and "closed source tree" in e for e in self.errs()))
                (self.root / f).unlink()

    def test_key_names_and_comments(self):
        p = self.root / "brain/source-archive.yaml"
        p.write_text(yaml.safe_dump([{MAIL: 1}]))
        self.assertTrue(any("email" in e for e in self.errs()))
        p.write_text(f"# {CLOSED}\n[]\n")
        self.assertTrue(any(e.startswith("V7") for e in self.errs()))

    def test_unscannable_is_an_error(self):
        for f, body in (("brain/eval/a.yaml", b"a: [\n"), ("brain/eval/b.bin", b"x"), ("brain/eval/c.json", b"{"),
                        ("brain/eval/d.tsv", b"\xff\xfe")):
            with self.subTest(f):
                p = self.root / f
                p.parent.mkdir(exist_ok=True)
                p.write_bytes(body)
                self.assertTrue(any(f in e and "cannot be scanned" in e for e in self.errs()))
                p.unlink()

    def test_shadowed_values(self):
        for f, body in (("brain/eval/a.yaml", f"url: {CLOSED}\nurl: ok\n"), ("brain/eval/b.yaml", f"{{<<: {{u: '{CLOSED}'}}, u: ok}}\n"),
                        ("brain/eval/e.yaml", 'url: "' + CLOSED.replace("github", "\\x67ithub") + '"\nurl: ok\n'),
                        ("brain/eval/c.json", json.dumps({"u": CLOSED})[:-1] + ', "u": "ok"}'),
                        ("brain/eval/d.json", '{"u": "' + CLOSED.replace("github", "\\u0067ithub") + '", "u": "ok"}')):
            with self.subTest(f):
                p = self.root / f
                p.parent.mkdir(exist_ok=True)
                p.write_text(body)
                self.assertTrue(any(e.startswith("V7 " + f) for e in self.errs()))
                p.unlink()

    def test_parser_crash_does_not_print_the_text(self):
        p = self.root / "brain/x.yaml"
        for body in (f"a: !!bool {MAIL}\n", f"&a [*a, {MAIL}]\n"):
            p.write_text(body)
            e = self.errs()
            self.assertTrue(any("cannot be scanned" in x for x in e))
            self.assertFalse(any(MAIL in x for x in e))

    def test_symlink_and_file_name(self):
        (self.root / "brain/link.yaml").symlink_to("../private/x.yaml")
        self.assertTrue(any("brain/link.yaml" in e for e in self.errs()))
        (self.root / "brain/link.yaml").unlink()
        (self.root / f"brain/{MAIL}").mkdir()
        for f in (f"brain/{MAIL}.yaml", f"brain/{MAIL}/x.yaml"):
            (self.root / f).write_text("[]\n")
            e = self.errs()
            self.assertTrue(any("email" in x for x in e), f)
            self.assertFalse(any(MAIL in x for x in e), f)
            (self.root / f).unlink()
        (self.root / f"brain/{MAIL}.yaml").symlink_to("x")
        self.assertFalse(any(MAIL in x for x in self.errs()))

    def test_gitkeep(self):
        p = self.root / "brain/eval/.gitkeep"
        p.parent.mkdir()
        p.write_text("")
        self.assertEqual(self.errs(), [])
        p.write_text(CLOSED)
        self.assertTrue(self.errs())

    def test_release_files(self):
        for f in RELEASE:
            with self.subTest(f):
                p = self.root / "out" / f
                write(p, "docs/data/facts.json")
                self.assertEqual(cv.check_files([p], self.root), [])
                write(p, CLOSED)
                self.assertTrue(any(e.startswith("V7 " + f) for e in cv.check_files([p], self.root)))
                write(p, MAIL)
                self.assertTrue(any("email" in e for e in cv.check_files([p], self.root)))
        self.assertTrue(cv.check_files([self.root / "absent"], self.root))


class Records(Base):
    """Files with their own reader: nothing in them may stay unread."""
    FACT = "facts:\n  - {id: e.a, visibility: public, claim: x, source: example.org}\n"

    def hit(self, rule, **files):
        for f, body in files.items():
            p = self.root / f
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(body)
        e = self.errs()
        for f in files:
            (self.root / f).unlink()
        self.assertTrue(any(x.startswith(rule) for x in e), (rule, files, e))
        self.assertFalse(any(MAIL in x or CLOSED in x for x in e))

    def test_clean(self):
        for f, body in (("brain/facts/e.yaml", self.FACT), ("README.md", "The folders `sources/<x>` and `private/`.\n"),
                        ("docs/a.md", "`sources/legal/...`\n"), ("docs/a.tsv", "a\tb\n")):
            (self.root / f).parent.mkdir(exist_ok=True)
            (self.root / f).write_text(body)
        self.assertEqual(self.errs(), [])

    def test_visibility_on_the_fact_itself(self):
        self.hit("V7", **{"brain/facts/e.yaml": self.FACT.replace("example.org", f"'{CLOSED}'")})

    def test_everything_written_in_a_record_file(self):
        twice = f"facts:\n  - id: e.a\n    visibility: public\n    source: {CLOSED}\n    source: ok\n"
        for body in (twice, self.FACT + f"# {CLOSED}\n", f"about: {CLOSED}\n" + self.FACT):
            self.hit("V7", **{"brain/facts/e.yaml": body})
            self.hit("V4", **{"brain/facts/e.yaml": body.replace(CLOSED, MAIL)})
        self.hit("V4", **{"brain/facts/e.yaml": self.FACT.replace("example.org", f"'{MAIL}'")})
        for f, body in (("brain/conflicts.yaml", "a: {}\n"), ("brain/usage/log.jsonl", '{{"q": "{}"}}\n'),
                        ("brain/links/strong.yaml", "[] # {}\n"), ("brain/vnext-theses/e.yaml", "a: 1 # {}\n")):
            self.hit("V7", **{f: body.replace("{{", "{").replace("}}", "}").replace("{}", CLOSED)})
        self.hit("V4", **{"brain/vnext-edge-events.jsonl": '{"note": "a", "note": "b"}\n'})

    def test_amount_in_a_comment_or_under_a_repeated_key(self):
        self.hit("V4", **{"brain/facts/e.yaml": self.FACT + f"# paid {SUM}\n"})
        self.hit("V4", **{"brain/facts/e.yaml": self.FACT.replace("claim: x", f"claim: '{SUM}', claim: x")})

    def test_file_name_is_masked(self):
        self.hit("V4", **{f"brain/facts/{MAIL}.yaml": self.FACT})

    def test_two_records_with_one_id(self):
        self.hit("V1", **{"brain/facts/a.yaml": self.FACT, "brain/facts/b.yaml": self.FACT})
        self.hit("V1", **{"brain/facts/a.yaml": self.FACT.replace("id: e.a, ", "")})

    def test_pages_texts_and_tables(self):
        for f in ("README.md", "docs/a.md", "views/a.md", "decisions/a.md", "llms.txt"):
            self.hit("V7", **{f: CLOSED + "\n"})
        for f in ("views/a.md", "docs/facts/e.md", "docs/data/a.json", "graph/g.json"):
            self.hit("V7", **{f: "sources/closed/x.md\n"})
        for f in ("docs/a.tsv", "docs/a.csv", "tools/a.tsv", "docs/a.py"):
            self.hit("V4", **{f: MAIL + "\n"})


class Amounts(Base):
    """Amounts of facts with amount_public may be repeated in lists of changes and release files, and nowhere else."""
    PUB, OTHER, OLD = "$" + "1.81 million", "$" + "9,876", "$" + "1,111"

    def git(self, *a, cwd=None):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t", *a], cwd=cwd or self.root, check=True, capture_output=True, text=True).stdout.strip()

    def setUp(self):
        super().setUp()
        for d in ("facts", "changes"):
            (self.root / "brain" / d).mkdir()
        self.git("init", "-q", "-b", "main")
        self.facts(self.OLD)
        self.git("add", "-A")
        self.git("commit", "-qm", "old")
        self.old, self.to = self.git("rev-parse", "HEAD"), None
        self.facts(self.PUB)
        self.ok = {"id": "a.open", "old_en": f"Sold for {self.OLD}.", "new_en": f"Sold for {self.PUB}."}

    def facts(self, amount):
        facts = [{"id": "a.open", "claim": f"Sold for {amount}.", "amount_public": True}, {"id": "a.shut", "claim": "Sold."}]
        (self.root / "brain/facts/a.yaml").write_text(yaml.safe_dump({"visibility": "public", "facts": facts}))

    def amounts(self, *entries, comment="", start=None):
        doc = {"from": start or self.old, "to": self.to or self.old, "entries": list(entries)}
        (self.root / "brain/changes/2026.12.1.yaml").write_text(yaml.safe_dump(doc, width=60) + comment)
        return [e for e in self.errs() if "amount" in e]

    def test_list_of_changes(self):
        self.assertEqual(self.amounts(self.ok), [])
        self.assertTrue(self.amounts(self.ok, {"id": "a.shut", "old_en": f"Sold for {self.PUB}."}))
        self.assertTrue(self.amounts(self.ok, {"id": "a.gone", "old_en": f"Sold for {self.OTHER}."}))
        self.assertTrue(self.amounts(self.ok, comment=f"# {self.OTHER}\n"))

    def test_the_list_itself_allows_nothing(self):
        for field in ("reason_en", "old_en", "new_ru", "status"):
            self.assertTrue(self.amounts({**self.ok, field: f"A client paid {self.OTHER} under a closed contract."}), field)
        self.assertTrue(self.amounts({**self.ok, "others": {"word": "disputed", "sides": self.OTHER}}))

    def test_unknown_start_is_an_error(self):
        for start in ("0" * 40, "main"):
            self.assertTrue(self.amounts(self.ok, start=start))

    def test_shallow_clone_asks_origin(self):
        self.amounts(self.ok)
        self.git("add", "-A")
        self.git("commit", "-qm", "new")
        with tempfile.TemporaryDirectory() as d:
            self.git("clone", "-q", "--depth", "1", f"file://{self.root}", d + "/c", cwd=d)
            self.assertEqual([e for e in cv.check(Path(d) / "c")[0] if "amount" in e], [])

    def test_released_list_survives_a_later_correction(self):
        self.git("commit", "-qam", "release 1")
        self.to = self.git("rev-parse", "HEAD")
        self.facts("$" + "2.5 million")
        self.assertEqual(self.amounts(self.ok), [])
        self.assertTrue(self.amounts({**self.ok, "reason_en": self.OTHER}))
        self.git("checkout", "-q", "--orphan", "elsewhere")
        self.git("commit", "-qam", "other history")
        self.assertTrue(self.amounts(self.ok))

    def test_wrapped_line(self):
        for n in range(20, 60):
            self.assertEqual(self.amounts({**self.ok, "reason_en": "x" * n + f" sold for {self.PUB} in all"}), [], n)

    def test_scale_is_part_of_the_amount(self):
        self.assertTrue(self.amounts({**self.ok, "reason_en": self.PUB.replace("million", "billion")}))
        self.assertEqual(self.amounts({**self.ok, "reason_en": f"It is {self.PUB}, not {self.OLD}."}), [])

    def test_corrections_page(self):
        self.amounts(self.ok)
        for name in ("views/corrections.md", "views/ru/corrections.md"):
            p = self.root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            for text, ok in ((f"### `a.open` · Value corrected\n\n- Was: ~~{self.OLD}~~\n- Now: {self.PUB}\n", True), (f"### `a.open` · Refuted\n\n- Reason: {self.OTHER}\n", False),
                             (f"### `a.open` · Refuted\n\n### `a.shut` · Refuted\n\n- Now: {self.PUB}\n", False), (f"## 2026.12.1\n\n{self.PUB}\n", False)):
                p.write_text(text)
                self.assertEqual([e for e in self.errs() if "amount" in e] == [], ok, text)
            p.unlink()

    def test_every_amount_pattern_is_compared(self):
        extra = [("amount-other", re.compile(r"\bUSD \d[\d,]*"))]
        with mock.patch.object(cv, "LEAKS", cv.LEAKS + ([] if any(n != "amount" and n.startswith("amount") for n, _ in cv.LEAKS) else extra)):
            self.assertTrue(cv._amounts("USD " + "5,000"))
            self.assertFalse(cv._amounts("USD " + "5,000") <= cv.Amounts(self.root).all)

    def test_other_data_files(self):
        (self.root / "brain/other.yaml").write_text(yaml.safe_dump([f"Sold for {self.PUB}."]))
        self.assertTrue([e for e in self.errs() if "amount" in e])

    def test_release_files(self):
        self.amounts(self.ok)
        notes = self.root / "NOTES.md"
        for text, ok in ((f"- Refuted: Sold for {self.OLD}. Now {self.PUB}, more.", True), (f"Sold for {self.OTHER}.", False), (f"{self.PUB} and {self.OTHER}", False)):
            notes.write_text(text)
            self.assertEqual([e for e in cv.check_files([notes], self.root) if "amount" in e] == [], ok, text)


if __name__ == "__main__":
    unittest.main()
