#!/usr/bin/env python3
"""coverage-manifest.py — M5: сколько КОНТЕНТА в каждом source-пуле и вычекучен ли он.

Проблема (backlog §10.3): ручной coverage врёт («arcanum 65/65» при 1340 файлах). Метрика должна
считать **content-файлы**, не `git ls-files` raw (иначе metadata.yaml + пустые image-dirs дают фантомы).

Скрипт: по каждому субмодулю `sources/*` (из .gitmodules) — вычекучен ли, и сколько content-файлов
на диске (по расширениям), чтобы недо-harvest стал ВИДЕН. READ-ONLY, без сети, без мутаций.

Usage: python3 scripts/coverage-manifest.py [--json]
Exit: 0 всегда (отчёт).
"""
from __future__ import annotations
import json as jsonlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# «Контент» = несёт знание. Исключаем чисто-структурное (метаданные, git-служебное, пустышки).
CONTENT_EXT = {".md", ".pdf", ".tex", ".txt", ".doc", ".docx", ".rtf",
               ".json", ".csv", ".tsv", ".html", ".stl", ".pptx", ".xlsx"}
EXCLUDE_NAMES = {"metadata.yaml", ".gitkeep", ".gitmodules", ".gitattributes", "README.md"}
EXCLUDE_DIR_PARTS = {".git", "node_modules", "__pycache__"}


def submodule_paths():
    gm = ROOT / ".gitmodules"
    if not gm.exists():
        return []
    return sorted(re.findall(r"^\s*path\s*=\s*(.+?)\s*$", gm.read_text(encoding="utf-8"), re.M))


def count_content(base: Path):
    total, by_ext = 0, {}
    if not base.exists():
        return 0, {}
    for p in base.rglob("*"):
        if not p.is_file():
            continue
        if any(part in EXCLUDE_DIR_PARTS for part in p.parts):
            continue
        if p.name in EXCLUDE_NAMES:
            continue
        if p.suffix.lower() in CONTENT_EXT:
            total += 1
            by_ext[p.suffix.lower()] = by_ext.get(p.suffix.lower(), 0) + 1
    return total, by_ext


def is_checked_out(base: Path):
    """Субмодуль вычекучен, если директория не пуста (кроме .git-указателя)."""
    if not base.exists():
        return False
    for child in base.iterdir():
        if child.name != ".git":
            return True
    return False


def dark_nested(base: Path):
    """Кол-во вложенных субмодулей (из .gitmodules пула), которые НЕ вычекучены —
    т.е. контент пула спрятан в тёмных nested-репо (напр. courses-hub → courses/*)."""
    gm = base / ".gitmodules"
    if not gm.exists():
        return 0, 0
    nested = re.findall(r"^\s*path\s*=\s*(.+?)\s*$", gm.read_text(encoding="utf-8"), re.M)
    dark = sum(1 for n in nested if not is_checked_out(base / n))
    return len(nested), dark


def main():
    as_json = "--json" in sys.argv
    rows = []
    for rel in submodule_paths():
        base = ROOT / rel
        checked = is_checked_out(base)
        total, by_ext = count_content(base) if checked else (0, {})
        n_nested, n_dark = dark_nested(base)
        rows.append({"pool": rel, "checked_out": checked, "content_files": total,
                     "by_ext": by_ext, "nested": n_nested, "dark_nested": n_dark})

    if as_json:
        print(jsonlib.dumps(rows, ensure_ascii=False, indent=2))
        return 0

    checked_rows = [r for r in rows if r["checked_out"]]
    dark_rows = [r for r in rows if not r["checked_out"]]
    total_content = sum(r["content_files"] for r in checked_rows)

    print("=" * 72)
    print(f"COVERAGE MANIFEST — {len(rows)} submodules, {len(checked_rows)} checked-out, "
          f"{total_content} content-files on disk")
    print("=" * 72)
    print("\n## Вычекученные пулы (content-файлы на диске)\n")
    for r in sorted(checked_rows, key=lambda r: -r["content_files"]):
        top = ", ".join(f"{k}:{v}" for k, v in sorted(r["by_ext"].items(), key=lambda x: -x[1])[:4])
        note = f"  ⚠️ 0 content + {r['dark_nested']}/{r['nested']} nested-субмодулей ТЁМНЫЕ" \
               if r["content_files"] == 0 and r["dark_nested"] else f"  ({top})"
        print(f"  {r['content_files']:5}  {r['pool']:42}{note}")
    print("\n## Не вычекучены (update=none / dark — контент не подсчитан)\n")
    for r in dark_rows:
        print(f"      -  {r['pool']}  ⏭️  (git submodule update --init --checkout {r['pool']})")
    if not dark_rows:
        print("  (все топ-уровневые вычекучены; тёмный контент — во вложенных субмодулях, см. ⚠️ выше)")
    print("\nЗаметка: content-файл = знание-несущий (расширения " +
          ", ".join(sorted(CONTENT_EXT)) + "); исключены metadata.yaml/README/пустые-dir/.git.")
    print("Coverage vs harvest-глубина сверять с investigations/README (какой пул на сколько пройден).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
