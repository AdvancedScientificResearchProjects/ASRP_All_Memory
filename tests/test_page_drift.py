import unittest

from tools import page_drift as d


class PageDriftTest(unittest.TestCase):
    OLD = {"a.one": {"id": "a.one", "claim": "x", "status": "stated", "external": "caveat"},
           "a.two": {"id": "a.two", "claim": "y", "status": "stated", "external": "caveat"},
           "a.gone": {"id": "a.gone", "claim": "z"}}

    def new(self, **kw):
        n = {k: dict(v) for k, v in self.OLD.items() if k != "a.gone"}
        n["a.one"].update(kw)
        n["a.new"] = {"id": "a.new", "claim": "n"}
        return n

    def test_changed_lists_only_differing_fields(self):
        self.assertEqual(d.changed(self.OLD, self.new(claim="x2", status="open")), {"a.one": ["claim", "status"]})

    def test_added_and_removed_facts_are_not_changes(self):
        self.assertEqual(d.changed(self.OLD, self.new()), {})

    def test_non_text_fields_are_ignored(self):
        self.assertEqual(d.changed(self.OLD, self.new(as_of="2026-12-21", source="s:1")), {})

    def test_hits_mark_untouched_lines_and_skip_nav_region(self):
        page = ("intro [f:a.one](x) and [f:a.two](y)\n"
                "<!-- build_public:nav — generated -->\n[f:a.one](nav)\n<!-- /build_public:nav -->\n"
                "rewritten [f:a.one](x) twice [f:a.one](x)\n")
        old_page = "intro [f:a.one](x) and [f:a.two](y)\nold [f:a.one](x)\n"
        rows = d.hits({"pages/p.md": page}, {"pages/p.md": old_page}, {"a.one": ["claim"]})
        self.assertEqual(rows, [("pages/p.md", 1, "a.one", ["claim"], True), ("pages/p.md", 5, "a.one", ["claim"], False)])

    def test_new_page_has_no_untouched_lines(self):
        rows = d.hits({"pages/n.md": "t [f:a.one](x)\n"}, {}, {"a.one": ["say_en"]})
        self.assertEqual(rows, [("pages/n.md", 1, "a.one", ["say_en"], False)])


if __name__ == "__main__":
    unittest.main()
