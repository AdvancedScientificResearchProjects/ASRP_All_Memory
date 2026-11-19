#!/usr/bin/env python3
"""
apply-harvest.py — превращает finding-records LLM-харвеста в связи памяти.

Вход: `materials/harvest/*.json` — записи харвеста источников (формат и правила — `materials/harvest/BRIEF.md`:
документ → сущности, типизированные связи с `evidence: path:line` и дословной цитатой, заявления).
Выход (перегенерируется целиком, руками не править):
  • `materials/relations-ledger.md` — реестр связей «A —отношение→ B · источник», кандидаты в новые
    сущности и найденные расхождения между документами;
  • на entity-страницах — блок «Что говорят источники» между <!-- harvest:start --> / <!-- harvest:end -->.

Запуск: python3 scripts/apply-harvest.py   (локально; сеть и субмодули не нужны — читает только JSON).
Связь из харвеста = «документ это говорит», НЕ подтверждённый факт; факты — в materials/identifiers.md.
"""
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENT = ROOT / "maps" / "entities"
HARV = ROOT / "materials" / "harvest"
OUT = ROOT / "materials" / "relations-ledger.md"
# Приоритет корпусов: первичные публикации выше маркетинга и прессы.
ORDER = ["patents", "studies-hyperbolic-core", "studies-hyperbolic-applied", "studies-gfs-gms-dreams",
         "studies-inspira-drift-journal", "studies-daat-crystal", "studies-axionetic-art", "studies-uap",
         "courses-science", "courses-school", "courses-engineering",
         "research-hub", "ecosystem-web", "media-documents", "press", "arcanum-docs-1", "arcanum-docs-2"]
PER_ENTITY = 16


def clean(s):
    return re.sub(r"\s+", " ", str(s)).replace("|", "/").strip()


def main():
    slugs = {f.stem for f in ENT.glob("*.md")}
    # Имя из документа → slug через materials/aliases.md (точное совпадение алиаса или алиас — начало имени).
    alias = []
    for line in (ROOT / "materials" / "aliases.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*([a-z0-9-]+)\s*\|\s*(.+?)\s*\|$", line)
        if m and m.group(1) in slugs:
            alias += [(a.strip().lower(), m.group(1)) for a in m.group(2).split(";") if len(a.strip()) >= 4]
    alias.sort(key=lambda x: -len(x[0]))

    def resolve(name):
        if name in slugs:
            return name
        low = name.lower()
        for a, sl in alias:
            if low == a or low.startswith(a + " ") or low.startswith(a + " (") or low.startswith(a + "/"):
                return sl
        return name
    rels, cands, gaps, seen = [], [], [], set()
    files = sorted(HARV.glob("*.json"), key=lambda f: ORDER.index(f.stem) if f.stem in ORDER else 99)
    for rank, f in enumerate(files):
        d = json.loads(f.read_text(encoding="utf-8"))
        for doc in d.get("docs", []):
            for r in doc.get("relations", []):
                a, b, rel, ev = resolve(clean(r.get("src", ""))), resolve(clean(r.get("dst", ""))), clean(r.get("rel", "")), clean(r.get("evidence", ""))
                if not (a and b and rel and ev) or (a not in slugs and b not in slugs):
                    continue
                key = (a, rel.lower(), b)
                if key in seen:
                    continue
                seen.add(key)
                rels.append({"a": a, "b": b, "rel": rel, "ev": ev, "rank": rank,
                             "explicit": r.get("strength") != "implied", "corpus": f.stem})
        cands += [dict(c, corpus=f.stem) for c in d.get("new_entity_candidates", [])]
        gaps += [(f.stem, clean(g)) for g in d.get("gaps_or_conflicts", [])]

    link = lambda x: f"[[{x}]]" if x in slugs else x
    L = ["---", 'title: "Relations Ledger"', 'title_ru: "Реестр связей из источников"', "type: moc", "lang: en",
         'source: "materials/harvest/BRIEF.md"', "status: draft", f"updated: {date.today().isoformat()}", "---", "",
         "# materials/relations-ledger.md — связи сущностей, найденные в документах", "",
         "> Сгенерировано `scripts/apply-harvest.py` из `materials/harvest/*.json`. НЕ редактировать руками.", "",
         "Каждая строка = «документ-источник утверждает связь A → B». Это **заявленное в документе**, не "
         "подтверждённый факт: маркетинговые тексты и пресса говорят о планах как о сделанном. Проверяемые факты — "
         "`materials/identifiers.md`; статус заявлений — `materials/claims-ledger.md`. `status: draft` — связи не "
         "прошли аппрув владельца как канон.", "",
         f"Всего связей: {len(rels)} · корпусов: {len(files)} · кандидатов в новые сущности: {len(cands)}.", "",
         "## Связи", "", "| A | отношение | B | источник (path:line / pdf:pN) | корпус |", "|---|---|---|---|---|"]
    for r in sorted(rels, key=lambda r: (r["a"] not in slugs, r["a"], r["rank"], r["b"])):
        L.append(f"| {link(r['a'])} | {r['rel']} | {link(r['b'])} | `{r['ev']}` | {r['corpus']} |")
    L += ["", "## Кандидаты в новые сущности (очередь обучения)", "",
          "Часто встречаются в источниках, но страниц в `maps/entities/` нет. Заводить — решением куратора "
          "(тип из закрытого словаря AGENTS.md; внешних частных лиц без публичной роли не заводить).", "",
          "| Название | тип (предложение) | почему | источник | упоминаний | корпус |", "|---|---|---|---|---|---|"]
    for c in sorted(cands, key=lambda c: -int(c.get("mentions") or 0)):
        L.append(f"| {clean(c.get('name'))} | {clean(c.get('type'))} | {clean(c.get('why'))[:160]} | "
                 f"`{clean(c.get('evidence'))}` | {c.get('mentions', '')} | {c['corpus']} |")
    L += ["", "## Расхождения между документами (найдено харвестом)", "",
          "Противоречия источников между собой и с каноном. Разбирать по Conflict Rule; решённое — переносить в "
          "`materials/claims-ledger.md` / `identifiers.md`.", ""]
    L += [f"- ({c}) {g}" for c, g in gaps]
    L.append("")
    OUT.write_text("\n".join(L), encoding="utf-8")

    # Досье (maps/studies, maps/patents): frontmatter `related` → на какие сущности повесить ссылку.
    dossiers = defaultdict(list)
    for d in sorted((ROOT / "maps").glob("studies/*.md")) + sorted((ROOT / "maps").glob("patents/*.md")) + sorted((ROOT / "maps").glob("courses/*.md")):
        head = d.read_text(encoding="utf-8")[:1500]
        t = re.search(r'^title_ru: "(.*)"$', head, re.M) or re.search(r'^title: "(.*)"$', head, re.M)
        m = re.search(r"^related: \[(.*)\]$", head, re.M)
        for e in re.findall(r"\[\[([a-z0-9-]+)\]\]", m.group(1) if m else ""):
            if e in slugs:
                dossiers[e].append((d.relative_to(ROOT).as_posix(), t.group(1) if t else d.stem))

    by_ent = defaultdict(list)
    for r in rels:
        for e in {r["a"], r["b"]} & slugs:
            by_ent[e].append(r)
    for slug in slugs:
        f = ENT / f"{slug}.md"
        s = f.read_text(encoding="utf-8")
        s = re.sub(r"<!-- harvest:start -->.*?<!-- harvest:end -->\n\n", "", s, flags=re.S)
        rs = sorted(by_ent.get(slug, []), key=lambda r: (r["rank"], not r["explicit"]))[:PER_ENTITY]
        if rs or dossiers.get(slug):
            rows = "\n".join(f"- {link(r['a'])} → *{r['rel']}* → {link(r['b'])} — `{r['ev']}`" for r in rs)
            dos = "".join(f"📄 **Досье по первоисточнику:** [{t}](../{p.removeprefix('maps/')}) — читай его первым: дизайн, выборка, "
                          "результаты и оговорки с путями.\n\n" for p, t in dossiers.get(slug, []))
            block = ("<!-- harvest:start -->\n## Что говорят источники\n\n" + dos +
                     f"Связи, заявленные в документах (показано {len(rs)} из {len(by_ent.get(slug, []))}; все — "
                     "`materials/relations-ledger.md`). «Документ говорит» ≠ подтверждённый факт.\n\n"
                     f"{rows}\n<!-- harvest:end -->\n\n")
            for marker in ("<!-- evidence:start -->", "\n---\n_Сгенерировано"):
                if marker in s:
                    i = s.index(marker)
                    s = s[:i] + ("" if marker.startswith("<!--") else "\n") + block.rstrip("\n") + "\n\n" + s[i:].lstrip("\n") if not marker.startswith("<!--") else s[:i] + block + s[i:]
                    break
            else:
                s = s.rstrip("\n") + "\n\n" + block.rstrip("\n") + "\n"
        f.write_text(s, encoding="utf-8")
    print(f"apply-harvest: {len(rels)} relations, {len(by_ent)} entities enriched, {len(cands)} candidates, {len(gaps)} conflicts → {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
