#!/usr/bin/env python3
"""Phase 3 seed: build entities.yaml from v1 entity pages + aliases.md + study/course/patent maps.

    python3 tools/migrate_entities.py      # writes entities.yaml (merges, never drops existing rows)

v1 `type` → v2 `kind` mapping; v1 slug becomes the stable id. Rows already in entities.yaml keep their
hand edits (only empty fields are filled). Output is sorted by id.
"""
import re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
V1 = ROOT / "archive/v1"  # v1 lives here since phase 7
KIND = {"project": "project", "channel": "channel", "institution": "organization",
        "person·external": "person", "person·team": "person", "patent": "patent-application",
        "publication": "work", "outreach": "event", "funding-source": "organization",
        "theory-anchor": "idea", "cluster": "direction", "event": "event", "legal-entity": "legal-entity",
        "tooling-class": "method", "accreditation": "ip-record", "legal-disclosure": "ip-record"}
CLUSTER_DIR = {"education": "education", "science": "science", "media": "media", "rnd": "rnd",
               "consciousness": "consciousness", "commerce": "commerce"}


def front(p: Path):
    t = p.read_text(errors="ignore")
    m = re.match(r"---\n(.*?)\n---", t, re.S)
    if not m:
        return {}
    try:
        return yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return {}


def main():
    out = ROOT / "entities.yaml"
    rows = {r["id"]: r for r in (yaml.safe_load(out.read_text()) or [])} if out.exists() else {}
    seen = {}
    for p in sorted((V1 / "maps/entities").glob("*.md")):
        fm = front(p)
        title = str(fm.get("title", p.stem))
        ids = {k: v for k, v in (fm.get("ids") or {}).items() if v}
        seen[p.stem] = {"id": p.stem, "name": title, "name_ru": fm.get("title_ru"), "aliases": [],
                        "kind": KIND.get(fm.get("type"), "concept"), "v1_type": fm.get("type"),
                        "direction": CLUSTER_DIR.get(fm.get("cluster")), "status": "unknown",
                        "ids": ids or None, "since": None, "home": None,
                        "v1": f"maps/entities/{p.name}", "v1_status": fm.get("status")}
    for sub, kind in (("studies", "study"), ("courses", "work"), ("patents", "patent-application"),
                      ("articles", "work")):
        for p in sorted((V1 / "maps" / sub).glob("*.md")):
            if p.stem in ("README", "index"):
                continue
            fm = front(p)
            sid = p.stem if p.stem not in seen else p.stem
            r = seen.setdefault(sid, {"id": sid, "name": str(fm.get("title", sid)), "name_ru": fm.get("title_ru"),
                                      "aliases": [], "kind": kind, "direction": CLUSTER_DIR.get(fm.get("cluster")),
                                      "status": "unknown", "ids": None, "since": None, "home": None,
                                      "v1": f"maps/{sub}/{p.name}", "v1_status": fm.get("status")})
            r.setdefault("v1_extra", []).append(f"maps/{sub}/{p.name}") if r.get("v1") != f"maps/{sub}/{p.name}" else None
    for line in (V1 / "materials/aliases.md").read_text().splitlines():
        m = re.match(r"\|\s*([a-z0-9][a-z0-9-]+)\s*\|\s*(.+?)\s*\|\s*$", line)
        if not m or m.group(1) == "slug":
            continue
        r = seen.setdefault(m.group(1), {"id": m.group(1), "name": m.group(1), "aliases": [], "kind": "concept",
                                          "status": "unknown", "v1": "materials/aliases.md"})
        r["aliases"] = sorted({a.strip() for a in m.group(2).split(";") if a.strip()})
    for k, v in seen.items():
        cur = rows.get(k)
        if cur is None:
            rows[k] = {kk: vv for kk, vv in v.items() if vv not in (None, [], {})}
        else:
            for kk, vv in v.items():
                if cur.get(kk) in (None, [], {}, "unknown") and vv not in (None, [], {}):
                    cur[kk] = vv
    out.write_text("# Neurons of the ASRP brain (schema: schema/README.md §1). Seeded from v1 by tools/migrate_entities.py.\n"
                   + yaml.safe_dump(sorted(rows.values(), key=lambda r: r["id"]), allow_unicode=True,
                                    sort_keys=False, width=120))
    kinds = {}
    for r in rows.values():
        kinds[r.get("kind")] = kinds.get(r.get("kind"), 0) + 1
    print(len(rows), "entities;", dict(sorted(kinds.items(), key=lambda x: -x[1])))


if __name__ == "__main__":
    sys.exit(main())
