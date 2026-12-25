#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""ADR-0014 step 3-6 prep: converter between verdict sidecars (brain/vnext-support/*.yaml) and the edge journal
(brain/vnext-edge-events.jsonl). rules/schema.md § 10 "Конвертер (vnext_switch)".

    python3 tools/vnext_switch.py [--dry-run] [--recorded DATE] [--link-sha SHA]   # report only (default)
    python3 tools/vnext_switch.py --write [PATH] --recorded DATE --link-sha SHA     # also write the events as JSONL
    python3 tools/vnext_switch.py --to-sidecars JOURNAL [--out DIR]                 # rollback: events -> sidecar rows
    python3 tools/vnext_switch.py --import-sidecar FILE [--recorded DATE] [--link-sha SHA]   # after the switch: late sidecar -> journal

Dry-run converts every sidecar row to a `reviewed` event, validates the events with tools/vnext_events.py,
replays them against the current copy and prints counts. Nothing is written without --write or --out.
--write without PATH writes the journal brain/vnext-edge-events.jsonl (the switch, step P8) and refuses when it already holds events;
any other path inside brain/ is refused.
--import-sidecar (flag `canonical: vnext` only): FILE is a verdict sidecar of a PR that was open at the switch. Its rows are converted with the
same rules (rows of a thesis take the text at the commit --link-sha, default HEAD), the events are appended to the journal (never rewritten),
and the copy is rebuilt. FILE must equal brain/vnext-support/<entity>.yaml at --link-sha (the link pins that commit). Any failed row, an invalid
sidecar or an invalid result refuses the whole import and nothing is written. An event id that is already taken gets a numeric suffix.
The occurrence of the row's source_id in its slot and claim_sha are computed on the copy statement AT THE ROW'S
revision (current copy first, then git history of brain/vnext/<entity>.yaml, then brain/facts/<entity>.yaml
projected with migrate_vnext.forward). A row whose revision cannot be found is reported, never invented.
Rows with a thesis (format vnext-support-2) become events with thesis and thesis_sha = H(text_en); text_en is taken from
brain/vnext-theses/<e>.yaml at the commit that set the row (git blame of the row's sidecar lines, newest commit): the entry's
revision equals the row's, or the copy statement at the entry's revision has the same claim_sha as at the row's; the current file
must hold the same text for the id. Otherwise the row is reported as a failure, never invented. --to-sidecars writes format -2 for an entity that has
thesis rows and format -1 otherwise.
Reads only the public tree; private/ is never opened. Imports vnext_events and vnext_support, edits neither.
"""
import argparse
import collections
import datetime
import json
import re
import subprocess
import sys
import time
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import migrate_vnext as m  # noqa: E402
import vnext_events as ve  # noqa: E402
import vnext_support as vs  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SHA40 = re.compile(r"^[0-9a-f]{40}$")
REPO_URL = "https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory"
EVENT_ORDER = ("id", "claim", "event", "slot", "position", "occurrence", "occurrences", "source_id", "revision",
               "claim_sha", "support", "availability", "inferred", "by", "date", "recorded", "source", "link",
               "note", "thesis", "thesis_sha")
ROW_ORDER = ("statement", "slot", "position", "revision", "source_id", "support", "availability", "inferred",
             "judged_by", "judged_at", "thesis", "note")


class History:
    """Finds the copy statement with a given revision: current copy, git history of the copy, projected facts."""

    def __init__(self, root):
        self.root = Path(root)
        self.cache = {}
        self.docs = {}

    def _git(self, *args):
        try:
            return subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, check=True).stdout
        except (subprocess.CalledProcessError, OSError):
            return None

    def _commits(self, path):
        key = ("log", path)
        if key not in self.cache:
            out = self._git("log", "--format=%H", "--", path)
            self.cache[key] = out.decode().split() if out else []
        return self.cache[key]

    def _blob(self, sha, path):
        key = ("blob", sha, path)
        if key not in self.cache:
            self.cache[key] = self._git("show", f"{sha}:{path}")
        return self.cache[key]

    def _index(self, doc):
        return ve.edge_index([doc])

    def _find(self, doc, statement, revision):
        st = self._index(doc).get(statement) if isinstance(doc, dict) else None
        return st if st and st["revision"] == revision else None

    def current(self, entity):
        if entity not in self.docs:
            p = self.root / ve.COPY / f"{entity}.yaml"
            self.docs[entity] = yaml.safe_load(p.read_text(encoding="utf-8")) if p.is_file() else None
        return self.docs[entity]

    def lookup(self, entity, statement, revision):
        """-> (statement index entry, where) or (None, reason)."""
        key = ("hit", entity, statement, revision)
        if key in self.cache:
            return self.cache[key]
        res = self._lookup(entity, statement, revision)
        self.cache[key] = res
        return res

    def _lookup(self, entity, statement, revision):
        cur = self.current(entity)
        if cur is not None:
            st = self._find(cur, statement, revision)
            if st:
                return st, "current copy"
        path = f"{ve.COPY}/{entity}.yaml"
        for sha in self._commits(path):
            raw = self._blob(sha, path)
            if raw is None:
                continue
            try:
                doc = yaml.safe_load(raw)
            except yaml.YAMLError:
                continue
            st = self._find(doc, statement, revision)
            if st:
                return st, f"copy history {sha[:8]}"
        path = f"brain/facts/{entity}.yaml"
        for sha in self._commits(path):
            raw = self._blob(sha, path)
            if raw is None:
                continue
            try:
                doc = m.forward(m.load(raw))
            except (ValueError, TypeError, OverflowError, RecursionError, yaml.YAMLError):
                continue
            st = self._find(doc, statement, revision)
            if st:
                return st, f"facts history {sha[:8]}"
        return None, "revision not found in the copy or facts history"


    def _theses_doc(self, key, raw):
        if key not in self.cache:
            try:
                self.cache[key] = yaml.safe_load(raw)
            except yaml.YAMLError:
                self.cache[key] = None
        return self.cache[key]

    def _thesis_versions(self, entity, statement, thesis):
        """[(entry revision, text_en, where)] for the thesis id: current theses file, then its git history (newest first)."""
        path = f"{ve.THESES}/{entity}.yaml"
        p = self.root / path
        srcs = [("current", ("cur", path), p.read_bytes())] if p.is_file() else []
        for sha in self._commits(path):
            raw = self._blob(sha, path)
            if raw is not None:
                srcs.append((f"history {sha[:8]}", ("doc", sha, path), raw))
        out = []
        for where, key, raw in srcs:
            data = self._theses_doc(key, raw)
            for e in (data.get("statements") if isinstance(data, dict) else None) or []:
                if isinstance(e, dict) and e.get("statement") == statement:
                    for t in e.get("theses") or []:
                        if isinstance(t, dict) and t.get("id") == thesis and isinstance(t.get("text_en"), str):
                            out.append((e.get("revision"), t["text_en"], where))
        return out

    def blame(self, path):
        """{final line: (commit, committer time)} from `git blame --porcelain` of the working file; one call per file, cached."""
        key = ("blame", path)
        if key not in self.cache:
            out = self._git("blame", "-M", "--porcelain", "--", path)
            res, times, cur = {}, {}, None
            for ln in (out.decode("utf-8", "replace").split("\n") if out else []):
                parts = ln.split(" ")
                if len(parts) >= 3 and re.fullmatch(r"[0-9a-f]{40}", parts[0]) and parts[1].isdigit() and parts[2].isdigit():
                    cur = (parts[0], int(parts[2]))
                    res[cur[1]] = parts[0]
                elif ln.startswith("committer-time ") and cur:
                    times[cur[0]] = int(ln.split(" ")[1])
            self.cache[key] = {n: (c, times.get(c, 0)) for n, c in res.items()}
        return self.cache[key]

    def row_commit(self, path, lines):
        """Newest commit (topological order) among the given sidecar lines (the commit that set the row's current content), or None."""
        bl = self.blame(path)
        hits = [bl[n] for n in lines if n in bl]
        if not hits or any(set(c) == {"0"} for c, _ in hits):
            return None
        rank = self._rank()
        return min(hits, key=lambda t: (rank.get(t[0], len(rank)), -t[1]))[0]

    def _rank(self):
        """{commit: position in `git rev-list --topo-order HEAD`}: 0 is the newest, so same-second commits are still ordered."""
        if "rank" not in self.cache:
            out = self._git("rev-list", "--topo-order", "HEAD")
            self.cache["rank"] = {c: i for i, c in enumerate(out.decode().split())} if out else {}
        return self.cache["rank"]

    def _theses_at(self, sha, entity, statement, thesis):
        """[(entry revision, text_en)] of the thesis id in brain/vnext-theses/<entity>.yaml at commit `sha`."""
        path = f"{ve.THESES}/{entity}.yaml"
        raw = self._blob(sha, path)
        if raw is None:
            return []
        data = self._theses_doc(("doc", sha, path), raw)
        out = []
        for e in (data.get("statements") if isinstance(data, dict) else None) or []:
            if isinstance(e, dict) and e.get("statement") == statement:
                for t in e.get("theses") or []:
                    if isinstance(t, dict) and t.get("id") == thesis and isinstance(t.get("text_en"), str):
                        out.append((e.get("revision"), t["text_en"]))
        return out

    def thesis_text(self, entity, statement, revision, thesis, claim_sha, commit):
        """text_en of a thesis id for a row whose current content was set at `commit` (revision `revision`, claim hash `claim_sha`).
        -> (text, how) or (None, reason). The text is the one in brain/vnext-theses at that commit. The entry is accepted when its
        revision equals the row's, or when the copy statement at the entry's revision has the same claim_sha. The current file must
        still hold the same text for the id, otherwise the verdict is stale."""
        key = ("thesis", entity, statement, revision, thesis, claim_sha, commit)
        if key in self.cache:
            return self.cache[key]
        res = None
        if commit is None:
            res = (None, "row not committed (no blame commit)")
        else:
            at = self._theses_at(commit, entity, statement, thesis)
            if not at:
                res = (None, "thesis not in theses file at verdict commit")
            else:
                res = (None, "split made for a different claim text")
                for rev, text in at:
                    ok = rev == revision
                    if not ok and isinstance(rev, str):
                        st, _ = self.lookup(entity, statement, rev)
                        ok = st is not None and st["sha"] == claim_sha
                    if ok:
                        now = self._current_text(entity, statement, thesis)
                        res = (text, "revision" if rev == revision else "claim_sha") if now == text else \
                            (None, "thesis text changed after the verdict (re-judge)")
                        break
        self.cache[key] = res
        return res

    def _current_text(self, entity, statement, thesis):
        p = self.root / ve.THESES / f"{entity}.yaml"
        if not p.is_file():
            return None
        data = self._theses_doc(("cur", str(p)), p.read_bytes())
        for e in (data.get("statements") if isinstance(data, dict) else None) or []:
            if isinstance(e, dict) and e.get("statement") == statement:
                for t in e.get("theses") or []:
                    if isinstance(t, dict) and t.get("id") == thesis:
                        return t.get("text_en")
        return None

    def thesis_changed_before(self, entity, statement, thesis):
        """True when the text of the id differs between versions (corrected before the verdict was given)."""
        return len({t for _, t, _ in self._thesis_versions(entity, statement, thesis)}) > 1


def row_lines(text):
    """YAML text of a sidecar -> [1-based line of each row mapping]."""
    node = yaml.compose(text)
    for k, v in node.value:
        if k.value == "rows" and isinstance(v, yaml.SequenceNode):
            return [r.start_mark.line + 1 for r in v.value]
    return []


def verdict_lines(text):
    """YAML text of a sidecar -> [set of 1-based lines of each row without its `note` (the verdict fields only)]."""
    node = yaml.compose(text)
    out = []
    for k, v in node.value:
        if k.value == "rows" and isinstance(v, yaml.SequenceNode):
            for r in v.value:
                first = r.start_mark.line + 1
                last = r.end_mark.line + (1 if r.end_mark.column else 0)
                rows = set(range(first, last + 1))
                for nk, nv in r.value:
                    if nk.value == "note":
                        end = nv.end_mark.line + (1 if nv.end_mark.column else 0)
                        rows -= set(range(nk.start_mark.line + 1, max(end, nk.start_mark.line + 1) + 1))
                out.append(rows)
    return out


def event_id(statement, slot, position, thesis=None):
    i = f"vs.{statement}.{slot}{position}" + (f".t{thesis.rsplit('#t', 1)[1]}" if thesis else "")
    return i if ve.ID.fullmatch(i) else "vs." + m.digest([statement, slot, position, thesis])[:32]


def convert(root, link_sha, recorded, files=None, commit=None):
    """-> {'rows', 'events': [event], 'failures': [(entity, statement, slot, position, thesis, reason)]}.
    files: sidecar files to convert instead of brain/vnext-support/*.yaml (their names are kept in `source` and `link`);
    commit: the commit that set every row (for the thesis text), instead of git blame of the working file."""
    root = Path(root)
    hist = History(root)
    out = {"rows": 0, "events": [], "failures": [], "thesis_rows": 0, "thesis_by_claim_sha": 0, "thesis_text_corrected_before": 0, "where": collections.Counter()}
    d = root / vs.DIR
    todo = [Path(x) for x in files] if files is not None else sorted(d.glob("*.yaml")) if d.is_dir() else []
    out["files"] = todo
    for f in todo:
        entity = f.stem
        text = f.read_text(encoding="utf-8")
        data = yaml.safe_load(text)
        lines = row_lines(text)
        vlines = verdict_lines(text)
        rows = data.get("rows") or []
        rel = f"{vs.DIR}/{f.name}"
        for n, r in enumerate(rows):
            out["rows"] += 1
            th = r.get("thesis")
            tag = (entity, r["statement"], r["slot"], r["position"], th)
            st, where = hist.lookup(entity, r["statement"], r["revision"])
            if st is None:
                out["failures"].append(tag + (where,))
                continue
            slot, pos, sid = r["slot"], r["position"], r["source_id"]
            if slot == "source":
                if (0, sid) not in st["edges"]["source"]:
                    out["failures"].append(tag + ("source edge differs at that revision",))
                    continue
                occ = total = 1
            else:
                ids = dict(st["edges"]["also"])
                if ids.get(pos) != sid:
                    out["failures"].append(tag + ("also edge differs at that revision",))
                    continue
                occ = sum(1 for p, s in st["edges"]["also"] if p <= pos and s == sid)
                total = sum(1 for p, s in st["edges"]["also"] if s == sid)
            tsha = None
            if th is not None:
                rc = commit or hist.row_commit(rel, vlines[n])
                text, twhere = hist.thesis_text(entity, r["statement"], r["revision"], th, st["sha"], rc)
                if text is None:
                    out["failures"].append(tag + (twhere,))
                    continue
                tsha = m.digest(text)
                out["thesis_rows"] += 1
                out["thesis_by_claim_sha"] += twhere == "claim_sha"
                out["thesis_text_corrected_before"] += hist.thesis_changed_before(entity, r["statement"], th)
            line = lines[n]
            e = {"id": event_id(r["statement"], slot, pos, th), "claim": r["statement"], "event": "reviewed",
                 "slot": slot, "position": pos, "occurrence": occ, "occurrences": total, "source_id": sid,
                 "revision": r["revision"], "claim_sha": st["sha"], "support": r["support"],
                 "availability": r["availability"], "inferred": r["inferred"], "by": r["judged_by"],
                 "date": str(r["judged_at"]), "recorded": recorded, "source": f"{rel}:{line}",
                 "link": f"{REPO_URL}/blob/{link_sha}/{rel}#L{line}"}
            if "note" in r:
                e["note"] = r["note"]
            e["thesis"] = th
            e["thesis_sha"] = tsha
            out["events"].append({k: e[k] for k in EVENT_ORDER if k in e})
            out["where"][" ".join(where.split()[:2])] += 1
    return out


def to_sidecars(events):
    """events -> {entity: [row]} in file order (by source line). The entity comes from the `source` path."""
    by = collections.defaultdict(list)
    for e in events:
        mt = ve.SOURCE.fullmatch(e["source"])
        entity = Path(mt["path"]).stem
        row = {"statement": e["claim"], "slot": e["slot"], "position": e["position"], "revision": e["revision"],
               "source_id": e["source_id"], "support": e["support"], "availability": e["availability"],
               "inferred": e["inferred"], "judged_by": e["by"], "judged_at": e["date"], "thesis": e["thesis"]}
        if "note" in e:
            row["note"] = e["note"]
        by[entity].append((int(mt["line"]), {k: row[k] for k in ROW_ORDER if k in row}))
    return {ent: [r for _, r in sorted(rs, key=lambda t: t[0])] for ent, rs in by.items()}


def _norm(row):
    r = dict(row)
    r["judged_at"] = str(r["judged_at"])
    return r


def expected_rows(root, conv):
    """Original sidecar rows that produced an event (not failed), per entity."""
    skip = {f[:5] for f in conv["failures"]}
    out = {}
    for f in conv.get("files", sorted((Path(root) / vs.DIR).glob("*.yaml"))):
        rows = [_norm(r) for r in yaml.safe_load(f.read_text(encoding="utf-8")).get("rows") or []
                if (f.stem, r["statement"], r["slot"], r["position"], r.get("thesis")) not in skip]
        if rows:
            out[f.stem] = rows
    return out


def round_trip_errors(root, conv):
    got = {e: [_norm(r) for r in rs] for e, rs in to_sidecars(conv["events"]).items()}
    want = expected_rows(root, conv)
    errs = []
    for ent in sorted(set(got) | set(want)):
        if got.get(ent) != want.get(ent):
            errs.append(f"round trip differs for {ent}")
    return errs


def dump_sidecar(entity, rows):
    fmt = vs.FORMAT2 if any(r.get("thesis") is not None for r in rows) else vs.FORMAT
    return yaml.safe_dump({"format": fmt, "entity": entity, "rows": rows}, sort_keys=False,
                          allow_unicode=True, width=120)


def verify_sha(root, sha, base="origin/main"):
    """Errors unless `sha` is an ancestor of `base` and every working-tree file of brain/vnext-support, brain/vnext and brain/vnext-theses equals `git show sha:path`."""
    root = Path(root)

    def git(*a):
        return subprocess.run(["git", "-C", str(root), *a], capture_output=True)

    errs = []
    if git("cat-file", "-e", f"{sha}^{{commit}}").returncode != 0:
        return [f"{sha} is not a commit of this repository"]
    r = git("merge-base", "--is-ancestor", sha, base)
    if r.returncode != 0:
        errs.append(f"{sha} is not an ancestor of {base}")
    for rel in (vs.DIR, ve.COPY, ve.THESES):
        tree = git("ls-tree", "--name-only", f"{sha}:{rel}")
        at_sha = {n for n in tree.stdout.decode().split() if n.endswith(".yaml")} if tree.returncode == 0 else set()
        d = root / rel
        here = {p.name for p in d.glob("*.yaml")} if d.is_dir() else set()
        for name in sorted(here ^ at_sha):
            errs.append(f"{rel}/{name} differs between the working tree and {sha[:8]} (file set)")
        for name in sorted(here & at_sha):
            blob = git("show", f"{sha}:{rel}/{name}")
            if blob.returncode != 0 or blob.stdout != (d / name).read_bytes():
                errs.append(f"{rel}/{name} differs from {sha[:8]}")
    return errs


def inside_brain(root, path):
    try:
        return (Path(root).resolve() / "brain") in (Path(path).resolve(), *Path(path).resolve().parents)
    except OSError:
        return True


def shallow(root):
    """True when the git history is incomplete (blame and thesis-text lookups would be wrong)."""
    r = subprocess.run(["git", "-C", str(root), "rev-parse", "--is-shallow-repository"], capture_output=True, text=True)
    return r.stdout.strip() == "true"


SHALLOW_MSG = "the repository is shallow: history lookups (blame, thesis text at the verdict commit) are unreliable; run `git fetch --unshallow` first"


def import_sidecar(root, file, link_sha, recorded, today):
    """Late sidecar -> events appended to the journal. -> (events, journal bytes to write, info lines, errors); nothing is written here."""
    import vnext_corpus as vc
    root = Path(root)
    file = Path(file)
    if shallow(root):
        return [], b"", [], [SHALLOW_MSG]
    if vc.switch(root)[0] != "vnext":
        return [], b"", [], [f"{vc.SWITCH} says canonical: v2; until the switch write verdicts to brain/vnext-support/"]
    if not file.is_file() or file.suffix != ".yaml":
        return [], b"", [], [f"{file}: not a sidecar *.yaml file"]
    rel = f"{vs.DIR}/{file.name}"
    r = subprocess.run(["git", "-C", str(root), "show", f"{link_sha}:{rel}"], capture_output=True)
    if r.returncode != 0 or r.stdout != file.read_bytes():
        return [], b"", [], [f"{file} must equal {rel} at {link_sha[:8]} (the event link pins that commit): commit the sidecar and pass --link-sha"]
    errs, _ = vs.check_file(root, file.resolve(), today)
    if errs:
        return [], b"", [], errs
    conv = convert(root, link_sha, recorded, files=[file], commit=link_sha)
    if conv["failures"]:
        return [], b"", [], [f"row failed: {' '.join(map(str, f))}" for f in conv["failures"]]
    jp = root / ve.JOURNAL
    raw = jp.read_bytes() if jp.is_file() else b""
    old, errs = ve.parse(raw)
    errs = errs + ve.validate(old, today)
    if errs:
        return [], b"", [], [f"{ve.JOURNAL} is invalid: {errs[0]}"]
    key = lambda e: (e["claim"], e["slot"], e["position"], e.get("thesis"))
    edge = lambda e: (e["claim"], e["slot"], e["position"])
    body = lambda e: tuple(e.get(k) for k in ("support", "availability", "inferred", "by", "date", "note"))
    seen, judged = collections.defaultdict(list), collections.defaultdict(list)
    for _, e in old:
        seen[key(e)].append(e)
        judged[edge(e)].append(e)
    taken = {e["id"] for _, e in old}
    events, dups, conflicts = [], 0, []
    for e in conv["events"]:
        if any(body(p) == body(e) for p in seen.get(key(e), [])):
            dups += 1   # already in the journal (the switch imported the whole file)
            continue
        if judged.get(edge(e)):
            conflicts.append((e, judged[edge(e)][-1]))   # the edge has events already: no date logic, use the judge
            continue
        base, n = e["id"], 1
        while e["id"] in taken:
            n += 1
            e["id"] = f"{base}.{n}"
        taken.add(e["id"])
        events.append(e)
    if conflicts:
        return [], b"", [f"new {len(events)}", f"duplicate skipped {dups}", f"conflict {len(conflicts)}"], [
            f"conflict {e['source']} {e['claim']} {e['slot']}{e['position']} thesis {e.get('thesis')}: "
            f"edge already judged ({p['id']}): use tools/vnext_judge.py" for e, p in conflicts]
    rows = old + [(len(old) + i, e) for i, e in enumerate(events, 1)]
    errs = ve.validate(rows, today) + round_trip_errors(root, conv)
    if errs:
        return [], b"", [], errs
    state, orphans = ve.replay([e for _, e in rows], ve.load_index(root), ve.load_aliases(root))
    mine = {e["id"] for e in events}
    new_orphans = [(e, w) for e, w in orphans if e["id"] in mine]
    info = [f"rows {conv['rows']}", f"new {len(events)}", f"duplicate skipped {dups}", f"conflict 0", f"events appended {len(events)}", f"applicable {len(events) - len(new_orphans)}",
            f"orphans {len(new_orphans)}"] + [f"ORPHAN {e['id']}: {w}" for e, w in new_orphans]
    return events, raw + "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in events).encode("utf-8"), info, []


def report(root, conv, recorded, today, verbose=False):
    """-> (lines, errors)."""
    rows = [(i + 1, e) for i, e in enumerate(conv["events"])]
    errs = ve.validate(rows, today) + round_trip_errors(root, conv)
    state, orphans = ve.replay([e for _, e in rows], ve.load_index(root), ve.load_aliases(root))
    why = collections.Counter(w for _, w in orphans)
    lines = [f"rows {conv['rows']}", f"events {len(conv['events'])}",
             f"applicable {len(conv['events']) - len(orphans)}", f"edges with a verdict {len(state)}",
             f"orphans {len(orphans)} " + json.dumps(dict(why), sort_keys=True),
             f"history-lookup failures {len(conv['failures'])}", f"thesis rows converted {conv['thesis_rows']} (claim_sha branch {conv['thesis_by_claim_sha']}, text corrected before the verdict {conv['thesis_text_corrected_before']})",
             "revision found in " + json.dumps(dict(conv["where"]), sort_keys=True), f"recorded {recorded}"]
    for reason, n in sorted(collections.Counter(f[-1] for f in conv["failures"]).items()):
        lines.append(f"failures by reason: {reason} = {n}")
    for tag, items in (("FAILURE", conv["failures"]),):
        for it in items if verbose else items[:20]:
            lines.append(f"{tag} " + " ".join(map(str, it)))
    for e, w in orphans if verbose else orphans[:20]:
        lines.append(f"ORPHAN {e['id']}: {w}")
    return lines, errs


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--dry-run", action="store_true", help="report only (the default)")
    ap.add_argument("--write", metavar="PATH", nargs="?", const=ve.JOURNAL,
                    help=f"write the events as JSONL; without PATH: the journal {ve.JOURNAL} (must not hold events yet); other paths inside brain/ are refused")
    ap.add_argument("--import-sidecar", metavar="FILE", help="after the switch: append the events of a late sidecar file to the journal")
    ap.add_argument("--recorded", help="recorded date for every event, default today (--write needs it explicit)")
    ap.add_argument("--link-sha", help="40-hex commit pinned in link, default HEAD; explicit values are verified against the "
                    "working tree and origin/main (--write needs it explicit)")
    ap.add_argument("--to-sidecars", metavar="JOURNAL", help="rollback: write sidecar rows from a journal")
    ap.add_argument("--out", metavar="DIR", help="with --to-sidecars: directory for the sidecar files")
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args(argv)
    if a.write and a.dry_run:
        print("ERROR --write and --dry-run exclude each other")
        return 2
    root = Path(a.root).resolve()
    if a.import_sidecar:
        sha = a.link_sha
        if not sha:
            sha = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        if not SHA40.fullmatch(sha or ""):
            print("ERROR --link-sha must be 40 hex characters")
            return 2
        today = datetime.date.today()
        events, data, info, errs = import_sidecar(root, a.import_sidecar, sha, a.recorded or today.isoformat(), today)
        for ln in info:
            print(ln)
        for e in errs[:50]:
            print("ERROR", e)
        if errs:
            print(f"import refused, nothing written ({len(errs)} errors)")
            return 1
        if a.dry_run:
            print(f"dry run: {len(events)} events would be appended to {ve.JOURNAL}; nothing written")
            return 0
        (root / ve.JOURNAL).write_bytes(data)
        import vnext_corpus as vc
        cerrs = vc.write(root)
        for e in cerrs:
            print("ERROR", e)
        print(f"appended {len(events)} events to {ve.JOURNAL}; copy rebuilt")
        return 1 if cerrs else 0
    if a.to_sidecars:
        raw = Path(a.to_sidecars).read_bytes()
        rows, errs = ve.parse(raw)
        errs += ve.validate(rows)
        if errs:
            for e in errs:
                print("ERROR", e)
            return 1
        sc = to_sidecars([e for _, e in rows])
        print(f"events {len(rows)}, entities {len(sc)}")
        if a.out:
            if inside_brain(root, a.out):
                print("ERROR --out inside brain/ is refused")
                return 2
            if a.dry_run:
                print(f"dry run: {len(sc)} sidecar files would be written to {a.out}; nothing written")
                return 0
            Path(a.out).mkdir(parents=True, exist_ok=True)
            for ent, rs in sc.items():
                (Path(a.out) / f"{ent}.yaml").write_text(dump_sidecar(ent, rs), encoding="utf-8")
        return 0
    today = datetime.date.today()
    recorded = a.recorded or today.isoformat()
    sha = a.link_sha
    if a.write and not (a.recorded and a.link_sha):
        print("ERROR --write needs explicit --recorded and --link-sha")
        return 2
    if not sha:
        r = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True)
        sha = r.stdout.strip()
    if not SHA40.fullmatch(sha or ""):
        print("ERROR --link-sha must be 40 hex characters")
        return 2
    if a.write and shallow(root):
        print("ERROR --write refused:", SHALLOW_MSG)
        return 2
    wpath = (root / ve.JOURNAL if a.write == ve.JOURNAL else Path(a.write)) if a.write else None
    if wpath and inside_brain(root, wpath):
        jp = root / ve.JOURNAL
        if wpath.resolve() != jp.resolve():
            print(f"ERROR --write inside brain/ is refused except for {ve.JOURNAL}")
            return 2
        if jp.is_file() and jp.stat().st_size:
            print(f"ERROR {ve.JOURNAL} already holds events: it is append-only, use --import-sidecar FILE")
            return 2
    t0 = time.time()
    if a.link_sha:
        bad = verify_sha(root, sha)
        if bad:
            for e in bad[:20]:
                print("ERROR", e)
            return 1
    conv = convert(root, sha, recorded)
    lines, errs = report(root, conv, recorded, today, a.verbose)
    for ln in lines:
        print(ln)
    for e in errs[:50]:
        print("ERROR", e)
    print(f"time {time.time() - t0:.1f}s, {len(errs)} errors")
    if a.write and not errs and (conv["failures"] or len(conv["events"]) != conv["rows"]):
        print(f"ERROR --write refused: {len(conv['failures'])} failures (events must equal rows)")
        return 1
    if a.write and not errs:
        wpath.write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in conv["events"]),
                                 encoding="utf-8")
        print(f"wrote {len(conv['events'])} events to {a.write}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
