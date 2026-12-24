#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""source_copies — closed text copies of cited web pages, for the day a page is gone (ADR-0020 D2, owner decision 2026-12-24).

    python3 tools/source_copies.py --new [--dry-run]   # copy pages that are cited, open, allowed and have no current copy
    python3 tools/source_copies.py --prune [--dry-run] # delete copies of pages that no published record cites any more
    python3 tools/source_copies.py --delete URL        # removal on request: the copy goes, address, date and hash stay

The copies lie only in the closed repository ASRP_Source_Archive (ASRP members), as files of its release `copies`, never in its git
history, so one file can really be deleted. Nothing from there goes into this repository, a release or an answer to a reader.
A copy is the text of the page after redaction: no comments, images, scripts, forms, e-mail addresses, phone numbers or links.
No copy: DOIs and registries, sites on `no_fetch` and `open_only`, pages that robots rules or `noarchive` close, files such as PDF
(their text cannot be redacted here; the public record names a Wayback capture if there is one).
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archive_sources as A  # noqa: E402

REPO = "AdvancedScientificResearchProjects/ASRP_Source_Archive"
RELEASE = "copies"
INDEX = "index.jsonl"
REDACTION = "r1"  # version of redact(); named in the index
EMAIL = re.compile(r"[\w.+-]+\s?(?:@|\[at\]|\(at\))\s?[\w-]+(?:\.[\w-]+)+", re.I)
PHONE = re.compile(r"(?<![\w/.-])(?:\+\d[\d ()\-.]{7,}\d|\(\d{3}\)\s?\d{3}[- .]\d{4}|\b\d{3}[-.]\d{3}[-.]\d{4}\b|\b8\s?\(?\d{3}\)?[ -]\d{3}[ -]?\d{2}[ -]?\d{2}\b)")
COMMENTS = re.compile(r"(?i)(^|[\s_-])(comments?|commentlist|disqus\w*|repl(y|ies)|respond|discussion|reviews?|likes|followers|participants|avatar)([\s_-]|$)")
README = """# ASRP_Source_Archive

Closed text copies of outside web pages that the public memory (ASRP_All_Memory) cites: ADR-0020 D2, owner decision 2026-12-24.

- For ASRP members only. **Never publish, quote at length, send out or commit a copy.**
- The copies are files of the release `copies`, named by their SHA-256. They are not in git, so one file can really be deleted. Keep
  immutable releases **off** here, and never add a copy to a commit.
- `index.jsonl`: address, hash and date of each copy, licence if known, what was removed. `state: deleted` keeps the address and the
  hash after a removal.
- Written only by `tools/source_copies.py` of ASRP_All_Memory. On a removal request: `--delete URL`, then delete local clones and
  downloads of the file too.
"""


class _Copy(A._Text):
    """Text of a page without comment sections and the like (recognised by class, id or aria-label)."""

    def __init__(self):
        super().__init__()
        self.hidden, self.title, self.licence = None, [], None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        super().handle_starttag(tag, attrs)
        if tag in ("a", "link") and "license" in (a.get("rel") or "").lower().split():
            self.licence = self.licence or a.get("href")
        if self.hidden is None and tag not in self.VOID and tag not in ("html", "body") and any(COMMENTS.search(a.get(k) or "") for k in ("class", "id", "aria-label")):
            self.hidden = len(self.stack)

    def handle_endtag(self, tag):
        super().handle_endtag(tag)
        if self.hidden is not None and len(self.stack) < self.hidden:
            self.hidden = None

    def handle_data(self, data):
        if "title" in self.stack and "head" in self.stack:
            self.title.append(data)
        if self.hidden is None:
            super().handle_data(data)


def redact(body):
    """HTML -> {title, text, noarchive, licence, removed}; `removed` counts what was taken out."""
    p = _Copy()
    p.feed(body.decode("utf-8", "replace"))
    p.close()
    norm = lambda parts: " ".join(" ".join(parts).split())
    main = norm(p.main)
    text, n = (main if len(main) >= A.MIN_TEXT else norm(p.all)), {}
    title = norm(p.title)
    for name, rx in (("email", EMAIL), ("phone", PHONE)):
        text, k = rx.subn(f"[{name} removed]", text)
        title = rx.sub(f"[{name} removed]", title)
        if k:
            n[name] = k
    return {"title": title, "text": text, "noarchive": p.noarchive, "licence": p.licence, "removed": n}


def copy_file(url, taken, r):
    return f"{r['title']}\n{url}\nTaken {taken}, redaction {REDACTION}. Closed copy, not for publication.\n\n{r['text']}\n".encode()


def wanted(recs, index, sites, cited):
    """Pages to copy: cited, open, hashed as HTML text, and not copied yet in this version of the text."""
    out = []
    for u, r in sorted(recs.items()):
        ok = [c for c in r["checks"] if c["text_sha256"]]
        if (r["class"] == "page" and u in cited and sites.mode(u) == "fetch" and r["state"] in ("live", "changed", "moved") and ok
                and ok[-1]["text_recipe"] == A.RECIPE and not any(i["url"] == u and (i["state"] == "deleted" or i["page_text_sha256"] == ok[-1]["text_sha256"]) for i in index)):
            out.append(u)  # a copy deleted on request is never made again
    return out


def make(url, net, sites, now):
    """-> (index row, file bytes), or (None, reason)."""
    at = url
    for _ in range(9):
        if sites.mode(at) != "fetch":
            return None, "the site does not allow copies"
        if not net.allowed(at):
            return None, "robots rules"
        r = net.hop(at)
        if r["http"] not in A.REDIRECTS or not r["next"]:
            break
        at = r["next"]
    if r["http"] != 200 or r["media_type"] not in ("text/html", "application/xhtml+xml"):
        return None, f"answer {r['http']} {r.get('media_type')}"
    if re.search(r"(?i)noarchive", r.get("robots_tag") or ""):
        return None, "noarchive"
    red = redact(r["body"])
    if red["noarchive"]:
        return None, "noarchive"
    if len(red["text"]) < A.MIN_TEXT:
        return None, "no text left"
    data = copy_file(url, now, red)
    return {"url": url, "state": "kept", "taken": now, "file_sha256": hashlib.sha256(data).hexdigest(), "page_text_sha256": A.sha(A.page_text(r["body"])[0].encode()),
            "bytes": len(data), "licence": red["licence"], "redaction": REDACTION, "removed": red["removed"]}, data


def outdated(index, cited):
    return [i for i in index if i["state"] == "kept" and i["url"] not in cited]


# ---- the closed repository -------------------------------------------------------------------------------------------

def run(*cmd, cwd=None):
    r = subprocess.run(list(map(str, cmd)), cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"{' '.join(map(str, cmd[:4]))}: {(r.stderr or r.stdout).strip()[-600:]}")
    return r.stdout


class Store:
    """Files of the release `copies` and the index in git."""

    def __init__(self, folder):
        self.dir = Path(folder) / "archive"
        if run("gh", "repo", "view", REPO, "--json", "visibility", "-q", ".visibility").strip() != "PRIVATE":
            raise SystemExit(f"{REPO} is not private: stop")
        run("gh", "repo", "clone", REPO, self.dir)
        run("git", "config", "user.name", "ASRP Triage Agent", cwd=self.dir)
        run("git", "config", "user.email", "info@asrp.tech", cwd=self.dir)
        self.path = self.dir / INDEX
        self.index = [json.loads(l) for l in self.path.read_text().splitlines() if l] if self.path.exists() else []

    def save(self, message):
        self.path.write_text("".join(json.dumps(i, ensure_ascii=False) + "\n" for i in sorted(self.index, key=lambda i: (i["url"], i["taken"]))))
        (self.dir / "README.md").write_text(README)
        run("git", "add", INDEX, "README.md", cwd=self.dir)
        if run("git", "status", "--porcelain", cwd=self.dir):
            run("git", "commit", "-qm", message, cwd=self.dir)
            run("git", "push", "-q", "origin", "HEAD:main", cwd=self.dir)

    def ready(self):
        if subprocess.run(["gh", "release", "view", RELEASE, "-R", REPO], capture_output=True).returncode:
            self.save("Index of closed copies")
            run("gh", "release", "create", RELEASE, "-R", REPO, "--title", "Closed copies", "--notes", "Files named by their SHA-256. Not for publication.")

    def upload(self, row, data):
        f = self.dir.parent / f"{row['file_sha256']}.txt"
        f.write_bytes(data)
        run("gh", "release", "upload", RELEASE, f, "-R", REPO, "--clobber")
        f.unlink()

    def delete(self, row, why):
        run("gh", "release", "delete-asset", RELEASE, f"{row['file_sha256']}.txt", "-R", REPO, "--yes")
        row.update(state="deleted", why=why, deleted=dt.date.today().isoformat())


def main(argv):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--new", action="store_true")
    g.add_argument("--prune", action="store_true")
    g.add_argument("--delete", metavar="URL")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args(argv)
    sites, cited = A.Sites(), A.addresses()
    with tempfile.TemporaryDirectory() as d:
        store = Store(d)
        if a.delete:
            rows = [i for i in store.index if i["url"] == a.delete and i["state"] == "kept"]
            if not rows:
                print("no copy of this address")
                return 1
            for i in [] if a.dry_run else rows:
                store.delete(i, "request")
            print(f"{len(rows)} copies {'would be ' if a.dry_run else ''}deleted. Delete local downloads of them too.")
        elif a.prune:
            rows = outdated(store.index, cited)
            for i in rows:
                print("not cited:", i["url"])
                if not a.dry_run:
                    store.delete(i, "not cited")
        else:
            net = A.Net(sites)
            if not a.dry_run:
                store.ready()
            for u in wanted(A.load(), store.index, sites, cited):
                row, data = make(u, net, sites, dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
                print(f"  {'copy ' + str(row['bytes']) + ' bytes, removed ' + str(row['removed']) if row else 'no copy: ' + data:<50} {u}")
                if row and not a.dry_run:
                    store.upload(row, data)
                    store.index.append(row)
        if not a.dry_run:
            store.save("Update the index")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
