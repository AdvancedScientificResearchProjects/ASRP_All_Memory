#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""migrate_visibility — one-time split of the memory into the public tree and private/ (ADR-0009 D7).

    python3 tools/migrate_visibility.py PLAN.json            # dry run: counts only
    python3 tools/migrate_visibility.py PLAN.json --apply    # rewrite the tree (run on a branch; private/ checked out)

PLAN.json lives in the closed module, never in this repo (fact ids of closed facts are telling):
  {"neurons": {id: class}, "facts": {id: class}, "pages": {path: class}, "move_paths": [paths to private/]}
Classes: public | internal | closed. A neuron that is not public takes all its facts with it (stricter wins).
Links and usage lines go public only if every end is public. Public pages: [f:<non-public>] -> [f:private].
"""
import json, re, shutil, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
PRIV = ROOT / "private"
ORDER = {"public": 0, "internal": 1, "closed": 2}


def stricter(*cs):
    return max((c or "internal" for c in cs), key=lambda c: ORDER[c])


class D(yaml.SafeDumper):
    pass


D.add_representer(str, lambda d, s: d.represent_scalar("tag:yaml.org,2002:str", s, style="|" if "\n" in s else None))


def dump(obj):
    return yaml.dump(obj, Dumper=D, allow_unicode=True, sort_keys=False, width=120)


def main(plan_path, apply):
    plan = json.loads(Path(plan_path).read_text())
    ncls, fcls, pcls = plan["neurons"], plan["facts"], plan.get("pages", {})
    ents = yaml.safe_load((ROOT / "brain/entities.yaml").read_text())
    stats = {}
    bump = lambda k, n=1: stats.__setitem__(k, stats.get(k, 0) + n)
    # neurons
    pub_e, prv_e = [], []
    for e in ents:
        c = ncls.get(e["id"], "internal")
        e = dict(e); e["visibility"] = c
        (pub_e if c == "public" else prv_e).append(e); bump(f"neurons {c}")
    pub_ids = {e["id"] for e in pub_e}
    # facts
    pub_f = set()
    out_pub, out_prv = {}, {}
    for f in sorted((ROOT / "brain/facts").glob("*.yaml")):
        d = yaml.safe_load(f.read_text()) or {}
        eid = d.get("entity", f.stem)
        keep, move = [], []
        for x in d.get("facts") or []:
            c = stricter(fcls.get(x["id"], "internal"), ncls.get(eid, "internal"))
            if c == "public":
                keep.append(x); pub_f.add(x["id"])
            else:
                x = dict(x); x["visibility"] = c; move.append(x)
            bump(f"facts {c}")
        head = {k: v for k, v in d.items() if k != "facts"}
        if keep:
            out_pub[f] = {**head, "visibility": "public", "facts": keep}
        if move:
            out_prv[f.name] = {**head, "visibility": "internal", "facts": move}
    known = pub_ids | pub_f
    # links
    links_pub, links_prv = {}, {}
    for name in ("strong", "weak"):
        L = yaml.safe_load((ROOT / "brain/links" / f"{name}.yaml").read_text()) or []
        links_pub[name] = [l for l in L if l.get("from") in known and l.get("to") in known]
        links_prv[name] = [l for l in L if not (l.get("from") in known and l.get("to") in known)]
        bump(f"links {name} public", len(links_pub[name])); bump(f"links {name} private", len(links_prv[name]))
    # usage
    u_pub, u_prv = [], []
    for line in (ROOT / "brain/usage/log.jsonl").read_text().splitlines():
        if line.strip():
            nodes = json.loads(line).get("nodes") or []
            (u_pub if all(n in known for n in nodes) else u_prv).append(line)
    bump("usage public", len(u_pub)); bump("usage private", len(u_prv))
    # pages
    page_moves, page_edits = [], {}
    for p in sorted((ROOT / "pages").rglob("*.md")):
        rel = str(p.relative_to(ROOT)); t = p.read_text()
        m = re.search(r"^id:\s*(\S+)", t, re.M)
        c = stricter(pcls.get(rel, "internal"), ncls.get(m.group(1) if m else "", "internal"))
        bump(f"pages {c}")
        if c != "public":
            page_moves.append((p, c)); continue
        n = 0
        def sub(mm):
            nonlocal n
            if mm.group(1) in pub_f or mm.group(1) == "private":
                return mm.group(0)
            n += 1; return "[f:private]"
        t2 = re.sub(r"\[f:([^\]\s]+)\]", sub, t)
        t2 = re.sub(r"^(---\n(?:(?!---\n).*\n)*?)(?=---\n)", lambda mm: mm.group(1) if "visibility:" in mm.group(1) else mm.group(1) + "visibility: public\n", t2, count=1)
        page_edits[p] = t2; bump("page refs -> [f:private]", n)
    for k in sorted(stats):
        print(f"{k:34} {stats[k]}")
    print("move paths:", len(plan.get("move_paths", [])))
    if not apply:
        print("dry run (add --apply)"); return 0
    if not PRIV.exists():
        print("private/ is not checked out"); return 1
    # write private
    (PRIV / "brain/facts").mkdir(parents=True, exist_ok=True); (PRIV / "brain/links").mkdir(parents=True, exist_ok=True)
    (PRIV / "brain/usage").mkdir(parents=True, exist_ok=True)
    (PRIV / "brain/entities.yaml").write_text("# Non-public neurons (ADR-0009). Public ones: ../brain/entities.yaml\n" + dump(prv_e))
    for name, d in out_prv.items():
        (PRIV / "brain/facts" / name).write_text(dump(d))
    for name in ("strong", "weak"):
        (PRIV / "brain/links" / f"{name}.yaml").write_text(dump(links_prv[name]))
    (PRIV / "brain/usage/log.jsonl").write_text("\n".join(u_prv) + "\n")
    for p, c in page_moves:
        dst = PRIV / p.relative_to(ROOT); dst.parent.mkdir(parents=True, exist_ok=True)
        t = p.read_text()
        if "visibility:" not in t.split("---", 2)[1] if t.startswith("---") else True:
            t = re.sub(r"^---\n", f"---\nvisibility: {c}\n", t, count=1)
        dst.write_text(t); p.unlink()
    # write public
    (ROOT / "brain/entities.yaml").write_text("# Neurons of the ASRP brain (schema: rules/schema.md §1). Public tree only (ADR-0009).\n" + dump(pub_e))
    for f in (ROOT / "brain/facts").glob("*.yaml"):
        if f in out_pub:
            f.write_text(dump(out_pub[f]))
        else:
            f.unlink()
    for name in ("strong", "weak"):
        (ROOT / "brain/links" / f"{name}.yaml").write_text(dump(links_pub[name]))
    (ROOT / "brain/usage/log.jsonl").write_text("\n".join(u_pub) + ("\n" if u_pub else ""))
    for p, t in page_edits.items():
        p.write_text(t)
    for rel in plan.get("move_paths", []):
        src = ROOT / rel; dst = PRIV / rel
        if src.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
    print("applied")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    sys.exit(main(a[0], "--apply" in a))
