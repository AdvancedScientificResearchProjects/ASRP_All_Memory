#!/usr/bin/env python3
"""
gen-material-links.py — карты связей МАТЕРИАЛОВ (статей) двух уровней.

Вход:  materials/harvest/material-links-*.json — записи читающих агентов (формат: materials/harvest/BRIEF.md,
       раздел «Material links»): по каждой статье серия / перевод / тема / внутренние ссылки (уровень 1 — внутри
       проекта) и ссылки на курс / исследование / патент / сущность (уровень 2 — между проектами).
Проверка: каждая связь уровня 2 и каждая внутренняя ссылка несёт дословную цитату; цитата ищется точным
       поиском в названном файле статьи. Не найдена → связь НЕ публикуется (счётчик в шапке карты).
       Если субмодуль-источник не инициализирован, проверка невозможна — скрипт останавливается.
Выход: maps/articles/<project>.md — карта проекта (серии, темы, таблица «статья → связи»);
       maps/articles/README.md — сводка и обратный разрез «исследование / курс / патент → статьи»;
       блок <!-- materials:start --> … <!-- materials:end --> на страницах досье (maps/studies|courses|patents)
       и entity-страницах: какие статьи школы и СМИ о них рассказывают.
Без сети и без LLM. Запуск: python3 scripts/gen-material-links.py
"""
import json
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HARVEST = ROOT / "materials" / "harvest"
OUT = ROOT / "maps" / "articles"
PROJECTS = {  # corpus key -> (file stem, title, title_ru, documents dir, cluster MOC)
    "school": ("school", "School articles — material links", "Статьи школы Arcanum12th — связи материалов",
               "sources/knowledge/arcanum12th-documents/documents", "education"),
    "media": ("media", "ASRP.media articles — material links", "Статьи ASRP.media — связи материалов",
              "sources/knowledge/media-documents/documents", "media"),
}
LEVEL_DIR = {"course": "courses", "study": "studies", "patent": "patents", "entity": "entities"}
LEVEL_RU = {"course": "курс", "study": "исследование", "patent": "патент", "entity": "сущность"}
REL_RU = {"fragment-of": "фрагмент курса", "promotes": "продвигает", "popularises": "популярно излагает",
          "reports": "сообщает о результатах", "describes": "описывает", "interviews": "интервью",
          "cites": "цитирует", "mentions": "упоминает", "same-topic": "та же тема", "continues": "продолжает",
          "republished": "перепечатка"}
TODAY = date.today().isoformat()


def norm(s):
    return re.sub(r"\s+", " ", s.replace(" ", " ")).strip().lower()


_TEXT = {}


def quote_ok(docs, slug, qfile, quote):
    if not quote or not quote.strip():
        return False
    d = ROOT / docs / slug
    files = [d / qfile] if qfile and (d / qfile).is_file() else []
    files += [f for f in sorted(d.glob("*.md")) + [d / "metadata.yaml"] if f not in files and f.is_file()]
    q = norm(quote).strip("\"'«»“”.,;: ")
    for f in files:
        if f not in _TEXT:
            _TEXT[f] = norm(f.read_text(encoding="utf-8", errors="ignore"))
        if q and q in _TEXT[f]:
            return True
    return False


def load():
    data = defaultdict(lambda: {"articles": {}, "notes": [], "cross": []})
    for f in sorted(HARVEST.glob("material-links-*.json")):
        key = f.stem.replace("material-links-", "").split("-")[0]
        if key not in PROJECTS:
            sys.exit(f"gen-material-links: неизвестный корпус в имени {f.name}")
        j = json.loads(f.read_text(encoding="utf-8"))
        for a in j.get("articles", []):
            data[key]["articles"][a["slug"]] = a
        data[key]["notes"] += j.get("notes", [])
        data[key]["cross"] += j.get("cross_corpus", [])
    return data


def target_path(level, target):
    p = ROOT / "maps" / LEVEL_DIR[level] / f"{target}.md"
    return p if p.exists() else None


def title_of(p):
    m = re.search(r'^title_ru: "(.*)"$', p.read_text(encoding="utf-8"), re.M) or \
        re.search(r'^title: "(.*)"$', p.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else p.stem


def short(t, n=90):
    t = t.replace("|", "/").strip()
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def main():
    data = load()
    if not data:
        sys.exit("gen-material-links: нет materials/harvest/material-links-*.json")
    OUT.mkdir(parents=True, exist_ok=True)
    reverse = defaultdict(list)      # (level, target) -> [(project, slug, title, rel)]
    stats = {}
    dropped_all = []

    for key, (stem, title, title_ru, docs, cluster) in PROJECTS.items():
        if key not in data:
            continue
        if not (ROOT / docs).is_dir() or not any((ROOT / docs).iterdir()):
            sys.exit(f"gen-material-links: {docs} не инициализирован — цитаты проверить нельзя "
                     f"(git submodule update --init --checkout --depth 1 {docs.rsplit('/', 1)[0]})")
        arts = data[key]["articles"]
        arts = {s: a for s, a in arts.items() if (ROOT / docs / s).is_dir()}
        kept, dropped = 0, []
        for slug, a in arts.items():
            good = []
            for ln in a.get("links") or []:
                lvl, tgt = ln.get("level"), ln.get("target", "")
                if lvl not in LEVEL_DIR or not target_path(lvl, tgt):
                    dropped.append((slug, f"{lvl}:{tgt}", "нет такой страницы"))
                elif not quote_ok(docs, slug, ln.get("quote_file", ""), ln.get("quote", "")):
                    dropped.append((slug, f"{lvl}:{tgt}", "цитата не найдена в тексте"))
                else:
                    good.append(ln)
                    reverse[(lvl, tgt)].append((stem, slug, a.get("title", slug), ln.get("rel", "mentions")))
            a["links"] = good
            kept += len(good)
            refs = []
            for r in a.get("internal_refs") or []:
                if r.get("slug") in arts and r["slug"] != slug and quote_ok(docs, slug, r.get("quote_file", ""), r.get("quote", "")):
                    refs.append(r["slug"])
                else:
                    dropped.append((slug, f"статья:{r.get('slug')}", "ссылка не подтверждена"))
            a["internal_refs"] = sorted(set(refs))
            if a.get("translation_of") and a["translation_of"] not in arts:
                a["translation_of"] = ""

        series = defaultdict(list)
        for slug, a in arts.items():
            s = a.get("series")
            if s and s.get("id"):
                series[s["id"]].append((s.get("part") if isinstance(s.get("part"), (int, float)) else 999, slug, s.get("title", "")))
        series = {k: sorted(v) for k, v in series.items() if len(v) > 1}
        themes = defaultdict(list)
        for slug, a in arts.items():
            if a.get("theme"):
                themes[a["theme"]].append(slug)
        themes = {k: sorted(v) for k, v in themes.items() if len(v) > 1}

        link = lambda s: f"[{short(arts[s].get('title', s), 80)}](../../{docs}/{s}/)"
        L = ["---", f'title: "{title}"', f'title_ru: "{title_ru}"', "type: moc", "lang: ru",
             f'source: "{docs}"', f"cluster: {cluster}", "status: draft", f"updated: {TODAY}", "---", "",
             f"# {title_ru}", "",
             f"> Сгенерировано `scripts/gen-material-links.py` из `materials/harvest/material-links-{stem}*.json` "
             "(записи читающих агентов). НЕ редактировать руками. Каждая связь уровня 2 подтверждена дословной "
             "цитатой из текста статьи (проверено точным поиском); цитаты — в JSON-записях. `status: draft` — "
             "связи не просмотрены владельцем.", "",
             f"Статей: {len(arts)} · серий: {len(series)} · тематических групп: {len(themes)} · связей с курсами, "
             f"исследованиями, патентами и сущностями: {kept} · отброшено непроверенных: {len(dropped)}.", "",
             "Два уровня: **1 — внутри проекта** (серии, переводы, темы, взаимные ссылки статей); "
             "**2 — между проектами** (статья → курс школы, исследование, патент, сущность экосистемы). "
             "Обратный разрез «исследование → статьи» — [README](README.md).", "",
             "## Уровень 1 — серии", ""]
        if not series:
            L.append("Серий из нескольких частей не найдено.")
        for sid, parts in sorted(series.items()):
            L += [f"### {parts[0][2] or sid} (`{sid}`, частей: {len(parts)})", ""]
            for part, slug, _ in parts:
                L.append(f"{'—' if part == 999 else int(part)}. {link(slug)}")
            L.append("")
        L += ["", "## Уровень 1 — тематические группы", ""]
        for th, slugs in sorted(themes.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            L += [f"### `{th}` ({len(slugs)})", ""] + [f"- {link(s)}" for s in slugs] + [""]
        tr = [(s, a["translation_of"]) for s, a in sorted(arts.items()) if a.get("translation_of")]
        if tr:
            L += ["## Уровень 1 — переводы (отдельные папки одной статьи)", ""]
            L += [f"- {link(s)} ↔ {link(t)}" for s, t in tr] + [""]
        refs = [(s, a["internal_refs"]) for s, a in sorted(arts.items()) if a["internal_refs"]]
        if refs:
            L += ["## Уровень 1 — статьи, которые ссылаются друг на друга", ""]
            L += [f"- {link(s)} → " + " · ".join(link(r) for r in rs) for s, rs in refs] + [""]

        L += ["## Уровень 2 — статья → курс / исследование / патент / сущность", "",
              "| Статья | Тип | Связи |", "|---|---|---|"]
        for slug, a in sorted(arts.items(), key=lambda kv: kv[1].get("title", kv[0]).lower()):
            if not a["links"]:
                continue
            cells = []
            for ln in a["links"]:
                p = target_path(ln["level"], ln["target"])
                cells.append(f"{REL_RU.get(ln.get('rel'), ln.get('rel', ''))} → "
                             f"[{short(title_of(p), 60)}](../{LEVEL_DIR[ln['level']]}/{ln['target']}.md) ({LEVEL_RU[ln['level']]})")
            L.append(f"| {link(slug)} | {a.get('kind') or ''} | " + "<br>".join(cells) + " |")
        lone = sorted(s for s, a in arts.items() if not a["links"])
        L += ["", f"## Статьи без связей уровня 2 ({len(lone)})", "",
              "Текст не называет ни курс, ни исследование, ни патент, ни сущность экосистемы (общие учебные и "
              "авторские материалы):", ""] + [f"- {link(s)} — {short(arts[s].get('summary', ''), 140)}" for s in lone] + [""]
        if data[key]["notes"]:
            L += ["## Замечания читающих агентов (на решение владельца)", ""] + [f"- {n}" for n in data[key]["notes"]] + [""]
        (OUT / f"{stem}.md").write_text("\n".join(L), encoding="utf-8")
        stats[stem] = (len(arts), len(series), len(themes), kept, len(dropped))
        dropped_all += [(stem,) + d for d in dropped]

    # cross-corpus (media <-> school)
    cross = []
    for c in data.get("media", {}).get("cross", []):
        fa, ta = data["media"]["articles"].get(c.get("from")), data.get("school", {}).get("articles", {}).get(c.get("to"))
        if fa and ta and quote_ok(PROJECTS["media"][3], c["from"], c.get("quote_file", ""), c.get("quote", "")):
            cross.append((c["from"], c["to"], c.get("rel", "same-topic"), fa.get("title"), ta.get("title")))

    # README with the reverse cut
    L = ["---", 'title: "Material links — articles by project"', 'title_ru: "Связи материалов — статьи по проектам"',
         "type: moc", "lang: ru", 'source: "scripts/gen-material-links.py"', "status: draft", f"updated: {TODAY}", "---", "",
         "# maps/articles/ — связи материалов", "",
         "> Сгенерировано `scripts/gen-material-links.py`. Сначала связи **внутри проекта** (серии, темы), затем "
         "**между проектами** (статья → курс, исследование, патент, сущность). Каждая связь уровня 2 проверена "
         "дословной цитатой из статьи.", "",
         "| Проект | Карта | Статей | Серий | Тем | Связей уровня 2 | Отброшено |", "|---|---|---|---|---|---|---|"]
    for stem, (n, s, t, k, d) in stats.items():
        L.append(f"| {stem} | [{stem}.md]({stem}.md) | {n} | {s} | {t} | {k} | {d} |")
    L += ["", "## Обратный разрез: что → какие статьи об этом", ""]
    for lvl in ("study", "patent", "course", "entity"):
        rows = sorted(((t, v) for (l, t), v in reverse.items() if l == lvl), key=lambda kv: (-len(kv[1]), kv[0]))
        if not rows:
            continue
        L += [f"### {LEVEL_RU[lvl].capitalize()} → статьи", ""]
        for tgt, v in rows:
            p = target_path(lvl, tgt)
            L.append(f"- [{short(title_of(p), 70)}](../{LEVEL_DIR[lvl]}/{tgt}.md) — {len(v)}: " + " · ".join(
                f"[{short(t, 50)}](../../{PROJECTS[pr][3]}/{s}/) ({pr}, {REL_RU.get(r, r)})" for pr, s, t, r in sorted(v)))
        L.append("")
    if cross:
        L += ["## СМИ ↔ школа (одна тема в двух проектах)", ""]
        L += [f"- [{short(ft, 60)}](../../{PROJECTS['media'][3]}/{f}/) — {REL_RU.get(r, r)} — "
              f"[{short(tt, 60)}](../../{PROJECTS['school'][3]}/{t}/)" for f, t, r, ft, tt in cross] + [""]
    if dropped_all:
        L += ["## Отброшенные связи (не прошли проверку)", "", "| Проект | Статья | Цель | Причина |", "|---|---|---|---|"]
        L += [f"| {p} | `{s}` | `{t}` | {why} |" for p, s, t, why in dropped_all] + [""]
    (OUT / "README.md").write_text("\n".join(L), encoding="utf-8")

    # blocks on target pages
    pat = re.compile(r"<!-- materials:start -->.*?<!-- materials:end -->\n?\n?", re.S)
    touched = 0
    for lvl, d in LEVEL_DIR.items():
        for f in sorted((ROOT / "maps" / d).glob("*.md")):
            s = f.read_text(encoding="utf-8")
            v = reverse.get((lvl, f.stem))
            new = pat.sub("", s)
            if v:
                rows = "\n".join(f"- [{short(t, 90)}](../../{PROJECTS[pr][3]}/{sl}/) — {pr}, {REL_RU.get(r, r)}"
                                 for pr, sl, t, r in sorted(v))
                block = ("<!-- materials:start -->\n## Статьи школы и СМИ об этом\n\n"
                         "Связи подтверждены цитатой из статьи (`maps/articles/README.md`).\n\n"
                         f"{rows}\n<!-- materials:end -->\n")
                if "\n---\n_Сгенерировано" in new:
                    new = new.replace("\n---\n_Сгенерировано", "\n" + block + "\n---\n_Сгенерировано", 1)
                else:
                    new = new.rstrip("\n") + "\n\n" + block
            if new != s:
                f.write_text(new, encoding="utf-8")
                touched += 1
    print(f"gen-material-links: {stats} · cross {len(cross)} · dropped {len(dropped_all)} · pages touched {touched}")


if __name__ == "__main__":
    main()
