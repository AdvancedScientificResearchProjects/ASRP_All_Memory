#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""verify-freshness.py — M2-seed: read-only freshness verifier для канона asrp.memory.

Реализует verifier-feasibility matrix (investigations/2026-07-14-research-backlog §10.2).
Извлекает внешние ID из views/identifiers.md, проверяет машинно-верифицируемые против ЖИВЫХ
реестров и репортит ALIVE / DEAD / ERROR / UNVERIFIABLE-OFFLINE. Это ловит «тихую смерть» DOI
(как trbq5) и протухание, без ручной сверки.

ПРИНЦИП (важно): скрипт READ-ONLY — НИЧЕГО не мутирует в каноне. `last_verified` обратно
НЕ пишет (это требует write-path M1; инвариант «M1 раньше M2» из ADR-0002/§7). Только отчёт.

Зависимостей нет (stdlib urllib) — пригоден для CI. Вежлив: последовательные запросы, таймаут,
User-Agent. Тир ⚠️ interactive-only (Sunbiz/Kazpatent/BIN) НЕ дёргается по сети — помечается offline.

Usage:
  python3 tools/verify-freshness.py                  # проверить views/identifiers.md (генерируется tools/gen_views.py)
  python3 tools/verify-freshness.py --file <path>    # иной файл
  python3 tools/verify-freshness.py --offline        # только классификация, без сети (dry-run)
Exit code: 0 если нет DEAD; 1 если найден хоть один DEAD (CI-совместимо).
"""
from __future__ import annotations
import argparse, json, re, subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TIMEOUT = 15
UA = "asrp-memory-freshness-verifier/1.0 (+https://github.com/AdvancedScientificResearchProjects)"

# Известные-мёртвые, уже задокументированные в каноне с заменой/пометкой (Conflict Rule).
# Такой DOI репортится как 🟡 KNOWN-DEAD и НЕ роняет exit-code — CI зелёный, пока не умрёт НОВОЕ.
KNOWN_DEAD = {
    "10.31219/osf.io/trbq5",  # помечен identifiers.md:55, живая замена 10.17605/OSF.IO/JGUBD
}

# --- ID-экстракторы. Не-DOI ловим паттернами ниже; DOI — отдельным проходом (внутри есть точки). ---
NON_DOI = [
    ("orcid",     re.compile(r"\b(000[09]-\d{4}-\d{4}-\d{3}[0-9X])\b")),
    ("copyright", re.compile(r"\b([TV]Xu\d{9})\b")),
    ("ror",       re.compile(r"\b(0[0-9a-hj-km-np-tv-z]{6}\d{2})\b")),  # ROR: 0 + 6 crockford + 2 digit
    ("companies_house", re.compile(r"\bCompanies House \*\*(\d{8})\*\*")),
]
# DOI: жадный захват до whitespace/кавычек/скобок/запятой/бэктика; хвостовую пунктуацию срежем.
DOI_RX = re.compile(r"\b(10\.\d{4,5}/[^\s\"'<>`)\]} ]+)")

def classify_non_doi(kind: str):
    return {
        "orcid": ("orcid", "auto"),
        "copyright": ("copyright", "auto"),
        "ror": ("ror", "auto"),
        "companies_house": ("companies_house", "interactive"),
    }[kind]

def classify_doi(val: str):
    """The OSF host in a DOI suffix does not identify its registration agency."""
    low = val.lower()
    if low.startswith("10.31219/"):
        # Includes OSF preprints indexed by Crossref as well as a dead identifier.
        # Report the resolver we actually check, without asserting a registration.
        return "doi.org"
    if "osf.io/" in low or low.startswith("10.17605/"):
        return "datacite"
    if val.startswith("10.66082"):
        return "crossref_selfpub"
    return "crossref"

def fetch(url: str, accept: str = "application/json"):
    """HTTP GET через curl (переносимо: cert из системного стора, есть в CI/macOS/linux).
    Возвращает (status:int|None, body:bytes). curl пишет body в stdout, затем http_code (3 цифры)."""
    try:
        p = subprocess.run(
            ["curl", "-sS", "-m", str(TIMEOUT), "-A", UA, "-H", f"Accept: {accept}",
             "-w", "%{http_code}", url],
            capture_output=True, timeout=TIMEOUT + 5)
    except OSError:
        return None, b"curl unavailable"
    except subprocess.TimeoutExpired:
        return None, b"timeout"
    if p.returncode:
        return None, p.stderr or b"incomplete transfer"
    out = p.stdout
    if len(out) < 3 or not out[-3:].isdigit():
        return None, (p.stderr or b"no-status")
    return int(out[-3:]), out[:-3]

def _q(val: str) -> str:
    return val.replace(" ", "%20")

def check(registry: str, val: str):
    """Вернуть (state, note). state ∈ ALIVE/DEAD/ERROR (ERROR = сеть/таймаут, НЕ мёртвый)."""
    if registry in ("crossref", "crossref_selfpub", "datacite", "doi.org"):
        # doi.org — УНИВЕРСАЛЬНЫЙ резолвер (Crossref+DataCite+OSF). Без -L: зарегистрированный
        # DOI → 3xx redirect, незарегистрированный → 404. DataCite JSON-API давал false-dead на
        # OSF-preprint-DOI (10.31219/*) — резолвер авторитетнее (verify 2026-07-14).
        st, _ = fetch(f"https://doi.org/{_q(val)}")
        if st is None: return ("ERROR", "doi.org network/timeout")
        if st == 404:
            extra = " — self-published, НЕ зарегистрирован" if registry == "crossref_selfpub" else ""
            return ("DEAD", f"doi.org 404{extra}")
        if 200 <= st < 400: return ("ALIVE", f"doi.org {st}")
        return ("ERROR", f"doi.org {st}")
    if registry in ("orcid", "ror"):
        url = (f"https://pub.orcid.org/v3.0/{val}/person" if registry == "orcid"
               else f"https://api.ror.org/organizations/{val}")
        st, body = fetch(url)
        if st is None:
            return ("ERROR", f"{registry} network/timeout")
        if st != 200:
            return ("DEAD" if st == 404 else "ERROR", f"{registry} {st}")
        try:
            record = json.loads(body)
        except ValueError:
            record = None
        field, expected = (("id", f"https://ror.org/{val}") if registry == "ror"
                           else ("path", f"/{val}/person"))
        if not isinstance(record, dict) or "error" in record or record.get(field) != expected:
            return ("ERROR", f"{registry} 200 / no JSON record")
        return ("ALIVE", f"{registry} 200")
    if registry == "copyright":
        url = f"https://api.publicrecords.copyright.gov/search_service_external/copyrights/pdf?copyright_number={val}"
        st, body = fetch(url, accept="application/pdf")
        if st is None: return ("ERROR", "copyright.gov network/timeout")
        if st == 200 and body[:4] == b"%PDF":
            return ("ALIVE", f"copyright.gov PDF {len(body)}B")
        return ("DEAD" if st == 404 else "ERROR", f"copyright.gov {st} / not-pdf")
    return ("ERROR", f"unknown registry {registry}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="views/identifiers.md")
    ap.add_argument("--offline", action="store_true", help="только классификация, без сети")
    args = ap.parse_args()

    path = (REPO / args.file) if not Path(args.file).is_absolute() else Path(args.file)
    text = path.read_text(encoding="utf-8")

    # dedup: (registry, tier, val) → первая строка появления
    found: dict[tuple, int] = {}
    def add(registry, tier, val, pos):
        key = (registry, tier, val)
        if key not in found:
            found[key] = text[:pos].count("\n") + 1
    for kind, rx in NON_DOI:
        for m in rx.finditer(text):
            registry, tier = classify_non_doi(kind)
            add(registry, tier, m.group(1), m.start())
    seen_dois = set()
    for m in DOI_RX.finditer(text):
        val = m.group(1).rstrip(".,;:)]}`*")   # срезать хвостовую пунктуацию/markdown
        # Match variant casing once and retain the original spelling and line number.
        if val.lower() not in seen_dois:
            seen_dois.add(val.lower())
            add(classify_doi(val), "auto", val, m.start())

    auto = sorted((k for k in found if k[1] == "auto"), key=lambda k: found[k])
    inter = sorted((k for k in found if k[1] == "interactive"), key=lambda k: found[k])

    print(f"# freshness-verify: {args.file}  ({len(auto)} auto-verifiable, {len(inter)} interactive-only)\n")
    dead = []
    errors = 0
    if args.offline:
        print("## OFFLINE dry-run — классификация без сети\n")
        for registry, _tier, val in auto:
            print(f"  [auto:{registry:18}] {val}  (line {found[(registry,'auto',val)]})")
    else:
        print("## AUTO-verifiable (машинная проверка против живых реестров)\n")
        for registry, _tier, val in auto:
            state, note = check(registry, val)
            line = found[(registry, "auto", val)]
            if state == "DEAD" and val.lower() in KNOWN_DEAD:
                print(f"  🟡 KNOWN-DEAD [{registry:18}] {val}  — {note} (задокументирован в каноне)  (line {line})")
                continue
            mark = {"ALIVE": "✅", "DEAD": "🔴", "ERROR": "⚠️"}.get(state, "?")
            print(f"  {mark} {state:5} [{registry:18}] {val}  — {note}  (line {line})")
            if state == "ERROR":
                errors += 1
            if state == "DEAD":
                dead.append((registry, val, note, line))

    print("\n## INTERACTIVE-only (⚠️ §10.2 — SPA/CAPTCHA/403; НЕ проверяется автоматически)\n")
    for registry, _tier, val in inter:
        print(f"  ⏭️  UNVERIFIABLE-OFFLINE [{registry}] {val}  (line {found[(registry,'interactive',val)]}) — нужна ручная/интерактивная сверка")

    if errors:
        # freshness.yml opens a dead-ID issue on *any* nonzero exit.
        # Use a workflow warning for inconclusive checks and reserve exit 1 for new DEAD.
        print(f"::warning::Неполная проверка. ERROR = {errors}. Повторите проверку этих ID.")
    if dead:
        print(f"\n🔴 {len(dead)} НОВЫХ DEAD — требуют внимания (не в KNOWN_DEAD):")
        for registry, val, note, line in dead:
            print(f"    - {val} ({registry}) line {line}: {note}")
        sys.exit(1)
    if errors:
        return
    print("\n✅ Новых мёртвых ID не найдено (KNOWN_DEAD игнорируются)." if not args.offline
          else "\n(offline — сеть не запрашивалась)")

if __name__ == "__main__":
    main()
