"""ADR-0014 step 1-2: committed v-next copy of the public fact corpus. Synthetic trees are built in a temp dir."""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))
import vnext_corpus as vc  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import schema_fixture  # noqa: E402
from test_migrate_vnext import m, sample  # noqa: E402

REAL = Path(__file__).resolve().parents[1]


def tree(root, docs, exclusions=None):
    (root / "brain/facts").mkdir(parents=True)
    (root / "rules").mkdir()
    (root / "rules/vnext-switch.yaml").write_text("canonical: v2\n", encoding="utf-8")
    for name, doc in docs.items():
        (root / "brain/facts" / name).write_bytes(m.dump(doc))
    if exclusions is not None:
        (root / "rules/vnext-exclusions.yaml").write_text(exclusions, encoding="utf-8")


class RealTree(unittest.TestCase):
    def test_committed_copy_is_current_and_reverses(self):
        errs, metrics = schema_fixture.part(vc)
        self.assertEqual(errs, [])
        n = len(list((REAL / "brain/facts").glob("*.yaml")))
        self.assertEqual(metrics["documents"] + metrics["excluded"], n)
        self.assertEqual(metrics["h_equal"], metrics["documents"])
        self.assertEqual((metrics["emit_mismatch"], metrics["canonical"]), (0, "vnext"))


class Synthetic(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.addCleanup(self.tmp.cleanup)

    def test_write_then_check_clean(self):
        tree(self.root, {"catalog.yaml": sample()})
        self.assertEqual(vc.write(self.root), [])
        errs, metrics = vc.check(self.root)
        self.assertEqual((errs, metrics["documents"], metrics["statements"], metrics["evidence_edges"]), ([], 1, 1, 4))
        self.assertEqual(vc.write(self.root), [])  # deterministic

    def test_missing_stale_extra(self):
        tree(self.root, {"catalog.yaml": sample()})
        errs, metrics = vc.check(self.root)
        self.assertEqual(metrics["missing"], 1)
        vc.write(self.root)
        copy = self.root / "brain/vnext/catalog.yaml"
        copy.write_bytes(copy.read_bytes().replace(b"catalog.entries", b"catalog.other", 1))
        errs, metrics = vc.check(self.root)
        self.assertEqual(metrics["stale"], 1)
        self.assertTrue(any("stale" in e for e in errs))
        vc.write(self.root)
        (self.root / "brain/vnext/ghost.yaml").write_text("x: 1\n")
        errs, metrics = vc.check(self.root)
        self.assertEqual(metrics["extra"], 1)

    def test_source_change_makes_copy_stale(self):
        tree(self.root, {"catalog.yaml": sample()})
        vc.write(self.root)
        doc = sample()
        doc["facts"][0]["claim"] = "changed"
        (self.root / "brain/facts/catalog.yaml").write_bytes(m.dump(doc))
        errs, _ = vc.check(self.root)
        self.assertTrue(any("stale" in e for e in errs))

    def test_forged_copy_fails_reverse(self):
        tree(self.root, {"catalog.yaml": sample()})
        vc.write(self.root)
        other = sample()
        other["facts"][0]["claim"] = "forged"
        copy = self.root / "brain/vnext/catalog.yaml"
        copy.write_bytes(m.dump(m.forward(other)))
        errs, metrics = vc.check(self.root)
        self.assertEqual(metrics["reverse_mismatch"], 1)
        self.assertTrue(any("differs" in e for e in errs))

    def test_unprojectable_needs_exclusion(self):
        bad = sample()
        bad["facts"][0]["status"] = "bogus"
        tree(self.root, {"catalog.yaml": sample(), "bad.yaml": bad})
        self.assertTrue(vc.write(self.root))  # refuses to write
        errs, _ = vc.check(self.root)
        self.assertTrue(any("bad.yaml" in e and "cannot be projected" in e for e in errs))

    def test_exclusion_honoured_and_validated(self):
        bad = sample()
        bad["facts"][0]["status"] = "bogus"
        excl = "- path: brain/facts/bad.yaml\n  reason: unknown status\n"
        tree(self.root, {"catalog.yaml": sample(), "bad.yaml": bad}, excl)
        self.assertEqual(vc.write(self.root), [])
        errs, metrics = vc.check(self.root)
        self.assertEqual((errs, metrics["documents"], metrics["excluded"]), ([], 1, 1))
        self.assertFalse((self.root / "brain/vnext/bad.yaml").exists())

    def test_stale_or_bad_exclusion_entries(self):
        excl = ("- path: brain/facts/catalog.yaml\n  reason: not needed\n"
                "- path: brain/facts/gone.yaml\n  reason: missing file\n"
                "- path: brain/facts/x.yaml\n")
        tree(self.root, {"catalog.yaml": sample()}, excl)
        errs, _ = vc.check(self.root)
        joined = "\n".join(errs)
        self.assertIn("projects fine", joined)
        self.assertIn("gone.yaml does not exist", joined)
        self.assertIn("needs path and reason", joined)

    def test_duplicate_and_non_list_exclusions(self):
        tree(self.root, {"catalog.yaml": sample()},
             "- path: brain/facts/a.yaml\n  reason: r\n- path: brain/facts/a.yaml\n  reason: r\n")
        self.assertIn("duplicate", "\n".join(vc.check(self.root)[0]))
        (self.root / "rules/vnext-exclusions.yaml").write_text("path: x\n", encoding="utf-8")
        self.assertIn("must be a list", "\n".join(vc.check(self.root)[0]))

    def test_malformed_exclusions_is_an_error_line(self):
        tree(self.root, {"catalog.yaml": sample()}, "- [unclosed\n")
        errs, _ = vc.check(self.root)
        self.assertTrue(any("cannot be read" in e for e in errs))

    def test_non_public_document_in_exclusions_is_honoured(self):
        doc = sample()
        doc["visibility"] = "internal"
        tree(self.root, {"hidden.yaml": doc, "catalog.yaml": sample()},
             "- path: brain/facts/hidden.yaml\n  reason: internal document\n")
        self.assertEqual(vc.write(self.root), [])
        errs, metrics = vc.check(self.root)
        self.assertEqual((errs, metrics["documents"], metrics["excluded"]), ([], 1, 1))

    def test_header_and_one_error_per_stale_document(self):
        tree(self.root, {"catalog.yaml": sample()})
        vc.write(self.root)
        copy = self.root / "brain/vnext/catalog.yaml"
        self.assertTrue(copy.read_bytes().startswith(b"# GENERATED by tools/vnext_corpus.py"))
        copy.write_bytes(copy.read_bytes().replace(b"catalog.entries", b"catalog.other", 1))
        errs, _ = vc.check(self.root)
        self.assertEqual(len([e for e in errs if "catalog.yaml" in e]), 1)

    def test_non_yaml_file_in_copy_dir_is_extra(self):
        tree(self.root, {"catalog.yaml": sample()})
        vc.write(self.root)
        (self.root / "brain/vnext/notes.txt").write_text("x")
        errs, metrics = vc.check(self.root)
        self.assertEqual(metrics["extra"], 1)
        vc.write(self.root)
        self.assertEqual(vc.check(self.root)[0], [])

    def test_symlink_in_corpus_is_an_error(self):
        tree(self.root, {"catalog.yaml": sample()})
        (self.root / "brain/facts/link.yaml").symlink_to(self.root / "brain/facts/catalog.yaml")
        errs, _ = vc.check(self.root)
        self.assertTrue(any("symlink" in e for e in errs))

    def test_non_public_document_is_not_copied(self):
        doc = sample()
        doc["visibility"] = "internal"
        tree(self.root, {"catalog.yaml": doc})
        self.assertTrue(vc.write(self.root))
        self.assertFalse((self.root / "brain/vnext").exists())


class Emit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.addCleanup(self.tmp.cleanup)

    def test_real_corpus_emit_equals_facts(self):
        files, errs = vc.emit(REAL)
        self.assertEqual(errs, [])
        paths, _ = vc.fact_files(REAL)
        self.assertEqual(sorted(files), sorted(p.relative_to(REAL).as_posix() for p in paths))
        for p in paths:
            rel = p.relative_to(REAL).as_posix()
            self.assertEqual(m.digest(m.load(files[rel])), m.digest(m.load(p.read_bytes())), rel)

    def test_emit_ignores_verdicts(self):
        tree(self.root, {"catalog.yaml": sample()})
        vc.write(self.root)
        copy = self.root / "brain/vnext/catalog.yaml"
        graph = m.load(copy.read_bytes())
        for st in graph["statements"]:
            st["rank"] = "preferred"
            ev = st["evidence"]
            for e in ([ev["source"]] if ev.get("source") else []) + list(ev.get("also") or []):
                e.update(support="supports", availability="available", inferred=True)
        copy.write_bytes(m.dump(self._seal(graph)))
        files, errs = vc.emit(self.root)
        self.assertEqual(errs, [])
        self.assertEqual(m.digest(m.load(files["brain/facts/catalog.yaml"])), m.digest(sample()))

    def _seal(self, graph):
        graph["checksum"] = m.digest({k: v for k, v in graph.items() if k != "checksum"})
        return graph

    def test_emit_skips_non_yaml_and_directories(self):
        tree(self.root, {"catalog.yaml": sample()})
        vc.write(self.root)
        (self.root / "brain/vnext/sub").mkdir()
        (self.root / "brain/vnext/notes.txt").write_text("x")
        files, errs = vc.emit(self.root)
        self.assertEqual(errs, [])
        self.assertEqual(list(files), ["brain/facts/catalog.yaml"])

    def test_sealed_tampered_copy_is_one_error(self):
        tree(self.root, {"catalog.yaml": sample()})
        vc.write(self.root)
        copy = self.root / "brain/vnext/catalog.yaml"
        graph = m.load(copy.read_bytes())
        graph["statements"][0]["assertion"]["claim"] = "tampered"
        copy.write_bytes(m.dump(self._seal(graph)))
        errs, metrics = vc.check(self.root)
        self.assertEqual(len([e for e in errs if "brain/vnext/catalog.yaml" in e or "facts/catalog.yaml" in e]), 1)
        self.assertEqual(metrics["reverse_mismatch"], 1)

    def test_emit_mismatch_is_one_error_per_document(self):
        tree(self.root, {"catalog.yaml": sample()})
        vc.write(self.root)
        other = sample()
        other["facts"][0]["claim"] = "other"
        real = vc.emit_graph
        vc.emit_graph = lambda graph: m.dump(other)
        self.addCleanup(setattr, vc, "emit_graph", real)
        errs, metrics = vc.check(self.root)
        self.assertEqual(metrics["emit_mismatch"], 1)
        self.assertEqual([e for e in errs if "emit(" in e], [e for e in errs])
        self.assertEqual(len(errs), 1)

    def test_emit_out_dir_never_touches_facts(self):
        tree(self.root, {"catalog.yaml": sample()})
        vc.write(self.root)
        before = (self.root / "brain/facts/catalog.yaml").read_bytes()
        emitted = vc.emit(self.root)
        with mock.patch.object(vc, "ROOT", self.root.resolve()), mock.patch.object(vc, "emit", return_value=emitted), \
                contextlib.redirect_stdout(io.StringIO()), tempfile.TemporaryDirectory() as out:
            for bad in ("brain/facts", "brain/facts/sub", "brain", ".", "brain/other"):
                self.assertIn("--out must not be", str(vc.emit_main(self.root / bad)), bad)
            self.assertEqual(vc.emit_main(out), [])
            self.assertTrue((Path(out) / "brain/facts/catalog.yaml").is_file())
        self.assertEqual((self.root / "brain/facts/catalog.yaml").read_bytes(), before)
        self.assertFalse((self.root / "brain/other").exists())

    def test_excluded_source_is_copied_as_is(self):
        bad = sample()
        bad["facts"][0]["status"] = "bogus"
        tree(self.root, {"catalog.yaml": sample(), "bad.yaml": bad},
             "- path: brain/facts/bad.yaml\n  reason: unknown status\n")
        vc.write(self.root)
        files, errs = vc.emit(self.root)
        self.assertEqual(errs, [])
        self.assertEqual(files["brain/facts/bad.yaml"], (self.root / "brain/facts/bad.yaml").read_bytes())


class Switch(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.addCleanup(self.tmp.cleanup)
        (self.root / "rules").mkdir()

    def put(self, text):
        (self.root / "rules/vnext-switch.yaml").write_text(text, encoding="utf-8")
        return vc.switch(self.root)

    def test_valid_values(self):
        self.assertEqual(self.put("canonical: vnext\n"), ("vnext", []))
        self.assertEqual(self.put("canonical: v2\n"), ("v2", []))

    def test_invalid_values(self):
        for text in ("canonical: v3\n", "canonical: 2\n", "canonical:\n", "canonical: v2\nextra: 1\n",
                     "- v2\n", "[unclosed\n", "other: v2\n"):
            self.assertTrue(self.put(text)[1], text)

    def test_missing_file_is_an_error(self):
        self.assertTrue(vc.switch(self.root)[1])

if __name__ == "__main__":
    unittest.main()
