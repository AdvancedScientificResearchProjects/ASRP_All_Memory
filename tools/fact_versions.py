#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Record time of public facts, computed from git (ADR-0019 D1). The result is attached to a release, never committed.

  python3 tools/fact_versions.py [--ref REF] [--out FILE]    # JSON lines; REF: origin/main if it exists, else HEAD

One line per change of `claim`, `say_en`, `say_ru`, `status`, `value` or `source` of a fact that is public at REF:
id, revision (H of rules/schema.md § 10), recorded (merge time, UTC), commit, path, line, state, changed.
The history starts at the first public release and follows the first parents of REF. If a branch or tag of a release
(`release/*`, `memory-*`) carried the same version earlier, that merge gives the time. `state: absent` means that the
public tree did not hold the fact from that merge on. Texts are not written, only their hash. Needs the full history.
Exit codes: 0 ok, 2 git or data problem.
"""
import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from migrate_vnext import digest  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FIRST = "a032b19a7af5fde62f09e7c7c6559fc18f974ac3"  # first public release; earlier commits were not reviewed for visibility
FIELDS = ("claim", "say_en", "say_ru", "status", "value", "source")
FACTS = "brain/facts/"
Loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


class Problem(Exception):
    pass


class Repo:
    """Read-only access to one clone. Files are read through one `git cat-file --batch` process and parsed once per blob."""

    def __init__(self, root=ROOT, first=FIRST):
        self.root, self.first, self.blobs, self.pipe = Path(root), first, {}, None

    def __enter__(self):
        return self

    def __exit__(self, *_):
        if self.pipe:
            self.pipe.stdin.close()
            self.pipe.stdout.close()
            self.pipe.wait()

    def git(self, *args):
        r = subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, text=True)
        if r.returncode:
            raise Problem(f"git {' '.join(args)}: {r.stderr.strip()}")
        return r.stdout

    def has(self, rev):
        return subprocess.run(["git", "-C", str(self.root), "rev-parse", "--verify", "--quiet", rev + "^{commit}"],
                              capture_output=True).returncode == 0

    def blob(self, sha):
        if self.pipe is None:
            self.pipe = subprocess.Popen(["git", "-C", str(self.root), "cat-file", "--batch"],
                                         stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.pipe.stdin.write(sha.encode() + b"\n")
        self.pipe.stdin.flush()
        head = self.pipe.stdout.readline().split()
        if len(head) != 3:
            raise Problem(f"object {sha} is missing")
        data = self.pipe.stdout.read(int(head[2]))
        self.pipe.stdout.read(1)
        return data.decode("utf-8")

    def facts(self, sha):
        """blob -> {fact id: (fact, revision, line)}, public facts only."""
        if sha not in self.blobs:
            text = self.blob(sha)
            try:
                doc = yaml.load(text, Loader) or {}
            except yaml.YAMLError as exc:
                raise Problem(f"object {sha}: YAML does not parse") from exc
            if not isinstance(doc, dict) or not all(isinstance(f, dict) and "id" in f for f in doc.get("facts") or []):
                raise Problem(f"object {sha}: not a file of facts")
            lines = {}
            for n, line in enumerate(text.splitlines(), 1):
                m = re.match(r"\s*- id: (['\"]?)([^\s'\"]+)\1\s*$", line)
                if m:
                    lines.setdefault(m.group(2), n)
            self.blobs[sha] = {f["id"]: (f, digest([doc.get("entity"), f]), lines.get(f["id"]))
                               for f in doc.get("facts") or [] if f.get("visibility", doc.get("visibility")) == "public"}
        return self.blobs[sha]

    def tree(self, rev):
        """path -> blob of the fact files of one commit."""
        out = {}
        for row in self.git("ls-tree", "-r", rev, "--", FACTS).splitlines():
            meta, path = row.split("\t", 1)
            if path.endswith(".yaml"):
                out[path] = meta.split()[2]
        return out

    def snapshot(self, rev):
        """fact id -> (fact, revision, path, line) of one commit."""
        return {i: (f, h, path, n) for path, sha in self.tree(rev).items() for i, (f, h, n) in self.facts(sha).items()}

    def chain(self, ref):
        """[(commit, merge time in UTC)] from the first public release to `ref`, oldest first."""
        if not self.has(self.first):
            raise Problem("the first public release is not in this clone: fetch the full history")
        rows = [r.split() for r in self.git("log", "--first-parent", "--reverse", "--format=%H %cI", ref).splitlines()]
        rows = [(sha, datetime.fromisoformat(t).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")) for sha, t in rows]
        shas = [sha for sha, _ in rows]
        if self.first not in shas:
            raise Problem(f"{ref} does not descend from the first public release by first parents")
        return rows[shas.index(self.first):]

    def releases(self):
        """Published branches and tags of releases with a history since the first public release. A local branch does not
        count: nobody could read it, and the result must be the same in every clone."""
        out = []
        for ref in self.git("for-each-ref", "--format=%(refname)", "refs/remotes/origin/release", "refs/tags/memory-*").split():
            try:
                self.chain(ref)
            except Problem:
                continue  # for example the branch that prepared the first public release
            out.append(ref)
        return out

    def versions(self, ref):
        """fact id -> [row], oldest first, along the first parents of `ref`. A row is a change of FIELDS or of presence.
        `closed`: from this version on the fact was at some time closed to outside use or not public."""
        out, old, before = {}, {}, None
        for sha, when in self.chain(ref):
            tree = self.tree(sha)
            if tree == before:
                continue
            before, new = tree, self.snapshot(sha)
            for i in old.keys() | new.keys():
                a, b = old.get(i), new.get(i)
                shut = b is None or b[0].get("external") not in ("ok", "caveat")
                if shut:
                    for earlier in out.get(i, []):
                        earlier["closed"] = True
                if b is None:
                    row = {"state": "absent", "changed": []}
                else:
                    changed = [k for k in FIELDS if a and digest(a[0].get(k)) != digest(b[0].get(k))]
                    if a and not changed:
                        continue
                    row = {"revision": b[1], "path": b[2], "line": b[3], "state": "present", "changed": changed, "fact": b[0]}
                out.setdefault(i, []).append({"id": i, "recorded": when, "commit": sha, "closed": shut, **row})
            old = new
        return out


def key(row):
    """Identity of a wording: the fields that make a version, not the check date and other metadata."""
    fact = row.get("fact")
    return None if fact is None else digest([fact.get(k) for k in FIELDS])


def history(repo, ref):
    """Versions on `ref`, with an earlier time where a release already carried the same wording."""
    main = repo.versions(ref)
    for other in repo.releases():
        for i, rows in repo.versions(other).items():
            for n, row in enumerate(main.get(i, [])):
                if row["state"] == "absent":
                    continue  # `ref` still held the fact, whatever a release did
                floor = main[i][n - 1]["recorded"] if n else ""
                for cand in rows:
                    if key(cand) == key(row) and floor < cand["recorded"] < row["recorded"]:
                        row.update({k: cand[k] for k in ("recorded", "commit", "revision", "path", "line") if k in cand})
    return main


def export(repo, ref):
    """Rows for the file of a release: facts public at `ref` only, without texts."""
    now = repo.snapshot(ref)
    order = ("id", "revision", "recorded", "commit", "path", "line", "state", "changed")
    rows = [r for i, group in history(repo, ref).items() if i in now for r in group]
    return [{k: r[k] for k in order if k in r} for r in sorted(rows, key=lambda r: (r["id"], r["recorded"]))]


def default_ref(repo):
    return "origin/main" if repo.has("origin/main") else "HEAD"


def main(argv):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--ref")
    p.add_argument("--out", type=Path)
    a = p.parse_args(argv)
    try:
        with Repo() as repo:
            rows = export(repo, a.ref or default_ref(repo))
    except Problem as exc:
        print(f"fact_versions: {exc}", file=sys.stderr)
        return 2
    text = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    if a.out:
        a.out.write_text(text, encoding="utf-8")
        print(f"fact_versions: {len(rows)} versions of {len({r['id'] for r in rows})} facts -> {a.out}")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
