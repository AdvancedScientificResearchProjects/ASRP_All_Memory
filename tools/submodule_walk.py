#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""
submodule_walk.py — парсит .gitmodules (path/url/update) + текущий gitlink SHA
(если субмодуль зарегистрирован в индексе git, даже не инициализирован) для reuse
в gen-index.py. Graceful degradation: НЕ падает, если субмодуль приватный/не
инициализирован/git недоступен — просто помечает статус.

Может использоваться и как CLI: `python3 tools/submodule_walk.py` печатает таблицу.
"""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GITMODULES = ROOT / ".gitmodules"


def parse_gitmodules():
    """Возвращает список dict: {name, path, url, update}."""
    if not GITMODULES.exists():
        return []
    text = GITMODULES.read_text(encoding="utf-8")
    entries = []
    blocks = re.split(r"^\[submodule \"(.+?)\"\]\s*$", text, flags=re.M)[1:]
    # blocks = [name1, body1, name2, body2, ...]
    for i in range(0, len(blocks), 2):
        name, body = blocks[i], blocks[i + 1]
        entry = {"name": name, "path": None, "url": None, "update": "checkout"}
        for line in body.splitlines():
            line = line.strip()
            m = re.match(r"(\w+)\s*=\s*(.+)", line)
            if m:
                key, val = m.group(1), m.group(2).strip()
                if key == "path":
                    entry["path"] = val
                elif key == "url":
                    entry["url"] = val
                elif key == "update":
                    entry["update"] = val
        entries.append(entry)
    return entries


def gitlink_sha(path: str):
    """SHA пиннинга субмодуля в дереве git (работает даже если субмодуль не
    инициализирован — это просто gitlink-запись в родительском дереве). Returns
    None if git is unavailable or the path isn't tracked."""
    try:
        res = subprocess.run(
            ["git", "ls-tree", "HEAD", path],
            cwd=ROOT, capture_output=True, text=True, timeout=10,
        )
        if res.returncode != 0:
            return None
        # format: "160000 commit <sha>\t<path>"
        line = res.stdout.strip()
        if not line:
            return None
        m = re.match(r"\S+\s+commit\s+([0-9a-f]{40})", line)
        return m.group(1) if m else None
    except Exception:
        return None


def is_initialized(path: str) -> bool:
    p = ROOT / path
    return p.exists() and any(p.iterdir()) if p.exists() else False


def walk():
    """Возвращает обогащённый список субмодулей: sha + initialized + graceful
    'private / not fetched' статус для gen-index."""
    entries = parse_gitmodules()
    for e in entries:
        e["sha"] = gitlink_sha(e["path"]) if e["path"] else None
        e["initialized"] = is_initialized(e["path"]) if e["path"] else False
        # Реальное состояние диска имеет приоритет над конфигом: раньше `update=none`
        # затирал факт инициализации, и уже склонированные субмодули показывались как
        # "not fetched" (C3). Теперь initialized-статус проверяется первым.
        if e["initialized"]:
            suffix = " (update=none)" if e["update"] == "none" else ""
            e["status"] = f"initialized{suffix}"
        elif e["update"] == "none":
            e["status"] = "private — not fetched (update=none)"
        else:
            e["status"] = "registered — not initialized"
    return entries


def main():
    entries = walk()
    print(f"{'path':45s} {'update':10s} {'sha':10s} status")
    for e in entries:
        sha = (e["sha"] or "")[:8]
        print(f"{e['path']:45s} {e['update']:10s} {sha:10s} {e['status']}")
    print(f"\ntotal: {len(entries)} submodules")


if __name__ == "__main__":
    main()
