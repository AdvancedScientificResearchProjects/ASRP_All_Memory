# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""tools/grounds_state.py on the small made-up repositories of test_grounds.py (ADR-0018 D5, D7–D11, D13). Offline; `gh` is a fake."""
import atexit
import contextlib
import copy
import functools
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tests")]
import grounds as G  # noqa: E402
import grounds_state as S  # noqa: E402
import test_grounds as T  # noqa: E402

MEM = "ASRP_All_Memory"
FAKE_GH = """#!{python} -IS
import json, os, sys
from pathlib import Path
d, a = Path(os.environ["FAKE_GH"]), sys.argv[1:]
with (d / "calls").open("a") as f:
    f.write(json.dumps(a) + "\\n")
db = json.loads((d / "db").read_text()) if (d / "db").exists() else []
if a[0] == "api":
    sys.exit(print("agent"))
repo = a[a.index("-R") + 1]
if a[1] == "list":
    if (d / "fail").exists():
        sys.stderr.write((d / "fail").read_text())
        sys.exit(1)
    print(json.dumps([x for x in db if x["repo"] == repo]))
elif a[1] == "create":
    db.append({{"repo": repo, "number": len(db) + 1, "state": "OPEN", "author": {{"login": "agent"}}, "title": a[a.index("--title") + 1], "body": sys.stdin.read()}})
else:
    db[int(a[2]) - 1]["state"] = "CLOSED"
(d / "db").write_text(json.dumps(db))
"""


class World(T.World):
    """The same world with a clock, public source paths and a channel that announces."""
    clock = 1_800_000_000

    def __init__(self, tmp):
        super().__init__(tmp)
        self.files[MEM]["rules/public-sources.yaml"] = {"public": [{"path": "sources/study", "nested": ["studies/*"]}, {"path": "sources/journal"}]}
        self.commit(MEM)
        self.hub(self.field(self.rel("study:f-data")))
        self.news(self.say("s-post", "hub:s-n"), self.say("s-other", "study:f-out"))

    def commit(self, repo, main=True):
        World.clock += 60
        T.ENV["GIT_COMMITTER_DATE"] = T.ENV["GIT_AUTHOR_DATE"] = f"{World.clock} +0000"
        if repo == MEM:                         # the state files stand in the memory clone and are committed with it
            for p in (S.SNAPSHOT, S.EVENTS, S.PUBLIC):
                if (self.t / MEM / p).exists():
                    self.files[MEM][p] = (self.t / MEM / p).read_text(encoding="utf-8")
        return super().commit(repo, main)

    def hub(self, *statements, **kw):
        self.grounds("Hub", "hub", statements=list(statements), **kw)

    def say(self, i, target, rel="announces", **kw):
        return {"id": i, "at": "news.yaml", "field": i, "kind": "announcement", "basis": "own", "grounds": [self.rel(target, rel, **kw)]}

    def news(self, *statements):
        self.files["Press"]["news.yaml"] = {s["id"]: f"Post {s['id']}." for s in statements}
        self.grounds("Press", "press", statements=list(statements))

    def finding(self, n=0, **kw):
        self.files["Study"]["knowledge/findings.yaml"]["findings"][n].update(kw)
        return self.commit("Study")

    def fact(self, i, **kw):
        next(f for f in self.files[MEM]["brain/facts/a.yaml"]["facts"] if f["id"] == i).update(kw)
        return self.commit(MEM)

    def run(self, *a, rc=0):
        with contextlib.redirect_stdout(io.StringIO()) as o, contextlib.redirect_stderr(o):
            got = S.main([*a, "--base", str(self.t), "--memory", str(self.t / MEM), "--offline"])
        if got != rc:
            raise AssertionError((got, o.getvalue()))
        return o.getvalue()

    def text(self, p=S.SNAPSHOT):
        f = self.t / MEM / p
        return f.read_text(encoding="utf-8") if f.exists() else ""

    def state(self):
        return json.loads(self.text())

    def events(self):
        return [json.loads(x) for x in self.text(S.EVENTS).splitlines()]

    def edge(self, src, dst=None):
        return next(e for e in self.state()["edges"] if e["source"] == src and (dst is None or e["target"] == dst))

    def refresh(self, *a):
        """New events of one run."""
        n = len(self.events())
        self.run("refresh", *a)
        return self.events()[n:]


@functools.lru_cache(maxsize=None)
def template():
    """One accepted state for all tests of the process, never changed: each test works in its own copy."""
    t = tempfile.TemporaryDirectory()
    atexit.register(t.cleanup)
    w = World(Path(t.name) / "w")
    w.run("refresh")
    return w


class Case(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template = template()

    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.dir = Path(t.name)
        self.w = copy.deepcopy(self.template)
        self.w.t = self.dir / "w"
        shutil.copytree(self.template.t, self.w.t, symlinks=True)

    def kinds(self, events):
        return [(r["event"], r.get("target") if "source" not in r else f"{r['source']} {r['rel']} {r['target']}") for r in events]

    def verified(self):
        self.assertEqual(S.verify(self.w.t / MEM)[0], [])

    def gh(self):
        d = self.dir / "gh"
        d.mkdir(exist_ok=True)
        (d / "gh").write_text(FAKE_GH.format(python=sys.executable))
        (d / "gh").chmod(0o755)
        p = mock.patch.dict(os.environ, {"PATH": f"{d}{os.pathsep}{os.environ['PATH']}", "FAKE_GH": str(d)})
        p.start()
        self.addCleanup(p.stop)
        return d


class Snapshot(Case):
    def test_same_inputs_same_bytes(self):
        a = self.w.text(), self.w.text(S.PUBLIC)
        self.w.run("snapshot")
        self.assertEqual(self.w.refresh(), [])
        self.assertEqual((self.w.text(), self.w.text(S.PUBLIC)), a)
        self.verified()

    def test_content(self):
        s = self.w.state()
        self.assertEqual(set(s["inputs"]), {"memory", "study", "hub", "journal", "press"})
        self.assertEqual(s["inputs"]["study"]["commit"], T.git(self.w.t / "Study", "rev-parse", "HEAD"))
        e = self.w.edge("hub:s-n")
        self.assertEqual((e["state"], e["standing"], e["roots"], e["verified"]), ("ok", "sound", ["series:one"], True))
        self.assertEqual(s["coverage"]["hub"], {"marked_up": {"n": 0, "of": 0}, "declared": {"n": 1, "of": 1}, "verified": {"n": 1, "of": 1}})
        self.assertNotIn("Gemini", self.w.text() + self.w.text(S.PUBLIC), "no text is stored")
        n = json.loads(self.w.text(S.PUBLIC))["nodes"]["study:f-data"]
        self.assertEqual(n["address"], "asrp:Study/knowledge/findings.yaml#f-data")
        self.assertIn("f-data", (self.w.t / "Study" / n["path"]).read_text().splitlines()[n["line"] - 1])

    def test_a_series_behind_a_fact_is_its_root(self):
        self.w.files[MEM]["brain/facts/a.yaml"]["facts"].append({"id": "a.s", "claim": "Series.", "status": "stated", "source": "sources/journal/x.md:1", "derived_from": ["series:one"]})
        self.w.commit(MEM)
        self.w.hub(self.w.field(self.w.rel("memory:a.s")))
        self.w.refresh()
        self.assertEqual(self.w.edge("hub:s-n")["roots"], ["series:one"])
        self.verified()

    def test_evidence_that_does_not_support_gives_no_root(self):
        ev = self.w.files["Study"]["knowledge/findings.yaml"]["findings"][0]["evidence"]
        ev[0]["relation"] = "qualifies"
        self.w.commit("Study")
        self.w.refresh()
        self.assertNotIn("roots", self.w.edge("hub:s-n"))
        self.verified()

    def test_coverage_missing_and_unverified(self):
        r = self.w.rel("study:f-data")
        r["checked"]["verdict"] = "proposed"
        self.w.hub(self.w.field(r), {"id": "s-m", "at": "data/card.yaml", "field": "caveat_en", "kind": "claim", "basis": "missing"})
        self.w.refresh()
        c = self.w.state()["coverage"]["hub"]
        self.assertEqual((c["declared"], c["verified"]), ({"n": 1, "of": 2}, {"n": 0, "of": 2}))

    def test_marked_up_needs_a_mark_in_every_paragraph(self):
        f = self.w.files["Journal"]
        self.assertEqual(self.w.state()["coverage"]["journal"]["marked_up"], {"n": 1, "of": 1})
        self.assertRegex(self.w.state()["inputs"]["journal"]["marked_up"]["journal:d-art"], G.SHA)
        f["doc/content.en.md"] += "\n| a | b |\n|---|---|\n"
        self.w.commit("Journal")
        self.w.refresh()
        self.assertEqual(self.w.state()["coverage"]["journal"]["marked_up"]["n"], 1, "a table needs no mark")
        f["doc/content.en.md"] += "\nA new paragraph without a mark.\n"
        self.w.commit("Journal")
        self.w.refresh()
        self.assertEqual(self.w.state()["coverage"]["journal"]["marked_up"], {"n": 0, "of": 1})
        self.verified()

    def test_snapshot_does_not_swallow_events(self):
        self.w.finding(record_status="refuted")
        old = self.w.text()
        self.assertIn("run refresh", self.w.run("snapshot", rc=2))
        self.assertEqual(self.w.text(), old)

    def test_a_state_that_needs_events_is_refused(self):
        self.w.hub(self.w.field(self.w.rel("memory:a.refuted")))
        for p in (S.SNAPSHOT, S.PUBLIC):
            (self.w.t / MEM / p).unlink()
        self.assertIn("run refresh", self.w.run("snapshot", rc=2))
        self.assertEqual(self.w.text(), "")

    def test_uncommitted_memory_is_refused(self):
        (self.w.t / MEM / "brain/facts/a.yaml").write_text("facts: []\n")
        self.assertIn("uncommitted", self.w.run("refresh", rc=2))


class Refresh(Case):
    def test_weakened_and_restored_between_two_runs(self):
        a = self.w.finding(record_status="refuted")
        b = self.w.finding(record_status="stated")
        new = self.w.refresh()
        self.assertEqual(self.kinds(new), [("weakened", "study:f-data"), ("changed", "study:f-data")])
        self.assertEqual(([r["commit"] for r in new], new[0]["reason"], new[1]["what"], new[1]["to"]), ([a, b], "record_refuted", ["standing"], "sound"))
        self.assertEqual(self.w.edge("hub:s-n")["open"], ["ge-000001"], "a later good event does not end the recheck")
        self.assertEqual(self.w.refresh(), [], "an event is written once")
        self.verified()

    def test_the_same_in_memory(self):
        self.w.hub(self.w.field(self.w.rel("memory:a.data")))
        self.w.refresh()
        self.w.fact("a.data", status="withdrawn")
        self.w.fact("a.data", status="stated")
        self.assertEqual(self.kinds(self.w.refresh()), [("weakened", "memory:a.data"), ("changed", "memory:a.data")])
        self.verified()

    def test_reworded_ground(self):
        self.w.finding(claim_en="Gemini picked 12 of 19.")
        self.assertEqual(self.kinds(self.w.refresh()), [("changed", "study:f-data")])
        self.assertEqual((self.w.edge("hub:s-n")["state"], self.w.edge("press:s-post")["state"]), ("recheck", "ok"))
        self.assertEqual([e["source"] for e in self.w.state()["edges"] if e.get("open")], ["hub:s-n"], "direct dependents with a pin only")
        self.w.hub(self.w.field(self.w.rel("study:f-data")))
        self.assertEqual(self.kinds(self.w.refresh()), [("rechecked", "hub:s-n relies_on study:f-data")])
        self.assertNotIn("open", self.w.edge("hub:s-n"))
        self.verified()

    def test_russian_only_and_dates(self):
        self.w.finding(checked="2026-12-24")
        self.w.refresh()
        old = self.w.text()
        self.w.finding(checked="2027-01-01")
        self.assertEqual(self.w.refresh(), [])
        self.assertEqual(self.w.text(), old, "nothing of the graph changed: no new state, so no loop of refreshes")
        self.w.finding(claim_ru="другое")
        self.assertEqual(self.w.refresh()[0]["what"], ["translation"])
        self.assertEqual((self.w.edge("hub:s-n")["state"], self.w.edge("hub:s-n").get("open")), ("translation", None))

    def test_level_fell_since_the_pin(self):
        self.w.finding(evidence_level="E0")
        self.assertEqual(self.w.refresh()[0]["what"], ["level"])
        e = self.w.edge("hub:s-n")
        self.assertEqual((e["state"], e["why"], e["open"]), ("recheck", ["level"], ["ge-000001"]))
        self.w.finding(evidence_level="E3")
        self.assertEqual(self.w.refresh(), [])
        self.assertEqual(self.w.edge("hub:s-n")["state"], "ok", "a higher level is no change")
        self.verified()

    def test_link_added_retargeted_removed(self):
        two = {**self.w.field(self.w.rel("study:f-out")), "id": "s-x", "field": "caveat_en"}
        one = self.w.field(self.w.rel("study:f-data"))
        self.w.hub(one, two)
        self.assertEqual(self.kinds(self.w.refresh()), [("linked", "hub:s-x relies_on study:f-out")])
        self.w.hub(one, {**two, "grounds": [self.w.rel("memory:a.data")]})
        self.assertEqual(self.kinds(self.w.refresh()), [("unlinked", "hub:s-x relies_on study:f-out"), ("linked", "hub:s-x relies_on memory:a.data")])
        self.w.hub(one, {**two, "grounds": [], "basis": "missing"})
        self.assertEqual(self.kinds(self.w.refresh()), [("unlinked", "hub:s-x relies_on memory:a.data")])
        self.verified()

    def test_only_accepts_ends_a_recheck_on_a_weak_ground(self):
        self.w.finding(record_status="refuted")
        self.w.refresh()
        self.w.hub(self.w.field(self.w.rel("study:f-data")))
        self.w.refresh()
        self.assertEqual(self.w.edge("hub:s-n")["open"], ["ge-000001"])
        r = self.w.rel("study:f-data")
        r["checked"]["accepts"] = "ge-000001"
        self.w.hub(self.w.field(r))
        self.w.refresh()
        e = self.w.edge("hub:s-n")
        self.assertEqual((e.get("open"), e["standing"], e.get("verified")), (None, "weak", None), "accepted, but it does not count")
        self.w.finding(record_status="stated")
        self.w.finding(record_status="refuted")
        self.w.refresh()
        self.assertEqual(self.w.edge("hub:s-n")["open"], [self.w.events()[-1]["id"]], "the next event raises it again")
        self.verified()

    def test_accepts_only_a_checked_event_of_this_ground(self):
        self.w.fact("a.open", claim="Reworded.")
        self.w.hub(self.w.field(self.w.rel("study:f-data"), self.w.rel("memory:a.data")))
        self.w.refresh()
        self.w.finding(record_status="refuted")
        self.w.fact("a.data", status="refuted")
        self.w.refresh()
        rows = {r["target"]: r["id"] for r in self.w.events() if r["event"] == "weakened"}
        for accepts, verdict in (("ge-999999", "holds"), (rows["memory:a.data"], "holds"), (rows["study:f-data"], "proposed")):
            r = self.w.rel("study:f-data")
            r["checked"].update(accepts=accepts, verdict=verdict)
            self.w.hub(self.w.field(r, self.w.rel("memory:a.data")))
            self.w.refresh()
            self.assertEqual(self.w.edge("hub:s-n", "study:f-data").get("open"), [rows["study:f-data"]], (accepts, verdict))
        self.verified()

    def test_a_lost_file_of_records_is_not_a_removal(self):
        f, name = self.w.files["Study"], "knowledge/findings.yaml"
        good = f[name]
        for bad in (None, {"standard": "asrp-knowledge/1.2", "corner": "study", "findings": []}):
            f.pop(name) if bad is None else f.update({name: bad})
            self.w.commit("Study")
            self.assertIn("--removed study", self.w.run("refresh"))
            e = self.w.edge("hub:s-n")
            self.assertEqual((self.w.events(), e["target"], e["state"]), ([], "study:f-data", "not checked"))
            f[name] = good
            self.w.commit("Study")
            self.assertEqual(self.w.refresh(), [], "lost and back again between two states")
        f["knowledge/findings/all.yaml"] = f.pop(name)
        self.w.commit("Study")
        self.assertNotIn("NOT CHECKED", self.w.run("refresh"), "moved to another file")
        del f["knowledge/findings/all.yaml"]
        self.w.commit("Study")
        self.assertNotIn("NOT CHECKED", self.w.run("refresh", "--removed", "study"))
        self.assertEqual(self.w.edge("hub:s-n")["state"], "broken")
        self.verified()

    def test_a_lost_file_of_facts_stops_the_run(self):
        self.w.hub(self.w.field(self.w.rel("memory:a.data")))
        self.w.refresh()
        del self.w.files[MEM]["brain/facts/a.yaml"]
        self.w.commit(MEM)
        self.assertIn("--removed memory", self.w.run("refresh", rc=2))
        self.w.run("refresh", "--removed", "memory")
        self.assertEqual(self.w.edge("hub:s-n")["state"], "broken")

    def test_a_list_instead_of_a_mapping_stops_one_corner_only(self):
        for name in ("sources", "documents", "findings"):
            old = self.w.files["Journal"].get(f"knowledge/{name}.yaml")
            self.w.files["Journal"][f"knowledge/{name}.yaml"] = [{"id": "x"}]
            self.w.commit("Journal")
            self.w.finding(claim_en=f"Words {name}.")
            out = self.w.run("refresh")
            self.assertIn("NOT CHECKED  journal", out)
            self.assertEqual((self.w.events()[-1]["target"], self.w.edge("journal:f-robust")["state"]), ("study:f-data", "not checked"))
            self.w.files["Journal"][f"knowledge/{name}.yaml"] = old
            if old is None:
                del self.w.files["Journal"][f"knowledge/{name}.yaml"]

    def test_weak_before_the_first_state(self):
        self.w.hub(self.w.field(self.w.rel("memory:a.refuted")))
        for p in (S.SNAPSHOT, S.PUBLIC):
            (self.w.t / MEM / p).unlink()
        self.assertEqual(self.kinds(self.w.refresh()), [("weakened", "memory:a.refuted")])
        self.assertEqual(self.w.edge("hub:s-n")["open"], ["ge-000001"])
        self.verified()

    def test_missing_input_is_not_checked_and_no_removal(self):
        (self.w.t / "Study").rename(self.w.t / "gone")
        n = len(self.w.state()["nodes"])
        self.assertIn("NOT CHECKED", self.w.run("refresh"))
        self.assertEqual(self.w.events(), [])
        e = self.w.edge("hub:s-n")
        self.assertEqual((e["state"], e["standing"], e.get("verified")), ("not checked", "not checked", None))
        self.assertEqual((len(self.w.state()["nodes"]), self.w.state()["coverage"]["study"]), (n, None))
        self.verified()
        (self.w.t / "gone").rename(self.w.t / "Study")
        self.w.finding(record_status="refuted")
        self.assertEqual(self.kinds(self.w.refresh()), [("weakened", "study:f-data")], "what happened meanwhile is found later")

    def test_malformed_grounds_file_is_not_a_removal(self):
        self.w.files["Hub"]["knowledge/grounds.yaml"] = {"standard": "x", "corner": "hub"}
        self.w.commit("Hub")
        self.assertIn("NOT CHECKED  hub", self.w.run("refresh"))
        self.assertEqual((self.w.events(), self.w.edge("hub:s-n")["state"]), ([], "not checked"))

    def test_lost_history_compares_the_two_ends(self):
        s = self.w.state()
        s["inputs"]["study"]["commit"] = "1" * 40
        (self.w.t / MEM / S.SNAPSHOT).write_text(S.dumps(s))
        self.w.finding(record_status="refuted")
        self.assertIn("two ends", self.w.run("refresh"))
        self.assertEqual(self.kinds(self.w.events()), [("weakened", "study:f-data")])
        s = self.w.state()
        s["inputs"]["hub"]["commit"] = "1" * 40
        (self.w.t / MEM / S.SNAPSHOT).write_text(S.dumps(s))
        self.w.hub(self.w.field(self.w.rel("study:f-out")))
        self.assertEqual(self.w.refresh(), [], "which links came and went is not known")
        self.assertEqual(self.w.edge("hub:s-n")["target"], "study:f-out")

    def test_only_memory(self):
        self.w.hub(self.w.field(self.w.rel("memory:a.data")))
        self.w.refresh()
        self.w.finding(record_status="refuted")
        self.w.fact("a.data", status="refuted")
        self.assertEqual(self.kinds(self.w.refresh("--only", "memory")), [("weakened", "memory:a.data")])
        self.assertEqual(self.w.edge("hub:c-main")["state"], "unpinned", "the others stay as they were read last")
        self.verified()

    def test_first_refresh_that_reads_nothing_writes_nothing(self):
        with tempfile.TemporaryDirectory() as out, tempfile.TemporaryDirectory() as empty, contextlib.redirect_stdout(io.StringIO()) as o, contextlib.redirect_stderr(o):
            rc = S.main(["refresh", "--base", empty, "--cache", empty, "--memory", str(self.w.t / MEM), "--out", out, "--offline"])
            self.assertEqual((rc, list(Path(out).iterdir())), (2, []), o.getvalue())
        self.assertIn("an empty state is never written", o.getvalue())

    def test_only_without_a_state_writes_nothing(self):
        files = (S.SNAPSHOT, S.EVENTS, S.PUBLIC)
        for p in files:
            (self.w.t / MEM / p).unlink(missing_ok=True)
        self.assertIn("merge main into the branch first", self.w.run("refresh", "--only", "memory", rc=2))
        self.assertEqual([p for p in files if (self.w.t / MEM / p).exists()], [])

    def test_retired_with_a_replacement(self):
        fs = self.w.files["Study"]["knowledge/findings.yaml"]["findings"]
        fs.append({**fs.pop(0), "id": "f-new"})
        self.w.grounds("Study", "study", retired=[{"id": "f-data", "at": "2026-12-24", "reason": "r", "replaced_by": "f-new"}])
        new = self.w.refresh()
        self.assertEqual((self.kinds(new), new[0]["replaced_by"]), ([("retired", "study:f-data")], "study:f-new"))
        e = self.w.edge("hub:s-n")
        self.assertEqual((e["state"], e["why"], e["open"]), ("recheck", ["retired"], ["ge-000001"]))
        self.verified()


class Marks(Case):
    def marks(self):
        return {k: [m["event"] for m in n["marks"]] for k, n in self.w.state()["nodes"].items() if n.get("marks")}

    def test_announcement_on_the_chain(self):
        self.w.finding(record_status="refuted")
        self.w.refresh()
        self.assertEqual(self.marks(), {"press:s-post": ["ge-000001"]}, "not its neighbour")
        self.assertEqual(self.w.state()["nodes"]["hub:s-n"]["standing"], "unsettled")
        self.assertEqual(json.loads(self.w.text(S.PUBLIC))["nodes"]["press:s-post"]["marks"][0]["reason"], "record_refuted")
        self.w.finding(record_status="stated")
        self.w.refresh()
        self.assertEqual(self.marks(), {"press:s-post": ["ge-000001"]}, "recovery of the ground does not remove it")
        p = self.w.say("s-post", "hub:s-n")
        p["grounds"][0]["checked"]["accepts"] = "ge-000001"
        self.w.news(p, self.w.say("s-other", "study:f-out"))
        self.w.refresh()
        self.assertEqual(self.marks(), {})
        self.verified()

    def test_a_cycle_ends(self):
        self.w.grounds("Study", "study", edges=[{"id": "f-data", "grounds": [{"rel": "relies_on", "target": "hub:s-n"}]}])
        self.w.finding(record_status="refuted")
        self.w.refresh()
        self.assertEqual(self.marks(), {"press:s-post": [self.w.events()[-1]["id"]]})

    def test_registry(self):
        m = self.w.files[MEM]["brain/conflicts.yaml"]
        m["entries"] = [{"id": "P1", "status": "resolved:A", "sides": [{"label": "A", "statement": "study:f-out"}, {"label": "B", "statement": "study:f-data"}]}]
        self.w.commit(MEM)
        self.assertTrue(S.verify(self.w.t / MEM)[0], "the state no longer follows from memory")
        new = self.w.refresh("--only", "memory")
        self.assertEqual([(r["event"], r["target"], r.get("reason")) for r in new], [("weakened", "study:f-data", "registry")])
        self.verified()
        m["entries"][0]["status"] = "resolved:B"
        self.w.commit(MEM)
        self.assertEqual(self.kinds(self.w.refresh()), [("changed", "study:f-data"), ("weakened", "study:f-out")])
        m["entries"][0]["sides"][0] = {"label": "A", "withheld": True}
        self.w.commit(MEM)
        self.w.refresh()
        self.assertEqual(self.w.state()["registry"], {"disputed": [], "losing": []})


HIDDEN = "zq-hidden"                            # every planted closed word contains it
HASH = G.h1("A closed sentence.")


class Closed(Case):
    def outputs(self):
        return "\n".join([self.w.text(), self.w.text(S.EVENTS), self.w.text(S.PUBLIC)])

    def silent(self, text, *more):
        for x in (HIDDEN, HASH, HASH[3:], *more):
            self.assertNotIn(x, text)

    def test_planted_ids_paths_hashes(self):
        m, key = self.w.files[MEM], "g-0123456789ab"
        m["brain/facts/a.yaml"]["facts"][0].update(derived_from=[f"z.{HIDDEN}"], also=[
            f"sources/study/studies/{HIDDEN}/r.md:4", f"ext/{HIDDEN}/x.md", f"https://github.com/{G.ORG}/{HIDDEN}/blob/main/x.md"])
        m["brain/facts/z.yaml"]["facts"][0]["id"] = f"z.{HIDDEN}"
        m["brain/conflicts.yaml"]["entries"] = [{"id": "P1", "status": "open", "sides": [{"label": "A", "statement": f"{HIDDEN}:f-x"}, {"label": "B", "statement": f"study:f-{HIDDEN}"}]}]
        self.w.commit(MEM)
        p = self.w.t / MEM / "private/brain/closed-grounds.yaml"
        p.parent.mkdir(parents=True)
        p.write_text(yaml.safe_dump({"keys": {key: {"corner": "hub", "subject": "s-n", "address": [f"{HIDDEN}-study:f-1", f"{HIDDEN}-study:f-2"]}}}))
        bad = [{"rel": "relies_on", "target": t} for t in (f"{HIDDEN}:f-a", f"study:f-{HIDDEN}", f"memory:z.{HIDDEN}", f"asrp:{HIDDEN}/k.yaml#f-a", f"asrp:Study/{HIDDEN}.yaml#f-{HIDDEN}")]
        bad += [{"rel": "cites", "target": f"study:f-{HIDDEN}", "pin": {"commit": "2" * 40, "sha": {"en": HASH, "ru": None}}},
                {"rel": "qualifies", "target": "study:f-out", "pin": {"commit": self.w.pin("study:f-out")["commit"], "sha": {"en": HASH, "ru": None}},
                 "checked": {"by": f"see {HIDDEN}", "at": "2026-12-24", "verdict": "holds", "accepts": HIDDEN}},
                {"rel": "relies_on", "target": "closed", "key": key}, self.w.rel("memory:a.data")]
        self.w.hub(self.w.field(*bad))
        doc = self.w.files["Journal"]["knowledge/documents.yaml"]["documents"][0]
        doc["links_research"].append({"target": "study:f-data", "relation": "supports", "finding": f"f-{HIDDEN}"})
        doc["path"] = f"private/{HIDDEN}"
        self.w.commit("Journal")
        d = self.gh()
        seen = [self.w.run("refresh"), self.w.run("refresh"), self.w.run("snapshot"), self.w.run("sync")]
        T.git(self.w.t / MEM, "add", "brain", "docs")          # not private/
        T.git(self.w.t / MEM, "commit", "-q", "-m", "state")
        T.git(self.w.t / MEM, "update-ref", "refs/remotes/origin/main", "HEAD")
        seen += [self.w.run("sync", "--apply"), self.w.run("verify"), (d / "calls").read_text(), (d / "db").read_text() if (d / "db").exists() else ""]
        self.silent("\n".join([*seen, self.outputs()]))
        states = [(e["state"], e["target"], e.get("key")) for e in self.w.state()["edges"] if e["source"] == "hub:s-n"]
        self.assertIn(("closed", "closed", key), states)
        self.assertIn(("broken", None, None), states)
        pinned = self.w.edge("hub:s-n", "study:f-out")
        self.assertEqual((pinned["state"], pinned["why"], "pin" in pinned), ("recheck", ["pin"], False), "a hash of unknown origin is not published")

    def test_unread_input_hides_an_id_nobody_confirmed(self):
        (self.w.t / "Study").rename(self.w.t / "gone")
        self.w.hub(self.w.field({"rel": "relies_on", "target": f"study:f-{HIDDEN}"}))
        self.silent(self.w.run("refresh") + self.outputs())
        self.assertEqual((self.w.edge("hub:s-n")["state"], self.w.edge("hub:s-n")["target"]), ("not checked", None))
        self.verified()

    def test_a_fact_that_becomes_closed(self):
        self.w.hub(self.w.field(self.w.rel("memory:a.data")))
        self.w.refresh()
        self.w.fact("a.data", claim="Data say it.")
        self.w.refresh()
        old = self.w.events()
        self.assertIn("a.data", self.outputs())
        sha = self.w.state()["nodes"]["memory:a.data"]["sha"]["en"]
        self.w.fact("a.data", visibility="internal")
        err = S.verify(self.w.t / MEM)[0]
        self.assertTrue(err)
        self.assertNotIn("a.data", str(err))
        self.silent(self.w.run("refresh") + self.outputs(), "a.data", sha)
        now = self.w.events()
        self.assertEqual([r["id"] for r in now[:len(old)]], [r["id"] for r in old], "ids stay")
        self.assertIn({"id": old[-1]["id"], "event": "changed", "date": old[-1]["date"], "redacted": True}, now)
        self.assertEqual(self.w.edge("hub:s-n")["state"], "broken")
        self.verified()
        self.w.hub(self.w.field({"rel": "relies_on", "target": "closed", "key": "g-0123456789ab"}))
        self.w.refresh()
        self.assertEqual((self.w.edge("hub:s-n")["state"], self.w.edge("hub:s-n")["key"]), ("closed", "g-0123456789ab"))
        self.silent(self.outputs(), "a.data", sha)
        self.verified()

    def test_a_repository_that_becomes_closed(self):
        m = self.w.files[MEM]
        self.w.finding(claim_en="Other words.")
        self.w.refresh()
        m["rules/public-repos.yaml"]["public"].remove("Study")
        m["rules/repos.yaml"]["corners"] = [c for c in m["rules/repos.yaml"]["corners"] if c["key"] != "study"]
        m["brain/evidence.yaml"]["roots"] = []
        self.w.commit(MEM)
        out = self.w.run("refresh")
        for x in ("study:", '"Study"', "f-data"):
            self.assertNotIn(x, out + self.outputs())
        self.verified()

    def test_link_moved_to_a_closed_ground(self):
        self.w.hub(self.w.field({"rel": "relies_on", "target": "closed", "key": "g-0123456789ab"}))
        self.assertEqual(self.kinds(self.w.refresh()), [("closed", "hub:s-n relies_on closed")])
        self.verified()

    def test_an_address_of_the_closed_module_stops_the_write(self):
        p = self.w.t / MEM / "private/brain/closed-grounds.yaml"
        p.parent.mkdir(parents=True)
        p.write_text(yaml.safe_dump({"keys": {"g-0123456789ab": {"corner": "hub", "subject": "x", "address": f"x:f-{HIDDEN}"}}}))
        before = self.outputs()
        with mock.patch.object(S, "public", lambda *_: {"x": f"x:f-{HIDDEN}"}):
            out = self.w.run("refresh", rc=2)
        self.assertIn("nothing was written", out)
        self.silent(out)
        self.assertEqual(self.outputs(), before)

    def test_a_public_neuron_is_not_a_closed_address(self):
        self.w.hub(self.w.field(self.w.rel("memory:a.data")))
        p = self.w.t / MEM / "private/brain/closed-grounds.yaml"
        p.parent.mkdir(parents=True)
        def closed(address):
            p.write_text(yaml.safe_dump({"keys": {"g-0123456789ab": {"corner": "hub", "subject": "x", "address": address}}}))
        closed("a")                                            # brain/facts/a.yaml holds public facts
        with mock.patch.object(S, "public", lambda *_: {"x": "see a"}):
            self.assertNotIn("STOPPED", self.w.run("refresh"))
        closed("z")                                            # brain/facts/z.yaml is internal
        with mock.patch.object(S, "public", lambda *_: {"x": "see z"}):
            self.assertIn("nothing was written", self.w.run("refresh", rc=2))

    def test_an_error_text_is_not_printed(self):
        with mock.patch.object(S, "read_all", side_effect=KeyError(HIDDEN)):
            out = self.w.run("refresh", rc=2)
        self.assertIn("KeyError", out)
        self.silent(out)

    def test_visibility_check_scans_the_state(self):
        import check_visibility as V
        d = self.dir / "tree"
        shutil.copytree(ROOT / "tools/fixtures/visibility/good", d)
        before = len(V.check(d)[0])
        (d / "brain").mkdir(exist_ok=True)
        (d / S.EVENTS).write_text('{"x":"someone' + "@" + 'example.org"}\n')
        self.assertEqual(len(V.check(d)[0]), before + 1)


class Verify(Case):
    def errors(self):
        return "\n".join(S.verify(self.w.t / MEM)[0])

    def test_nothing_there(self):
        for p in (S.SNAPSHOT, S.PUBLIC):
            (self.w.t / MEM / p).unlink()
        self.assertEqual(S.verify(self.w.t / MEM), ([], []))
        self.assertEqual(S.public_files(self.w.t / MEM), {})
        (self.w.t / MEM / S.EVENTS).write_text("")
        self.assertIn("without", self.errors())

    def test_other_repositories_cannot_break_it(self):
        self.w.finding(record_status="refuted")
        shutil.rmtree(self.w.t / "Study")
        self.verified()

    def test_a_cited_fact_changed(self):
        self.w.hub(self.w.field(self.w.rel("memory:a.data")))
        self.w.refresh()
        self.w.fact("a.open", claim="Nobody cites it.")
        self.verified()
        self.w.fact("a.data", status="refuted")
        self.assertIn("--only memory", self.errors())
        self.w.refresh("--only", "memory")
        self.verified()

    def test_a_new_origin_of_a_cited_fact(self):
        self.w.hub(self.w.field(self.w.rel("memory:a.data")))
        self.w.refresh()
        self.w.fact("a.data", derived_from=["a.open"])
        self.assertIn("memory:a.data", self.errors())
        self.w.refresh("--only", "memory")
        self.verified()

    def test_edited_by_hand(self):
        p = self.w.t / MEM / S.SNAPSHOT
        good = p.read_text()
        for a, b in (('"state":"ok"', '"state":"closed"'), ('"standing":"sound"', '"standing":"weak"'), ('"roots":["series:one"]', '"roots":[]'),
                     ('{"n":1,"of":1}', '{"n":0,"of":1}'), ('"inputs": {\n', '"inputs": {\n\n'), ('"target":"study:f-data"', f'"target":"study:{HIDDEN}"')):
            self.assertIn(a, good)
            p.write_text(good.replace(a, b, 1))
            self.assertTrue(self.errors(), b)
            self.assertNotIn(HIDDEN, self.errors())
        p.write_text("{")
        self.assertTrue(self.errors())
        p.write_text(good)
        (self.w.t / MEM / S.PUBLIC).write_text("{}\n")
        self.assertIn("build_public", self.errors())

    def test_journal_is_append_only(self):
        self.w.finding(claim_en="Other.")
        self.w.refresh()
        self.w.commit(MEM)
        p = self.w.t / MEM / S.EVENTS
        good = p.read_text()
        self.verified()
        r = json.loads(good)
        p.write_text(S.row_text({**r, "date": "2020-01-01"}) + "\n")
        self.assertIn("append-only", self.errors())
        p.write_text(S.row_text({**r, "id": "ge-000002"}) + "\n")
        self.assertIn("number", self.errors())

    def test_this_repository(self):
        self.assertEqual(S.verify(ROOT)[0], [])


class Sync(Case):
    def merged(self, *a):
        """Refresh, merge it into main of memory, sync."""
        self.w.refresh()
        self.w.commit(MEM)
        return self.w.run("sync", *a)

    def db(self, d):
        return json.loads((d / "db").read_text()) if (d / "db").exists() else []

    def test_plan_changes_nothing(self):
        d = self.gh()
        self.w.finding(record_status="refuted")
        out = self.merged()
        self.assertIn("would open   hub:s-n relies_on study:f-data ge-000001", out)
        self.assertNotIn("press:", out, "no issue for a distant dependent (Q5)")
        self.assertEqual({json.loads(x)[1] for x in (d / "calls").read_text().splitlines()}, {"list", "user"})

    def test_open_once_and_close_after_the_recheck(self):
        d = self.gh()
        self.w.finding(claim_en="Gemini picked 12 of 19.")
        self.merged("--apply")
        self.w.run("sync", "--apply")
        db = self.db(d)
        self.assertEqual([(x["repo"], x["state"]) for x in db], [(f"{G.ORG}/Hub", "OPEN")])
        self.assertIn("`press:s-post` (announces)", db[0]["body"])
        self.assertIn("/Hub/blob/", db[0]["body"])
        self.w.finding(claim_en="Gemini picked 13 of 19.")
        self.merged("--apply")
        self.assertEqual(len(self.db(d)), 2, "a second event on the same link is an issue of its own")
        self.w.hub(self.w.field(self.w.rel("study:f-data")))
        self.assertIn("closed", self.merged("--apply"))
        self.assertEqual([x["state"] for x in self.db(d)], ["CLOSED", "CLOSED"])

    def test_health_patents_money_go_to_a_person(self):
        d = self.gh()
        for word, text in (("health", "The patient recovered."), ("patents", "The patent is pending."), ("money", "The price is 5.")):
            self.w.finding(claim_en=text)
            line = next(x for x in self.merged("--apply").splitlines() if "needs a human hub:s-n relies_on study:f-data" in x)
            self.assertIn(word, line)
        self.assertEqual(self.db(d), [])
        self.w.hub(self.w.field(self.w.rel("study:f-data")))
        (d / "db").write_text(json.dumps([{"repo": f"{G.ORG}/Hub", "number": 1, "state": "OPEN", "author": {"login": "agent"}, "body": "<!-- asrp-grounds-issue: hub:s-n relies_on study:f-data ge-000001 -->"}]))
        self.assertIn("a person", self.merged("--apply"))
        self.assertEqual(self.db(d)[0]["state"], "OPEN")

    def test_words(self):
        for text, want in (("The order is robust.", []), ("Blood clots faster.", ["health"]), ("EEG changes after contact.", ["health"]), ("Изменения ЭЭГ участников.", ["health"]), ("Анализ крови пациента.", ["health"]), ("PCT application filed.", ["patents"]),
                           ("A commercial version exists.", ["money"]), ("Есть коммерческая версия.", ["money"]), ("Коммерциализация идёт.", ["money"]),
                           ("Commerce comes later.", ["money"]),
                                          ("Стоимость в тенге.", ["money"]), ("A grant paid for it.", ["money"]), (None, ["unknown"]),
                           ("Стало больше и болота.", []), ("The order is secure and accurate.", [])):
            self.assertEqual(S._human("a:x", G.Node("a:x", text)), want, text)
        for want, words in (("health", "virus infection vaccine pain doctor hospital surgery heart stress mortality PTSD diabetes covid immune treat cure symptom drug врач боль вакцина "
                                       "инфекция вирус иммунитет лечение симптом лекарство"), ("money", "tenge investor invest price pricing тенге инвестор цена"), ("patents", "patent патент изобретение")):
            for word in words.split():
                self.assertEqual(S._human("a:x", G.Node("a:x", f"One {word} here.")), [want], word)

    def test_a_corner_can_be_for_people_only(self):
        d = self.gh()
        c = self.w.files[MEM]["rules/repos.yaml"]["corners"]
        c[1]["human"] = True
        self.w.commit(MEM)
        self.w.finding(record_status="refuted")
        self.assertIn("ge-000001 (corner)", self.merged("--apply"))
        self.assertEqual(self.db(d), [])
        self.assertEqual(G.memory_part(self.w.t / MEM)[0], [])
        c[1]["human"] = "yes"
        self.w.commit(MEM)
        self.assertTrue(G.memory_part(self.w.t / MEM)[0])
        real = {x["key"] for x in yaml.safe_load((ROOT / "rules/repos.yaml").read_text(encoding="utf-8"))["corners"] if x.get("human")}
        self.assertEqual(real, {"patents-hub", "hyperbolic-blood-plasma", "arcanum12th-documents", "media-documents"})

    def test_class_of_an_end_when_the_other_is_not_read(self):
        d = self.gh()
        self.w.finding(claim_en="The patient recovered.")
        self.w.refresh("--only", "study")
        self.w.commit(MEM)
        self.assertIn("needs a human hub:s-n relies_on study:f-data", self.w.run("sync", "--apply"))
        self.assertEqual(self.db(d), [])

    def test_a_class_stays_when_the_word_is_deleted(self):
        d = self.gh()
        self.w.finding(claim_en="The patient recovered.")
        self.w.finding(claim_en="Gemini picked 12 of 19.")
        out = self.merged("--apply")
        self.assertIn("needs a human", out)
        self.assertEqual([r["human"] for r in self.w.events()], [["health"], ["health"]])
        self.w.hub(self.w.field(self.w.rel("study:f-data")))
        self.merged("--apply")
        self.w.finding(claim_en="Gemini picked 13 of 19.")
        self.assertIn("needs a human", self.merged("--apply"))
        self.assertEqual(self.db(d), [])
        self.verified()

    def retire(self, old, new, text):
        """Study: `old` leaves, `new` stands for it."""
        fs = self.w.files["Study"]["knowledge/findings.yaml"]["findings"]
        fs.append({**fs.pop(next(n for n, f in enumerate(fs) if f["id"] == old)), "id": new, "claim_en": text})
        gone = (self.w.files["Study"].get("knowledge/grounds.yaml") or {}).get("retired") or []
        self.w.grounds("Study", "study", retired=[*gone, {"id": old, "at": "2026-12-24", "reason": "r", "replaced_by": new}])

    def test_a_class_stays_when_the_record_is_retired(self):
        d = self.gh()
        self.w.finding(claim_en="The patient recovered.")
        self.merged("--apply")
        self.w.finding(claim_en="Gemini picked 12 of 19.")
        self.w.hub(self.w.field(self.w.rel("study:f-data")))
        self.merged("--apply")
        self.assertEqual(self.w.edge("hub:s-n")["state"], "ok")
        self.retire("f-data", "f-new", "Gemini picked 13 of 19.")
        self.assertIn("needs a human hub:s-n relies_on study:f-data", self.merged("--apply"))
        last = self.w.events()[-1]
        self.assertEqual((last["event"], last["replaced_by"], last.get("human")), ("retired", "study:f-new", ["health"]))
        self.w.hub(self.w.field(self.w.rel("study:f-new")))
        self.merged("--apply")
        self.w.finding(n=-1, claim_en="Gemini picked 14 of 19.")
        self.assertIn("needs a human hub:s-n relies_on study:f-new", self.merged("--apply"), "the new record keeps the class")
        self.assertEqual(self.w.events()[-1].get("human"), ["health"])
        self.assertEqual(self.db(d), [])
        self.verified()

    def test_a_class_between_two_states_reaches_the_last_replacement(self):
        d = self.gh()
        self.w.finding(claim_en="The patient recovered.")
        self.w.finding(claim_en="Gemini picked 12 of 19.")
        self.retire("f-data", "f-mid", "Gemini picked 13 of 19.")
        self.retire("f-mid", "f-new", "Gemini picked 14 of 19.")
        self.w.hub(self.w.field(self.w.rel("study:f-new")))
        self.merged("--apply")
        self.assertEqual(self.w.state()["nodes"]["study:f-new"].get("human"), ["health"])
        self.assertTrue(all(r.get("human") == ["health"] for r in self.w.events() if r.get("target") == "study:f-data" and "source" not in r), self.w.events())
        self.assertEqual(self.db(d), [])
        self.verified()

    def test_a_class_passes_through_two_replacements(self):
        d = self.gh()
        self.w.finding(claim_en="The patient recovered.")
        self.merged("--apply")
        self.retire("f-data", "f-mid", "Gemini picked 13 of 19.")
        self.retire("f-mid", "f-new", "Gemini picked 14 of 19.")
        self.assertIn("needs a human hub:s-n relies_on study:f-data", self.merged("--apply"))
        s = self.w.state()
        self.assertEqual((self.w.edge("hub:s-n")["state"], s["retired"], s["nodes"]["study:f-new"].get("human")),
                         ("recheck", {"study:f-data": "study:f-new"}, ["health"]))
        self.verified()
        self.w.hub(self.w.field(self.w.rel("study:f-new")))
        self.merged("--apply")
        self.assertEqual(self.w.edge("hub:s-n")["state"], "ok")
        self.w.finding(n=-1, claim_en="Gemini picked 15 of 19.")
        self.assertIn("needs a human hub:s-n relies_on study:f-new", self.merged("--apply"))
        self.assertEqual((self.db(d), self.w.refresh()), ([], []))
        self.verified()

    def test_replacements_in_a_circle_are_broken(self):
        self.gh()
        self.retire("f-data", "f-mid", "Gemini picked 13 of 19.")
        self.retire("f-mid", "f-new", "Gemini picked 14 of 19.")
        self.retire("f-new", "f-end", "Gemini picked 15 of 19.")
        del self.w.files["Study"]["knowledge/findings.yaml"]["findings"][-1]
        gone = self.w.files["Study"]["knowledge/grounds.yaml"]["retired"]
        gone[-1]["replaced_by"] = "f-mid"
        self.w.grounds("Study", "study", retired=gone)
        self.assertIn("needs a human hub:s-n relies_on broken", self.merged("--apply"))
        self.assertEqual((self.w.edge("hub:s-n")["state"], self.w.state()["retired"]), ("broken", {}))
        self.verified()

    def test_an_event_of_the_registry_carries_the_kept_class(self):
        self.w.finding(claim_en="The patient recovered.")
        self.w.refresh()
        self.w.finding(claim_en="Gemini picked 12 of 19.")
        self.w.refresh()
        self.w.files[MEM]["brain/conflicts.yaml"] = {"entries": [
            {"id": "P1", "status": "open", "sides": [{"label": "A", "statement": "study:f-data"}]}]}
        self.w.commit(MEM)
        self.assertEqual([(r["what"], r.get("human")) for r in self.w.refresh()], [(["standing"], ["health"])])

    def test_issue_of_a_link_that_is_gone_or_has_no_class_is_for_a_person(self):
        d = self.gh()
        self.w.finding(claim_en="Gemini picked 12 of 19.")
        self.merged("--apply")
        self.assertIn("<!-- asrp-grounds-class: none -->", self.db(d)[0]["body"])
        self.w.hub(self.w.field(basis="missing"))
        self.assertIn("a person", self.merged("--apply"))
        self.assertEqual(self.db(d)[0]["state"], "OPEN")
        self.w.hub(self.w.field(self.w.rel("study:f-data")))
        (d / "db").write_text((d / "db").read_text().replace("<!-- asrp-grounds-class: none -->", ""))
        self.assertIn("a person", self.merged("--apply"))
        self.assertEqual(self.db(d)[0]["state"], "OPEN")

    def test_only_issues_of_our_accounts_count(self):
        d = self.gh()
        self.w.finding(claim_en="Gemini picked 12 of 19.")
        spoof = {"repo": f"{G.ORG}/Hub", "number": 1, "state": "OPEN", "author": {"login": "stranger"},
                 "body": "<!-- asrp-grounds-issue: hub:s-n relies_on study:f-data ge-000001 -->\n<!-- asrp-grounds-class: none -->"}
        (d / "db").write_text(json.dumps([spoof]))
        self.w.refresh()
        self.w.commit(MEM)
        self.w.run("sync", "--apply")
        self.assertEqual(len(self.db(d)), 2, "a mark in the issue of a stranger does not stop ours")
        others = [{**spoof, "number": 1}, {**spoof, "number": 2, "state": "CLOSED"}, {**spoof, "number": 3, "body": "no mark"}]
        (d / "db").write_text(json.dumps(others))
        out = self.w.run("sync")
        self.assertIn("not counted  hub: 2 issues with our mark by other authors", out)
        self.assertNotIn("stranger", out)
        self.assertNotIn("not counted", self.w.run("sync", "--author", "stranger"))
        (d / "db").write_text(json.dumps([spoof]))
        self.assertNotIn("would open", self.w.run("sync", "--author", "stranger"))

    def test_broken_link_is_for_a_person_and_names_no_target(self):
        self.gh()
        del self.w.files["Study"]["knowledge/findings.yaml"]["findings"][0]
        self.w.commit("Study")
        out = self.merged()
        self.assertIn("needs a human hub:s-n relies_on broken", out)
        self.assertNotIn("f-data", out + self.w.text() + self.w.text(S.EVENTS))

    def test_issues_not_listed_means_nothing_done(self):
        d = self.gh()
        (d / "fail").write_text(HIDDEN)
        self.w.finding(record_status="refuted")
        out = self.merged("--apply")
        self.assertIn("NOT CHECKED  hub", out)
        self.assertNotIn(HIDDEN, out)
        self.assertEqual(self.db(d), [])

    def test_apply_needs_the_merged_state(self):
        d = self.gh()
        self.w.finding(record_status="refuted")
        self.w.refresh()
        self.assertIn("merged into main", self.w.run("sync", "--apply", rc=2))
        self.assertFalse((d / "calls").exists())

    def test_unread_corner_keeps_its_issues(self):
        d = self.gh()
        self.w.finding(claim_en="Other.")
        self.merged("--apply")
        (self.w.t / "Study").rename(self.w.t / "gone")
        self.merged("--apply")
        self.assertEqual([x["state"] for x in self.db(d)], ["OPEN"])


if __name__ == "__main__":
    unittest.main()
