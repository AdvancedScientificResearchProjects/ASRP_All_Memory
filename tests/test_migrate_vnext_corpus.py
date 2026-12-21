"""ADR-0014 read-only round trip of all public fact documents. Emit totals only."""
from collections import Counter
import json
from pathlib import Path
import unittest

from test_migrate_vnext import m, sample


CORPUS = Path(__file__).resolve().parents[1] / "brain" / "facts"


def corpus_files(directory):
    if directory.resolve() != directory:
        raise ValueError("The corpus directory must not traverse symlinks")
    files = []
    for path in directory.rglob("*"):
        if path.is_symlink():
            raise ValueError("The corpus must not contain symlinks")
        if path.suffix in (".yaml", ".yml") and path.is_file():
            files.append(path)
    return sorted(files)


def ordered_tree(data):
    return json.dumps(m.typed(m.load(data)), ensure_ascii=True)


def roundtrip(raw):
    wire = m.transform("forward", raw)
    restored = m.transform("reverse", wire)
    graph = m.load(wire)
    return Counter(
        documents=1,
        facts=len(graph["statements"]),
        fields=sum(len(statement["order"]) for statement in graph["statements"]),
        source_entries=len(graph["sources"]),
        tree_equal=int(ordered_tree(raw) == ordered_tree(restored)),
        wire_stable=int(wire == m.transform("forward", restored)),
        byte_equal=int(raw == restored),
        input_bytes=len(raw),
        projected_bytes=len(wire),
        restored_bytes=len(restored),
    )


class CorpusRoundtrip(unittest.TestCase):
    def test_roundtrip_counts_and_formatting(self):
        metrics = roundtrip(b"# removable YAML comment\n" + m.dump(sample()))
        self.assertEqual(
            tuple(metrics[key] for key in
                  ("documents", "facts", "tree_equal", "wire_stable", "byte_equal")),
            (1, 1, 1, 1, 0),
        )

    def test_public_fact_corpus(self):
        files = corpus_files(CORPUS)
        self.assertTrue(files, "Missing public fact corpus")

        totals = Counter()
        failures = 0
        for path in files:
            try:
                totals.update(roundtrip(path.read_bytes()))
            except (ValueError, OSError, TypeError, OverflowError, RecursionError, m.yaml.YAMLError):
                failures += 1

        print(json.dumps(dict(totals, candidates=len(files), errors=failures), sort_keys=True))
        self.assertEqual(failures, 0, "Corpus inputs could not be projected or restored")
        self.assertEqual(totals["tree_equal"], len(files))
        self.assertEqual(totals["wire_stable"], len(files))
