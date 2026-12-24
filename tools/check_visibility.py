#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""check_visibility — nothing internal or closed reaches the public tree (ADR-0009 D5).

    python3 tools/check_visibility.py              # V1–V5 on the public tree; exit 1 on errors when enforced
    python3 tools/check_visibility.py --selftest   # fixtures in tools/fixtures/visibility must behave
    python3 tools/check_visibility.py --files F…   # V4 and V7 on files outside the tree (files attached to a release, ADR-0020 D5)
    python3 tools/check_visibility.py --build-deny # private/rules/deny-terms.yaml -> rules/deny.hmac (needs MEMORY_DENY_KEY)

Enforcement: `rules/visibility.yaml: enforce: true` (set by the migration PR, ADR-0009 D7). Before that the
check only reports. V5 needs the secret MEMORY_DENY_KEY; without it V5 is skipped with a warning (owner decision 2026-12-21: no key will
exist). VIS_REQUIRE_KEY=1 turns a missing key into an error; no CI template sets it.
"""
import functools, hashlib, hmac, json, os, re, subprocess, sys, unicodedata
from pathlib import Path
import yaml

Loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)  # the same safe loader, in C where it is built in
ROOT = Path(__file__).resolve().parent.parent
CLASSES = ("public", "internal", "closed")

# V4: leak patterns (text). Each: (name, regex). Allow-lists below.
# One threshold for a number next to a currency sign or an ISO code: 4+ digits, thousand groups, or a k/m/bn scale. Smaller
# numbers are fees and market sizes quoted from public sources (`USD 500`, `USD 21.61 million`); amount_public covers prices.
_NUM = r"(?:(?:\d{1,3}(?:[, ]\d{3})+|\d{4,})(?:[.,]\d+)?(?:\s?(?:k|m|bn|bln|млн|тыс\.?))?|\d[\d.]*\s?(?:k|m|bn|bln|billion|млн|тыс\.?)(?!\w))"
LEAKS = [
    ("bin-iin", re.compile(r"(?i)(\bBIN\b|\bIIN\b|БИН|ИИН|\bINN\b|ИНН)\W{0,6}\d{10,12}\b")),
    ("iban", re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{14,30}\b")),
    ("card", re.compile(r"\b(?:\d{4}[ -]){3}\d{4}\b")),
    ("phone", re.compile(r"(?<![\w/.])(\+\d[\d ()\-]{9,}\d|\b8\s?\(\d{3}\)\s?\d{3}[\s-]?\d{2}[\s-]?\d{2})")),
    # phone forms without brackets: 8 + spaced groups, local dashed groups, dotted international
    ("phone-spaced", re.compile(r"(?<![\w/.-])(?:8[ -]\d{3}[ -]\d{3}[ -]?\d{2}[ -]?\d{2}|8\d{10}|\d{3}-\d{3}-\d{2}-\d{2}|\+\d{1,3}\.\d{2,4}\.\d{3,4}\.\d{3,4})(?![\w-])")),
    ("email", re.compile(r"[\w.+-]+(?:[@＠]|\s@\s)[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}", re.I)),
    # obfuscated address: bracketed at word and a dotted host, or plain at + dot words
    ("email-obf", re.compile(r"(?i)[\w.+-]+(?:\s?[\[({]\s?at\s?[\])}]\s?[\w-]+(?:\.|\s?[\[({]\s?dot\s?[\])}]\s?)[\w-]+(?:(?:\.|\s?[\[({]\s?dot\s?[\])}]\s?)[\w-]+)*|\s+at\s+[\w-]+(?:\s+dot\s+[\w-]+)+)")),
    ("messenger", re.compile(r"(?i)(?<![\w.-])(?:t\.me|telegram\.me|wa\.me|signal\.me|api\.whatsapp\.com)/[\w+@./?=&%#-]+|(?<![\w.-])(?:tg|viber)://[\w+@./?=&%#-]+")),
    # a bare IIN: YYMMDD + century/sex digit 1-6 + 5 digits, not inside a longer token, number or DOI
    ("iin-bare", re.compile(r"(?<![\w.:/#+-])\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])[1-6]\d{5}(?![\w-]|[.,]\d)")),
    ("contract-no", re.compile(r"\bASRP-CTR-[\w-]+|\bICA-\d+\b|(?i:договор\w*\s+№\s*\S+)")),
    ("amount", re.compile(r"(?i)(?:[$€₸£¥₽]\s?\d[\d,.\s]*(?:k|m|млн|тыс)?\b|\b\d[\d,.\s]*\s?(?:k|m|млн|тыс\.?)?\s?(?:usd|eur|kzt|rub|руб\w*|тенге|₸|€|долл\w*)\b)")),
    # a currency sign after the number, and an ISO code before a number of 4+ digits or with a k/m scale (smaller
    # code-first numbers are fees and market sizes quoted from public sources)
    ("amount-after-sign", re.compile(r"(?i)(?<![\w.])" + _NUM + r"\s?[₸€$£¥₽]")),
    ("amount-code-first", re.compile(r"(?i)\b(?:USD|EUR|KZT|RUB|GBP|CHF|AED|CNY|UAH|BYN)\s?" + _NUM)),
]
# The edge journal is append-only and pinned (P8): a leaked line stays in history. Its `note` is a short locator remark,
# so one stricter rule applies there: no at-sign, no currency amount in any scale or word, no 9+ digit run, no spaced "at host.tld".
_CUR = r"(?:usd|eur|gbp|chf|aed|kzt|rub|uah|cny|jpy|pln|dollars?|euros?|pounds?|francs?|dirhams?|руб\w*|тенге|долл\w*|[$€₸£¥₽])"
JOURNAL_NOTE = re.compile(r"(?i)[@＠]|\b\d[\d ,.]*\s?(?:k|m|bn|million|thousand|тыс\.?|млн)?\s?" + _CUR + r"(?!\w)|(?<!\w)" + _CUR
                          + r"\s?\d|\s[\[({<]?(?:at|собака)[\])}>]?\s+[\w-]+\.[a-z]{2,}\b|\b\d{9,}\b")
EMAIL_OK = re.compile(r"^(info@asrp\.tech|noreply@[\w.]+|[\w.+-]+@users\.noreply\.github\.com)$", re.I)
PHONE_OK = re.compile(r"\d{4}-\d{2}-\d{2}|10\.\d{4,}/|\d{4}-\d{4}-\d{4}-\d{3}[\dX]")  # dates, DOIs, ORCIDs
VIS_OK = re.compile(r"<!--\s*vis:ok\s+([\w.\-:]+)\s*-->")

TEXT_FIELDS = ("claim", "say_en", "say_ru", "note")


sys.path.insert(0, str(Path(__file__).resolve().parent))
from closed_sources import MASK as CLOSED_MASK, Closed  # noqa: E402
from grounds import repeated_keys  # noqa: E402


def ld(p):
    return yaml.load(p.read_text(), Loader) if p.exists() else None


def front(t):
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    return (yaml.load(m.group(1), Loader) or {}) if m else {}


def norm(s):
    s = unicodedata.normalize("NFKC", s).lower().replace("ё", "е")
    return re.findall(r"[\w]+", s)


def ngrams(words, nmax=6):
    for n in range(1, nmax + 1):
        for i in range(len(words) - n + 1):
            yield " ".join(words[i:i + n])


def stems(words):
    for w in words:
        if len(w) >= 7 and re.search("[а-яё]", w):  # Russian case endings only; Latin terms match exactly
            yield "stem:" + w[:6]


def walk_strings(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from walk_strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk_strings(v)
    elif o is not None and not isinstance(o, bool):
        yield str(o)

# vnext public sidecars (ADR-0014): free text of verdicts, theses, the edge journal and the generated copy brain/vnext is public text too.
COPY_DIR = "brain/vnext"
SIDECAR_GLOBS = ("brain/vnext-support/*.yaml", "brain/vnext-theses/*.yaml", "brain/vnext-edge-events*.jsonl")
SIDECAR_DIRS = ("brain/vnext-support", "brain/vnext-theses")
_FACT_ID = r"[a-z0-9][a-z0-9._-]{0,200}"
# An id/enum key is skipped only when its value has the key's shape; anything else is scanned like free text.
SIDECAR_SHAPES = {
    "revision": re.compile(r"[0-9a-f]{64}"),
    "checksum": re.compile(r"[0-9a-f]{64}"),
    "source_id": re.compile(r"s-[0-9a-f]{64}"),
    "id": re.compile(_FACT_ID + r"(#t\d{1,4})?"),
    "statement": re.compile(_FACT_ID),
    "entity": re.compile(_FACT_ID),
    "judged_at": re.compile(r"\d{4}-\d\d-\d\d"),
    "slot": re.compile(r"source|also"),
    "support": re.compile(r"supports|partial|not_supported|unknown|not_applicable"),
    "availability": re.compile(r"available|unavailable|pointer_off|unknown"),
    "format": re.compile(r"asrp\.memory/[a-z0-9-]{1,60}-\d{1,3}"),
    "position": re.compile(r"\d{1,4}"),
    "inferred": re.compile(r"True|False"),
}


def shape_walk(o, key=None):
    """(key, text) of every scalar, key names included; a pure identifier/enum of the key's shape (SIDECAR_SHAPES) is skipped."""
    if isinstance(o, dict):
        for k, v in o.items():
            yield "(key name)", str(k)
            yield from shape_walk(v, str(k))
    elif isinstance(o, list):
        for v in o:
            yield from shape_walk(v, key)
    elif o is not None and not isinstance(o, bool):
        sv = str(o)
        rx = SIDECAR_SHAPES.get(key)
        # a value of the key's shape is skipped only when it is no leak either (an id can carry money or a contact)
        if not (rx and rx.fullmatch(sv) and not leaks_in(sv)):
            yield key, sv


def copy_strings(root):
    """The generated copy brain/vnext/*.yaml (ADR-0014): yield (where, key, text, amount_ok, closed_check).
    Same value-shape rules as the sidecars. A statement with extensions.amount_public: true may carry amounts, as in brain/facts.
    The closed-source-tree check applies to the locators in `sources` only (as for brain/facts, claim text may name `private/` in prose).
    Problems are yielded as (where, None, message, False, False)."""
    root = Path(root)
    base = root / COPY_DIR
    if not base.is_dir():
        return
    for f in sorted(base.rglob("*")):
        if f.is_file() and not (f.parent == base and f.suffix == ".yaml"):
            yield str(f.relative_to(root)), None, "not a depth-1 *.yaml file (cannot be scanned)", False, False
    for f in sorted(base.glob("*.yaml")):
        rel = str(f.relative_to(root))
        try:
            d = yaml.load(f.read_text(), Loader)
        except (ValueError, yaml.YAMLError, UnicodeDecodeError):
            yield rel, None, "unparseable sidecar (cannot be scanned)", False, False
            continue
        if not isinstance(d, dict):
            yield rel, None, "not a mapping (scanned as text)", False, False
            d = {"value": d}
        recs = [("header", {k: v for k, v in d.items() if k not in ("statements", "sources")}, False, False),
                ("sources", d.get("sources"), False, True)]
        sts = d.get("statements") or []
        for n, st in enumerate(sts if isinstance(sts, list) else [sts], 1):
            ok = isinstance(st, dict) and isinstance(st.get("extensions"), dict) and st["extensions"].get("amount_public") is True
            recs.append((f"statement {n}", st, ok, False))
        for n, r, amount_ok, closed in recs:
            if not isinstance(r, dict):
                if r is not None:
                    yield f"{rel}:{n}", None, "not a mapping (scanned as text)", False, False
                continue
            for k, sv in shape_walk(r):
                yield f"{rel}:{n}", k, sv, amount_ok, closed


def _unique(pairs):
    if len({k for k, _ in pairs}) != len(pairs):
        raise ValueError("repeated key")
    return dict(pairs)


def sidecar_strings(root):
    """Yield (where, key, text) for the text of the sidecar files, including key names and non-string scalars.
    A skipped value is a pure identifier/enum of the right shape. Problems are yielded as (where, None, message)."""
    walk = shape_walk
    root = Path(root)
    for d in SIDECAR_DIRS:
        base = root / d
        if base.is_dir():
            for f in sorted(base.rglob("*")):
                if f.is_file() and not (f.parent == base and f.suffix == ".yaml"):
                    yield str(f.relative_to(root)), None, "not a depth-1 *.yaml file (cannot be scanned)"
    for g in SIDECAR_GLOBS:
        for f in sorted(root.glob(g)):
            rel = str(f.relative_to(root))
            recs = []
            try:
                if f.suffix == ".jsonl":
                    for n, l in enumerate(f.read_text().splitlines(), 1):
                        if not l.strip():
                            continue
                        try:
                            recs.append((str(n), json.loads(l, object_pairs_hook=_unique)))
                        except ValueError:
                            yield f"{rel}:{n}", None, "unparseable sidecar line (cannot be scanned)"
                else:
                    d = yaml.load(f.read_text(), Loader) or {}
                    if not isinstance(d, dict):
                        d = {"value": d}
                    recs = [("header", {k: v for k, v in d.items() if k not in ("rows", "theses")})]
                    for key in ("rows", "theses"):
                        v = d.get(key) or []
                        recs += [(f"{'row' if key == 'rows' else 'thesis'} {n}", r) for n, r in enumerate(v if isinstance(v, list) else [v], 1)]
            except (ValueError, yaml.YAMLError, UnicodeDecodeError):
                yield rel, None, "unparseable sidecar (cannot be scanned)"
                continue
            for n, r in recs:
                if not isinstance(r, dict):
                    yield f"{rel}:{n}", None, "not a mapping (scanned as text)"
                for k, sv in walk(r):
                    yield f"{rel}:{n}", k, sv


# Every other file under brain/ (ADR-0020 D5): scanned whole, key names included. Listed here are only the files that have their
# own reader above or in check(), so a new data file (source-archive.yaml, changes/, eval/, hypotheses.yaml, evidence.yaml,
# evidence-events.jsonl, ...) is covered from the day it is added.
OWN_READER = re.compile(r"brain/(facts/[^/]+\.yaml|links/(strong|weak)\.yaml|usage/log\.jsonl|vnext/.+|vnext-support/.+|vnext-theses/.+"
                        r"|vnext-edge-events[^/]*\.jsonl|entities\.yaml|conflicts\.yaml)")
CLOSED_SRC = re.compile(r"(^|[\s'\"(\[=`,;:/.])(sources/legal/(contracts|corporate|grants|data-dumps|[\w-]+-2026-08)|sources/(commerce|partnerships)-hub|private/)")
# V7 also reads these texts; not rules/, tools/ and tests/, which hold the patterns themselves and invented names
PUBLIC_TEXT = ("pages/", "views/", "docs/", "graph/", "decisions/", "README", "START.md", "AGENTS.md", "CLAUDE.md", "CHANGELOG.md", "CITATION.cff",
               "llms.txt", "log.md")
RECORD_PAGES = ("pages/", "views/", "docs/facts/", "docs/data/", "docs/graph/", "graph/")   # made of records, no prose about folders
LINE_SUFFIXES = (".md", ".txt", ".tsv", ".csv")


def _all_strings(o):
    """Every scalar and every key name; numbers and dates as text."""
    if isinstance(o, dict):
        for k, v in o.items():
            yield str(k)
            yield from _all_strings(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            yield from _all_strings(v)
    elif o is not None and not isinstance(o, bool):
        yield str(o)


def _node_strings(text):
    """Every scalar of a YAML text as written, unescaped: also under a key that a later duplicate or an override replaces."""
    seen, todo = set(), list(yaml.compose_all(text, Loader=Loader))
    while todo:
        n = todo.pop()
        if n is None or id(n) in seen:
            continue
        seen.add(id(n))
        if isinstance(n, yaml.ScalarNode):
            yield n.value
        else:
            todo += [y for x in n.value for y in (x if isinstance(x, tuple) else (x,))]


def file_strings(path, name):
    """Yield (where, text) for a data file; (where, None) when it cannot be scanned, which is an error for the caller.
    Structured files are read twice: parsed (escapes, folded lines) and as raw lines (comments, duplicate or overridden keys)."""
    path = Path(path)
    try:
        text = path.read_text(encoding="utf-8")
        lines = [(f"{name}:{n}", line) for n, line in enumerate(text.splitlines(), 1)]
        if path.suffix in (".yaml", ".yml"):
            parsed = [(name, s) for x in yaml.load_all(text, Loader) for s in _all_strings(x)]
            parsed += [(name, s) for s in _node_strings(text)]
        elif path.suffix == ".json":
            parsed = [(name, s) for s in _all_strings(json.loads(text, object_pairs_hook=list))]
        elif path.suffix == ".jsonl":
            parsed = [(w, s) for w, line in lines if line.strip() for s in _all_strings(json.loads(line, object_pairs_hook=list))]
        elif path.suffix in LINE_SUFFIXES or path.name == "SHA256SUMS":
            parsed = []
        else:
            lines, parsed = [], [(name, None)]
    except Exception:  # any parser failure; its message may quote the text, so it is not shown
        lines, parsed = [], [(name, None)]
    yield from lines
    yield from parsed


# Read as written too, not only as parsed. Not here: the generated copy brain/vnext (compared with its source by vnext_corpus.py)
# and the edge journal (one JSON object per line, a repeated key is an error).
AS_WRITTEN = re.compile(r"brain/(facts/[^/]+\.yaml|links/(strong|weak)\.yaml|usage/log\.jsonl|vnext-support/[^/]+\.yaml|vnext-theses/[^/]+\.yaml"
                        r"|entities\.yaml|conflicts\.yaml)")


def as_written(root, closed):
    """V4 and V7 errors of whole record files: comments, fields outside the records, a value under a key that is written twice.
    Amounts of a record are judged with its amount_public in check(); here only those in comments."""
    err, base = [], Path(root) / "brain"
    for f in sorted(base.rglob("*")) if base.is_dir() else []:
        name = f.relative_to(root).as_posix()
        if not f.is_file() or not AS_WRITTEN.fullmatch(name):
            continue
        name = "/".join(mask(x) if leaks_in(x) else x for x in name.split("/"))
        try:
            twice = repeated_keys(f.read_text(encoding="utf-8")) if f.suffix == ".yaml" else []
        except Exception:                       # file_strings reports it
            twice = []
        err += [f"V4 {name}:{n}: a key is written twice in one record; the first value is not checked" for n in twice]
        if name != f.relative_to(root).as_posix():
            err.append(f"V4 {name}: the file name holds a contact or a number that may not be public")
        for where, s in dict.fromkeys(file_strings(f, name)):
            if s is None:
                err.append(f"V4 {where}: cannot be scanned (unparseable)")
                continue
            err += [f"V4 {where}: {kind} {mask(hit)}" for kind, hit in leaks_in(s, not s.lstrip().startswith("#"))]
            if closed.configured:
                err += [f"V7 {where}: closed source reference {mask(r)} (use `{CLOSED_MASK}`)" for r in closed.refs(s)]
    return list(dict.fromkeys(err))


def data_strings(root):
    base = Path(root) / "brain"
    for f in sorted(base.rglob("*")) if base.is_dir() else []:
        rel = f.relative_to(root).as_posix()
        name = "/".join(mask(x) if leaks_in(x) else x for x in rel.split("/"))
        if f.is_symlink():  # git publishes the target path
            yield name, None
        elif f.is_file() and not OWN_READER.fullmatch(rel) and not (f.name == ".gitkeep" and not f.stat().st_size):
            yield name, rel
            yield from file_strings(f, name)


SCALE = re.compile(r"(?i)[\s-]{0,2}(?:thousand|million|billion|trillion|mln|bln|bn|[kmb]|тыс\w*|млн|млрд|трлн|миллион\w*|миллиард\w*|триллион\w*)\b")


def _amounts(text):
    """Amounts of a text with their scale, so that the same number in millions and in billions is two amounts."""
    out = set()
    for m in (m for name, rx in LEAKS if name.startswith("amount") for m in rx.finditer(text)):
        scale = SCALE.match(text, m.end()) or SCALE.match(text, m.start() + len(m.group(0).rstrip()))
        out.add(" ".join(text[m.start():scale.end() if scale else m.end()].lower().replace("-", " ").split()).strip(" .,"))
    return out


def _facts_at(root, commit):
    """Facts of an earlier commit of this branch, or None. A shallow clone (CI) asks origin for that one commit and cannot see the ancestry."""
    git = lambda *a: subprocess.run(["git", *a], cwd=root, capture_output=True, text=True)
    if not re.fullmatch(r"[0-9a-f]{40}", str(commit)):
        return None
    shallow = git("rev-parse", "--is-shallow-repository").stdout.strip() == "true"
    if git("cat-file", "-e", commit + "^{commit}").returncode:
        if not shallow or git("fetch", "-q", "--depth", "1", "origin", commit).returncode:
            return None
    if not shallow and git("merge-base", "--is-ancestor", commit, "HEAD").returncode:
        return None
    out = []
    for name in git("ls-tree", "--name-only", commit, "brain/facts/").stdout.split("\n"):
        if name.endswith(".yaml"):
            out += (yaml.load(git("show", f"{commit}:{name}").stdout, Loader) or {}).get("facts") or []
    return out


class Amounts:
    """Amounts already published with a fact that has amount_public: `ids` {fact id: amounts}. A list of changes, the pages made from it
    and release files may repeat them. The list itself allows nothing: an amount that
    is not in the fact now has to stand in it at the commit `from` or `to` of the list (a later release may have changed it again)."""

    def __init__(self, root):
        self.root, self.ids, self.errors = Path(root), {}, []
        for f in sorted((self.root / "brain/facts").glob("*.yaml")):
            self.add((ld(f) or {}).get("facts") or [])
        now = set(self.ids)
        for f in sorted((self.root / "brain/changes").glob("*.yaml")):
            try:
                doc = ld(f)
                entries = [(e.get("id"), set().union(*map(_amounts, _all_strings(e)))) for e in doc["entries"]]
            except Exception:  # not a list of changes: nothing is allowed, and file_strings reports what cannot be read
                continue
            for end in ("from", "to"):
                if any(i in now and found - self.ids[i] for i, found in entries):
                    old = _facts_at(self.root, doc.get(end))
                    if old is None:
                        self.errors.append(f"V4 {f.relative_to(self.root).as_posix()}: commit `{end}` is not in the history of this clone, its amounts cannot be checked")
                    self.add([x for x in old or [] if x.get("id") in now])
            for i, found in entries:
                self.errors += [f"V4 {f.relative_to(self.root).as_posix()}: amount {mask(a)} is not published with the fact of this entry"
                                for a in sorted(found - self.ids.get(i, set()))]
        self.all = set().union(*self.ids.values())
        self.all |= {SCALE.sub("", a).strip() for a in self.all if SCALE.search(a)}  # a wrapped line may end before the scale

    def add(self, facts):
        for x in facts:
            if x.get("amount_public") is True:
                self.ids.setdefault(x.get("id"), set()).update(_amounts(" ".join(walk_strings({k: v for k, v in x.items() if k not in ("source", "also")}))))


def scan_strings(pairs, closed, amounts=frozenset()):  # amounts: Amounts.all
    """V4 and V7 errors of (where, text) pairs. `amounts`: published ones, allowed in lists of changes and release files."""
    err = []
    for where, s in pairs:
        if s is None:
            err.append(f"V4 {where}: cannot be scanned (unknown type or unparseable)")
            continue
        if CLOSED_SRC.search(s):
            err.append(f"V4 {where}: cites a closed source tree")
        may = not where.startswith("brain/") or where.startswith("brain/changes/")
        err += [f"V4 {where}: {kind} {mask(hit)}" for kind, hit in leaks_in(s, may and _amounts(s) <= amounts)]
        if closed.configured:
            err += [f"V7 {where}: closed source reference {mask(r)} (use `{CLOSED_MASK}`)" for r in closed.refs(s)]
    return list(dict.fromkeys(err))


def check_files(paths, root=ROOT):
    """V4 and V7 on files that are not in the tree: the files attached to a release (ADR-0020 D5, D8)."""
    closed = Closed(root)
    err = [] if closed.configured else ["V7 rules/public-sources.yaml missing: closed references cannot be checked"]
    amounts = Amounts(root)
    err += amounts.errors
    for p in paths:
        if not Path(p).is_file():
            err.append(f"V4 {Path(p).name}: no such file")
            continue
        err += scan_strings(file_strings(p, Path(p).name), closed, amounts.all)
    return err


def mask(s):
    return f"{s[:2]}…({len(s)} chars)"


def leaks_in(text, allowed_amount=False):
    return [(name, s) for name, s in _leaks(text) if not (allowed_amount and name.startswith("amount"))]


@functools.lru_cache(maxsize=1 << 18)  # the same lines stand in several generated files, and tests check many copies of the tree
def _leaks(text):
    out = []
    for name, rx in LEAKS:
        for m in rx.finditer(text):
            s = m.group(0).strip()
            if name == "email" and EMAIL_OK.match(s):
                continue
            if name == "phone" and PHONE_OK.search(s):
                continue
            if name == "card" and re.fullmatch(r"000\d-\d{4}-\d{4}-\d{3}[\dX]", s):  # ORCID iD (0000-000x-…), not a card
                continue
            out.append((name, s))
    return tuple(out)


class Tree:
    """The public tree at `root` (the repo root without private/)."""

    def __init__(self, root):
        self.root = Path(root)
        rows = ld(self.root / "brain/entities.yaml") or []
        self.ents = {e["id"]: e for e in rows if e.get("id")}
        self.facts = {}      # fact id -> (fact, file visibility, path)
        self.repeated = []   # records that a later one with the same id would hide from every rule
        self.files = {}      # facts file -> file visibility
        for f in sorted((self.root / "brain/facts").glob("*.yaml")):
            d = ld(f) or {}
            fv = d.get("visibility")
            self.files[f] = fv
            for x in d.get("facts") or []:
                if not x.get("id") or x["id"] in self.facts:
                    self.repeated.append(str(f.relative_to(self.root)))
                self.facts[x.get("id")] = (x, fv, f)

        if len(self.ents) != len(rows):
            self.repeated.append("brain/entities.yaml")

    def pages(self):
        for d in ("pages", "views"):
            q = self.root / d
            if q.exists():
                yield from sorted(q.rglob("*.md"))


def check(root, deny=None, key=None):
    t = Tree(root)
    err, warn = [], []
    rel = lambda p: str(Path(p).relative_to(t.root))
    # V0 private/ must be the submodule pointer, never committed files (CI checks out no submodules)
    pv = t.root / "private"
    if pv.is_dir() and not (pv / ".git").exists() and any(pv.rglob("*")):
        err.append("V0 private/: holds files but is not the submodule checkout (private content committed to the public tree?)")
    for f in dict.fromkeys(t.repeated):
        err.append(f"V1 {f}: a record without an id or with an id that is used twice (only the last one would be checked)")
    for i, e in t.ents.items():
        v = e.get("visibility")
        if v != "public":
            err.append(f"V1 entities:{i}: visibility {v!r} (public tree holds only public)")
    for f, fv in t.files.items():
        if fv not in (None, "public"):
            err.append(f"V1 {rel(f)}: file visibility {fv!r}")
    for fid, (x, fv, f) in t.facts.items():
        v = x.get("visibility", fv)
        if v != "public":
            err.append(f"V1 {rel(f)}:{fid}: visibility {v!r}")
    for p in t.pages():
        if p.parts[-2:-1] == ("views",) or "views" in p.relative_to(t.root).parts[:1]:
            continue  # generated; V4/V5 still scan them
        v = front(p.read_text()).get("visibility")
        if v != "public":
            err.append(f"V1 {rel(p)}: frontmatter visibility {v!r}")
    # V2 page refs
    for p in t.pages():
        for r in set(re.findall(r"\[f:([^\]\s]+)\]", p.read_text())):
            if r != "private" and r not in t.facts:
                err.append(f"V2 {rel(p)}: [f:{r}] is not a public fact (use [f:private])")
    # V3 links and usage
    known = set(t.ents) | set(t.facts)
    for name in ("strong", "weak"):
        for l in ld(t.root / "brain/links" / f"{name}.yaml") or []:
            for k in ("from", "to"):
                if l.get(k) not in known:
                    err.append(f"V3 brain/links/{name}: {k} {l.get(k)!r} is not public")
    u = t.root / "brain/usage/log.jsonl"
    if u.exists():
        for n, line in enumerate(u.read_text().splitlines(), 1):
            if line.strip():
                for node in json.loads(line).get("nodes") or []:
                    if node not in known:
                        err.append(f"V3 brain/usage/log.jsonl:{n}: node {node!r} is not public")
    # V4 text leaks
    texts = []
    for fid, (x, fv, f) in t.facts.items():
        texts.append((f"{rel(f)}:{fid}", " ".join(walk_strings({k: v for k, v in x.items() if k not in ("source", "also")})), bool(x.get("amount_public"))))
        sup = str(x.get("supersedes") or "").split("@")[0]
        if sup and sup not in t.facts:
            err.append(f"V3 {rel(f)}:{fid}: supersedes a fact that is not public")
    for i, e in t.ents.items():
        texts.append((f"entities:{i}", " ".join(walk_strings(e)), False))
    cf = ld(t.root / "brain/conflicts.yaml")  # ADR-0016: every string of the registry, rendered in a view or not
    if cf:
        texts.append(("brain/conflicts.yaml", "\n".join(walk_strings(cf)), False))
    extra = [t.root / n for n in ("README.md", "README.ru.md", "START.md", "AGENTS.md", "CLAUDE.md", "llms.txt", "log.md", "CITATION.cff", "CHANGELOG.md")]
    skip = ("sources", "private", ".git", "brain", "pages", "views")
    for x in sorted(t.root.iterdir()):
        if x.is_file() and x.suffix in (".md", ".yaml", ".yml", ".cff", ".txt", ".json") and x not in extra:
            extra.append(x)
    for x in sorted(t.root.rglob("*")):
        parts = x.relative_to(t.root).parts
        if x.is_file() and parts[0] not in skip and parts[0] not in ("decisions", "rules", "docs", "graph") \
                and not parts[0].startswith(".git") and x.suffix in (".md", ".yaml", ".yml", ".json", ".txt", ".cff", ".py", ".html", ".js", ".css", ".sh", ".tsv", ".csv") \
                and not str(x).startswith(str(t.root / "tools/fixtures/visibility")) and x not in extra:
            extra.append(x)
    for x in (t.root / ".gitmodules", t.root / ".github"):
        if x.is_file():
            extra.append(x)
        elif x.is_dir():
            extra += sorted(y for y in x.rglob("*") if y.is_file())
    for d in ("decisions", "rules", "docs"):
        q = t.root / d
        if q.exists():
            extra += sorted(x for x in q.rglob("*") if x.is_file() and x.suffix in (".md", ".yaml", ".yml", ".json", ".jsonld", ".txt", ".svg", ".html", ".tsv", ".csv", ".py")
                            and x.name not in ("deny.hmac",))
    extra += sorted((t.root / "graph").glob("*")) if (t.root / "graph").exists() else []
    amounts, cl = Amounts(t.root), Closed(t.root)
    for p in list(t.pages()) + [p for p in extra if p.is_file()]:
        name = rel(p)
        entry = None  # views/corrections.md: the fact id of the entry a line belongs to
        for n, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            ok = VIS_OK.search(line)
            # docs/data, docs/graph and docs/facts are serialisations of public facts, whose amounts are gated at fact level (amount_public)
            export = name.startswith(("docs/data/", "docs/graph/", "docs/facts/"))
            if name in ("views/corrections.md", "views/ru/corrections.md"):
                if line.startswith("#"):
                    entry = (re.match(r"### `([^`]+)` ", line) or [None, None])[1]
                export = _amounts(line) <= amounts.ids.get(entry, set())
            if cl.configured and name.startswith(PUBLIC_TEXT):
                # prose may explain the folders `sources/` and `private/`; a page of records may not name them
                err += [f"V7 {name}:{n}: closed source reference {mask(r)} (use `{CLOSED_MASK}`)" for r in cl.refs(line)
                        if name.startswith(RECORD_PAGES) or not r.startswith(("sources/", "private/"))]
            texts.append((f"{name}:{n}", line, export or bool(ok and ok.group(1) in t.facts and t.facts[ok.group(1)][0].get("amount_public"))))
    scanned = [(w, k, sv, False, True) for w, k, sv in sidecar_strings(t.root)] + list(copy_strings(t.root))
    for where, k, sv, amount_ok, closed in scanned:
        if k is None:
            err.append(f"V4 {where}: {sv}")
            continue
        texts.append((f"{where}:{k}", sv, amount_ok))
        if k == "note" and where.startswith("brain/vnext-edge-events") and JOURNAL_NOTE.search(sv):
            err.append(f"V4 {where}:{k}: journal note: {mask(JOURNAL_NOTE.search(sv).group(0))} (strict rule for the append-only journal)")
        if closed and CLOSED_SRC.search(sv):
            err.append(f"V4 {where}:{k}: cites a closed source tree")
    for name in ("strong", "weak"):
        for n, l in enumerate(ld(t.root / "brain/links" / f"{name}.yaml") or [], 1):
            blob = " ".join(map(str, [l.get("source", "")] + list(l.get("evidence") or []) + [l.get("why", "")]))
            texts.append((f"brain/links/{name}:{l.get('from')}->{l.get('to')}", blob, False))
            if CLOSED_SRC.search(blob):
                err.append(f"V4 brain/links/{name}: {l.get('from')}->{l.get('to')} cites a closed source tree")
    for fid, (x, fv, f) in t.facts.items():
        if CLOSED_SRC.search(" ".join(map(str, [x.get("source", "")] + list(x.get("also") or [])))):
            err.append(f"V4 {rel(f)}:{fid}: cites a closed source tree (contracts, corporate, grants, dumps, commerce, partnerships)")
    for i, e in t.ents.items():
        texts.append((f"entities:{i}:aliases", " ".join(str(v) for k, v in (e.get("ids") or {}).items() if k != "orcid"), False))
    for where, s, amount_ok in texts:
        for kind, hit in leaks_in(s, amount_ok):
            err.append(f"V4 {where}: {kind} {mask(hit)}")
    # V7 no closed source reference in a public record (ADR-0009 D9): the record says `closed ASRP materials`, the exact
    # path or link lives in private/brain/closed-sources.yaml (tools/mask_closed_sources.py)
    if not cl.configured:
        warn.append("V7 skipped: rules/public-sources.yaml missing")
    else:
        recs = [(f"{rel(f)}:{fid}", x) for fid, (x, fv, f) in t.facts.items() if x.get("visibility", fv) == "public"]
        recs += [(f"entities:{i}", e) for i, e in t.ents.items() if e.get("visibility", "public") == "public"]
        for name in ("strong", "weak"):
            recs += [(f"brain/links/{name}:{l.get('from')}->{l.get('to')}", l) for l in ld(t.root / "brain/links" / f"{name}.yaml") or []]
        recs += [(f"{w}:{k}", sv) for w, k, sv, _, _ in scanned if k is not None]
        for where, rec in recs:
            for s in (walk_strings(rec) if isinstance(rec, dict) else [rec]):
                for r in cl.refs(s):
                    err.append(f"V7 {where}: closed source reference {mask(r)} (use `{CLOSED_MASK}`)")
    data = list(data_strings(t.root))
    err += amounts.errors + scan_strings(data, cl, amounts.all) + as_written(t.root, cl)
    texts += [(w, sv, False) for w, sv in data if sv is not None]  # V5 below
    # V5 deny-list (HMAC of closed names/terms)
    if key and not deny:
        err.append("V5 rules/deny.hmac is missing or empty: build it with --build-deny (needs private/)")
    if deny and key:
        for where, s, _ in texts:
            ws = norm(s)
            for g in list(ngrams(ws)) + list(stems(ws)):
                if hmac.new(key, g.encode(), hashlib.sha256).hexdigest() in deny:
                    err.append(f"V5 {where}: closed term ({len(g.split())}-gram)")
                    break
    elif deny is not None:
        (err if os.environ.get("VIS_REQUIRE_KEY") == "1" else warn).append("V5 skipped: MEMORY_DENY_KEY not set")
    return err, warn


def v7_notice(root=ROOT):
    """Warning line when the private/ module is absent: V7 then runs without the closed-source map (manual check)."""
    if (Path(root) / "private/brain/closed-sources.yaml").exists():
        return None
    return "visibility: V7 skipped (private/ module absent): manual check with the module required"


def load_deny():
    p = ROOT / "rules/deny.hmac"
    if not p.exists():
        return set()
    return {l.strip() for l in p.read_text().splitlines() if l.strip() and not l.startswith("#")}


def build_deny(key):
    src = ROOT / "private/rules/deny-terms.yaml"
    if not src.exists():
        print("private/rules/deny-terms.yaml missing (check out private/)"); return 1
    terms = ld(src) or []
    grams = set()
    for x in terms:
        ws = norm(str(x))
        if ws:
            grams.add(" ".join(ws))
            if len(ws) == 1:
                grams.update(stems(ws))  # Russian case endings: a closed surname in any grammatical case
    out = sorted(hmac.new(key, g.encode(), hashlib.sha256).hexdigest() for g in grams)
    (ROOT / "rules/deny.hmac").write_text("# ADR-0009 V5: HMAC-SHA256 of closed terms; key = MEMORY_DENY_KEY. Rebuild: tools/check_visibility.py --build-deny\n" + "\n".join(out) + "\n")
    print(f"deny.hmac: {len(out)} terms"); return 0


def selftest():
    fx = ROOT / "tools/fixtures/visibility"
    key = b"selftest-key"
    deny = {hmac.new(key, b"ivan testovich", hashlib.sha256).hexdigest()}
    e_good, _ = check(fx / "good", deny, key)
    e_bad, _ = check(fx / "bad", deny, key)
    need = {"V1", "V2", "V3", "V4", "V5", "V7"}
    got = {e.split()[0] for e in e_bad}
    kinds = {e.split()[2] for e in e_bad if e.startswith("V4")}
    ok = not e_good and need <= got and {"bin-iin", "email", "amount", "iban", "contract-no"} <= kinds
    print(f"selftest: good {len(e_good)} errors (want 0); bad {len(e_bad)} errors, rules {sorted(got)}, leak kinds {sorted(kinds)}")
    for e in e_good:
        print("  unexpected", e)
    print("selftest", "ok" if ok else "FAILED")
    return 0 if ok else 1


def main(a):
    if a == ["--selftest"]:
        return selftest()
    key = os.environ.get("MEMORY_DENY_KEY", "").encode() or None
    a = [x for x in a] 
    if a == ["--build-deny"]:
        if not key:
            print("MEMORY_DENY_KEY not set"); return 1
        return build_deny(key)
    if a[:1] == ["--files"]:
        err = check_files(a[1:]) if a[1:] else ["V4 --files needs at least one path"]
        print(f"visibility of {len(a) - 1} file(s): {len(err)} errors")
        for e in err[:60]:
            print("  ERROR", e)
        return 1 if err else 0
    cfg = ld(ROOT / "rules/visibility.yaml") or {}
    if os.environ.get("VIS_REQUIRE_KEY") == "1" and not key:
        print("visibility: MEMORY_DENY_KEY is required here (VIS_REQUIRE_KEY=1)"); return 1
    err, warn = check(ROOT, load_deny(), key)
    if v7_notice():
        warn.append(v7_notice())
    enforce = bool(cfg.get("enforce")) or "--enforce" in a  # CI passes --enforce: a PR cannot switch the gate off
    by = {}
    for e in err:
        by[e.split()[0]] = by.get(e.split()[0], 0) + 1
    print(f"visibility ({'enforced' if enforce else 'report only, ADR-0009 D7 pending'}): {len(err)} errors {dict(sorted(by.items()))}, {len(warn)} warnings")
    for e in err[: (60 if enforce else 10)]:
        print("  ERROR", e)
    for w in warn:
        print("  warn ", w)
    return 1 if (err and enforce) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
