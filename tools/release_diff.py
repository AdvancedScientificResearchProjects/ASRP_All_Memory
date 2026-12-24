#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""List of changes of a release (ADR-0019 D5): brain/changes/<version>.yaml, its export, the feed and the corrections page.

  python3 tools/release_diff.py OLD NEW --version V           # write or refresh the draft; OLD, NEW: commits
  python3 tools/release_diff.py --verify V                    # is the list complete and current? needs OLD in the clone
  python3 tools/release_diff.py --verify V --only-listed      # urgent corrections: no other fact may differ at all

The script finds the facts and sets the class where it can. The editor sets `class: ... by: editor` for the rest, with a
reason. A refreshed draft keeps the editor's work while both wordings are unchanged. Facts that left the public tree are
printed for the owner and never written to the file. Generated from the file by build_public.py and gen_views.py:
docs/data/changes/<version>.json, docs/data/feed.json, views/corrections.md, views/ru/corrections.md.
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_quotations as quotations  # noqa: E402
import fact_versions as fv  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CHANGES = "brain/changes"
FIRST_RELEASE = "2026.12"  # published before this rule: no list of changes, no reader test
VERSION = re.compile(r"[0-9]{4}\.[0-9]{2}\.[1-9][0-9]*")
CLASSES = ("refuted", "value_fixed", "weakened", "strengthened", "added", "retired", "clarified")
ORDER = ("refuted", "value_fixed", "weakened", "clarified", "retired", "added", "strengthened")  # good news last
NEED_REASON = {"refuted", "value_fixed", "weakened", "strengthened"}
# About a work of someone else (ADR-0019 D5): one of these words, never "refuted" or "corrected".
OTHERS = {"retracted": ("retracted", "отозвано"), "not_confirmed": ("not confirmed", "не подтверждено"),
          "disputed": ("disputed", "спорно"), "not_verified": ("ASRP could not verify", "ASRP не удалось проверить")}
BANNED = re.compile(r"\b(false|fake\w*|fraud\w*|plagiar\w*)\b|\bлож(ь|н)\w*|поддел\w*|мошенн\w*|плагиат\w*", re.I)
TOP = {"version", "previous", "from", "to", "scope", "counted", "entries"}
ENTRY = {"id", "class", "by", "external", "status", "key", "old_en", "old_ru", "new_en", "new_ru", "reason_en", "reason_ru",
         "source", "successor", "others"}
RESTRICTED_EXTRA = ("old_en", "old_ru", "reason_en", "reason_ru", "others")
LABEL = {"refuted": ("Refuted", "Опровергнуто"), "value_fixed": ("Value corrected", "Исправлено значение"),
         "weakened": ("Weakened", "Ослаблено"), "strengthened": ("Strengthened", "Усилено"), "added": ("Added", "Добавлено"),
         "retired": ("Retired", "Заменён идентификатор"), "clarified": ("Clarified", "Уточнено")}
LEFT_MAP = ("Records can leave the public map for reasons of privacy or law. They are not listed here.",
            "Записи могут уйти с публичной карты из-за приватности или закона. Здесь они не перечислены.")
TEST_FAILED = ("The reader test did not pass. Published because of an urgent correction.",
               "Проверка чтением не пройдена. Опубликовано из-за срочного исправления.")
GH = "https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory"
RAW = "https://raw.githubusercontent.com/AdvancedScientificResearchProjects/ASRP_All_Memory/main/"


def order_key(version):
    return tuple(int(x) for x in str(version).split("."))


def wording(fact):
    """The wording memory.json exports, with its verdict."""
    return {f"new_{lang}": quotations.verdict(fact, ru) + " ".join((quotations.say_text(fact, ru) or "").split())
            for lang, ru in (("en", False), ("ru", True))}


def classify(old, new):
    """Class the script can be sure of, None = the editor decides, "" = only counted."""
    if old is None:
        return "added"
    a, b = old["status"], new["status"]
    if a != b:
        if b == "refuted":
            return "refuted"
        rank = {"open": 0, "stated": 1, "documented": 2, "proven": 2}
        if a in rank and b in rank and rank[a] != rank[b]:
            return "weakened" if rank[b] < rank[a] else "strengthened"
        return None
    if fv.digest([old.get("value"), old.get("unit")]) != fv.digest([new.get("value"), new.get("unit")]):
        return "value_fixed"
    if any(old.get(k) != new.get(k) for k in ("claim", "say_en", "say_ru")):
        return None
    return ""


def entry(fact_id, old, new):
    kind = classify(old, new)
    row = {"id": fact_id, "class": kind, "by": "script", "external": new["external"],
           "status": [old and old["status"], new["status"]],
           "key": fv.digest([[f and f.get(k) for k in (*fv.FIELDS, "unit", "external")] for f in (old, new)])}
    # An old wording that is, or was, closed to outside use is never repeated.
    if old and new["external"] != "no" and old["external"] != "no" and kind != "added":
        for lang, ru in (("en", False), ("ru", True)):
            row["old_" + lang] = " ".join(str(old.get("say_" + lang) or "").split())
    return row | wording(new) | {"source": str(new.get("source") or "")}


def compare(old, new, aliases):
    """old, new: {id: fact} -> (entries, counted, ids that left the public tree without a successor)."""
    entries, counted, gone = [], {"source_changed": 0, "metadata": 0}, []
    for i in sorted(old.keys() | new.keys()):
        a, b = old.get(i), new.get(i)
        if b is None:
            if aliases.get(i) in new:
                entries.append({"id": i, "class": "retired", "by": "script", "successor": aliases[i]})
            else:
                gone.append(i)
        elif a is None or classify(a, b) != "":
            entries.append(entry(i, a, b))
        elif any(a.get(k) != b.get(k) for k in ("source", "also")):
            counted["source_changed"] += 1
        elif a != b:
            counted["metadata"] += 1
    return entries, counted, gone


def merge(entries, earlier):
    """Keep the editor's class, reasons and `others` where both wordings are the ones the editor saw."""
    before = {e["id"]: e for e in earlier}
    for e in entries:
        last = before.get(e["id"])
        if not last or last.get("key") != e.get("key"):
            continue
        for k in ("reason_en", "reason_ru", "others"):
            if k in last:
                e[k] = last[k]
        if last.get("by") == "editor":
            e["class"], e["by"] = last["class"], "editor"
        if "others" in e:  # a wrong old wording of ASRP about someone else is not repeated
            e.pop("old_en", None), e.pop("old_ru", None)
    return entries


def load_aliases(root):
    path = Path(root) / "rules/id-aliases.yaml"
    rows = (yaml.safe_load(path.read_text(encoding="utf-8")) or []) if path.exists() else []
    return {a["id"]: a["superseded_by"] for a in rows if isinstance(a, dict) and a.get("kind") == "fact" and a.get("superseded_by")}


def load(root):
    """version -> document, newest first."""
    docs = {}
    for path in (Path(root) / CHANGES).glob("*.yaml"):
        docs[path.stem] = yaml.safe_load(path.read_text(encoding="utf-8"))
    return dict(sorted(docs.items(), key=lambda kv: order_key(kv[0]) if VERSION.fullmatch(kv[0]) else (0,), reverse=True))


def text(value):
    return isinstance(value, str) and bool(value.strip())


def entry_errors(e, ready):
    if not isinstance(e, dict) or not text(e.get("id")):
        return ["entry without id"]
    out, kind = [], e.get("class")
    if set(e) - ENTRY:
        out.append(f"unknown fields {sorted(set(e) - ENTRY)}")
    if kind is None:
        if ready:
            out.append("no class: the editor has to name the change")
    elif kind not in CLASSES:
        out.append(f"class {kind!r}")
    if e.get("by") not in ("script", "editor"):
        out.append("by must be script or editor")
    if kind == "retired":
        return out + ([] if text(e.get("successor")) and set(e) <= {"id", "class", "by", "successor"} else
                      ["retired takes only a successor"])
    if e.get("external") not in ("ok", "caveat", "no"):
        out.append("external")
    status = e.get("status")
    if not isinstance(status, list) or len(status) != 2:
        out.append("status needs [old, new]")
    elif kind is not None and (kind == "refuted") != (status[1] == "refuted" and status[0] not in (None, "refuted")):
        out.append("class refuted belongs to a status that became refuted")
    if not all(text(e.get(k)) for k in ("new_en", "new_ru", "source")):
        out.append("new_en, new_ru and source are required")
    if e.get("external") == "no":
        if any(k in e for k in RESTRICTED_EXTRA):
            out.append("external: no allows neither an old wording nor a reason")
        if not str(e.get("new_en")).startswith((quotations.verdict({"status": "refuted"}), "Not for outside use")):
            out.append("external: no needs the restricted wording")
    elif ready and kind in NEED_REASON and not all(text(e.get(k)) for k in ("reason_en", "reason_ru")):
        out.append(f"{kind} needs reason_en and reason_ru")
    if "others" in e:
        o = e["others"]
        if not (isinstance(o, dict) and set(o) <= {"word", "source", "date", "sides"} and o.get("word") in OTHERS):
            out.append("others: word, source, date, sides")
        else:
            if o["word"] != "not_verified" and not (text(o.get("source")) and text(o.get("date"))):
                out.append(f"others: {o['word']} needs its source and date")
            if o["word"] == "disputed" and not text(o.get("sides")):
                out.append("others: disputed names both sides")
        if "old_en" in e or "old_ru" in e:
            out.append("an old wording about someone else is not repeated")
    for k in ("reason_en", "reason_ru"):
        if BANNED.search(str(e.get(k) or "")):
            out.append(f"{k}: word not allowed in a list of changes")
    return out


def document_errors(version, doc, ready):
    if not VERSION.fullmatch(version):
        return ["file name must be a version YYYY.MM.N"]
    if not isinstance(doc, dict) or set(doc) - TOP or not isinstance(doc.get("entries"), list):
        return ["top level: " + ", ".join(sorted(TOP))]
    out = []
    if doc.get("version") != version or not text(doc.get("previous")):
        out.append("version and previous")
    if not all(re.fullmatch("[0-9a-f]{40}", str(doc.get(k))) for k in ("from", "to")):
        out.append("from and to must be full commits")
    if doc.get("scope", "full") not in ("full", "corrections"):
        out.append("scope must be full or corrections")
    if not (isinstance(doc.get("counted"), dict) and set(doc["counted"]) == {"source_changed", "metadata"}):
        out.append("counted")
    ids = [e.get("id") for e in doc["entries"] if isinstance(e, dict)]
    out += [f"{i}: listed twice" for i in sorted({i for i in ids if ids.count(i) > 1}, key=str)]
    for e in doc["entries"]:
        out += [f"{e.get('id') if isinstance(e, dict) else '?'}: {m}" for m in entry_errors(e, ready)]
    return out


def released(root):
    return [str(r["version"]) for r in yaml.safe_load((Path(root) / "changelog.yaml").read_text(encoding="utf-8")) or []]


def check(root=ROOT):
    """-> (errors, warnings). A list named in changelog.yaml must be ready; one that is not yet named is a draft."""
    errs, warns, docs, versions = [], [], load(root), released(root)
    for version, doc in docs.items():
        ready = version in versions
        errs += [f"{CHANGES}/{version}.yaml: {m}" for m in document_errors(version, doc, ready)]
        if not ready:
            warns.append(f"{CHANGES}/{version}.yaml: draft, not in changelog.yaml")
    errs += [f"changelog.yaml: {v} has no {CHANGES}/{v}.yaml" for v in versions if v != FIRST_RELEASE and v not in docs]
    return errs, warns


# ---------------------------------------------------------------- generated files
def ready_docs(root):
    versions = released(root)
    return [(v, d) for v, d in load(root).items() if v in versions]


def exported(root, version, doc):
    """The public form of one list: ordered, without the editor's working fields."""
    dates = {str(r["version"]): str(r["date"]) for r in yaml.safe_load((Path(root) / "changelog.yaml").read_text(encoding="utf-8"))}
    rows = sorted(doc["entries"], key=lambda e: (ORDER.index(e["class"]), e["id"]))
    counts = {c: n for c in ORDER if (n := sum(e["class"] == c for e in rows))} | doc["counted"]
    return {"format": "asrp.memory/changes-1", "version": version, "date": dates[version], "previous": doc["previous"],
            "scope": doc.get("scope", "full"), "counts": counts, "note_en": LEFT_MAP[0], "note_ru": LEFT_MAP[1],
            "entries": [{k: v for k, v in e.items() if k not in ("key", "by")} for e in rows]}


def exception(root, version):
    path = Path(root) / f"brain/eval/{version}.yaml"
    return bool(path.exists() and (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("exception"))


def feed(root):
    """JSON Feed 1.1, one item per release, newest first. The ids never change."""
    lists = dict(ready_docs(root))
    items = []
    for r in sorted(yaml.safe_load((Path(root) / "changelog.yaml").read_text(encoding="utf-8")),
                    key=lambda r: order_key(r["version"]), reverse=True):
        v = str(r["version"])
        item = {"id": f"asrp-memory:{v}", "url": f"{GH}/blob/main/CHANGELOG.md", "title": f"ASRP memory {v}",
                "date_published": f"{r['date']}T00:00:00Z", "language": "en"}
        if v in lists:
            pub = exported(root, v, lists[v])
            by_class = {c: [e for e in pub["entries"] if e["class"] == c] for c in ORDER}
            item["url"] = f"{GH}/releases/tag/memory-{v}"
            item["title"] += ": " + (", ".join(f"{len(by_class[c])} {LABEL[c][0].lower()}" for c in ORDER if by_class[c]) or "no changed facts")
            lines = [TEST_FAILED[0]] if exception(root, v) else []
            for c in ("refuted", "value_fixed", "weakened"):
                lines += [f"{LABEL[c][0]}: {e['new_en']} ({e['id']})" for e in by_class[c]]
            lines += [f"{LABEL[c][0]}: {len(by_class[c])}." for c in ORDER[3:] if by_class[c]]
            item["content_text"] = "\n".join([*lines, LEFT_MAP[0]])
            item["_asrp"] = {"changes": f"{RAW}docs/data/changes/{v}.json"}
        else:
            item["content_text"] = "\n".join(r["en"])
        items.append(item)
    return {"version": "https://jsonfeed.org/version/1.1", "title": "ASRP memory: releases and corrections",
            "home_page_url": GH, "feed_url": f"{RAW}docs/data/feed.json", "language": "en",
            "authors": [{"name": "Advanced Scientific Research Projects LLC", "url": "https://asrp.tech"}], "items": items}


def data_files(root=ROOT):
    """{repo path: text} for docs/data."""
    dump = lambda x: json.dumps(x, ensure_ascii=False, indent=1) + "\n"
    out = {f"docs/data/changes/{v}.json": dump(exported(root, v, d)) for v, d in ready_docs(root)}
    return out | {"docs/data/feed.json": dump(feed(root))}


def corrections_page(root, tr, prefix):
    """views/corrections.md: refuted and fixed claims, newest release first."""
    esc = lambda s: re.sub(r"([\\`*_\[\]<>|~])", r"\\\1", str(s))
    lines = ["# " + tr("Corrections", "Исправления"), "",
             tr("Claims that a release of this memory refuted or whose value it corrected, newest first. The other changes are in "
                "the JSON file of each release.",
                "Утверждения, которые выпуск этой памяти опроверг или в которых исправил значение, новые сверху. Остальные изменения — "
                "в JSON-файле каждого выпуска."), "",
             tr(*LEFT_MAP), "", f"[{tr('Feed (JSON Feed)', 'Лента (JSON Feed)')}]({prefix}docs/data/feed.json) · "
             + f"[{tr('Changelog', 'Журнал изменений')}]({prefix}{tr('CHANGELOG.md', 'CHANGELOG.ru.md')})", ""]
    docs = ready_docs(root)
    if not docs:
        lines += [tr("No release with a list of changes yet.", "Выпуска со списком изменений пока нет."), ""]
    lang = tr("en", "ru")
    for v, doc in docs:
        pub = exported(root, v, doc)
        lines += [f"## {v} — {pub['date']}", ""]
        if exception(root, v):
            lines += [tr(*TEST_FAILED), ""]
        lines += [f"[{tr('All changes of this release', 'Все изменения выпуска')}]({prefix}docs/data/changes/{v}.json)", ""]
        rows = [e for e in pub["entries"] if e["class"] in ("refuted", "value_fixed")]
        if not rows:
            lines += [tr("Nothing refuted and no value corrected.", "Опровергнутых утверждений и исправленных значений нет."), ""]
        for e in rows:
            word = tr(*OTHERS[e["others"]["word"]]) if "others" in e else tr(*LABEL[e["class"]])
            lines += [f"### `{e['id']}` · {word}", ""]
            if e.get("old_" + lang):
                lines += [f"- {tr('Was', 'Было')}: ~~{esc(e['old_' + lang])}~~"]
            lines += [f"- {tr('Now', 'Стало')}: {esc(e['new_' + lang])}"]
            if e.get("reason_" + lang):
                lines += [f"- {tr('Reason', 'Причина')}: {esc(e['reason_' + lang])}"]
            if "others" in e and e["others"].get("source"):
                o = e["others"]
                lines += [f"- {tr('Shown by', 'Основание')}: {esc(o['source'])}, {esc(o['date'])}" + (f". {esc(o['sides'])}" if o.get("sides") else "")]
            lines += [f"- {tr('Source', 'Источник')}: `{e['source'].replace('`', '')}`", ""]
    return "\n".join(lines).rstrip() + "\n"


# ---------------------------------------------------------------- command line
def snapshots(repo, old, new):
    return ({i: row[0] for i, row in repo.snapshot(rev).items()} for rev in (old, new))


def verify(repo, root, version, only_listed=False):
    """The list against git and the working tree: nothing missing, nothing outdated."""
    doc = load(root).get(version)
    if doc is None:
        return [f"{CHANGES}/{version}.yaml is missing"]
    old = {i: row[0] for i, row in repo.snapshot(doc["from"]).items()}
    new = {}
    for path in sorted((Path(root) / fv.FACTS).glob("*.yaml")):
        d = yaml.load(path.read_text(encoding="utf-8"), fv.Loader) or {}
        new.update({f["id"]: f for f in d.get("facts") or [] if f.get("visibility", d.get("visibility")) == "public"})
    entries, counted, gone = compare(old, new, load_aliases(root))
    have = {e["id"]: e for e in doc["entries"]}
    out = [f"{e['id']}: changed, not listed" for e in entries if e["id"] not in have]
    out += [f"{e['id']}: changed after the list was made" for e in entries
            if e["id"] in have and have[e["id"]].get("key") != e.get("key")]
    out += [f"{i}: listed, but not changed" for i in sorted(have.keys() - {e["id"] for e in entries})]
    if doc["counted"] != counted:
        out.append(f"counted: {doc['counted']}, found {counted}")
    if only_listed or doc.get("scope") == "corrections":
        out += [f"{i}: differs from {doc['previous']} but is not a listed correction" for i in sorted(old.keys() | new.keys())
                if old.get(i) != new.get(i) and i not in have and i not in gone]
        out += [f"{len(gone)} facts left the public tree; a release of corrections may not remove facts"] if gone else []
    return out


def main(argv):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("old", nargs="?")
    p.add_argument("new", nargs="?")
    p.add_argument("--version")
    p.add_argument("--previous", help="version of OLD; the latest in changelog.yaml by default")
    p.add_argument("--scope", choices=("full", "corrections"), default="full")
    p.add_argument("--verify", metavar="V")
    p.add_argument("--only-listed", action="store_true")
    a = p.parse_args(argv)
    try:
        with fv.Repo() as repo:
            if a.verify:
                problems = verify(repo, ROOT, a.verify, a.only_listed)
                for m in problems:
                    print("ERROR", m)
                print(f"release_diff --verify {a.verify}: {len(problems)} errors")
                return 1 if problems else 0
            if not (a.old and a.new and a.version and VERSION.fullmatch(a.version)):
                p.error("OLD, NEW and --version YYYY.MM.N are required")
            old_sha, new_sha = (repo.git("rev-parse", "--verify", r + "^{commit}").strip() for r in (a.old, a.new))
            old, new = snapshots(repo, old_sha, new_sha)
    except fv.Problem as exc:
        print(f"release_diff: {exc}", file=sys.stderr)
        return 2
    entries, counted, gone = compare(old, new, load_aliases(ROOT))
    path = ROOT / CHANGES / f"{a.version}.yaml"
    earlier = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("entries", []) if path.exists() else []
    entries = merge(entries, earlier)
    previous = a.previous or max((v for v in released(ROOT) if v != a.version), key=order_key)
    doc = {"version": a.version, "previous": previous, "from": old_sha, "to": new_sha, "scope": a.scope,
           "counted": counted, "entries": entries}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")
    for c in (*CLASSES, None):
        print(f"{c or 'no class yet'}: {sum(e['class'] == c for e in entries)}")
    print(f"counted only: {counted}")
    # For the owner only; the list and the page never name them.
    print(f"left the public tree: {len(gone)}" + "".join(f"\n  {i} ({old[i]['status']}){' NEEDS CONSENT OF THE OWNER' if old[i]['status'] == 'refuted' else ''}" for i in gone))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
