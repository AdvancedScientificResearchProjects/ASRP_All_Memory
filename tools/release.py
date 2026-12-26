#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""release — prepare a verifiable release of the memory, and check a published one (ADR-0020 D6–D10).

    python3 tools/release.py prepare VERSION --out DIR   # from the head of the branch release/VERSION on GitHub
    python3 tools/release.py draft VERSION --out DIR     # build the files again, compare with DIR, upload a DRAFT release
    python3 tools/release.py verify VERSION              # check the published release like an outsider

`prepare` works in a clean copy and refuses if check.py, the generated files, the reader test, the list of changes or the
visibility check (with the closed module at hand) does not pass. Only then it writes to DIR: SHA256SUMS, RELEASE.json,
fact-versions.jsonl (attached to the release), NOTES.md (public text of the release) and OWNER-SUMMARY.md (for the owner only,
never uploaded). `draft` never uploads a file from DIR: it uploads its own fresh build, if that equals what the owner read.
Nothing here publishes: the owner presses "Publish" on GitHub. Files cannot be added after that.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
REPO = "AdvancedScientificResearchProjects/ASRP_All_Memory"
GH = f"https://github.com/{REPO}"
VERSION = re.compile(r"\d{4}\.\d{2}\.[1-9]\d*")
ATTACHED = ("SHA256SUMS", "RELEASE.json", "fact-versions.jsonl")
UPLOADED = (*ATTACHED, "NOTES.md")
NOTES_LIMIT = 120_000  # characters of the list in NOTES.md; GitHub accepts 125,000 for the whole text of a release
FIRST_COMMIT = {"2026.12": "a032b19a7af5fde62f09e7c7c6559fc18f974ac3"}  # published before releases had tags
# generated files that carry the sentence "the reader test did not pass": they change together with a result that has an exception
NOTICE = ("docs/data/feed.json", "views/corrections.md", "views/ru/corrections.md")
LOUD = ("refuted", "value_fixed", "weakened")  # the owner reads these in full


class Refused(Exception):
    pass


def run(cmd, cwd=None):
    r = subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        raise Refused(f"{' '.join(str(c) for c in cmd[:4])}…: exit {r.returncode}\n{(r.stdout + r.stderr).strip()[-1500:]}")
    return r.stdout


def git(*a, cwd=ROOT):
    return run(["git", *a], cwd)


def tag_of(version):
    return f"memory-{version}"


# ---- list of hashes --------------------------------------------------------------------------------------------------

def tracked(repo, commit):
    """[(path, blob id)] of every tracked file. Submodules (mode 160000) are fixed by the commit hash and have no file here."""
    out = []
    for row in git("ls-tree", "-r", "-z", commit, cwd=repo).split("\0"):
        if row:
            meta, path = row.split("\t", 1)
            mode, _, blob = meta.split()
            if mode == "160000":
                continue
            if mode not in ("100644", "100755"):
                raise Refused(f"{path}: mode {mode} (a link cannot be checked by its content)")
            if "\n" in path or "\\" in path:
                raise Refused(f"{path!r}: this file name breaks the format of shasum")
            out.append((path, blob))
    return out


def blob_hashes(repo, files):
    """SHA-256 of the committed bytes of each file, through one `git cat-file --batch`."""
    p = subprocess.run(["git", "cat-file", "--batch"], cwd=repo, input="".join(b + "\n" for _, b in files).encode(), capture_output=True)
    data, at, out = p.stdout, 0, {}
    for path, blob in files:
        end = data.index(b"\n", at)
        got, kind, size = data[at:end].split()
        if got.decode() != blob or kind != b"blob":
            raise Refused(f"{path}: cannot read {blob}")
        body = data[end + 1:end + 1 + int(size)]
        out[path] = hashlib.sha256(body).hexdigest()
        at = end + 2 + int(size)
    return out


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sums_text(hashes):
    return "".join(f"{h}  {p}\n" for p, h in sorted(hashes.items()))


def parse_sums(text):
    out = {}
    for n, line in enumerate(text.splitlines(), 1):
        m = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not m or m.group(2) in out:
            raise Refused(f"SHA256SUMS:{n}: malformed or repeated line")
        out[m.group(2)] = m.group(1)
    return out


# ---- checks before a draft -------------------------------------------------------------------------------------------

def load(p):
    return yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else None


def check_result(tree, repo, version, commit):
    """The reader test belongs to this very commit: candidate + the result file, nothing else (ADR-0019 D7)."""
    path = f"brain/eval/{version}.yaml"
    doc = load(tree / path)
    if not doc:
        raise Refused(f"{path} is missing: no reader test result for this candidate")
    cand = str(doc.get("candidate"))
    if not re.fullmatch("[0-9a-f]{40}", cand):
        raise Refused(f"{path}: candidate is not a full commit")
    if subprocess.run(["git", "merge-base", "--is-ancestor", cand, commit], cwd=repo, capture_output=True).returncode:
        raise Refused(f"{path}: the tested commit {cand[:12]} is not part of this release")
    changed = [p for p in git("diff", "--name-only", "--no-renames", "-z", cand, commit, cwd=repo).split("\0") if p]
    extra = [p for p in changed if p != path and not (doc.get("exception") and p in NOTICE)]
    if extra or path not in changed:
        raise Refused(f"files changed after the reader test: {extra[:5] or 'none, but the result is not new'}")
    if doc.get("verdict") != "passed" and not doc.get("exception"):
        raise Refused("the reader test failed and there is no exception approved by the owner")
    return doc


def check_version(tree, version):
    """changelog.yaml and CITATION.cff name this release. -> the version before it."""
    log = [str(r.get("version")) for r in load(tree / "changelog.yaml") or []]
    cited = str((load(tree / "CITATION.cff") or {}).get("version"))
    if (log[:1], cited) != ([version], version):
        raise Refused(f"changelog.yaml names {log[:1]}, CITATION.cff names {cited}, expected {version}")
    if len(log) < 2:
        raise Refused("changelog.yaml names no previous release")
    return log[1]


def check_newest(tags, prev):
    """No release was made after the one that changelog.yaml names as the previous one."""
    key = lambda t: [int(n) for n in re.findall(r"\d+", t)]
    newest = max((t for t in tags if VERSION.fullmatch(t.removeprefix("memory-"))), key=key, default=None)
    if newest and newest != tag_of(prev):
        raise Refused(f"the newest release is {newest}, changelog.yaml names {prev} as the previous one")


def check_start(doc, prev, tag_commit):
    """The list of changes starts at the previous release, not somewhere later: nothing can be left out of it. `tag_commit`: of its tag."""
    start = tag_commit or FIRST_COMMIT.get(prev)
    if not start:
        raise Refused(f"the previous release {prev} has no tag {tag_of(prev)}. If it was withdrawn (ADR-0020 D9), changelog.yaml must not name it")
    if (str((doc or {}).get("previous")), str((doc or {}).get("from"))) != (prev, start):
        raise Refused(f"the list of changes must start at release {prev}, commit {start[:12]}; it names {(doc or {}).get('previous')}, {str((doc or {}).get('from'))[:12]}")
    return {"version": prev, "tag": tag_of(prev) if tag_commit else None, "commit": start}


def closed_module(repo, tree, commit):
    """Check out the closed module, at the commit the release points to, into the clean copy."""
    src = Path(repo) / "private"
    if not (src / ".git").exists():
        raise Refused("the closed module private/ is not checked out: without it the search for closed references (V7) is incomplete")
    pin = git("rev-parse", f"{commit}:private", cwd=tree).strip()
    shutil.rmtree(tree / "private", ignore_errors=True)
    git("clone", "-q", "--shared", "--no-checkout", src, tree / "private")
    git("checkout", "-q", "--detach", pin, cwd=tree / "private")
    if not (tree / "private/brain/closed-sources.yaml").exists():
        raise Refused("the closed module at this commit has no list of closed sources (V7)")


def gone_ids(repo, tree, since):
    """Public fact ids of the previous release that are not in this one. For the owner's eyes only (ADR-0019 D5)."""
    def ids(docs):
        return {f["id"] for d in docs for f in (d or {}).get("facts") or [] if f.get("visibility", d.get("visibility")) == "public"}
    names = [p for p in git("ls-tree", "--name-only", since, "brain/facts/", cwd=repo).split("\n") if p.endswith(".yaml")]
    old = ids(yaml.load(git("show", f"{since}:{p}", cwd=repo), getattr(yaml, "CSafeLoader", yaml.SafeLoader)) for p in names)
    new = ids(yaml.load(p.read_text(encoding="utf-8"), getattr(yaml, "CSafeLoader", yaml.SafeLoader)) for p in sorted((tree / "brain/facts").glob("*.yaml")))
    return sorted(old - new)


# ---- texts -----------------------------------------------------------------------------------------------------------

def release_json(version, commit, tree_hash, previous, result, sources):
    return {"format": "asrp.memory/release-1", "version": version, "tag": tag_of(version), "commit": commit, "tree": tree_hash, "previous": previous,
            "reader_test": {k: result[k] for k in ("candidate", "question_set", "verdict", "counts")} | {"exception": bool(result.get("exception"))},
            "visibility_check": {"errors": 0, "closed_module_present": True, "not_run": ["V5"]}, "sources": sources}


def source_states(tree):
    out = {}
    for r in load(tree / "brain/source-archive.yaml") or []:
        out[r["state"]] = out.get(r["state"], 0) + 1
    return dict(sorted(out.items()))


def entries(doc, cls):
    return [e for e in (doc or {}).get("entries") or [] if e.get("class") == cls]


def shorten(lines, limit=NOTES_LIMIT):
    """GitHub refuses a longer text. Only the last `Weakened` lines may go, and the text says how many; refuted and corrected facts always stay."""
    weak = [n for n, line in enumerate(lines) if line.startswith("- Weakened: ")]
    kept, size = len(weak), sum(len(line) + 1 for line in lines)
    while size > limit and kept:
        kept -= 1
        size -= len(lines[weak[kept]]) + 1
    if size > limit:
        raise Refused("the refuted and corrected entries alone are longer than the text GitHub accepts: shorten() needs a decision")
    if kept == len(weak):
        return lines
    gone = set(weak[kept:])
    note = f"- Not shown here for length: {len(gone)} more weakened entries. The list of all changes below has every one of them."
    return [note if n == weak[kept] else line for n, line in enumerate(lines) if n == weak[kept] or n not in gone]


def notes(version, commit, tree):
    """The public text of the release: the item of the feed (ADR-0019 D5), cut to the length GitHub accepts."""
    path = tree / "docs/data/feed.json"
    feed = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"items": []}
    item = next((i for i in feed["items"] if i["id"] == f"asrp-memory:{version}"), None)
    if not item or not (tree / f"docs/data/changes/{version}.json").exists():
        raise Refused(f"docs/data has no feed item or list of changes for {version}: run tools/build_public.py")
    text = "\n".join(shorten(["- " + re.sub(r"([\\`*_\[\]<>|~@#])", r"\\\1", line) for line in item["content_text"].splitlines()]))
    here = f"{GH}/blob/{tag_of(version)}"
    return "\n".join([f"ASRP memory {version}: public facts with source and status.", "", text, "",
                      f"All changes: [docs/data/changes/{version}.json]({here}/docs/data/changes/{version}.json)",
                      f"How to check these files: [docs/VERIFY.md]({here}/docs/VERIFY.md)", "",
                      "A verified file is unchanged since the release. That does not mean that its content is true.", "", f"Commit: `{commit}`"]) + "\n"


def owner_summary(version, commit, doc, result, gone, tree):
    ru = {"refuted": "Опровергнуто", "value_fixed": "Исправлено значение", "weakened": "Ослаблено"}
    lines = [f"# Выпуск {version}: сводка для владельца", "", f"Коммит `{commit}`. Этот файл не публикуется.", "",
             f"- Тест читателей: **{'пройден' if result['verdict'] == 'passed' else 'НЕ пройден'}** · {json.dumps(result['counts'], ensure_ascii=False)}"]
    if result.get("exception"):
        lines.append(f"- **Исключение:** {result['exception'].get('reason')}")
    for cls in LOUD:
        es = entries(doc, cls)
        lines += ["", f"## {ru[cls]}: {len(es)}"] + [f"- `{e['id']}`: {e.get('new_ru') or e.get('new_en')}" + (f" (чужая работа: {e['others'].get('word')})" if e.get("others") else "")
                                                     for e in es]
    lines += ["", f"## Факты, которых больше нет в публичной памяти: {len(gone)}"] + [f"- `{i}`" for i in gone]
    dead = [r for r in load(tree / "brain/source-archive.yaml") or [] if r["state"].startswith("gone")]
    lines += ["", f"## Источники, которые больше не открываются: {len(dead)}"] + [f"- {r['url']} ({r['state']})" for r in dead]
    lines += ["", "Публикация: GitHub → Releases → черновик → Publish release. После этого файлы и тег изменить нельзя."]
    return "\n".join(lines) + "\n"


# ---- commands --------------------------------------------------------------------------------------------------------

def clean_copy(repo, d):
    """A clone that holds only what is on GitHub: no local branch, tag or edit of `repo` can get in."""
    tree = Path(d) / "tree"
    url = git("remote", "get-url", "origin", cwd=repo).strip()
    git("clone", "-q", "--shared", "--no-checkout", repo, tree, cwd=d)
    git("checkout", "-q", "--detach", cwd=tree)
    for name in git("for-each-ref", "--format=%(refname)", cwd=tree).split():
        git("update-ref", "--no-deref", "-d", name, cwd=tree)
    git("remote", "set-url", "origin", url, cwd=tree)
    git("fetch", "-q", "--no-tags", "origin", "+refs/heads/*:refs/remotes/origin/*", "+refs/tags/memory-*:refs/tags/memory-*", cwd=tree)
    return tree


def check_origin(repo):
    url = git("remote", "get-url", "origin", cwd=repo).strip()
    if not re.fullmatch(r"(https://github\.com/|git@github\.com:|ssh://git@github\.com/)" + re.escape(REPO) + r"(\.git)?/?", url):
        raise Refused(f"origin of this clone is not {REPO} on GitHub")


def commit_of(tree, ref):
    r = subprocess.run(["git", "rev-parse", "--verify", "--quiet", ref + "^{commit}"], cwd=tree, capture_output=True, text=True)
    return r.stdout.strip() or None


def build(version, out, repo):
    """Every check, then every file, into the empty folder `out`."""
    with tempfile.TemporaryDirectory() as d:
        tree = clean_copy(repo, d)
        commit = commit_of(tree, f"refs/remotes/origin/release/{version}")
        if not commit:
            raise Refused(f"there is no branch release/{version} on GitHub")
        if commit_of(tree, f"refs/tags/{tag_of(version)}"):
            raise Refused(f"tag {tag_of(version)} exists already")
        git("checkout", "-q", "--detach", commit, cwd=tree)
        prev = check_version(tree, version)
        check_newest(git("tag", "--list", "memory-*", cwd=tree).split(), prev)
        result = check_result(tree, tree, version, commit)
        doc = load(tree / f"brain/changes/{version}.yaml")
        previous = check_start(doc, prev, commit_of(tree, f"refs/tags/{tag_of(prev)}"))
        py = sys.executable
        run([py, "tools/release_gate.py", "--head", commit, "--version", version], tree)  # needs a clean tree: before the closed module
        closed_module(repo, tree, commit)
        for cmd in (["tools/release_diff.py", "--verify", version], ["tools/check_visibility.py", "--enforce"],
                    ["tools/check.py", "--schema"], ["tools/build_public.py", "--check"]):
            run([py, *cmd], tree)
        run([py, "tools/fact_versions.py", "--ref", commit, "--out", out / "fact-versions.jsonl"], tree)
        meta = release_json(version, commit, git("rev-parse", commit + "^{tree}", cwd=tree).strip(), previous, result, source_states(tree))
        (out / "RELEASE.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        hashes = blob_hashes(tree, tracked(tree, commit))
        for n in ATTACHED[1:]:
            if n in hashes:
                raise Refused(f"{n} is also a tracked file: the list of hashes would name it twice")
            hashes[n] = file_hash(out / n)
        (out / "SHA256SUMS").write_text(sums_text(hashes), encoding="utf-8")
        (out / "NOTES.md").write_text(notes(version, commit, tree), encoding="utf-8")
        run([py, "tools/check_visibility.py", "--files", *(out / n for n in UPLOADED)], tree)
        (out / "OWNER-SUMMARY.md").write_text(owner_summary(version, commit, doc, result, gone_ids(tree, tree, doc["from"]), tree), encoding="utf-8")
    return meta


def prepare(version, out, repo=ROOT):
    out = Path(out).resolve()
    if not VERSION.fullmatch(version):
        raise Refused("version must be YYYY.MM.N")
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise Refused(f"{out} is not an empty folder")
    with tempfile.TemporaryDirectory() as d:  # nothing is written to `out` unless every check passed
        meta = build(version, Path(d), repo)
        out.mkdir(parents=True, exist_ok=True)
        for n in (*UPLOADED, "OWNER-SUMMARY.md"):
            shutil.copyfile(Path(d) / n, out / n)
    return meta


def differs(fresh, read):
    return [n for n in (*UPLOADED, "OWNER-SUMMARY.md") if not (Path(read) / n).is_file() or file_hash(Path(fresh) / n) != file_hash(Path(read) / n)]


def draft(version, out, repo=ROOT):
    tag = tag_of(version)
    if not VERSION.fullmatch(version):
        raise Refused("version must be YYYY.MM.N")
    if subprocess.run(["gh", "release", "view", tag, "-R", REPO], capture_output=True).returncode == 0:
        raise Refused(f"a release or draft {tag} exists already")
    with tempfile.TemporaryDirectory() as d:
        fresh = Path(d)
        meta = build(version, fresh, repo)
        changed = differs(fresh, out)
        if changed:
            raise Refused(f"{', '.join(changed)} in {out} differs from a fresh build: prepare again, and let the owner read the new summary")
        print(run(["gh", "release", "create", tag, "-R", REPO, "--draft", "--target", meta["commit"], "--title", f"ASRP memory {version}",
                   "--notes-file", fresh / "NOTES.md", *(fresh / n for n in ATTACHED)]).strip())
    print("Draft only. The owner reads OWNER-SUMMARY.md and publishes.")


def compare(sums, hashes):
    """Differences between the list and the files that are really there."""
    return ([f"{p}: hash differs from the list" for p in sorted(sums.keys() & hashes.keys()) if sums[p] != hashes[p]]
            + [f"{p}: in the list, not in the release" for p in sorted(sums.keys() - hashes.keys())]
            + [f"{p}: in the release, not in the list" for p in sorted(hashes.keys() - sums.keys())])


def verify(version):
    tag, bad = tag_of(version), []
    view = json.loads(run(["gh", "release", "view", tag, "-R", REPO, "--json", "isDraft,isImmutable,assets,publishedAt"]))
    if view["isDraft"]:
        raise Refused("still a draft")
    if not view["isImmutable"]:
        bad.append("the release is not immutable")
    names = sorted(a["name"] for a in view["assets"])
    if names != sorted(ATTACHED):
        bad.append(f"attached files: {names}")
    if not {"SHA256SUMS", "RELEASE.json"} <= set(names):
        return bad
    with tempfile.TemporaryDirectory() as d:
        run(["gh", "release", "download", tag, "-R", REPO, "-D", d])
        for cmd in (["gh", "release", "verify", tag, "-R", REPO], *(["gh", "release", "verify-asset", tag, f"{d}/{n}", "-R", REPO] for n in names)):
            try:
                run(cmd)
            except Refused as e:
                bad.append(str(e))
        git("clone", "-q", "--depth", "1", "--branch", tag, f"{GH}.git", f"{d}/tree", cwd=d)
        head = git("rev-parse", "HEAD", cwd=f"{d}/tree").strip()
        if commit_of(f"{d}/tree", f"refs/tags/{tag}") != head:       # `clone --branch` prefers a branch of the same name
            bad.append(f"{tag} is also a branch, or the tag cannot be read: the files of the tag were not checked")
        meta, sums = json.loads(Path(d, "RELEASE.json").read_text()), parse_sums(Path(d, "SHA256SUMS").read_text())
        if (meta["commit"], meta["tag"], meta["version"]) != (head, tag, version):
            bad.append("RELEASE.json names another commit, tag or version")
        if meta.get("tree") != git("rev-parse", "HEAD^{tree}", cwd=f"{d}/tree").strip():
            bad.append("RELEASE.json names another tree")
        hashes = blob_hashes(f"{d}/tree", tracked(f"{d}/tree", head))
        attached = {n: file_hash(Path(d, n)) for n in names if n != "SHA256SUMS"}
        bad += [f"{n}: both a tracked file and an attached one, so the list cannot cover both" for n in sorted(hashes.keys() & attached.keys())]
        hashes |= attached
        bad += compare(sums, hashes)
    print(f"{tag}: commit {head}, published {view['publishedAt']}, {len(sums)} files in the list, {len(bad)} problems")
    return bad


def main(argv):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    s = p.add_subparsers(dest="cmd", required=True)
    for name in ("prepare", "draft", "verify"):
        q = s.add_parser(name)
        q.add_argument("version")
        if name != "verify":
            q.add_argument("--out", required=True)
    a = p.parse_args(argv)
    try:
        if a.cmd == "verify":
            bad = verify(a.version)
            for b in bad:
                print("  ERROR", b)
            return 1 if bad else 0
        check_origin(ROOT)
        if a.cmd == "draft":
            draft(a.version, a.out)
        else:
            meta = prepare(a.version, a.out)
            print(f"prepared {meta['tag']} at {meta['commit']} in {a.out}")
        return 0
    except Refused as e:
        print("REFUSED:", e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
