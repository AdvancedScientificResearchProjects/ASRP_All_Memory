#!/usr/bin/env python3
"""Every number on the showcase pages and diagrams is computed here, from the repository itself.

    python3 tools/facts.py            # print all facts

`facts()` returns a flat dict of strings. tools/build_facts.py writes them into the pages
(markers `<!--n:key-->value<!--/n-->`); tools/build_visuals.py draws diagrams from the same dict.
Nothing is copied from older prose. Standard library only (frontmatter is read with a tiny parser,
so the tool also runs in CI without PyYAML).
"""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLUSTERS = ["education", "science", "media", "rnd", "consciousness", "commerce"]
# groups of the golden set, by question-id prefix (see investigations/2026-11-19-agent-navigability.md)
GROUPS = [("facts", "Факты"), ("overview", "Обзор и проекты"), ("depth", "Глубина")]
INVESTIGATION = "investigations/2026-11-19-agent-navigability.md"


def p_(*a):
    return os.path.join(ROOT, *a)


def p(*a):
    return os.path.join(ROOT, *a)


def read(rel):
    return open(p(rel), encoding="utf-8").read()


def frontmatter(rel):
    t = read(rel)
    if not t.startswith("---"):
        return {}
    end = t.find("\n---", 3)
    out = {}
    for ln in t[3:end].split("\n"):
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", ln)
        if m:
            out[m.group(1)] = m.group(2).strip().strip('"')
    return out


def group_of(qid):
    """M* (meaning-layer questions) are overview-type: they ask what ASRP is / how projects connect."""
    return "depth" if qid.startswith("D") else "overview" if qid[0] in "SM" else "facts"


def pct(x):
    return "%.1f" % (100 * x)


def investigation_before():
    """'Before' numbers: the group table of the investigation note (the pre-work state was re-judged
    against the current golden set, so .eval/results/base-haiku.json - 36 questions judged by the old
    set - cannot reproduce them). Returns {group: (runs, correct%, false%, canon%, calls, files)}."""
    rows = {}
    text = read(INVESTIGATION)
    names = {"Факты": "facts", "Обзор и проекты": "overview", "Глубина": "depth", "Все 52 вопроса": "all"}
    for ln in text.split("\n"):
        if not ln.startswith("|"):
            continue
        cells = [c.strip().strip("*") for c in ln.strip().strip("|").split("|")]
        key = next((v for k, v in names.items() if cells[0].startswith(k)), None)
        if key and len(cells) >= 7 and "→" in cells[2]:
            num = lambda c, i: float(re.sub(r"[^\d.]", "", c.split("→")[i].replace("%", "")))
            rows[key] = {"runs": int(cells[1].split("→")[0]), "correct": num(cells[2], 0), "false": num(cells[3], 0),
                         "canon": num(cells[4], 0), "calls": num(cells[5], 0), "files": num(cells[6], 0)}
    return rows


BEFORE_RESULTS = ".eval/results/final-haiku.json"      # previous run (52 questions) = "before"
AFTER_RESULTS = ".eval/results/after-meaning.json"     # current run (70 questions) = "after"


def eval_before():
    return eval_after(BEFORE_RESULTS)[0]


def eval_after(path=AFTER_RESULTS):
    d = json.load(open(p(path), encoding="utf-8"))
    acc = {}
    for r in d["rows"]:
        g = acc.setdefault(group_of(r["id"]), [0, 0, 0, 0, 0.0, 0.0])
        g[0] += 1
        g[1] += bool(r["correct"])
        g[2] += bool(r["false"])
        g[3] += bool(r.get("canon_cite"))
        g[4] += r.get("tool_calls") or 0
        g[5] += r.get("files_read") or 0
    res = {k: {"runs": v[0], "correct": 100 * v[1] / v[0], "false": 100 * v[2] / v[0], "canon": 100 * v[3] / v[0],
               "calls": v[4] / v[0], "files": v[5] / v[0]} for k, v in acc.items()}
    n = sum(v[0] for v in acc.values())
    res["all"] = {"runs": n, "correct": 100 * sum(v[1] for v in acc.values()) / n,
                  "false": 100 * sum(v[2] for v in acc.values()) / n,
                  "canon": 100 * sum(v[3] for v in acc.values()) / n,
                  "calls": sum(v[4] for v in acc.values()) / n, "files": sum(v[5] for v in acc.values()) / n}
    return res, d


def facts():
    f = {}
    # entities
    ents = sorted(glob.glob(p("maps/entities/*.md")))
    f["entities"] = str(len(ents))
    st = {"verified": 0, "draft": 0, "external-unverified": 0}
    cl = {c: 0 for c in CLUSTERS}
    for e in ents:
        fm = frontmatter(os.path.relpath(e, ROOT))
        st[fm.get("status", "")] = st.get(fm.get("status", ""), 0) + 1
        if fm.get("cluster") in cl:
            cl[fm["cluster"]] += 1
    f["ent_verified"], f["ent_draft"], f["ent_unverified"] = (str(st["verified"]), str(st["draft"]),
                                                              str(st["external-unverified"]))
    for c in CLUSTERS:
        f["ent_" + c] = str(cl[c])
    f["clusters"] = str(len(glob.glob(p("maps/clusters/*.md"))))
    # dossiers
    for k in ("studies", "patents", "courses"):
        f[k] = str(len(glob.glob(p("maps", k, "*.md"))))
    f["dossiers"] = str(sum(int(f[k]) for k in ("studies", "patents", "courses")))
    # registries
    regs = sorted(glob.glob(p("materials/*.md")))
    gen = [r for r in regs if "Сгенерировано" in open(r, encoding="utf-8").read()[:2500]]
    f["registries"] = str(len(regs))
    f["reg_generated"] = str(len(gen))
    f["reg_curated"] = str(len(regs) - len(gen))
    f["harvest_files"] = str(len([x for x in glob.glob(p("materials/harvest/*.json"))]))
    adrs = sorted(glob.glob(p("decisions/ADR-*.md")))
    f["adrs"] = str(len(adrs))
    nums = [re.search(r"ADR-(\d+)", os.path.basename(a)).group(1) for a in adrs]
    f["adr_range"] = "%s..%s" % (nums[0], nums[-1])
    # submodules
    gm = read(".gitmodules")
    paths = re.findall(r"path = (\S+)", gm)
    f["submodules"] = str(len(paths))
    f["groups"] = str(len({x.split("/")[1] for x in paths}))
    order = ["ecosystem-map", "knowledge", "courses-hub", "research-hub", "website-content", "press",
             "partnerships-hub", "commerce-hub", "legal"]
    cnt = [sum(1 for x in paths if x.split("/")[1] == g) for g in order]
    for g, n in zip(order, cnt):
        f["grp_" + g.replace("-", "_")] = str(n)
    f["grp_sum"] = " + ".join(map(str, cnt)) + " = " + str(sum(cnt))
    f["sub_none"] = str(len(re.findall(r"update = none", gm)))
    f["sub_checkout"] = str(len(paths) - int(f["sub_none"]))
    # relations ledger header
    rl = read("materials/relations-ledger.md")
    m = re.search(r"Всего связей: (\d+) · корпусов: (\d+) · кандидатов в новые сущности: (\d+)", rl)
    f["relations"], f["corpora"], f["candidates"] = m.groups()
    sec = rl.split("## Расхождения между документами")[1]
    f["conflicts"] = str(len(re.findall(r"^- \(", sec, re.M)))
    # repositories
    rp = read("materials/repositories.md")
    m = re.search(r"\*\*Итого:\*\* (\d+) репозиториев · подключено в память: (\d+) · привязано к сущности: (\d+) · "
                  r"форков: (\d+) · не классифицировано: (\d+)", rp)
    f["repos"], f["repos_mounted"], f["repos_linked"], f["repos_forks"], f["repos_unclassified"] = m.groups()
    # material links
    ar = read("maps/articles/README.md")
    tot = [0, 0]
    for proj in ("school", "media"):
        m = re.search(r"\| %s \| \[%s\.md\]\(%s\.md\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|" % (proj, proj, proj), ar)
        for key, v in zip(("articles", "series", "themes", "links", "dropped"), m.groups()):
            f["%s_%s" % (proj, key)] = v
    f["links_total"] = str(int(f["school_links"]) + int(f["media_links"]))
    f["articles_total"] = str(int(f["school_articles"]) + int(f["media_articles"]))
    # scripts, ci
    f["hub_drafts"] = str(len([x for x in glob.glob(p("maps/hub-drafts/*.md")) if not x.endswith("README.md")]))
    f["scripts"] = str(len(glob.glob(p("scripts/*.py"))))
    f["workflows"] = str(len(glob.glob(p(".github/workflows/*.yml"))))
    f["investigations"] = str(len([x for x in glob.glob(p("investigations/*.md")) if not x.endswith("README.md")]))
    m = re.search(r"([\d]+) сущностей / ([\d]+) связей", read("ECOSYSTEM_GRAPH_SEED.md"))
    f["seed_entities"], f["seed_edges"] = m.groups()
    # eval
    golden = json.load(open(p(".eval/golden.json"), encoding="utf-8"))
    f["eval_questions"] = str(len(golden))
    after, raw = eval_after()
    before = eval_before()
    f["eval_reps"] = str(raw["reps"])
    f["eval_runs"] = str(after["all"]["runs"])
    f["eval_before"] = "%.0f" % before["all"]["correct"]
    f["eval_after"] = "%.0f" % after["all"]["correct"]
    f["eval_before_1"] = "%.1f" % before["all"]["correct"]
    f["eval_after_1"] = "%.1f" % after["all"]["correct"]
    f["eval_false_before"] = "%.1f" % before["all"]["false"]
    f["eval_false_after"] = "%.1f" % after["all"]["false"]
    f["eval_calls_before"] = "%.2f" % before["all"]["calls"]
    f["eval_calls_after"] = "%.2f" % after["all"]["calls"]
    f["eval_canon_before"] = "%.1f" % before["all"]["canon"]
    f["eval_canon_after"] = "%.1f" % after["all"]["canon"]
    f["eval_index_read"] = "%.0f" % (100 * raw["index_read"])
    sn = json.load(open(p_(".eval/results/final-sonnet.json"), encoding="utf-8"))
    f["sonnet_runs"] = str(sn["n"])
    f["sonnet_correct"] = pct(sn["correct"])
    f["sonnet_false"] = pct(sn["false_claims"])
    f["sonnet_calls"] = "%.2f" % sn["avg_tool_calls"]
    f["sonnet_index_read"] = "%.0f" % (100 * sn["index_read"])
    f["eval_questions_facts"] = str(after["facts"]["runs"] // raw["reps"])
    f["eval_questions_overview"] = str(after["overview"]["runs"] // raw["reps"])
    f["eval_questions_depth"] = str(after["depth"]["runs"] // raw["reps"])
    for g, _ in GROUPS:
        f["eval_%s_before" % g] = "%.1f" % before[g]["correct"]
        f["eval_%s_after" % g] = "%.1f" % after[g]["correct"]
        f["eval_%s_false_before" % g] = "%.1f" % before[g]["false"]
        f["eval_%s_false_after" % g] = "%.1f" % after[g]["false"]
        f["eval_%s_calls_before" % g] = "%.2f" % before[g]["calls"]
        f["eval_%s_calls_after" % g] = "%.2f" % after[g]["calls"]
    # owner decisions: numbered items under the heading of the investigation note
    sec = read(INVESTIGATION).split("## Открытые решения владельца")[1].split("Не сделано")[0]
    f["owner_decisions"] = str(len(re.findall(r"^\d+\. ", sec, re.M)))
    return f


def badges(lang, F):
    """Computed shields.io badges for the README header (the URL carries the numbers)."""
    from urllib.parse import quote
    names = {"en": ("entity pages", "source submodules", "agent accuracy"),
             "ru": ("entity-страниц", "субмодулей источников", "точность агента")}[lang]
    items = [(names[0], F["entities"], "1f6feb", "Entities"), (names[1], F["submodules"], "8957e5", "Sources"),
             (names[2], "%s%% → %s%%" % (F["eval_before"], F["eval_after"]), "34d399", "Eval")]
    return "\n".join("![%s](https://img.shields.io/badge/%s-%s-%s?style=flat-square)"
                     % (alt, quote(label.replace("-", "--").replace(" ", "_"), safe="_-"), quote(msg.replace("-", "--").replace(" ", "_"), safe="_-"), col)
                     for label, msg, col, alt in items)


FACTS_RAW = None


def raw_eval():
    return eval_after(), eval_before()


if __name__ == "__main__":
    for k, v in facts().items():
        print("%-24s %s" % (k, v))
