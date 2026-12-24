#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""The reader test blocks a release and nothing else (ADR-0019 D7). Called by check.py --schema.

  python3 tools/release_gate.py                                  # results of the releases in changelog.yaml
  python3 tools/release_gate.py --into release/V --base COMMIT   # the same as a PR into that branch, before pushing
  python3 tools/release_gate.py --head COMMIT --version V        # before publishing: the checked-out COMMIT is the tested candidate plus result

A result is brain/eval/<version>.yaml: version, candidate (commit), question_set (sha256), models, counts, verdict
(passed | failed), roles, and for an urgent correction `exception: {approved_by: owner, reason, scope: corrections}`.
In a pull request the base is the first parent of the merge commit CI checks out. CI does not see a direct push to a
release branch or a merge of an older PR after the result: --head closes that gap, tools/release.py has to call it.
"""
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fact_versions as fv  # noqa: E402
import release_diff  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
EVAL = "brain/eval"
REQUIRED = {"version", "candidate", "question_set", "models", "counts", "verdict", "roles"}
MODELS = {"readers", "grader", "second_grader"}
# The sentence "the reader test did not pass" is generated from the result, so with an exception these files change with it.
NOTICE = ("docs/data/feed.json", "views/corrections.md", "views/ru/corrections.md")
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
    if not (isinstance(doc["models"], dict) and {"readers", "grader"} <= set(doc["models"]) and set(doc["models"]) <= MODELS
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
    return {p.stem: release_diff.read(p) for p in sorted((Path(root) / EVAL).glob("*.yaml"))}


def check_results(root, into=None):
    """Every release of changelog.yaml has a valid result. `into`: version whose release branch the PR goes to."""
    docs, lists, versions = results(root), release_diff.load(root), release_diff.released(root)
    out = [f"{EVAL}/{v}.yaml: no such release in changelog.yaml" for v in docs if v not in versions]
    for v in versions:
        if v in docs:
            scope = lists[v].get("scope", "full") if isinstance(lists.get(v), dict) else "full"
            out += [f"{EVAL}/{v}.yaml: {m}" for m in result_errors(v, docs[v], scope)]
        elif v not in (release_diff.FIRST_RELEASE, into):
            out.append(f"changelog.yaml: release {v} has no reader test result {EVAL}/{v}.yaml")
    return out


def check_pull(root, into, base, changed):
    """Rules of a PR into release/<into>. `changed`: [(status, path)] against `base`."""
    path = f"{EVAL}/{into}.yaml"
    status = dict((p, s) for s, p in changed).get(path)
    if not (Path(root) / path).exists():
        return []  # the candidate, or a removed result: a new test is needed anyway
    doc = results(root).get(into)
    if not isinstance(doc, dict):
        return [f"{path} does not parse"]
    if status is None:
        return [f"{path} already exists: an edit after the test needs a new test (remove the result in this PR)"]
    out = []
    if status != "A":
        out.append(f"{path}: a result is never edited; remove it in one PR and add the result of a new test in another")
    out += extra_files(doc, path, changed, f"a PR that adds {path}")
    if doc.get("candidate") != base:
        out.append(f"{path}: candidate must be the base commit of the PR, {base}")
    return out


def extra_files(doc, path, changed, what):
    allowed = {path, *(NOTICE if doc.get("exception") else ())}
    extra = sorted(p for _, p in changed if p not in allowed)
    return [f"{what} changes nothing else, found {len(extra)}: {', '.join(extra[:5])}"] if extra else []


def notice_errors(root):
    """Generated files of an exception say exactly what the tool writes."""
    want = release_diff.data_files(root)["docs/data/feed.json"]
    path = Path(root) / "docs/data/feed.json"
    return [] if path.exists() and path.read_text(encoding="utf-8") == want else ["docs/data/feed.json is out of date: run tools/build_public.py"]


def built_errors(root):
    r = subprocess.run([sys.executable, "tools/build_public.py", "--check"], cwd=root, capture_output=True, text=True)
    return [] if r.returncode == 0 else ["generated files are out of date: run tools/build_public.py"]


def check_head(root, version, head, built=built_errors):
    """The commit to publish is checked out, has a valid result and is the tested candidate plus that result, nothing else."""
    path = f"{EVAL}/{version}.yaml"
    sha = (git(root, "rev-parse", "--verify", "--quiet", "--end-of-options", head + "^{commit}") or "").strip()
    if not sha or sha != (git(root, "rev-parse", "HEAD") or "").strip() or git(root, "status", "--porcelain") != "":
        return [f"check out {head} in a clean working tree first"]
    if not (Path(root) / path).exists():
        return [f"{path} is missing at {head}"]
    errs = check_results(root) + release_diff.check(root)[0]
    if errs:
        return errs  # from here on the result is well-formed and its candidate is a full commit
    doc = results(root)[version]
    fetch(root, doc["candidate"])
    changed = diff(root, doc["candidate"], sha)
    if changed is None:
        return [f"{path}: candidate {doc['candidate']} is not a commit of this repository"]
    errs = [] if ("A", path) in changed else [f"{path} is part of the candidate"]
    errs += extra_files(doc, path, changed, "the commit after the test") + check_list(root, version)
    return errs + (built(root) if doc.get("exception") else [])


def check_origin(root, version):
    """On the way into main: the candidate exists and holds this list of changes, or the list before --redact."""
    path, doc = f"{release_diff.CHANGES}/{version}.yaml", results(root).get(version)
    sha = str(doc.get("candidate")) if isinstance(doc, dict) else ""
    if not re.fullmatch("[0-9a-f]{40}", sha):
        return []  # reported by result_errors
    tested = blob(root, sha, path)
    if tested is None:
        return [f"{EVAL}/{version}.yaml: candidate {sha} is not available or has no {path}; push release/{version} first"]
    try:
        tested = release_diff.plain(yaml.safe_load(tested))
    except yaml.YAMLError:
        tested = None
    mine = release_diff.load(root).get(version)
    if release_diff.document_errors(version, tested, True) or release_diff.document_errors(version, mine, True):
        return [f"{path} is not valid here or at the tested candidate {sha}"]
    errs = release_diff.only_redacted(tested, mine, release_diff.tree_facts(root), release_diff.load_aliases(root))
    return [f"{path} differs from the tested candidate {sha}: {e}" for e in errs]


def fetch(root, sha):
    """Make one commit readable in a shallow CI checkout."""
    if git(root, "cat-file", "-e", sha + "^{tree}") is None:
        git(root, "fetch", "--quiet", "--no-tags", "--depth=1", "origin", sha)


def blob(root, sha, path):
    fetch(root, sha)
    return git(root, "show", f"{sha}:{path}")


def git(root, *args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def diff(root, base, head="HEAD"):
    raw = git(root, "diff", "--name-status", "--no-renames", "-z", base, head, "--")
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
    if m or (target and results(root)):  # an ordinary PR has nothing to compare while no result exists
        head = (git(root, "cat-file", "-p", "HEAD") or "").split("\n\n")[0]
        parents = re.findall(r"^parent ([0-9a-f]{40})$", head, re.M)
        if len(parents) != 2:
            return out + ["the checkout is not the merge commit of the PR, so its base is unknown; rerun the job"]
        base = parents[0]
        fetch(root, base)
        changed = diff(root, base)
        if changed is None:
            return out + [f"could not read the base commit {base}; rerun the job"]
        if m:
            out += check_pull(root, m.group(1), base, changed) + check_list(root, m.group(1))
        else:
            for _, path in changed:
                if path.startswith(EVAL + "/") and (Path(root) / path).exists():
                    out += check_origin(root, Path(path).stem)
    return out


def check_list(root, version):
    """On a release branch the list of changes is complete, and a release of corrections holds nothing else."""
    doc = release_diff.load(root).get(version)
    if not isinstance(doc, dict) or not re.fullmatch("[0-9a-f]{40}", str(doc.get("from"))):
        return [] if version not in release_diff.released(root) else [f"{release_diff.CHANGES}/{version}.yaml: missing or without `from`"]
    fetch(root, doc["from"])
    try:
        with fv.Repo(root) as repo:
            errs = release_diff.verify(repo, root, version)
    except fv.Problem as exc:
        errs = [str(exc)]
    if release_diff.exception(root, version):
        errs += notice_errors(root)
    return [f"{release_diff.CHANGES}/{version}.yaml: {e}" for e in errs]


def main(argv):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--into")
    p.add_argument("--base")
    p.add_argument("--head")
    p.add_argument("--version")
    a = p.parse_args(argv)
    if a.head or a.version:
        if not (a.head and a.version):
            p.error("--head COMMIT and --version V")
        errs = check_head(ROOT, a.version, a.head)
    elif a.into or a.base:
        m, base = RELEASE.fullmatch(a.into or ""), (git(ROOT, "rev-parse", "--verify", f"{a.base}^{{commit}}") or "").strip()
        if not (m and base):
            p.error("--into release/YYYY.MM.N and --base COMMIT")
        errs = check_results(ROOT, m.group(1)) + check_pull(ROOT, m.group(1), base, diff(ROOT, base)) + check_list(ROOT, m.group(1))
    else:
        errs = check(ROOT)
    for e in errs:
        print("ERROR", e)
    print(f"release_gate: {len(errs)} errors")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
