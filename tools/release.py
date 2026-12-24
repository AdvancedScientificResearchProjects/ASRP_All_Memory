#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""release — prepare a verifiable release of the memory, and check a published one (ADR-0020 D6–D10).

    python3 tools/release.py prepare VERSION --out DIR [--commit REF]   # REF: origin/release/VERSION by default
    python3 tools/release.py draft VERSION --out DIR                    # upload the prepared files as a DRAFT release
    python3 tools/release.py verify VERSION                             # check the published release like an outsider

`prepare` works in a clean copy of the commit and refuses if the reader test, the list of changes or the visibility check
(with the closed module at hand) does not pass. It writes to DIR: SHA256SUMS, RELEASE.json, fact-versions.jsonl (attached to
the release), NOTES.md (public text of the release) and OWNER-SUMMARY.md (for the owner only, never uploaded).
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
    if changed != [path]:
        raise Refused(f"files changed after the reader test: {[p for p in changed if p != path][:5] or 'none, but the result is not new'}")
    if doc.get("verdict") != "passed" and not doc.get("exception"):
        raise Refused("the reader test failed and there is no exception approved by the owner")
    return doc


def check_version(tree, version):
    """changelog.yaml and CITATION.cff name this release."""
    top = str((load(tree / "changelog.yaml") or [{}])[0].get("version"))
    cited = str((load(tree / "CITATION.cff") or {}).get("version"))
    if (top, cited) != (version, version):
        raise Refused(f"changelog.yaml names {top}, CITATION.cff names {cited}, expected {version}")


def closed_module(repo, tree, commit):
    """Check out the closed module, at the commit the release points to, into the clean copy."""
    src = Path(repo) / "private"
    if not (src / ".git").exists() or not (src / "brain/closed-sources.yaml").exists():
        raise Refused("the closed module private/ is not checked out: without it the search for closed references (V7) is incomplete")
    pin = git("rev-parse", f"{commit}:private", cwd=repo).strip()
    shutil.rmtree(tree / "private", ignore_errors=True)
    git("clone", "-q", "--shared", "--no-checkout", src, tree / "private")
    git("checkout", "-q", "--detach", pin, cwd=tree / "private")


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


def notes(version, commit, doc, result):
    """The public text of the release."""
    lines = [f"ASRP memory {version}: public facts with source and status.", ""]
    if result.get("exception"):
        lines += ["The reader test did not pass. Published because of an urgent correction.", ""]
    for cls, label in zip(LOUD, ("Refuted", "Value corrected", "Weakened")):
        lines += [f"- **{label}:** {e['new_en']} (`{e['id']}`)" for e in entries(doc, cls)]
    lines += ["", f"All changes: [{tag_of(version)}/docs/data/changes/{version}.json]({GH}/blob/{tag_of(version)}/docs/data/changes/{version}.json)",
              f"How to check these files: [docs/VERIFY.md]({GH}/blob/{tag_of(version)}/docs/VERIFY.md)", "",
              "A verified file is unchanged since the release. That does not mean that its content is true.", "", f"Commit: `{commit}`"]
    return "\n".join(lines) + "\n"


def owner_summary(version, commit, doc, result, gone, tree):
    ru = {"refuted": "Опровергнуто", "value_fixed": "Исправлено значение", "weakened": "Ослаблено"}
    lines = [f"# Выпуск {version}: сводка для владельца", "", f"Коммит `{commit}`. Этот файл не публикуется.", "",
             f"- Тест читателей: **{'пройден' if result['verdict'] == 'passed' else 'НЕ пройден'}** · {json.dumps(result['counts'], ensure_ascii=False)}"]
    if result.get("exception"):
        lines.append(f"- **Исключение:** {result['exception'].get('reason')}")
    for cls in LOUD:
        es = entries(doc, cls)
        lines += ["", f"## {ru[cls]}: {len(es)}"] + [f"- `{e['id']}`: {e.get('new_ru') or e['new_en']}" for e in es]
    lines += ["", f"## Факты, которых больше нет в публичной памяти: {len(gone)}"] + [f"- `{i}`" for i in gone]
    dead = [r for r in load(tree / "brain/source-archive.yaml") or [] if r["state"].startswith("gone")]
    lines += ["", f"## Источники, которые больше не открываются: {len(dead)}"] + [f"- {r['url']} ({r['state']})" for r in dead]
    lines += ["", "Публикация: GitHub → Releases → черновик → Publish release. После этого файлы и тег изменить нельзя."]
    return "\n".join(lines) + "\n"


# ---- commands --------------------------------------------------------------------------------------------------------

def previous_release(tree, repo, version, doc):
    prev = str(doc["previous"])
    r = subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"refs/tags/{tag_of(prev)}^{{commit}}"], cwd=repo, capture_output=True, text=True)
    return {"version": prev, "tag": tag_of(prev), "commit": r.stdout.strip()} if r.returncode == 0 else {"version": prev, "tag": None, "commit": doc["from"]}


def prepare(version, out, ref=None, repo=ROOT):
    if not VERSION.fullmatch(version):
        raise Refused("version must be YYYY.MM.N")
    commit = git("rev-parse", "--verify", (ref or f"origin/release/{version}") + "^{commit}", cwd=repo).strip()
    if not git("branch", "-r", "--contains", commit, cwd=repo).strip():
        raise Refused(f"commit {commit[:12]} is not pushed")
    out = Path(out).resolve()
    if out.exists() and any(out.iterdir()):
        raise Refused(f"{out} is not empty")
    with tempfile.TemporaryDirectory() as d:
        tree = Path(d) / "tree"
        git("clone", "-q", "--shared", "--no-checkout", repo, tree)
        git("checkout", "-q", "--detach", commit, cwd=tree)
        for ref_ in git("for-each-ref", "--format=%(refname) %(objectname)", "refs/remotes/origin", "refs/tags", cwd=repo).splitlines():
            name, obj = ref_.split()
            if not name.endswith("/HEAD"):
                git("update-ref", name, obj, cwd=tree)  # the history tools read release branches and tags
        check_version(tree, version)
        result = check_result(tree, tree, version, commit)
        closed_module(repo, tree, commit)
        py = sys.executable
        run([py, "tools/release_gate.py"], tree)
        run([py, "tools/release_diff.py", "--verify", version], tree)
        run([py, "tools/check_visibility.py", "--enforce"], tree)
        doc = load(tree / f"brain/changes/{version}.yaml")
        out.mkdir(parents=True, exist_ok=True)
        run([py, "tools/fact_versions.py", "--ref", commit, "--out", out / "fact-versions.jsonl"], tree)
        meta = release_json(version, commit, git("rev-parse", commit + "^{tree}", cwd=tree).strip(), previous_release(tree, repo, version, doc), result, source_states(tree))
        (out / "RELEASE.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        hashes = blob_hashes(tree, tracked(tree, commit))
        for n in ATTACHED[1:]:
            if n in hashes:
                raise Refused(f"{n} is also a tracked file: the list of hashes would name it twice")
            hashes[n] = file_hash(out / n)
        (out / "SHA256SUMS").write_text(sums_text(hashes), encoding="utf-8")
        (out / "NOTES.md").write_text(notes(version, commit, doc, result), encoding="utf-8")
        run([py, "tools/check_visibility.py", "--files", *(out / n for n in (*ATTACHED, "NOTES.md"))], tree)
        (out / "OWNER-SUMMARY.md").write_text(owner_summary(version, commit, doc, result, gone_ids(tree, tree, doc["from"]), tree), encoding="utf-8")
    return meta


def ready_to_upload(version, out):
    """The files in DIR are the ones `prepare` wrote, for this version."""
    out = Path(out)
    meta, sums = json.loads((out / "RELEASE.json").read_text()), parse_sums((out / "SHA256SUMS").read_text())
    if meta["version"] != version:
        raise Refused(f"{out} holds release {meta['version']}")
    for n in ATTACHED[1:]:
        if sums.get(n) != file_hash(out / n):
            raise Refused(f"{n} was changed after prepare")
    return meta


def draft(version, out):
    meta = ready_to_upload(version, out)
    tag = meta["tag"]
    if git("ls-remote", "origin", f"refs/tags/{tag}").strip():
        raise Refused(f"tag {tag} exists already")
    print(run(["gh", "release", "create", tag, "-R", REPO, "--draft", "--target", meta["commit"], "--title", f"ASRP memory {version}",
               "--notes-file", Path(out) / "NOTES.md", *(Path(out) / n for n in ATTACHED)]).strip())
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
    with tempfile.TemporaryDirectory() as d:
        run(["gh", "release", "download", tag, "-R", REPO, "-D", d])
        for cmd in (["gh", "release", "verify", tag, "-R", REPO], *(["gh", "release", "verify-asset", tag, f"{d}/{n}", "-R", REPO] for n in names)):
            try:
                run(cmd)
            except Refused as e:
                bad.append(str(e))
        git("clone", "-q", "--depth", "1", "--branch", tag, f"{GH}.git", f"{d}/tree", cwd=d)
        head = git("rev-parse", "HEAD", cwd=f"{d}/tree").strip()
        meta, sums = json.loads(Path(d, "RELEASE.json").read_text()), parse_sums(Path(d, "SHA256SUMS").read_text())
        if (meta["commit"], meta["tag"], meta["version"]) != (head, tag, version):
            bad.append("RELEASE.json names another commit, tag or version")
        hashes = blob_hashes(f"{d}/tree", tracked(f"{d}/tree", head)) | {n: file_hash(Path(d, n)) for n in names if n != "SHA256SUMS"}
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
        if name == "prepare":
            q.add_argument("--commit")
    a = p.parse_args(argv)
    try:
        if a.cmd == "verify":
            bad = verify(a.version)
            for b in bad:
                print("  ERROR", b)
            return 1 if bad else 0
        if a.cmd == "draft":
            draft(a.version, a.out)
        else:
            meta = prepare(a.version, a.out, a.commit)
            print(f"prepared {meta['tag']} at {meta['commit']} in {a.out}")
        return 0
    except Refused as e:
        print("REFUSED:", e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
