#!/usr/bin/env python3
"""Build the interactive memory graph: graph/memory_graph.json + graph/index.html.

Stdlib only, read-only over the repo. Everything is derived from files:
  nodes  maps/entities/*.md, dossiers maps/{studies,patents,courses}/*.md, clusters maps/clusters/*.md,
         threads maps/threads/*.md + maps/company-overview.md,
         articles from materials/harvest/material-links-*.json (separate layer)
  edges  frontmatter `related`, body [[wikilinks]], materials/relations-ledger.md "Связи" rows,
         material links (article -> target). Each edge keeps provenance (path[:line], quote) and kind
         (curated | harvested | material); cluster membership is a fourth, structural kind.
The viewer template is tools/graph_viewer.html; the json is inlined so the page opens from disk.
Run: python3 tools/build_graph.py
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "graph")
WIKI = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")


def rel(p):
    return os.path.relpath(p, ROOT)


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).split("\n"):
        k = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if k:
            v = k.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] == '"':
                v = v[1:-1]
            fm[k.group(1)] = v
    return fm, text[m.end():]


def short(s, n=90):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def strip_prefix(t):
    return re.sub(r"^(Study dossier|Patent dossier|Course dossier|Досье исследования|Досье патентной заявки|Досье курса)\s*[—-]\s*", "", t)


def main():
    nodes = {}
    slug_entity = {}   # slug -> node id
    slug_dossier = {}  # slug -> [node ids]
    pages = []         # (node id, path, text-with-frontmatter-stripped, body-line-offset, fm)

    def add_page(nid, path, group, ntype_default):
        text = open(path, encoding="utf-8").read()
        fm, body = frontmatter(text)
        offset = text[: len(text) - len(body)].count("\n")
        title = strip_prefix(fm.get("title", nid)) if group != "entity" else fm.get("title", nid)
        title_ru = strip_prefix(fm.get("title_ru", "")) if group != "entity" else fm.get("title_ru", "")
        nodes[nid] = {
            "id": nid, "group": group, "label": short(title), "label_ru": short(title_ru or title),
            "type": fm.get("type", ntype_default) if group == "entity" else group,
            "cluster": fm.get("cluster", ""), "status": fm.get("status", ""),
            "path": rel(path), "updated": fm.get("updated", ""),
        }
        pages.append((nid, rel(path), body, offset, fm))

    for p in sorted(glob.glob(os.path.join(ROOT, "maps/entities/*.md"))):
        slug = os.path.basename(p)[:-3]
        slug_entity[slug] = slug
        add_page(slug, p, "entity", "entity")
    for grp in ("studies", "patents", "courses"):
        for p in sorted(glob.glob(os.path.join(ROOT, "maps", grp, "*.md"))):
            slug = os.path.basename(p)[:-3]
            nid = "%s:%s" % (grp[:-1] if grp != "courses" else "course", slug)
            slug_dossier.setdefault(slug, []).append(nid)
            add_page(nid, p, {"studies": "study", "patents": "patent-dossier", "courses": "course"}[grp], "moc")
    # meaning layer: cross-project threads + the one-page company overview (curated links only, status draft)
    for p in sorted(glob.glob(os.path.join(ROOT, "maps/threads/*.md"))) + [os.path.join(ROOT, "maps/company-overview.md")]:
        if os.path.basename(p) == "README.md" or not os.path.exists(p):
            continue
        add_page("thread:" + os.path.basename(p)[:-3], p, "thread", "moc")
    clusters = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(ROOT, "maps/clusters/*.md")))
    for c in clusters:
        nodes["cluster:" + c] = {"id": "cluster:" + c, "group": "cluster", "label": c, "label_ru": c, "type": "cluster-map",
                                 "cluster": c, "status": "", "path": "maps/clusters/%s.md" % c, "updated": ""}

    def resolve(slug, prefer=None):
        slug = slug.strip()
        if slug in slug_entity:
            return slug_entity[slug]
        ds = slug_dossier.get(slug, [])
        if prefer:
            for d in ds:
                if d.startswith(prefer + ":"):
                    return d
        if len(ds) == 1:
            return ds[0]
        if slug in clusters:
            return "cluster:" + slug
        return None

    edges = {}  # (a, b, kind) -> {"a","b","kind","items":[...]}

    def add_edge(a, b, kind, label, src, quote=""):
        if not a or not b or a == b:
            return
        key = (a, b, kind)
        e = edges.setdefault(key, {"source": a, "target": b, "kind": kind, "items": []})
        item = {"label": label, "src": src}
        if quote:
            item["quote"] = quote
        if item not in e["items"]:
            e["items"].append(item)

    # curated: frontmatter related + body wikilinks
    for nid, path, body, offset, fm in pages:
        for s in WIKI.findall(fm.get("related", "")):
            add_edge(nid, resolve(s), "curated", "related", path + " (frontmatter related)")
        for i, line in enumerate(body.split("\n")):
            for s in WIKI.findall(line):
                add_edge(nid, resolve(s), "curated", "link in text", "%s:%d" % (path, i + 1 + offset))
        if fm.get("cluster") in clusters:
            add_edge(nid, "cluster:" + fm["cluster"], "cluster", "in cluster", path + " (frontmatter cluster)")

    # harvested: relations-ledger § Связи, rows between two existing nodes
    lp = os.path.join(ROOT, "materials/relations-ledger.md")
    in_sec = False
    for ln, line in enumerate(open(lp, encoding="utf-8").read().split("\n"), 1):
        if line.startswith("## "):
            in_sec = line.startswith("## Связи")
            continue
        if not in_sec or not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        ma, mb = WIKI.fullmatch(cells[0]), WIKI.fullmatch(cells[2])
        if ma and mb:
            a, b = resolve(ma.group(1)), resolve(mb.group(1))
            add_edge(a, b, "harvested", cells[1], "materials/relations-ledger.md:%d <- %s" % (ln, cells[3].strip("`")))

    # material links: articles -> targets
    n_art = n_link = n_miss = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "materials/harvest/material-links-*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        for a in d["articles"]:
            aid = "art:" + a["slug"]
            if aid not in nodes:
                n_art += 1
                nodes[aid] = {"id": aid, "group": "article", "label": short(a.get("title", a["slug"])),
                              "label_ru": short(a.get("title", a["slug"])), "type": "article", "kind": str(a.get("kind") or ""),
                              "cluster": "", "status": "", "path": rel(f), "updated": "",
                              "theme": a.get("theme") or "", "corpus": "media" if "media" in os.path.basename(f) else "school", "summary": short(a.get("summary", ""), 240)}
            for l in a.get("links", []):
                pref = {"study": "study", "patent": "patent", "course": "course"}.get(l.get("level"))
                t = resolve(l["target"], pref)
                if t is None:
                    n_miss += 1
                    continue
                n_link += 1
                add_edge(aid, t, "material", l.get("rel", ""), "%s (%s)" % (rel(f), l.get("quote_file", "")), l.get("quote", ""))

    # derive a cluster where the page has none: dossier -> cluster of the entity it links to (most common);
    # article -> its corpus (school = education, media = media); entities without a cluster stay empty
    from collections import Counter
    for nid, n in nodes.items():
        if n["cluster"] or n["group"] not in ("study", "patent-dossier", "course"):
            continue
        votes = Counter()
        for e in edges.values():
            if e["kind"] == "cluster":
                continue
            other = e["target"] if e["source"] == nid else e["source"] if e["target"] == nid else None
            if other and nodes[other]["group"] == "entity" and nodes[other]["cluster"]:
                votes[nodes[other]["cluster"]] += 1
        if votes:
            n["cluster"] = votes.most_common(1)[0][0]
            n["cluster_derived"] = True
    for nid, n in nodes.items():
        if n["group"] == "article" and n.get("corpus"):
            n["cluster"] = {"media": "media"}.get(n["corpus"], "education")
            n["cluster_derived"] = True
    for nid, n in nodes.items():
        if n["cluster"] and n["cluster"] in clusters and n.get("cluster_derived") and n["group"] != "article":
            add_edge(nid, "cluster:" + n["cluster"], "cluster", "in cluster (derived)", n["path"] + " (derived from linked entities)")

    # drop edges to unresolved nodes already skipped; compute degree
    elist = list(edges.values())
    deg = {}
    for e in elist:
        if e["kind"] == "cluster":
            continue
        deg[e["source"]] = deg.get(e["source"], 0) + 1
        deg[e["target"]] = deg.get(e["target"], 0) + 1
    for nid, n in nodes.items():
        n["degree"] = deg.get(nid, 0)

    data = {"nodes": list(nodes.values()), "edges": elist,
            "clusters": clusters, "meta": {"generated_from": "asrp.memory working tree", "private": True}}
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "memory_graph.json"), "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    tpl = open(os.path.join(ROOT, "tools/graph_viewer.html"), encoding="utf-8").read()
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    if "/*__GRAPH_DATA__*/" not in tpl:
        sys.exit("tools/graph_viewer.html: data placeholder missing")
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(tpl.replace("/*__GRAPH_DATA__*/null", payload))

    by = lambda pred: sum(1 for n in nodes.values() if pred(n))
    ek = {}
    ei = {}
    for e in elist:
        ek[e["kind"]] = ek.get(e["kind"], 0) + 1
        ei[e["kind"]] = ei.get(e["kind"], 0) + len(e["items"])
    print("nodes: %d  (entities %d, dossiers %d, clusters %d, articles %d)" % (
        len(nodes), by(lambda n: n["group"] == "entity"),
        by(lambda n: n["group"] in ("study", "patent-dossier", "course")), len(clusters), n_art))
    print("edges: %d  by kind %s  (provenance records %s)" % (len(elist), ek, ei))
    print("material links: %d resolved, %d unresolved" % (n_link, n_miss))


if __name__ == "__main__":
    main()
