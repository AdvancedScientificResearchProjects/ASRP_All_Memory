import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import import_corners as IC  # noqa: E402

LINKS = [{"from": "a", "type": "supports", "to": "b", "origin": "hub-claims:x"},
         {"from": "a", "type": "contradicts", "to": "c", "origin": "hub-claims:x"}]
HAND = [{"from": "h", "type": "cites", "to": "i"}]
FACTS = [{"id": "e.k-one", "claim": "x"}, {"id": "e.kc-two", "claim": "y"}]


def dump(x):
    return yaml.safe_dump(x, allow_unicode=True, sort_keys=False, width=120)


def write(path, text):
    path.write_text(text, encoding="utf-8")
    return path


class PutBlock(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())

    def test_marked_file_is_idempotent_and_keeps_hand_records(self):
        text = (dump([{"from": "z", "type": "cites", "to": "y"}]) + IC.LINK_MARK + dump(LINKS)
                + IC.BLOCK_END + dump(HAND))
        p = write(self.d / "strong.yaml", text)
        IC.put_block(p, IC.LINK_MARK, LINKS)
        self.assertEqual(p.read_text(), text)
        IC.put_block(p, IC.LINK_MARK, LINKS)
        self.assertEqual(p.read_text(), text)
        data = yaml.safe_load(p.read_text())
        self.assertEqual(len(data), 4)

    def test_marked_file_replaces_block(self):
        p = write(self.d / "s.yaml", IC.LINK_MARK + dump(LINKS) + IC.BLOCK_END + dump(HAND))
        IC.put_block(p, IC.LINK_MARK, LINKS[:1])
        self.assertEqual(yaml.safe_load(p.read_text()), LINKS[:1] + HAND)

    def test_missing_marker_new_records_appended_once(self):
        p = write(self.d / "s.yaml", dump(HAND))
        IC.put_block(p, IC.LINK_MARK, LINKS)
        IC.put_block(p, IC.LINK_MARK, LINKS)   # now marked: no second copy
        self.assertEqual(yaml.safe_load(p.read_text()), HAND + LINKS)

    def test_missing_marker_with_existing_generated_links_refuses(self):
        text = dump(HAND + LINKS)
        p = write(self.d / "s.yaml", text)
        with self.assertRaises(SystemExit) as cm:
            IC.put_block(p, IC.LINK_MARK, LINKS)
        self.assertIn("marker is missing", str(cm.exception))
        self.assertEqual(p.read_text(), text)

    def test_missing_marker_with_existing_facts_refuses(self):
        text = "entity: e\nfacts:\n" + dump(FACTS)
        with self.assertRaises(SystemExit):
            IC.refuse_duplicates(text, FACTS, "f")
        IC.refuse_duplicates("entity: e\nfacts:\n- id: e.other\n  claim: z\n", FACTS, "f")   # no clash: fine


if __name__ == "__main__":
    unittest.main()
