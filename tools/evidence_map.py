# SPDX-License-Identifier: MIT
"""Public evidence provenance. Never fetch a source or copy a claim into these views."""
from collections import defaultdict
import json
from pathlib import Path
import re

import yaml

if __package__:
    from .closed_sources import closed_refs
else:
    from closed_sources import closed_refs

ROOT = Path(__file__).resolve().parents[1]
PRESS = "https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.press_Documents/blob"
RELATIONS = {
    "probable_reprint": ("Probable reprint", "Вероятная перепечатка"),
    "possible_reprint": ("Possible reprint", "Возможная перепечатка"),
    "retelling": ("Preprint coverage", "Пересказ препринта"),
}
FIELDS = ("derived_from", "independent_sources")


def require(condition, reason):
    if not condition:
        # Don't echo potentially restricted IDs, source strings or field values in CI.
        raise ValueError("evidence map: " + reason)


def load():
    return yaml.safe_load((ROOT / "brain/evidence.yaml").read_text(encoding="utf-8"))


def eligible(x, entity, cards):
    """The two views have exactly the same admission rule, before any counting."""
    source = str(x.get("source") or "")
    return (entity.get("visibility") == "public" and entity.get("kind") in {"project", "work"}
            and (x["_e"], x["id"]) in cards and x.get("visibility", "public") == "public"
            and x.get("external") in {"ok", "caveat"} and x.get("status") in {"proven", "stated"}
            and x.get("say_en") and x.get("say_ru") and not x.get("amount_public")
            and source.startswith(("https://doi.org/", "https://osf.io/", "https://habr.com/",
                                   "sources/research-hub/", "sources/knowledge/", "sources/press/"))
            and not closed_refs(source) and ".." not in source and not re.search(
                r"(?i)(?:private|sensitive|/raw_data/|/data-dumps/|/participants?/|/donors?/)", source))


def validate_fields(x):
    parents = x.get("derived_from")
    require(isinstance(parents, list) and parents and all(isinstance(p, str) and p for p in parents)
            and len(set(parents)) == len(parents), "expected distinct parent IDs")
    require(type(x.get("independent_sources")) is int and x["independent_sources"] >= 0,
            "expected a non-negative integer")


def collect(config, entities, facts, cards):
    """Validate the whole graph, including parents, before exposing any rows."""
    families = config["families"]
    groups = {}
    for group, spec in families.items():
        if "reference" in spec:
            require(re.fullmatch(r"https://github\.com/AdvancedScientificResearchProjects/ASRP_Research_Hub/"
                                 r"blob/[a-f0-9]{40}/docs/studies/[a-z0-9-]+\.md#L[1-9][0-9]*", spec["reference"])
                    and not closed_refs(spec["reference"]), "invalid study reference")
        for name in spec["entities"]:
            require(name not in groups, "ambiguous entity")
            groups[name] = group
    rows = {}
    by_group = defaultdict(list)
    for x in facts:
        if not any(k in x for k in FIELDS):
            continue
        key = x["id"]
        require(x["_e"] in groups and eligible(x, entities.get(x["_e"], {}), cards),
                "annotation outside the public selection")
        require(key not in rows and key.startswith(x["_e"] + ".")
                and re.fullmatch(r"[a-z0-9.-]+", key), "invalid or duplicate fact ID")
        validate_fields(x)
        rows[key] = x
        by_group[groups[x["_e"]]].append(key)

    roots, active = {}, set()

    def resolve(key):
        require(key in rows, "missing or uncleared parent")
        require(key not in active, "dependency cycle")
        if key in roots:
            return roots[key]
        active.add(key)
        x = rows[key]
        group = groups[x["_e"]]
        found = set()
        for parent in x["derived_from"]:
            kind, _, name = parent.partition(":")
            if kind == "series":
                require(name in families[group]["series"], "unknown series")
                found.add(name)
            elif kind == "doc":
                require(config["documents"].get(name) == group, "unknown document")
            elif kind == "doi":
                require(re.fullmatch(r"10\.\d{4,9}/[a-z0-9.-]+", name)
                        and x["source"].lower() == "https://doi.org/" + name, "DOI mismatch")
            else:
                found.update(resolve(parent))
        require(found <= set(families[group]["series"]), "foreign series")
        require(len(found) == x["independent_sources"], "series count differs from provenance")
        active.remove(key)
        roots[key] = found
        return found

    for key in rows:
        resolve(key)

    repeats = defaultdict(set)
    for pair in config["external_repeats"]:
        original, repeat = pair["original"], pair["repeat"]
        require(original in roots and repeat in roots and roots[original] and len(roots[repeat]) == 1
                and roots[repeat].isdisjoint(roots[original])
                and groups[rows[original]["_e"]] == groups[rows[repeat]["_e"]], "invalid repeat")
        repeats[groups[rows[repeat]["_e"]]].update(roots[repeat])

    press = defaultdict(list)
    seen = set()
    require(re.fullmatch("[0-9a-f]{40}", config["press_commit"]), "invalid press revision")
    for item in config["press"]:
        validate_fields(item)
        doc = item["document"]
        require(doc not in seen and re.fullmatch("[a-z0-9-]+", doc)
                and item["relation"] in RELATIONS and type(item["line"]) is int and item["line"] > 0,
                "invalid press reference")
        seen.add(doc)
        require(len(item["derived_from"]) == 1 and item["independent_sources"] == 0,
                "a reprint cannot add a series")
        parent = item["derived_from"][0]
        require(parent in rows, "missing or uncleared press parent")
        press[groups[rows[parent]["_e"]]].append(item)

    result = []
    for group, spec in families.items():
        keys = sorted(by_group[group])
        require(keys, "empty selection")
        series = set().union(*(roots[k] for k in keys))
        require(series == set(spec["series"]), "unrepresented study series")
        result.append((spec, [rows[k] for k in keys], series, repeats[group], press[group]))
    return result


def render(config, groups, ru, link):
    """Return the shared summary and the detailed trace. Only IDs and typed metadata are rendered."""
    lang = "ru" if ru else "en"

    def tr(en, local):
        return local if ru else en

    summary = [tr("Selected public facts on the topics in the table only; other ASRP studies are not counted here. Series count distinct datasets, including indirect or negative results. "
                  "A series count gives no measure of confirmation. External repeats require a separate study of the same outcome. "
                  "Zero means none documented here.",
                  "Учитываются только отобранные публичные факты по темам из таблицы; другие исследования ASRP здесь не посчитаны. Серии считаются по исходным данным, включая косвенные и отрицательные результаты. "
                  "Количество серий не показывает, сколько раз подтверждён эффект. Для внешнего повтора нужна отдельная проверка того же исхода. "
                  "Ноль означает, что в выборке такой проверки нет."), "",
               tr("| Topic | Facts | Series | External repeats | Press echoes |",
                  "| Тема | Факты | Серии | Внешние повторы | Эхо в прессе |"), "|---|---:|---:|---:|---:|"]
    details = []
    facts = {x["id"]: x for _, items, *_ in groups for x in items}

    def parent_link(p):
        if p in facts:
            return link(facts[p])
        if p.startswith("doi:"):
            return f"[{p}](https://doi.org/{p[4:]})"
        return f"`{p}`"

    for spec, items, series, repeats, press in groups:
        title = spec[lang]
        summary.append(f"| {title} | {len(items)} | {len(series)} | {len(repeats)} | {len(press)} |")
        note = spec["note_" + lang]
        if "reference" in spec:
            note += f" [Research Hub]({spec['reference']})"
        details.extend(["", f"## {title}", "", note, "",
                        tr("| Fact | Status | Derived from | Series |", "| Факт | Статус | Происхождение | Серии |"),
                        "|---|---|---|---:|"])
        for x in items:
            parents = ", ".join(map(parent_link, x["derived_from"]))
            status = tr("documented", "задокументировано") if x["status"] == "proven" else tr("stated", "заявлено")
            if x["external"] == "caveat":
                status += tr(" · caveat", " · с оговоркой")
            details.append(f"| {link(x)} | {status} | {parents} | {x['independent_sources']} |")
        if press:
            details.append("")
        for item in press:
            url = f"{PRESS}/{config['press_commit']}/knowledge/documents/{item['document']}.yaml#L{item['line']}"
            label = RELATIONS[item["relation"]][ru]
            details.append(f"- [{label}]({url}) ← {parent_link(item['derived_from'][0])}")
    all_series = set().union(*(g[2] for g in groups))
    all_repeats = set().union(*(g[3] for g in groups))
    summary.append(f"| **{tr('Total', 'Всего')}** | {len(facts)} | {len(all_series)} | "
                   f"{len(all_repeats)} | {sum(len(g[4]) for g in groups)} |")
    return summary, details


def check_export(facts, path):
    """The standalone views CI job must also catch stale provenance in the JSON export."""
    def selected(rows):
        return {x["id"]: tuple(x.get(k) for k in FIELDS)
                for x in rows if any(k in x for k in FIELDS)}

    data = json.loads(path.read_text(encoding="utf-8"))
    require(selected(facts) == selected(data["facts"]), "stale export, run python3 tools/build_public.py")
