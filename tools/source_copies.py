#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""source_copies — closed text copies of cited web pages, for the day a page is gone (ADR-0020 D2, owner decision 2026-12-24).

    python3 tools/source_copies.py --prepare DIR   # redacted texts of the pages to copy, into an empty local folder
    python3 tools/source_copies.py --upload DIR    # after a person or agent has READ every text in DIR and deleted the unfit ones
    python3 tools/source_copies.py --prune         # delete copies of pages that no published record cites any more
    python3 tools/source_copies.py --delete URL    # removal on request; also: never copy this address (comments, health data, …)

The copies lie only in the closed repository ASRP_Source_Archive (ASRP members), as files of its release `copies`, never in its git
history, so one file can really be deleted. Nothing from there goes into this repository, a release or an answer to a reader.
A copy is the text of the page after redaction: no comments, images, scripts, forms, e-mail addresses, phone numbers or links.
No copy: DOIs and registries, sites on `no_fetch` and `open_only`, pages that robots rules or `noarchive` close, files such as PDF
(their text cannot be redacted here; the public record names a Wayback capture if there is one), and pages whose comments cannot be
told from the text. The patterns below do not find every name or address: that is why somebody reads each text before the upload.
Order of writing: the index says what is about to happen, then the file moves; every run first repairs what a crash left behind.
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archive_sources as A  # noqa: E402

REPO = "AdvancedScientificResearchProjects/ASRP_Source_Archive"
RELEASE = "copies"
INDEX = "index.jsonl"
REDACTION = "r1"  # version of redact(); named in the index
TAKE_OUT = [(n, re.compile(rx, re.I)) for n, rx in (
    ("email", r"[\w.+-]+\s?(?:@|\[at\]|\(at\))\s?[\w-]+(?:(?:\.|\s?\[dot\]\s?|\s?\(dot\)\s?|\sdot\s)[\w-]+)+|[\w.+-]+\sat\s[\w-]+(?:\s(?:dot|\[dot\]|\(dot\))\s[\w-]+)+"),
    ("messenger", r"(?:https?://)?(?:www\.)?(?:t\.me|wa\.me|telegram\.me|vk\.com|instagram\.com|facebook\.com|discord\.gg)/\S+"
                  r"|\b(?:whatsapp|telegram|viber|skype|instagram)\b(?:\s*:\s*(?=[@+\d]|\w*_|\w+\.\w|live:)@?(?:live:)?[\w.+()-]{4,}|\s+(?!\d{1,3}(?: \d{3})+\b)\+?\d(?:[ ()-]*\d){8,}|\s+@\w[\w.]+)|\bsignal\s*:?\s+\+\d[\d ()-]{7,}\d"),
    ("handle", r"(?<![\w/.])@[a-z_][\w.]{2,}"),
    ("address query", r"(?<=\w)\?[\w.%-]+=[^\s)\]]*"),
    ("birth date", r"\b(?:born|date of birth|dob|дата рождения|родил(?:ся|ась))\b(?!\W*(?:between|before|after))\W{0,3}(?:on\s|in\s)?[\w ,./-]{0,20}?\d{4}|\b\d{1,2}\.\d{1,2}\.\d{4}\s?г\.\s?р\."),
    ("document", r"\b(?:passport|паспорт\w*|iin|иин|bin|бин|ssn|snils|снилс)\b\W{0,4}(?:no\.?|number|№|серия)?\W{0,3}[A-ZА-Я]{0,2}\s?\d[\d -]{5,}"),
    ("ip", r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])"),
    ("phone", r"(?<![\w/.-])(?:\+\d[\d ()\-.]{7,}\d|\(\d{3}\)\s?\d{3}[- .]\d{4}|\(0\d{2,4}\)\s?\d{3,4}[- ]\d{3,4}|[78]\s?\(\d{3,5}\)\s?\d{1,3}(?:[- ]\d{2,3}){2}|\d{3}[-.]\d{3}[-.]\d{4}|0\d{2,4} \d{3,4} \d{3,4}|[78]\s?\(?\d{3}\)?[ -]?\d{3}[ -]?\d{2}[ -]?\d{2})(?![\w/-])"),
)]
COMMENTS = re.compile(r"(?i)(?:^|[\s_:-])(comments?|comentarios|commentaires|commentlist|commenters?|disqus\w*|repl(?:y|ies)|respond|discussions?|(?:user|customer|reader)[\s_-]reviews?|review[\s_-]?list|\w*comments"
                      r"|testimonials?|likes|liked|kudos|followers|participants|attendees|avatars?)(?:[\s_:-]|$)")
HEADING = re.compile(r"(?i)^\W*\d*\s*(comments?|responses?|repl(?:y|ies)|leave a (?:comment|reply)|discussion|комментари\w*|обсуждение|отзывы)\b[\s(:]*\d*\W*$")
README = """# ASRP_Source_Archive

Closed text copies of outside web pages that the public memory (ASRP_All_Memory) cites: ADR-0020 D2, owner decision 2026-12-24.

- For ASRP members only. **Never publish, quote at length, send out or commit a copy.**
- The copies are files of the release `copies`, named by their SHA-256. They are not in git, so one file can really be deleted. Keep
  immutable releases **off** here, and never add a copy to a commit.
- `index.jsonl`: address, hash and date of each copy, licence if known, what was removed. States: `kept`, `uploading`
  (a crash; the next run repairs it), `retired` (no fact cites the page), `never` (removed on request, or unfit: never copied again).
- Written only by `tools/source_copies.py` of ASRP_All_Memory. On a removal request: `--delete URL`, then delete local clones and
  downloads of the file too.
"""


def says_comments(tag, a):
    if any(k.startswith("data-comment") for k in a) or re.fullmatch(r"(?i)\s*reviews\s*", a.get("class") or a.get("id") or ""):
        return True
    words = [tag] + [str(v) for k, v in a.items() if v and (k in ("class", "id", "aria-label", "role", "itemprop", "itemtype") or k.startswith("data-"))]
    return any(COMMENTS.search(re.sub(r"(?<=[a-z])(?=[A-Z])", "-", w)) for w in words)


class _Copy(A._Text):
    """Text of a page without comment sections and hidden parts. `unclear`: comments are there, but cannot be told from the text."""

    def __init__(self):
        super().__init__()
        self.cut, self.title, self.licence, self.unclear, self.heading = None, [], None, False, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.cut is not None and tag in ("article", "main") and not says_comments(tag, a):
            self.unclear = True  # a wrapper named after comments that also holds an article
        super().handle_starttag(tag, attrs)
        if tag in ("a", "link") and "license" in (a.get("rel") or "").lower().split() and re.match(r"https?://", a.get("href") or "") and not A.bad_address(a["href"]):
            self.licence = self.licence or a["href"]
        if self.cut is None and tag not in self.VOID and tag not in ("html", "body") and ("hidden" in a or a.get("aria-hidden") == "true" or says_comments(tag, a)):
            self.cut = len(self.stack)
        if re.fullmatch("h[1-6]", tag):
            self.heading = []

    def handle_endtag(self, tag):
        super().handle_endtag(tag)
        if self.cut is not None and len(self.stack) < self.cut:
            self.cut = None
        if re.fullmatch("h[1-6]", tag) and self.heading is not None:
            self.unclear = self.unclear or bool(HEADING.match(" ".join(self.heading)))
            self.heading = None

    def handle_data(self, data):
        if "title" in self.stack and "head" in self.stack:
            self.title.append(data)
        if self.cut is None:
            if self.heading is not None:
                self.heading.append(data)
            super().handle_data(data)


def take_out(text, count):
    text = re.sub("[\u2010-\u2015\u2212]", "-", unicodedata.normalize("NFKC", text))
    for name, rx in TAKE_OUT:
        text, k = rx.subn(f"[{name} removed]", text)
        if k:
            count[name] = count.get(name, 0) + k
    return text


def redact(body):
    """HTML -> {title, text, noarchive, licence, unclear, removed}; `removed` counts what was taken out."""
    p = _Copy()
    p.feed(body.decode("utf-8", "replace"))
    p.close()
    norm = lambda parts: " ".join(" ".join(parts).split())
    main, n = norm(p.main), {}
    return {"text": take_out(main if len(main) >= A.MIN_TEXT else norm(p.all), n), "title": take_out(norm(p.title), n), "noarchive": p.noarchive,
            "licence": p.licence, "unclear": p.unclear, "removed": n}


def copy_file(url, taken, r):
    return f"{r['title']}\n{url}\nTaken {taken}, redaction {REDACTION}. Closed copy, not for publication.\n\n{r['text']}\n".encode()


def norm_address(u):
    return re.sub(r"^https?://(www\.)?", "", u or "").rstrip("/").lower()


def forms(row):
    """The address of a row and where it led to, so that another spelling of the same page is recognised."""
    return {norm_address(u) for u in (row["url"], row.get("final_url")) if u}


def never_copied(index):
    return set().union(*(forms(i) for i in index if i["state"] == "never"))


def wanted(recs, index, sites, cited):
    """Pages to copy: cited, open, hashed as HTML text, not copied in this version of the text, never removed on request."""
    out, never = [], never_copied(index)
    for u, r in sorted(recs.items()):
        ok = [c for c in r["checks"] if c["text_sha256"]]
        if (r["class"] == "page" and u in cited and sites.mode(u) == "fetch" and r["state"] in ("live", "changed", "moved") and ok
                and ok[-1]["text_recipe"] == A.RECIPE and not {norm_address(u), norm_address(ok[-1].get("final_url"))} & never
                and not any(i["url"] == u and i["state"] == "kept" and i["record_sha256"] == ok[-1]["text_sha256"] for i in index)):
            out.append(u)
    return out


def make(url, record_sha256, net, sites, now, never=frozenset()):
    """-> (index row, file bytes), or (None, reason)."""
    at = url
    for _ in range(9):
        if A.bad_address(at) or sites.mode(at) != "fetch":
            return None, "the site does not allow copies"
        if not net.allowed(at):
            return None, "robots rules"
        r = net.hop(at)
        if r["http"] not in A.REDIRECTS or not r["next"]:
            break
        at = r["next"]
    if norm_address(A.plain(at)) in never:
        return None, "this address is never copied (removal request, or unfit)"
    if r["http"] != 200 or r["media_type"] not in ("text/html", "application/xhtml+xml"):
        return None, f"answer {r['http']} {r.get('media_type')}"
    red = redact(r["body"])
    if red["noarchive"] or re.search(r"(?i)noarchive|\bnone\b", r.get("robots_tag") or ""):
        return None, "noarchive"
    if red["unclear"]:
        return None, "comments cannot be told from the text"
    if len(red["text"]) < A.MIN_TEXT:
        return None, "no text left"
    data = copy_file(url, now, red)
    return {"url": url, "final_url": A.plain(at), "state": "uploading", "taken": now, "file_sha256": A.sha(data), "record_sha256": record_sha256,
            "bytes": len(data), "licence": red["licence"], "redaction": REDACTION, "removed": red["removed"]}, data


# ---- the closed repository -------------------------------------------------------------------------------------------

def run(*cmd, cwd=None):
    r = subprocess.run(list(map(str, cmd)), cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"{' '.join(map(str, cmd[:4]))}: {(r.stderr or r.stdout).strip()[-600:]}")
    return r.stdout


class GitHub:
    """The four things the store needs from the closed repository."""

    def __init__(self, folder):
        self.tmp, self.dir = Path(folder), Path(folder) / "archive"
        if run("gh", "repo", "view", REPO, "--json", "visibility", "-q", ".visibility").strip() != "PRIVATE":
            raise SystemExit(f"{REPO} is not private: stop")
        run("gh", "repo", "clone", REPO, self.dir)
        run("git", "config", "user.name", "ASRP Triage Agent", cwd=self.dir)
        run("git", "config", "user.email", "info@asrp.tech", cwd=self.dir)

    def read_index(self):
        p = self.dir / INDEX
        return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l] if p.exists() else []

    def push_index(self, text):
        (self.dir / INDEX).write_text(text, encoding="utf-8")
        (self.dir / "README.md").write_text(README, encoding="utf-8")
        run("git", "add", INDEX, "README.md", cwd=self.dir)
        if run("git", "status", "--porcelain", cwd=self.dir):
            run("git", "commit", "-qm", "Update the index of closed copies", cwd=self.dir)
            run("git", "push", "-q", "origin", "HEAD:main", cwd=self.dir)

    def assets(self):
        if subprocess.run(["gh", "release", "view", RELEASE, "-R", REPO], capture_output=True).returncode:
            run("gh", "release", "create", RELEASE, "-R", REPO, "--title", "Closed copies", "--notes", "Files named by their SHA-256. Not for publication.")
        return set(run("gh", "release", "view", RELEASE, "-R", REPO, "--json", "assets", "-q", ".assets[].name").split())

    def upload(self, name, data):
        (self.tmp / name).write_bytes(data)
        run("gh", "release", "upload", RELEASE, self.tmp / name, "-R", REPO, "--clobber")
        (self.tmp / name).unlink()

    def delete(self, name):
        run("gh", "release", "delete-asset", RELEASE, name, "-R", REPO, "--yes")


class Store:
    """Index first, file second. `repair` makes the files agree with the index, so a crash at any point heals at the next run."""

    def __init__(self, remote):
        self.remote, self.index = remote, remote.read_index()
        self.save()  # an empty repository needs a first commit before it can hold a release
        self.repair()

    @staticmethod
    def name(row):
        return row["file_sha256"] + ".txt"

    def save(self):
        self.remote.push_index("".join(json.dumps(i, ensure_ascii=False, sort_keys=True) + "\n" for i in sorted(self.index, key=lambda i: (i["url"], i.get("taken") or ""))))

    def repair(self):
        there = self.remote.assets()
        for i in [i for i in self.index if i["state"] == "uploading"]:
            if self.name(i) in there:
                i["state"] = "kept"
            else:
                self.index.remove(i)
        self.save()
        keep = {self.name(i) for i in self.index if i["state"] == "kept"}
        for n in sorted(there - keep):
            self.remote.delete(n)

    def add(self, row, data):
        if A.sha(data) != row["file_sha256"]:
            raise SystemExit(f"{row['url']}: the text was changed after --prepare; delete it or prepare it again")
        self.index = [i for i in self.index if not (i["url"] == row["url"] and i.get("file_sha256") == row["file_sha256"])] + [row]
        self.save()
        self.remote.upload(self.name(row), data)
        row["state"] = "kept"
        self.save()

    def end(self, rows, state):
        for i in rows:
            i["state"] = state
            i["ended"] = dt.date.today().isoformat()
        self.save()
        self.repair()

    def remove(self, url, final_url=None):
        """On request: every copy of this page goes, and it is never copied again."""
        want = {norm_address(u) for u in (url, final_url) if u}
        rows = [i for i in self.index if forms(i) & want]
        if not any(norm_address(i["url"]) == norm_address(url) for i in rows):
            self.index.append({"url": url, "final_url": final_url, "state": "never"})
            rows.append(self.index[-1])
        self.end(rows, "never")
        return sum("file_sha256" in i for i in rows)

    def prune(self, cited):
        rows = [i for i in self.index if i["state"] == "kept" and i["url"] not in cited]
        self.end(rows, "retired")  # may be copied again if a fact cites the page again
        return rows


def requested(url, recs, index):
    """The recorded address a removal request means: `#comment-5`, tracking and spelling do not matter. An unknown address is refused."""
    want = norm_address(A.plain(A.clean(url)))
    known = [i["url"] for i in index if want in forms(i)]
    known += [u for u, r in sorted(recs.items()) if want in {norm_address(u), *(norm_address(c["final_url"]) for c in r["checks"] if c["final_url"])}]
    if not want or not known:
        raise SystemExit(f"{url}: no record and no copy has this address; check the spelling")
    return known[0]


def current_main():
    """Which pages are cited is read from this checkout, so it must be the published state."""
    run("git", "fetch", "-q", "origin", "main", cwd=A.ROOT)
    if run("git", "status", "--porcelain", "--untracked-files=no", "--ignore-submodules", cwd=A.ROOT).strip() or run("git", "rev-parse", "HEAD", "FETCH_HEAD", cwd=A.ROOT).split()[0] != run("git", "rev-parse", "FETCH_HEAD", cwd=A.ROOT).strip():
        raise SystemExit("run this in a clean checkout of the current main")


def main(argv):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = p.add_mutually_exclusive_group(required=True)
    for n, m in (("--prepare", "DIR"), ("--upload", "DIR"), ("--delete", "URL")):
        g.add_argument(n, metavar=m)
    g.add_argument("--prune", action="store_true")
    a = p.parse_args(argv)
    if a.prepare or a.prune or a.upload:
        current_main()
    sites, recs = A.Sites(), A.load()
    with tempfile.TemporaryDirectory() as d:
        store = Store(GitHub(d))
        if a.delete:
            url = requested(a.delete, recs, store.index)
            last = next((c["final_url"] for c in reversed((recs.get(url) or {}).get("checks") or []) if c["final_url"]), None)
            print(f"{store.remove(url, last)} copies removed; {url} will not be copied again. Delete local downloads too.")
        elif a.prune:
            for i in store.prune(A.addresses()):
                print("removed, not cited:", i["url"])
        elif a.prepare:
            out, net = Path(a.prepare), A.Net(sites)
            if A.ROOT in out.resolve().parents or out.exists() and any(out.iterdir()):
                raise SystemExit("DIR must be empty and outside this repository")
            out.mkdir(parents=True, exist_ok=True)
            for u in wanted(recs, store.index, sites, A.addresses()):
                ok = [c for c in recs[u]["checks"] if c["text_sha256"]][-1]
                row, data = make(u, ok["text_sha256"], net, sites, dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), never_copied(store.index))
                print(f"  {'text, taken out: ' + str(row['removed']) if row else 'no copy: ' + data:<50} {u}")
                if row:
                    (out / (row["file_sha256"] + ".txt")).write_bytes(data)
                    (out / (row["file_sha256"] + ".json")).write_text(json.dumps(row, ensure_ascii=False), encoding="utf-8")
            print("Read every text. Delete those with comments, contacts, private persons or health data about a person, and run --delete URL for them, "
                  "or they come back next time. Check also that no evidence was taken out by mistake. Then --upload.")
        else:
            ready = wanted(recs, store.index, sites, A.addresses())
            for f in sorted(Path(a.upload).glob("*.txt")):
                row = json.loads(f.with_suffix(".json").read_text(encoding="utf-8"))
                if row["url"] in ready and not forms(row) & never_copied(store.index):
                    store.add(row, f.read_bytes())
                    f.unlink()
                    f.with_suffix(".json").unlink()
                    print("kept:", row["url"])
                else:
                    print("skipped, not wanted any more:", row["url"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
