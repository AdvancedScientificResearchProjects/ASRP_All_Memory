#!/usr/bin/env python3
"""
lint.py — проверки курируемого слоя asrp.memory:
  (a) битые wikilinks — [[x]] на несуществующий entity-слаг/файл
  (b) сироты — entity, на который не ссылается ни один MOC (maps/home.md, maps/clusters/*.md)
  (c) отсутствие `source:` у press/contract-типов (в этой генерации: publication без ids.doi/rg)
  (d) устаревшие/несогласованные EN/RU пары (title без title_ru, или updated дата в прошлом
      относительно нескольких документов — best-effort сигнал, не истина)
  (e) ключи `ids` вне закрытого словаря схемы (AGENTS.md)

Запуск: python3 scripts/lint.py          — только отчёт, НИЧЕГО не мутирует (по умолчанию).
        python3 scripts/lint.py --fix    — дополнительно дописывает сирот в кластерные MOC
                                           (единственный мутирующий режим, включается явно).
Раньше автопривязка сирот вызывалась безусловно, из-за чего «отчётный» линт молча правил MOC
(в т.ч. на CI) — теперь мутация только под флагом. Exit code: 0 всегда (отчётный линт, не gate).
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
ENTITIES_DIR = ROOT / "maps" / "entities"
# index.md carries the "by type" cut (legal-entity/team/accreditation/…) that home→clusters
# deliberately doesn't (AGENTS.md query protocol: "юрлица/команда достижимы только отсюда") —
# it's generated straight from entity frontmatter, so counting it here can't drift/duplicate.
MOC_FILES = [ROOT / "maps" / "home.md", ROOT / "index.md"] + sorted((ROOT / "maps" / "clusters").glob("*.md"))

WIKILINK_RE = re.compile(r"\[\[([a-zA-Z0-9_-]+)\]\]")

# Закрытый словарь ключей ids (согласован с AGENTS.md §Frontmatter и генератором gen-entities.py).
ALLOWED_ID_KEYS = {"doi", "rg", "patent", "kz_patent", "pct", "us_copyright",
                   "uuid", "bin", "registry_url", "orcid", "ror"}

# (f) one-writable-home (ADR-0002) — advisory: внешний fact-key в >1 writable-реестре.
# 6 writable-домов materials/ (ADR-0002:38 + claims-ledger). Извлекаем стабильные fact-key
# (patent/DOI/copyright/ORCID/ROR/BIN) и репортим кросс-реестровые совпадения ГЛАЗУ куратора.
# ADVISORY (не gate, exit 0): факт↔claim cross-ref легален (напр. 2026/000010 в identifiers-caveat
# И в claims-ledger C1 — разные типы истины). Жёсткий gate потребовал бы owned-id-разметки (см.
# investigations/2026-07-14-m1-cheap-ingest-design §3-поправка). Здесь — сигнал, не запрет.
WRITABLE_REGISTRIES = ["identifiers", "chronology", "glossary", "channels",
                       "partnerships-registry", "claims-ledger"]
FACT_KEY_PATTERNS = [
    ("kz_patent",   re.compile(r"\b(20\d{2}/0*\d{3,4}(?:\.\d+)?)\b")),
    ("doi",         re.compile(r"\b(10\.\d{4,5}/[^\s\"'<>`)\]} ]+?)(?=[\s\"'<>`)\]}*,;]|$)")),
    ("us_copyright", re.compile(r"\b([TV]Xu\d{9})\b")),
    ("orcid",       re.compile(r"\b(000[09]-\d{4}-\d{4}-\d{3}[0-9X])\b")),
    ("ror",         re.compile(r"\b(0[0-9a-hj-km-np-tv-z]{6}\d{2})\b")),
    ("bin",         re.compile(r"\bBIN\s+\**(\d{12})\b")),
]


def parse_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    body = text[end + 4:]
    try:
        fm = yaml.safe_load(text[3:end].strip()) or {}
    except Exception:
        fm = {}
    return fm, body


def strip_code_fences(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.S)


def all_md_files():
    files = []
    for pattern in ["maps/**/*.md", "materials/**/*.md", "decisions/**/*.md",
                    "investigations/**/*.md", "*.md"]:
        files.extend(p for p in ROOT.glob(pattern) if p.is_file())
    return files


def main():
    entity_files = sorted(ENTITIES_DIR.glob("*.md"))
    known_slugs = {p.stem for p in entity_files}
    all_files = all_md_files()

    report = {"broken_links": [], "orphans": [], "missing_source": [],
              "stale_bilingual": [], "bad_id_keys": [], "cross_home": []}

    # (a) broken wikilinks — scan every tracked .md file, check target exists among entity
    # slugs OR as another top-level curated file stem (maps/clusters/*, materials/*, root).
    other_stems = {p.stem for p in all_files} | known_slugs
    for f in all_files:
        text = f.read_text(encoding="utf-8")
        text_no_code = strip_code_fences(text)  # skip schema examples (e.g. AGENTS.md ```…```)
        for m in WIKILINK_RE.finditer(text_no_code):
            target = m.group(1)
            if target not in other_stems:
                report["broken_links"].append((str(f.relative_to(ROOT)), target))

    # (b) orphans — entity slug never referenced as [[slug]] from any MOC (home + clusters)
    moc_text = ""
    for f in MOC_FILES:
        if f.exists():
            moc_text += f.read_text(encoding="utf-8") + "\n"
    linked_from_moc = set(WIKILINK_RE.findall(moc_text))
    for slug in sorted(known_slugs):
        if slug not in linked_from_moc:
            report["orphans"].append(slug)

    # (c) missing source/ids for press/contract-like types — in this generation the closest
    # analogues are `publication` (should carry a doi/rg id) and `patent` (should carry a
    # kz_patent/pct id). Flag entities of these types with no `ids` at all.
    for p in entity_files:
        fm, _ = parse_frontmatter(p)
        if fm.get("type") in ("publication", "patent") and not fm.get("ids"):
            report["missing_source"].append((p.stem, fm.get("type")))

    # (d) stale/inconsistent EN/RU — every generated entity page currently has title but no
    # title_ru (bilingual pairing not present in seed for most entities); flag ones whose type
    # implies a public-facing bilingual surface (project/publication) since those DO have
    # descriptionRu-equivalent fields in the source marketing graph per ECOSYSTEM_GRAPH_SEED header.
    for p in entity_files:
        fm, _ = parse_frontmatter(p)
        if fm.get("type") in ("project", "publication") and not fm.get("title_ru"):
            report["stale_bilingual"].append(p.stem)

    # (e) ids-ключи вне закрытого словаря схемы (AGENTS.md)
    for p in entity_files:
        fm, _ = parse_frontmatter(p)
        ids = fm.get("ids") or {}
        if isinstance(ids, dict):
            for k in ids:
                if k not in ALLOWED_ID_KEYS:
                    report["bad_id_keys"].append((p.stem, k))

    # (f) one-writable-home (ADR-0002) — advisory: fact-key в >1 writable-реестре materials/
    id_homes = {}   # (id_type, value) -> set(registry_stem)
    for stem in WRITABLE_REGISTRIES:
        reg = ROOT / "materials" / f"{stem}.md"
        if not reg.exists():
            continue
        text = strip_code_fences(reg.read_text(encoding="utf-8"))
        for id_type, rx in FACT_KEY_PATTERNS:
            for m in rx.finditer(text):
                val = m.group(1).rstrip(".,;:)]}`*")
                id_homes.setdefault((id_type, val), set()).add(stem)
    # identifiers.md — канонический дом внешних ID (ADR-0002:38). Совпадение «identifiers + другой»
    # = ожидаемо (дом+ссылка). Настоящий сигнал (⚠️) = fact-key в ≥2 реестрах, среди которых НЕТ
    # identifiers — тогда неясно, кто владелец. Помечаем приоритет для куратора.
    for (id_type, val), homes in sorted(id_homes.items()):
        if len(homes) > 1:
            priority = "expected" if "identifiers" in homes else "review"
            report["cross_home"].append((id_type, val, sorted(homes), priority))

    # ---- fixable (ТОЛЬКО под --fix): дописать сирот в кластерные MOC. По умолчанию read-only. ----
    do_fix = "--fix" in sys.argv
    fixed = fix_orphans(report["orphans"]) if do_fix else []

    # re-run orphan check after fixes
    moc_text2 = ""
    for f in MOC_FILES:
        if f.exists():
            moc_text2 += f.read_text(encoding="utf-8") + "\n"
    linked_after_fix = set(WIKILINK_RE.findall(moc_text2))
    remaining_orphans = [s for s in report["orphans"] if s not in linked_after_fix]

    # ---- print report ----
    print("=" * 70)
    print("LINT REPORT — asrp.memory curated layer")
    print("=" * 70)

    print(f"\n(a) Broken wikilinks: {len(report['broken_links'])}")
    for f, target in report["broken_links"][:50]:
        print(f"    {f} -> [[{target}]] (not found)")

    mode = "auto-fixed" if do_fix else "auto-fix OFF (run --fix to append)"
    print(f"\n(b) Orphans (entities not linked from any MOC): "
          f"{len(report['orphans'])} found, {len(fixed)} {mode}, "
          f"{len(remaining_orphans)} remaining")
    for s in fixed:
        print(f"    FIXED: added [[{s}]] to its cluster MOC")
    for s in remaining_orphans:
        print(f"    REMAINING (no cluster inferred — needs manual triage): {s}")

    print(f"\n(c) publication/patent entities missing external ids: {len(report['missing_source'])}")
    for slug, typ in report["missing_source"]:
        print(f"    {slug} ({typ}) — no ids.doi/rg/kz_patent/pct captured from seed")

    print(f"\n(d) project/publication entities missing title_ru (EN/RU pairing gap): "
          f"{len(report['stale_bilingual'])}")
    if report["stale_bilingual"]:
        print(f"    known gap (see below): {', '.join(report['stale_bilingual'][:20])}"
              f"{' ...' if len(report['stale_bilingual']) > 20 else ''}")

    print(f"\n(e) ids keys outside schema vocabulary: {len(report['bad_id_keys'])}")
    for slug, k in report["bad_id_keys"][:50]:
        print(f"    {slug} -> ids.{k} (not in ALLOWED_ID_KEYS)")

    review = [c for c in report["cross_home"] if c[3] == "review"]
    expected = [c for c in report["cross_home"] if c[3] == "expected"]
    print(f"\n(f) ADVISORY — fact-key в >1 writable-реестре (ADR-0002 «один дом», не gate): "
          f"{len(review)} ⚠️ review + {len(expected)} expected (identifiers=дом)")
    for id_type, val, homes, _ in review[:50]:
        print(f"    ⚠️ {id_type}:{val} → {', '.join(homes)} (НЕТ identifiers — кто владелец?)")
    if expected:
        print(f"    (expected, identifiers=канон-дом + ссылки: "
              f"{', '.join(f'{t}:{v}' for t, v, _h, _p in expected[:12])}"
              f"{' …' if len(expected) > 12 else ''})")

    # (g) ADVISORY — паспорта субмодулей и провенанс: проверяется только то, что есть на диске
    # (в CI субмодули не клонируются → проверка тихо пропускает неинициализированные).
    pass_keys = ["id", "title", "title_ru", "organization", "type", "status", "data_classification",
                 "description", "description_ru", "language", "memory_path", "last_updated"]
    pass_issues, dead_sources = [], []
    gm = ROOT / ".gitmodules"
    for sub in (re.findall(r"^\s*path = (.+)$", gm.read_text(encoding="utf-8"), flags=re.M) if gm.exists() else []):
        d = ROOT / sub
        if not d.exists() or not any(d.iterdir()):
            continue
        meta = d / "metadata.yaml"
        if not meta.exists():
            pass_issues.append(f"{sub}: нет metadata.yaml")
            continue
        top = set(re.findall(r"^([A-Za-z_]+):", meta.read_text(encoding="utf-8"), flags=re.M))
        miss = [k for k in pass_keys if k not in top]
        if miss:
            pass_issues.append(f"{sub}: metadata.yaml без ключей {miss}")
        if f"memory_path: {sub}" not in meta.read_text(encoding="utf-8"):
            pass_issues.append(f"{sub}: memory_path не совпадает с путём монтирования")
    for p in all_md_files():
        fm, _body = parse_frontmatter(p)
        src = fm.get("source")
        if isinstance(src, str) and src.startswith(("sources/", "materials/", "maps/", "scripts/")):
            target = ROOT / src
            top_sub = ROOT / "/".join(src.split("/")[:2])
            if src.startswith("sources/") and (not top_sub.exists() or not any(top_sub.iterdir())):
                continue  # субмодуль не инициализирован — проверить нельзя
            anc = target.parent
            while not anc.exists():
                anc = anc.parent
            if src.startswith("sources/") and anc != ROOT and anc.is_dir() and not any(anc.iterdir()):
                continue  # вложенный субмодуль не инициализирован — проверить нельзя
            if not target.exists():
                dead_sources.append(f"{p.relative_to(ROOT)} → {src}")
    print(f"\n(g) ADVISORY — паспорта субмодулей (единый шаблон metadata.yaml): {len(pass_issues)} проблем; "
          f"мёртвых `source:`-путей в frontmatter: {len(dead_sources)}")
    for x in pass_issues[:30] + dead_sources[:30]:
        print(f"    ⚠️ {x}")

    print("\n" + "=" * 70)
    print("Известные пробелы (НЕ автоисправляются — оставлены как факт, не выдуманы):")
    print(f"  - {len(report['missing_source'])} publication/patent без ids: seed-текст не содержит "
          "чистого DOI/patent-номера в отдельном поле для части записей (напр. Kazpatent-заявки "
          "без присвоенного номера до granted-стадии) — оставлено пустым, НЕ придумано.")
    print(f"  - {len(report['stale_bilingual'])} project/publication без title_ru: "
          "ECOSYSTEM_GRAPH_SEED.md не содержит отдельного русского label для большинства project-"
          "сущностей (только description иногда бывает billingual) — заполнение требует ручного "
          "перевода куратором, не генерируется.")
    if remaining_orphans:
        print(f"  - {len(remaining_orphans)} orphans без cluster (cross-cutting сущности —"
              " person·team/external, legal-entity, часть outreach/funding: не привязаны к одному"
              " из 6 навигационных кластеров по смыслу, это ожидаемо, не баг): "
              f"{', '.join(remaining_orphans)}")
    if report["broken_links"]:
        print(f"  - {len(report['broken_links'])} битых wikilinks в дневниковых снимках "
              "(investigations/*.md, log.md) — исторические записи, ссылающиеся на контент ВНЕ "
              "147-сущностного графа-seed. (2026-07-19: те же слаги в maps/clusters/*.md переведены "
              "в обычный текст без wikilink-синтаксиса, т.к. страниц для них нет и не выдумываются; "
              "записи в investigations/log.md намеренно оставлены как есть — задним числом историю "
              "не переписываем.)")
    print("=" * 70)

    return 0


def fix_orphans(orphan_slugs):
    """Дописывает [[slug]] в соответствующий maps/clusters/<c>.md для сирот, у которых
    удаётся вывести cluster из frontmatter entity-страницы (NAV_CLUSTER в gen-entities.py).
    Возвращает список фактически исправленных слагов."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("gen_entities", ROOT / "scripts" / "gen-entities.py")
    gen_entities = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen_entities)
    nav_cluster = gen_entities.NAV_CLUSTER

    fixed = []
    by_cluster = {}
    for slug in orphan_slugs:
        cl = nav_cluster.get(slug)
        if not cl:
            continue
        by_cluster.setdefault(cl, []).append(slug)

    for cl, slugs in by_cluster.items():
        moc_path = ROOT / "maps" / "clusters" / f"{cl}.md"
        if not moc_path.exists():
            continue
        text = moc_path.read_text(encoding="utf-8")
        addition_lines = "\n".join(f"- [[{s}]]" for s in sorted(slugs))
        marker = "\n## Автодополнено линтом (сироты, привязанные к кластеру)\n"
        if marker in text:
            text = text.rstrip("\n") + "\n" + addition_lines + "\n"
        else:
            text = text.rstrip("\n") + "\n" + marker + addition_lines + "\n"
        moc_path.write_text(text, encoding="utf-8")
        fixed.extend(slugs)
    return fixed


if __name__ == "__main__":
    sys.exit(main())
