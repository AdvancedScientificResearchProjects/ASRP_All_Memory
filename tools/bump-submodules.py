#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""
bump-submodules.py — обновляет gitlink-указатели субмодулей в sources/ на свежий HEAD-SHA
их default-веток, БЕЗ клонирования байт (соответствует политике `update = none` для приватных
репо организации). Переиспользует `submodule_walk.parse_gitmodules`/`gitlink_sha` — не дублирует
парсинг `.gitmodules`.

Механика:
  1. Прочитать текущие записи .gitmodules (path/url/update) + текущий gitlink SHA каждого пути.
  2. Резолвить относительный `url` (`../repo.git`) в `owner/repo` относительно $GITHUB_REPOSITORY
     (тот же org/owner, что и у этого репозитория — так устроены все текущие relative URL в .gitmodules).
  3. Запросить `gh api repos/<owner>/<repo>/commits/HEAD` (требует токен с read-доступом к репо —
     см. secrets.SUBMODULE_PAT в workflow) → получить SHA текущего HEAD default-ветки.
  4. Если SHA отличается от текущего gitlink — обновить индекс через
     `git update-index --add --cacheinfo 160000,<sha>,<path>` (это ТОЛЬКО меняет запись gitlink
     в git-дереве, не тянет содержимое субмодуля).

Требует переменную окружения GH_TOKEN (или GITHUB_TOKEN) с доступом на чтение к репозиториям —
проставляется в workflow из secrets.SUBMODULE_PAT. Без валидного токена `gh api` вернёт ошибку —
скрипт пропускает такую запись и печатает предупреждение (graceful degradation), не падает целиком.

Запуск: python3 tools/bump-submodules.py   (из корня репозитория, требует `gh` CLI в PATH)
"""
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from submodule_walk import parse_gitmodules, gitlink_sha  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def resolve_owner_repo(rel_url: str) -> str | None:
    """Резолвит относительный submodule URL (`../repo.git`) в `owner/repo`, используя
    $GITHUB_REPOSITORY (owner/reponame текущего репо) как базу — так устроены все текущие
    relative URL в .gitmodules этого проекта (один уровень вверх, тот же owner)."""
    base = os.environ.get("GITHUB_REPOSITORY")
    if not base or "/" not in base:
        return None
    owner = base.split("/")[0]
    if not rel_url.startswith("../"):
        return None
    name = rel_url[len("../"):]
    if name.endswith(".git"):
        name = name[:-4]
    return f"{owner}/{name}"


def fetch_remote_head_sha(owner_repo: str) -> str | None:
    try:
        res = subprocess.run(
            ["gh", "api", f"repos/{owner_repo}/commits/HEAD", "--jq", ".sha"],
            capture_output=True, text=True, timeout=30,
        )
        if res.returncode != 0:
            print(f"WARNING: gh api failed for {owner_repo}: {res.stderr.strip()}", file=sys.stderr)
            return None
        sha = res.stdout.strip()
        return sha or None
    except Exception as e:
        print(f"WARNING: gh api errored for {owner_repo}: {e}", file=sys.stderr)
        return None


def main():
    entries = parse_gitmodules()
    bumped = []
    skipped = []

    for e in entries:
        path = e["path"]
        if not path:
            continue
        owner_repo = resolve_owner_repo(e["url"] or "")
        if not owner_repo:
            skipped.append((path, "cannot resolve owner/repo from url"))
            continue

        current_sha = gitlink_sha(path)
        remote_sha = fetch_remote_head_sha(owner_repo)
        if remote_sha is None:
            skipped.append((path, f"gh api failed / no read access to {owner_repo}"))
            continue

        if current_sha == remote_sha:
            continue  # уже актуально

        subprocess.run(
            ["git", "update-index", "--add", "--cacheinfo", f"160000,{remote_sha},{path}"],
            cwd=ROOT, check=True,
        )
        bumped.append((path, current_sha, remote_sha))

    print(f"bump-submodules: {len(bumped)} bumped, {len(skipped)} skipped, "
          f"{len(entries) - len(bumped) - len(skipped)} already up to date")
    for path, old, new in bumped:
        print(f"  BUMPED {path}: {(old or '—')[:10]} -> {new[:10]}")
    for path, reason in skipped:
        print(f"  SKIPPED {path}: {reason}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
