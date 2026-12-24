#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""The reader test blocks a release and nothing else (ADR-0019 D7). Called by check.py --schema.

  python3 tools/release_gate.py                                  # results of the releases in changelog.yaml
  python3 tools/release_gate.py --into release/V --base COMMIT   # the same as a PR into that branch, before pushing

A result is brain/eval/<version>.yaml: version, candidate (commit), question_set (sha256), models, counts, verdict
(passed | failed), roles, and for an urgent correction `exception: {approved_by: owner, reason, scope: corrections}`.
In a pull request the base is the first parent of the merge commit CI checks out.
"""
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import release_diff  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
EVAL = "brain/eval"
REQUIRED = {"version", "candidate", "question_set", "models", "counts", "verdict", "roles"}
MODELS = {"readers", "grader", "second_grader"}
RELEASE = re.compile(r"release/([0-9]{4}\.[0-9]{2}\.[1-9][0-9]*)")


def text(value):
    return isinstance(value, str) and bool(value.strip())


def numbers(value):
    """A non-empty tree of names with whole numbers at its leaves: no text can hide in the counts."""
    if isinstance(value, dict):
        return bool(value) and all(isinstance(k, str) and re.fullmatch(r"[a-z0-9_]+", k) and numbers(v) for k, v in value.items())
    return type(value) is int and value >= 0


def result_errors(version, doc, scope):
    """`scope`: scope of the list of changes of this version."""
    if not isinstance(doc, dict) or not REQUIRED <= set(doc) or set(doc) - REQUIRED - {"exception"}:
        return ["fields: " + ", ".join(sorted(REQUIRED)) + " and, if approved, exception"]
    out = []
    if doc["version"] != version:
        out.append("version differs from the file name")
    if not re.fullmatch("[0-9a-f]{40}", str(doc["candidate"])):
        out.append("candidate must be a full commit")
    if not re.fullmatch("[0-9a-f]{64}", str(doc["question_set"])):
        out.append("question_set must be a sha256")
    if not (isinstance(doc["models"], dict) and {"readers", "grader"} <= set(doc["models"]) <= MODELS
            and all(map(text, doc["models"].values()))):
        out.append("models: readers, grader and, if used, second_grader")
    if not (isinstance(doc["roles"], dict) and doc["roles"] and all(map(text, doc["roles"].values()))):
        out.append("roles")
    if not (isinstance(doc["counts"], dict) and numbers(doc["counts"])):
        out.append("counts must be whole numbers")
    if doc["verdict"] not in ("passed", "failed"):
        out.append("verdict must be passed or failed")
    ex = doc.get("exception")
    if "exception" in doc:
        if not (isinstance(ex, dict) and set(ex) == {"approved_by", "reason", "scope"} and ex["approved_by"] == "owner" and text(ex["reason"])):
            out.append("exception: approved_by: owner, reason, scope")
        elif ex["scope"] != "corrections" or scope != "corrections":
            out.append("an exception is accepted only for a release of corrections")
        if doc["verdict"] != "failed":
            out.append("an exception belongs to a failed test")
    elif doc["verdict"] == "failed":
        out.append("the reader test failed: no release without an exception approved by the owner")
    return out


def results(root):
    return {p.stem: yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted((Path(root) / EVAL).glob("*.yaml"))}


def check_results(root, into=None):
    """Every release of changelog.yaml has a valid result. `into`: version whose release branch the PR goes to."""
    docs, lists, versions = results(root), release_diff.load(root), release_diff.released(root)
    out = [f"{EVAL}/{v}.yaml: no such release in changelog.yaml" for v in docs if v not in versions]
    for v in versions:
        if v in docs:
            scope = (lists.get(v) or {}).get("scope", "full")
            out += [f"{EVAL}/{v}.yaml: {m}" for m in result_errors(v, docs[v], scope)]
        elif v not in (release_diff.FIRST_RELEASE, into):
            out.append(f"changelog.yaml: release {v} has no reader test result {EVAL}/{v}.yaml")
    return out


def check_pull(root, into, base, changed):
    """Rules of a PR into release/<into>. `changed`: [(status, path)] against `base`."""
    path = f"{EVAL}/{into}.yaml"
    status = dict((p, s) for s, p in changed).get(path)
    doc = results(root).get(into)
    if doc is None:
        return []  # the candidate, or a removed result: a new test is needed anyway
    if status is None:
        return [f"{path} already exists: an edit after the test needs a new test (remove the result in this PR)"]
    out = []
    if len(changed) != 1:
        out.append(f"a PR that adds {path} changes nothing else, found {len(changed)} files")
    if (doc or {}).get("candidate") != base:
        out.append(f"{path}: candidate must be the base commit of the PR, {base}")
    return out


def git(root, *args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def diff(root, base):
    raw = git(root, "diff", "--name-status", "--no-renames", "-z", base, "HEAD")
    if raw is None:
        return None
    parts = raw.split("\0")[:-1]
    return list(zip(parts[::2], parts[1::2]))


def check(root=ROOT, env=None):
    env = os.environ if env is None else env
    target = env.get("GITHUB_BASE_REF") or ""
    m = RELEASE.fullmatch(target)
    if target.startswith("release/") and not m:
        return [f"branch {target}: expected release/YYYY.MM.N"]
    out = check_results(root, m and m.group(1))
    if m:
        head = (git(root, "cat-file", "-p", "HEAD") or "").split("\n\n")[0]
        parents = re.findall(r"^parent ([0-9a-f]{40})$", head, re.M)
        if len(parents) != 2:
            return out + ["the checkout is not the merge commit of the PR, so its base is unknown; rerun the job"]
        base = parents[0]
        if git(root, "cat-file", "-e", base + "^{tree}") is None:
            git(root, "fetch", "--quiet", "--no-tags", "--depth=1", "origin", base)
        changed = diff(root, base)
        out += [f"could not read the base commit {base}; rerun the job"] if changed is None else check_pull(root, m.group(1), base, changed)
    return out


def main(argv):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--into")
    p.add_argument("--base")
    a = p.parse_args(argv)
    if a.into or a.base:
        m, base = RELEASE.fullmatch(a.into or ""), (git(ROOT, "rev-parse", "--verify", f"{a.base}^{{commit}}") or "").strip()
        if not (m and base):
            p.error("--into release/YYYY.MM.N and --base COMMIT")
        errs = check_results(ROOT, m.group(1)) + check_pull(ROOT, m.group(1), base, diff(ROOT, base))
    else:
        errs = check(ROOT)
    for e in errs:
        print("ERROR", e)
    print(f"release_gate: {len(errs)} errors")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
