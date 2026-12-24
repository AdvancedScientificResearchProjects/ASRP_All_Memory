# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""tools/brain_header.py: stored node places, lobes by direction, deterministic example fact."""
import copy
import json
import sys
import unittest
import xml.dom.minidom
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import brain_header as BH  # noqa: E402
from svg_engine import LayoutError  # noqa: E402

MEM = json.loads((ROOT / "docs/data/memory.json").read_text(encoding="utf-8"))
LAY = json.loads((ROOT / "docs/data/header-layout.json").read_text(encoding="utf-8"))


class BrainHeader(unittest.TestCase):
    def test_every_neuron_has_a_place_in_its_lobe(self):
        self.assertEqual(sorted(LAY["nodes"]), sorted(n["id"] for n in MEM["neurons"]))
        for n in MEM["neurons"]:
            self.assertEqual(LAY["nodes"][n["id"]]["lobe"], BH.LOBE_OF[n["direction"]], n["id"])

    def test_known_neurons_do_not_move(self):
        mem, gone = copy.deepcopy(MEM), MEM["neurons"][0]["id"]
        stored = copy.deepcopy(LAY)
        stored["nodes"]["ghost"] = {"lobe": "media", "x": 0, "y": 0}
        del stored["nodes"][gone]
        new = BH.place(mem, stored)
        self.assertNotIn("ghost", new["nodes"])
        self.assertIn(gone, new["nodes"])
        self.assertEqual({k: v for k, v in new["nodes"].items() if k != gone}, {k: v for k, v in LAY["nodes"].items() if k != gone})
        self.assertEqual(BH.place(mem, new), new)

    def test_a_big_new_neuron_moves_nobody(self):
        mem = copy.deepcopy(MEM)
        new = {**copy.deepcopy(mem["neurons"][0]), "id": "zz-new", "direction": "rnd", "facts": {"proven": 60, "stated": 0, "open": 0, "refuted": 0}}
        mem["neurons"].append(new)
        stored = copy.deepcopy(LAY)
        moved = next(i for i, v in stored["nodes"].items() if v["lobe"] == "media")
        stored["nodes"][moved]["x"] += .001  # a stored place is used as it is, not recomputed
        lay = BH.place(mem, stored)
        self.assertEqual(lay["cuts"], LAY["cuts"])
        self.assertEqual({k: v for k, v in lay["nodes"].items() if k != "zz-new"}, stored["nodes"])
        self.assertEqual(lay["nodes"]["zz-new"]["lobe"], "rnd")

    def test_nodes_do_not_overlap(self):
        r = {n["id"]: BH.node_r(sum(n["facts"].values())) for n in MEM["neurons"]}
        p = [(v["x"], v["y"], r[i]) for i, v in LAY["nodes"].items()]
        for a in range(len(p)):
            for b in range(a):
                self.assertGreater(((p[a][0] - p[b][0]) ** 2 + (p[a][1] - p[b][1]) ** 2) ** .5, p[a][2] + p[b][2])

    def test_unknown_direction_stops_the_build(self):
        mem = copy.deepcopy(MEM)
        mem["neurons"][0]["direction"] = "no-such-direction"
        with self.assertRaises(LayoutError):
            BH.place(mem, LAY)

    def test_pictures_are_valid_and_repeatable(self):
        for lang in ("en", "ru"):
            for mobile in (False, True):
                svg = BH.render(MEM, lang, mobile, LAY)
                self.assertEqual(svg, BH.render(MEM, lang, mobile, LAY))
                xml.dom.minidom.parseString(svg)
                self.assertIn(BH.example(MEM)["source"], svg)  # the full path is in <desc>
                for k in BH.KEYS:
                    self.assertIn(BH.NAMES[k][lang == "ru"], svg)


if __name__ == "__main__":
    unittest.main()
