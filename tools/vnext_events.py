#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""ADR-0014: edge verdict journal brain/vnext-edge-events.jsonl (rules/schema.md § 10 "Журнал рёбер").

    python3 tools/vnext_events.py             # validate the journal, print counts
    python3 tools/vnext_events.py --orphans   # list events that no longer match an edge; exit 0

validate(rows) -> errors; verify_prefix(raw) -> errors (milestone CHECKPOINTS); check_base(root) -> (errors, note);
replay(rows, index, aliases) -> (state, orphans). A missing or empty journal is valid only while there is no milestone.
Reads only the public tree (brain/vnext/, rules/id-aliases.yaml). private/ is never opened.
Also called from tools/check.py --schema (validation only; the journal does not affect levels or ranks)
check_base (append-only against the merge base, needs git history) is called from check.py only.
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from migrate_vnext import digest  # noqa: E402
from vnext_support import AVAIL, JUDGED_BY, NEAR_NOTE, NOTE_MAX, SLOTS, SUPPORT  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
JOURNAL = "brain/vnext-edge-events.jsonl"
COPY = "brain/vnext"
THESES = "brain/vnext-theses"
ALIASES = "rules/id-aliases.yaml"
EVENTS = {"reviewed"}
KEYS = {"id", "claim", "event", "slot", "position", "occurrence", "occurrences", "source_id", "revision", "claim_sha",
        "support", "availability", "inferred", "by", "date", "recorded", "source", "link", "note", "thesis", "thesis_sha"}
REQUIRED = KEYS - {"note"}
ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
THESIS_ID = re.compile(r"^(?P<claim>.+)#t(?P<n>[1-9][0-9]*)$")
SHA = re.compile(r"^[0-9a-f]{64}$")
SOURCE_ID = re.compile(r"^s-[0-9a-f]{64}$")
SOURCE = re.compile(r"^(?P<path>brain/(?:vnext-support|vnext)/(?!.*\.\.)[^\s:#]+):(?P<line>[1-9][0-9]*)$")
LINK = re.compile(r"^https://github\.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/[0-9a-f]{40}/"
                  r"(?P<path>brain/(?:vnext-support|vnext)/(?!.*\.\.)[^\s#]+)#L(?P<line>[1-9][0-9]*)$")

# Milestones only (for example the P8 import): (byte length, SHA-256) of an accepted prefix. Routine verdicts append without
# touching this list; their append-only property is checked against the merge base (check_base). Older prefixes must still match.
CHECKPOINTS = [
    # P8 switch import: 7446 rows of brain/vnext-support converted by vnext_switch.py --write (link-sha 2712f32369a2e9871f354df208ceba87665ee4b3)
    (7562486, "f6bfd67b7e413a75b11fe0e27864f76a40ccfee933502a6e15b232bbbcda256d"),
]


def _date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d\d-\d\d", value):
        return None
    try:
        return datetime.date.fromisoformat(value)
    except ValueError:
        return None


def validate_row(r, today=None):
    """Errors for one event (a decoded JSON object)."""
    today = today or datetime.date.today()
    if not isinstance(r, dict):
        return ["event must be an object"]
    if set(r) - KEYS or REQUIRED - set(r):
        return [f"keys unknown {sorted(set(r) - KEYS)} missing {sorted(REQUIRED - set(r))}"]
    errs = []
    for k in ("id", "claim", "revision"):
        if not isinstance(r[k], str) or not r[k].strip():
            errs.append(f"{k} must be a non-empty string")
    if isinstance(r["id"], str) and r["id"].strip() and not ID.fullmatch(r["id"]):
        errs.append("id must match [A-Za-z0-9][A-Za-z0-9._-]*")
    if not isinstance(r["event"], str) or r["event"] not in EVENTS:
        errs.append(f"event {r['event']!r} not in {sorted(EVENTS)}")
    slot, pos, occ = r["slot"], r["position"], r["occurrence"]
    isint = lambda v: isinstance(v, int) and not isinstance(v, bool)  # noqa: E731
    if not isinstance(slot, str) or slot not in SLOTS:
        errs.append("slot must be source or also")
    if not isint(pos) or pos < 0:
        errs.append("position must be an integer >= 0")
    if not isint(occ) or occ < 1:
        errs.append("occurrence must be an integer >= 1")
    if slot == "source" and (pos != 0 or occ != 1):
        errs.append("slot source needs position 0 and occurrence 1")
    if isint(pos) and isint(occ) and occ > pos + 1:
        errs.append("occurrence cannot exceed position + 1")
    total = r["occurrences"]
    if not isint(total) or total < 1:
        errs.append("occurrences must be an integer >= 1")
    elif isint(occ) and occ > total:
        errs.append("occurrence cannot exceed occurrences")
    elif slot == "source" and total != 1:
        errs.append("slot source needs occurrences 1")
    if not isinstance(r["source_id"], str) or not SOURCE_ID.fullmatch(r["source_id"]):
        errs.append("source_id must be s- plus 64 hex characters")
    if not isinstance(r["claim_sha"], str) or not SHA.fullmatch(r["claim_sha"]):
        errs.append("claim_sha must be 64 hex characters")
    sup, av = r["support"], r["availability"]
    if not isinstance(sup, str) or sup not in SUPPORT:
        errs.append(f"support {sup!r} not in {sorted(SUPPORT)}")
    if not isinstance(av, str) or av not in AVAIL:
        errs.append(f"availability {av!r} not in {sorted(AVAIL)}")
    if isinstance(sup, str) and isinstance(av, str) and sup in SUPPORT and av in AVAIL \
            and av != "available" and sup not in ("unknown", "not_applicable"):
        errs.append(f"availability {av} allows only support unknown or not_applicable, got {sup}")
    if r["inferred"] is not None and not isinstance(r["inferred"], bool):
        errs.append("inferred must be true, false or null")
    if not isinstance(r["by"], str) or not JUDGED_BY.fullmatch(r["by"]):
        errs.append("by must look like agent:label")
    d, rec = _date(r["date"]), _date(r["recorded"])
    for k, v in (("date", d), ("recorded", rec)):
        if v is None:
            errs.append(f"{k} must be a valid YYYY-MM-DD date")
        elif v > today:
            errs.append(f"{k} is in the future")
    if d and rec and d > rec:
        errs.append("date is later than recorded")
    src, link = r["source"], r["link"]
    m = SOURCE.fullmatch(src) if isinstance(src, str) else None
    if not m:
        errs.append("source must be path:line")
    lm = LINK.fullmatch(link) if isinstance(link, str) else None
    if not lm:
        errs.append("link must be a pinned blob/<40 hex sha>/path#L<line> URL of this repository")
    if m and lm and (m["path"], m["line"]) != (lm["path"], lm["line"]):
        errs.append("link path and line must equal source")
    th, tsha = r["thesis"], r["thesis_sha"]
    if th is None:
        if tsha is not None:
            errs.append("thesis_sha must be null when thesis is null")
    else:
        m = THESIS_ID.fullmatch(th) if isinstance(th, str) else None
        if not m:
            errs.append("thesis must be null or '<claim>#t<n>' with n >= 1")
        elif isinstance(r["claim"], str) and m["claim"] != r["claim"]:
            errs.append("thesis prefix must equal claim")
        if not isinstance(tsha, str) or not SHA.fullmatch(tsha):
            errs.append("thesis_sha must be 64 hex characters when thesis is set")
    note = r.get("note")
    if "note" in r:
        if not isinstance(note, str) or len(note) > NOTE_MAX:
            errs.append(f"note must be a string of at most {NOTE_MAX} characters")
        elif note.startswith("pointer off") and not NEAR_NOTE.match(note):
            errs.append("note starting 'pointer off' must match 'pointer off: line N' or 'line N-M'")
    return errs


def _unique(pairs):
    if len({k for k, _ in pairs}) != len(pairs):
        raise ValueError("repeated key")        # its first value would be hidden from every check
    return dict(pairs)


def parse(raw):
    """bytes -> (rows, errors). Every line is one JSON object, the file ends with a newline."""
    if not raw:
        return [], []
    errs = []
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return [], ["journal is not valid UTF-8"]
    if not text.endswith("\n"):
        errs.append("journal must end with a newline")
    rows = []
    for n, line in enumerate(text.split("\n")[:-1] if text.endswith("\n") else text.split("\n"), 1):
        if not line.strip():
            errs.append(f"line {n}: blank line")
            continue
        try:
            rows.append((n, json.loads(line, object_pairs_hook=_unique)))
        except ValueError:
            errs.append(f"line {n}: not valid JSON or a repeated key")
    return rows, errs


def validate(rows, today=None):
    """rows: [(line, event)] -> errors: row rules, unique id, recorded non-decreasing."""
    errs, seen, last = [], set(), None
    for n, r in rows:
        errs.extend(f"line {n}: {m}" for m in validate_row(r, today))
        if not isinstance(r, dict):
            continue
        if isinstance(r.get("id"), str):
            if r["id"] in seen:
                errs.append(f"line {n}: duplicate id {r['id']}")
            seen.add(r["id"])
        rec = r.get("recorded")
        if _date(rec):
            if last is not None and rec < last:
                errs.append(f"line {n}: recorded {rec} is earlier than the previous row's {last}")
            last = max(last or rec, rec)
    return errs


def verify_prefix(raw, checkpoints=None):
    """Milestones: every listed prefix keeps its hash. Bytes after the last checkpoint are allowed (see check_base)."""
    cps = CHECKPOINTS if checkpoints is None else checkpoints
    for length, expected in cps:
        if hashlib.sha256(raw[:length]).hexdigest() != expected or len(raw) < length:
            return ["accepted edge event history changed"]
    return []


def _git(root, *args):
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    except OSError:
        return None
    return r.stdout if r.returncode == 0 else None


def _prefix_errors(root, old, label):
    p = Path(root) / JOURNAL
    new = p.read_bytes() if p.is_file() else b""
    if new.startswith(old):
        return []
    return [f"{JOURNAL}: the journal at {label} is not a prefix of this journal (history edited, only appends are allowed)"]


def _names(line, claim):
    m = re.fullmatch(r"\s*-\s+statement:\s*(['\"]?)(.+?)\1\s*", line)
    return bool(m) and m[2] == claim


def _pinned_lines(root, old, ci):
    """New rows (after the bytes `old`): the pinned line must exist and name the judged source. -> (errors, note)."""
    p = Path(root) / JOURNAL
    raw = p.read_bytes() if p.is_file() else b""
    files, errs, unread = {}, [], 0
    for n, r in parse(raw[len(old):])[0]:
        m = re.fullmatch(r".*/blob/([0-9a-f]{40})/([^#]+)#L([1-9][0-9]*)", str(r.get("link")) if isinstance(r, dict) else "")
        if not m:
            continue                            # validate_row reports the form
        sha, path, line = m[1], m[2], int(m[3])
        if (sha, path) not in files:
            if ci and _git(root, "cat-file", "-e", sha + "^{commit}") is None:
                _git(root, "fetch", "--quiet", "--depth=1", "origin", sha)
            known = _git(root, "cat-file", "-e", sha + "^{commit}") is not None
            text = _git(root, "show", f"{sha}:{path}") if known else None
            files[sha, path] = (known, (text or b"").decode("utf-8", "replace").splitlines())
        known, lines = files[sha, path]
        if not known:
            unread += 1
            continue
        at = lines[line - 1] if line <= len(lines) else ""
        # an imported sidecar row is pinned by its first line, `- statement: <claim>` (vnext_switch.row_lines)
        good = _names(at, r.get("claim")) if path.startswith("brain/vnext-support/") else str(r.get("source_id")) in at
        if not good:
            errs.append(f"{JOURNAL}: new line {n}: the pinned line does not name the judged source_id (or, in a sidecar, the statement)")
    if unread and ci:
        errs.append(f"{JOURNAL}: {unread} new events pin a commit that origin does not give; if the commit is right, rerun the job")
    return errs, f"vnext-edge-events: the pinned lines of {unread} new events not checked (commit not in this clone)" if unread and not ci else None


def _ci_base(root, env):
    """In GitHub Actions: one cheap fetch of the base. -> (journal bytes at the base, label, None), (None, note, None) for a
    deliberate skip, or (None, error, True) when the guard cannot run (a failed fetch or an unusable `before`: rerun the job).
    Pull request: the checkout is the merge ref, so the working journal already holds main's lines; compare with the merge
    ref's first parent (`git cat-file -p HEAD`), not the moving base tip. Push: the `before` SHA of the event (all zeros: a new
    branch, nothing to compare)."""
    ref = env.get("GITHUB_BASE_REF")
    if ref:
        what = f"origin/{ref}"
        head = (_git(root, "cat-file", "-p", "HEAD") or b"").decode("utf-8", "replace")
        parents = [ln.split()[1] for ln in head.split("\n\n")[0].split("\n") if ln.startswith("parent ") and len(ln.split()) == 2]
        if len(parents) >= 2 and re.fullmatch(r"[0-9a-f]{40}", parents[0]):
            ref = what = parents[0]
    else:
        try:
            before = json.loads(Path(env["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8")).get("before")
        except (KeyError, OSError, ValueError, AttributeError):
            before = None
        if not isinstance(before, str) or not re.fullmatch(r"[0-9a-f]{40}", before):
            return None, "vnext-edge-events: the CI event has no base ref and no usable `before` SHA, so append-only cannot be checked; rerun the job", True
        if set(before) == {"0"}:
            return None, "vnext-edge-events: append-only check skipped (new branch, `before` is all zeros)", None
        ref = what = before
    if _git(root, "fetch", "--quiet", "--depth=1", "origin", ref) is None:
        return None, f"vnext-edge-events: could not fetch {what} in CI, so append-only cannot be checked; rerun the job", True
    sha = (_git(root, "rev-parse", "FETCH_HEAD") or b"").decode().strip()
    return _git(root, "show", f"FETCH_HEAD:{JOURNAL}") or b"", f"{what} {sha[:8]}", None


def check_base(root, ref="origin/main", env=None):
    """Append-only without checkpoints: the journal at the base must be a byte prefix of the working journal.
    -> (errors, note). note is a message when the check was skipped or only as fresh as the local `ref`.
    In CI (GITHUB_ACTIONS) the base tip is fetched (depth 1, no workflow change); elsewhere the merge base with the local `ref`
    is used, with no network: run `git fetch origin` first, or a stale ref lets an edit of a newer line pass."""
    env = os.environ if env is None else env
    if env.get("GITHUB_ACTIONS"):
        old, label, fatal = _ci_base(root, env)
        if old is None:
            return ([label], None) if fatal else ([], label)
        errs = _prefix_errors(root, old, label) or _pinned_lines(root, old, True)[0]
        return errs, (None if errs else f"vnext-edge-events: append-only verified against {label} (CI fetch)")
    base = (_git(root, "merge-base", "HEAD", ref) or b"").decode().strip()
    if not base:
        return [], f"vnext-edge-events: append-only check against {ref} skipped (no merge base: shallow clone or no {ref}; run git fetch origin)"
    old = _git(root, "show", f"{base}:{JOURNAL}") or b""
    errs = _prefix_errors(root, old, f"merge base {base[:8]} with {ref}")
    hint = f"vnext-edge-events: append-only checked against merge base {base[:8]} with local {ref}; run `git fetch origin` first so the ref is current"
    if errs:
        return [e + "; run git fetch origin if the ref is stale" for e in errs], hint
    errs, note = _pinned_lines(root, old, False)
    return errs, f"{hint}. {note}" if note else hint


def committed_journal(root):
    """Journal bytes at HEAD (empty when absent)."""
    return _git(root, "show", f"HEAD:{JOURNAL}") or b""


def edge_index(docs, theses=None):
    """docs: [v-next copy documents]; theses: {statement id: {thesis id: text_en}} (brain/vnext-theses)
    -> {statement id: {'sha', 'revision', 'edges': {slot: [(position, source_id)]}, 'theses': {thesis id: H(text_en)}}}."""
    theses = theses or {}
    out = {}
    for doc in docs:
        for s in doc.get("statements") or []:
            ev = s.get("evidence") or {}
            edges = {"source": [], "also": []}
            if isinstance(ev.get("source"), dict):
                edges["source"].append((0, ev["source"].get("source_id")))
            for i, e in enumerate(ev.get("also") or []):
                if isinstance(e, dict):
                    edges["also"].append((i, e.get("source_id")))
            out[s.get("id")] = {"sha": digest((s.get("assertion") or {}).get("claim")),
                                "revision": s.get("revision"), "edges": edges,
                                "theses": {t: digest(x) for t, x in (theses.get(s.get("id")) or {}).items()}}
    return out


def resolve(event, index, aliases=None):
    """-> ((statement id, slot, position, thesis id or None), None) or (None, reason). The edge is found by slot, source_id and occurrence."""
    sid = event["claim"]
    seen = set()
    while sid not in index and aliases and sid in aliases and sid not in seen:
        seen.add(sid)
        sid = aliases[sid]
    if sid not in index:
        return None, "statement is gone"
    st = index[sid]
    if event["claim_sha"] != st["sha"]:
        return None, "claim text changed"
    hits = [p for p, s in st["edges"][event["slot"]] if s == event["source_id"]]
    if not hits:
        return None, "edge locator changed or removed"
    if len(hits) != event["occurrences"]:
        return None, "occurrence count changed"
    thesis = None
    if event["thesis"] is not None:
        thesis = sid + "#t" + event["thesis"].rsplit("#t", 1)[1]   # fact aliases carry the thesis prefix along
        if thesis not in st["theses"]:
            return None, "thesis removed"
        if st["theses"][thesis] != event["thesis_sha"]:
            return None, "thesis text changed"
    return (sid, event["slot"], hits[event["occurrence"] - 1], thesis), None


def replay(rows, index, aliases=None, at=None):
    """rows: validated events in file order -> (state, orphans).

    state: {(statement id, slot, position, thesis id or None): {support, availability, inferred, event, by, date, note?}}.
    An event applies when the statement (through fact id aliases), the claim text (claim_sha), the slot and the
    occurrence of source_id still match; a thesis event also needs the thesis in brain/vnext-theses with the same
    thesis_sha (H(text_en)), otherwise it is an orphan (thesis removed / thesis text changed). Among applicable events the last by (recorded, file order) wins.
    Edges with no applicable event are absent (unknown). Per edge the latest applicable event decides the mode (whole
    edge or per thesis); state keeps only events since the last change of mode, older ones are history, not orphans. orphans: [(event, reason)], never dropped.
    revision and the other history keys do not take part. at: ignore events recorded after that date."""
    state, orphans, modes, order = {}, [], {}, sorted(enumerate(rows), key=lambda t: (t[1]["recorded"], t[0]))
    for _, e in order:
        if at is not None and e["recorded"] > at:
            continue
        key, why = resolve(e, index, aliases)
        if key is None:
            orphans.append((e, why))
            continue
        v = {k: e[k] for k in ("support", "availability", "inferred", "by", "date")}
        v["event"] = e["id"]
        if "note" in e:
            v["note"] = e["note"]
        edge = key[:3]
        if modes.get(edge, key[3] is None) != (key[3] is None):
            # the latest applicable event decides whole-edge or per-thesis mode; earlier events of the other kind are history
            for k in [k for k in state if k[:3] == edge]:
                del state[k]
        modes[edge] = key[3] is None
        state[key] = v
    # An applicable event overwritten by a later one is history, not an orphan.
    return state, orphans


def load_aliases(root):
    p = Path(root) / ALIASES
    if not p.is_file():
        return {}
    data = yaml.safe_load(p.read_text(encoding="utf-8")) or []
    return {a["id"]: a["folded_into"] for a in data if isinstance(a, dict) and a.get("kind") == "fact"
            and isinstance(a.get("id"), str) and isinstance(a.get("folded_into"), str)}


def load_index(root):
    d = Path(root) / COPY
    docs = [yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted(d.glob("*.yaml"))] if d.is_dir() else []
    return edge_index([x for x in docs if isinstance(x, dict)], load_theses(root))


def load_theses(root):
    """{statement id: {thesis id: text_en}} from brain/vnext-theses/*.yaml (best effort, no validation)."""
    d, out = Path(root) / THESES, {}
    for p in sorted(d.glob("*.yaml")) if d.is_dir() else []:
        try:
            data = yaml.safe_load(p.read_text(encoding="utf-8"))
        except (yaml.YAMLError, OSError, UnicodeDecodeError):
            continue
        for s in (data.get("statements") if isinstance(data, dict) else None) or []:
            if isinstance(s, dict) and isinstance(s.get("theses"), list):
                out[s.get("statement")] = {t["id"]: t["text_en"] for t in s["theses"]
                                           if isinstance(t, dict) and isinstance(t.get("id"), str) and isinstance(t.get("text_en"), str)}
    return out


def check(root=ROOT, today=None):
    """-> errors. A missing or empty journal is valid only while CHECKPOINTS is empty."""
    p = Path(root) / JOURNAL
    raw = p.read_bytes() if p.is_file() else b""   # a deleted journal fails the milestones like an emptied one
    rows, errs = parse(raw)
    errs = errs + validate(rows, today) + verify_prefix(raw)
    return [f"{JOURNAL}: {m}" for m in errs]


if __name__ == "__main__":
    errs = check(ROOT)
    for m in errs:
        print("ERROR", m)
    p = ROOT / JOURNAL
    rows = [r for _, r in parse(p.read_bytes())[0]] if p.is_file() else []
    if not errs and "--orphans" in sys.argv:
        state, orphans = replay(rows, load_index(ROOT), load_aliases(ROOT))
        for e, why in orphans:
            print(f"ORPHAN {e['id']} {e['claim']} {e['slot']}/{e['position']}: {why}")
    elif not errs:
        state, orphans = replay(rows, load_index(ROOT), load_aliases(ROOT))
        print(f"vnext-edge-events: {len(rows)} events, {len(state)} edges with a verdict, {len(orphans)} orphans")
    print(f"vnext-edge-events: {len(errs)} errors")
    sys.exit(1 if errs else 0)
