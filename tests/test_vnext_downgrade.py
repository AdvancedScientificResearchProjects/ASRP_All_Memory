"""ADR-0014: downgrade() = reverse() без вердиктов рёбер и rank. Всё остальное строго."""
from copy import deepcopy
from pathlib import Path
import unittest

from test_migrate_vnext import m, sample

ROOT = Path(__file__).resolve().parents[1]


def seal(graph):
    graph["checksum"] = m.digest({k: v for k, v in graph.items() if k != "checksum"})
    return graph


def graph():
    doc = sample()
    doc["facts"][0]["source"] = "a.md:1"
    return m.forward(doc)


def judge(g):
    """Ненулевые вердикты на всех рёбрах и rank. Контрольная сумма пересчитана."""
    g = deepcopy(g)
    for s in g["statements"]:
        s["rank"] = "preferred"
        edges = [s["evidence"]["source"]] + (s["evidence"].get("also") or [])
        for e in edges:
            e.update(support="partial", availability="pointer_off", inferred=True)
    return seal(g)


class Corpus(unittest.TestCase):
    def test_all_copies_equal_reverse(self):
        files = sorted((ROOT / "brain/vnext").glob("*.yaml"))
        self.assertTrue(files)
        for path in files:
            g = m.load(path.read_bytes())
            bare = deepcopy(g)  # the same copy without edge verdicts (canonical: vnext carries them)
            for s in bare["statements"]:
                edges = [s["evidence"]["source"]] + (s["evidence"].get("also") or [])
                for e in edges:
                    if isinstance(e, dict):
                        e.update(support="unknown", availability="unknown", inferred=None)
            self.assertEqual(m.downgrade(g), m.reverse(seal(bare)), path.name)


class Downgrade(unittest.TestCase):
    def test_default_equals_reverse(self):
        g = graph()
        self.assertEqual(m.downgrade(g), m.reverse(g))

    def test_verdicts_ignored_reverse_fails(self):
        g = graph()
        j = judge(g)
        with self.assertRaises(m.Invalid):
            m.reverse(j)
        self.assertEqual(m.downgrade(j), m.reverse(g))

    def test_only_verdict_fields_and_rank(self):
        g = graph()
        n = len(g["statements"][0]["evidence"]["also"])
        self.assertGreater(n, 1)
        j = judge(g)
        j["statements"][0]["evidence"]["also"][1]["support"] = "not_supported"
        self.assertEqual(m.downgrade(seal(j)), m.reverse(g))

    def test_bad_checksum(self):
        g = judge(graph())
        g["statements"][0]["revision"] = "0" * 64
        with self.assertRaises(m.Invalid):
            m.downgrade(g)

    def test_tamper_sealed(self):
        def run(edit):
            g = judge(graph())
            edit(g)
            with self.assertRaises(m.Invalid):
                m.downgrade(seal(g))
        run(lambda g: g["statements"][0].update(revision="0" * 64))
        run(lambda g: g["statements"][0]["assertion"].pop("claim"))
        run(lambda g: g["statements"][0]["assertion"].update(claim="other"))
        run(lambda g: g["statements"][0]["evidence"]["also"].insert(0, g["statements"][0]["evidence"]["also"].pop(1)))
        run(lambda g: g["statements"][0]["evidence"]["source"].pop("level"))
        run(lambda g: g["statements"][0]["evidence"]["source"].update(relation="x"))
        run(lambda g: g["statements"][0]["evidence"]["source"].update(level="LEVEL_A"))
        run(lambda g: g["statements"][0]["evidence"]["source"].pop("support"))
        run(lambda g: g["statements"][0]["evidence"]["source"].update(support="bogus"))
        run(lambda g: g["statements"][0]["evidence"]["source"].update(availability=None))
        run(lambda g: g["statements"][0]["evidence"]["source"].update(inferred="yes"))
        run(lambda g: g["statements"][0].update(rank="best"))
        run(lambda g: g["statements"][0].update(repetitions=[{"x": 1}]))
        run(lambda g: g["statements"][0]["extensions"].update(extra=1))
        run(lambda g: g["metadata"].update(entity="other"))
        run(lambda g: g["sources"].update({"s-x": "x"}))
        run(lambda g: g["statements"].append(deepcopy(g["statements"][0])))

    def test_unsealed_tamper(self):
        for edit in (lambda g: g["statements"][0]["assertion"].pop("claim"),
                     lambda g: g["statements"][0]["evidence"]["also"].insert(0, g["statements"][0]["evidence"]["also"].pop(1)),
                     lambda g: g.update(order=list(reversed(g["order"])))):
            g = judge(graph())
            edit(g)
            with self.assertRaises(m.Invalid):
                m.downgrade(g)

    def test_input_not_mutated(self):
        j = judge(graph())
        before = deepcopy(j)
        m.downgrade(j)
        self.assertEqual(j, before)


if __name__ == "__main__":
    unittest.main()
