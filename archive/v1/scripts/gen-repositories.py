#!/usr/bin/env python3
"""
gen-repositories.py — реестр репозиториев организации: репозиторий → сущность памяти → где подключён.

Вход: `materials/repositories.json` (снимок `gh repo list`, команда записана в поле `source`; обновляется
вручную/агентом — в CI доступа к списку приватных репо нет) + `.gitmodules` (корневой и вложенные в хабах).
Выход: `materials/repositories.md` (перегенерируется целиком). Привязка к сущностям — правила RULES ниже:
первое совпавшее правило выигрывает; репозиторий без правила попадает в «Не классифицировано» — назначение
НЕ выдумывается.
Запуск: python3 scripts/gen-repositories.py
"""
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAP = ROOT / "materials" / "repositories.json"
OUT = ROOT / "materials" / "repositories.md"

# (regex по имени репо, группа, slug сущности или "", роль)
RULES = [
    (r"^(asrp\.memory)$", "Память и хабы", "", "этот репозиторий"),
    (r"-hub$|website-content$|^asrp\.(brand|books|av-archive|press|corporate-records|contracts|grants|media-documents|science-documents)$|^(documents|presentations|arcanum12th-documents|arcanum12th\.education-backup|ASRP_ecosystem_marketing)$", "Память и хабы", "", "источник памяти (субмодуль)"),
    (r"^(wirebee-memory|arcanum12th-memory)$", "Память и хабы", "", "отдельная продуктовая память (не часть asrp.memory)"),
    (r"^(12thArcanumBot|arcanum12th-telegram-bot.*|arcanum12th-telegram-webapp)$", "Образование — Arcanum12th", "arcanum12th-bot", "Telegram-бот / webapp"),
    (r"^ASRP_UAP_Reverse_Engineering_Course$", "Образование — Arcanum12th", "uap-course-agent-team", "курс (флагман)"),
    (r"-course$|_Course$", "Образование — Arcanum12th", "arcanum12th-education", "курс"),
    (r"^arcanum12th|^(course-kit|asrp-courses|asrp-author-kit|asrp\.school-staff-website|asrp\.author-profile-website)$", "Образование — Arcanum12th", "arcanum12th-education", "платформа школы"),
    (r"^(asrp\.art|ASRP_Axionetic)", "Технологии сознания", "asrp-art", "ASRP.art"),
    (r"^(ASRP_Drift_Study|ASRP\.synchromodel)$", "Технологии сознания", "asrp-drift", "ASRP.drift"),
    (r"^(asrp\.gms-core|Global_Mental_System_Study)$", "Технологии сознания", "gms", "GMS"),
    (r"^(gfs-|asrp\.gfs|Global_Forecasting_System_Study)", "R&D — GFS", "gfs", "GFS"),
    (r"^ASRP_KAPUSTA", "R&D — GFS", "kapusta-money", "Kapusta"),
    (r"^Banchenko_Dream_Research_Study$", "R&D — GFS", "pub-dream-synchronisation", "исследование сновидений"),
    (r"^ASRP_Hyperbolic_Field_Agricultural_Study$", "R&D — гиперболическое поле", "hyperbolic-agricultural", "исследование"),
    (r"^ASRP_Hyperbolic_Field_BloodPlasma_Study$", "R&D — гиперболическое поле", "hyperbolic-blood-plasma", "исследование"),
    (r"^ASRP_Hyperbolic_Field_DAAT_Crystal_Study$", "R&D — гиперболическое поле", "hyperbolic-daat-crystal", "исследование"),
    (r"^ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study$", "R&D — гиперболическое поле", "hyperbolic-saccharomyces", "исследование"),
    (r"^(ASRP_Hyperbolic_Field_(Emitter_Programs|Platform_Study)|ASRP_Hiperbolic_Emitter_Generator|ASRP_The_Hypercomplexs_Numbers_and_Hyperbolic_Fields|ASRP_Channel19_Chocolate_Neurocognitive_Research|crystal-oscillator|ASRP_D_G_Ahmetov_Toroidal_Vortex_Rings)$", "R&D — гиперболическое поле", "fbhfs-patent", "платформа H-поля"),
    (r"^Inspira-X_Study$", "R&D — устройства", "inspira-x", "Inspira-X"),
    (r"^ASRP_Quantum-Grade", "R&D — устройства", "qtdsa", "QTDSA (концепт-ТЗ)"),
    (r"^(Neiry_BCI|Neuro_Play_SDK|capsule-public)", "R&D — устройства", "", "SDK нейроинтерфейсов партнёров (код, вне памяти)"),
    (r"^ASRP_UAP_Reverse_Engineering_Study$", "R&D — UAP", "uap-reverse-engineering", "исследование"),
    (r"^ASRP_Oncology", "R&D — биомед", "temporal-desynchronization", "онкологические наблюдения (🔒 pending IP, memory-policy)"),
    (r"^(kazpatent|Atlant_Patents|patents-reverse-engineering)$", "Патенты", "kazpatent", "патентные инструменты/портфель"),
    (r"^(atlant|asrpukatlant|atlantida)", "Патенты", "", "Atlant (сущности нет)"),
    (r"^(ASRP\.media|asrp\.media|ai-journalist|media-service|presfeed-scrapper|pressfeed-scrapper|video-uploader-engine|ASRP_marketing_engine|content-orchestrator)", "Медиа", "asrp-media", "ASRP.media / контент-фабрика"),
    (r"^(asrp\.science|crossref-service|docling)", "Наука — журнал", "asrp-science", "ASRP.science"),
    (r"^(asrp\.tech|asrp-tech-client|asrp\.donate-website)", "Медиа", "asrp-tech", "asrp.tech"),
    (r"^(asrp\.exchange|asrp\.market)", "Коммерция", "asrp-exchange", "ASRP.exchange / Market"),
    (r"^asrp\.shop", "Коммерция", "asrp-shop", "ASRPshop"),
    (r"^ASRP_Crowdfunding_Research$", "Коммерция", "crowdfunding-inspira-x", "краудфандинг"),
    (r"^(ASRP_Legal_Entities_and_Contracts_Registry|sub-contracts|asrp\.docs-templates|asrp\.investor-package|ASRP_Investment_Due_Diligence|ASRP_Funding_Correspondence|asrp\.application-submissions|asrp\.portfolio|asrp-portfolio-public|ASRP_Portfolio_Template)", "Коммерция и право", "", "юр./инвест./портфолио"),
    (r"^(wirebee|osnova|woolf)", "Партнёрства", "", "партнёр (см. partnerships-registry)"),
    (r"^(ASRP_Agents_Hierarchy|ASRP_AION_Command_Center|ASRP_Open_AI_Models_Vault|ASRP_Universal_Operating_System|asrp-harness|asrp-kit|asrp-mcp-kit|asrp-ui-library|asrp-core|asrp\.business-agent-spec|asrp\.voice-ai-spec|asrp\.monitoring|asrp\.partner-telegram-bot|agent-|lang-agent-core|developer-bridge|docgen|dev-envs|packages|services|email-service|github-sdk|graphql-schema-watcher|telegram-tma-boilerplate|tender-agent|lumus-ai|editor|ASRP_Single_Study_Template|ASRP_Track_Hub_Template|ASRP_WebAR_MiniScene|AdvancedScientificResearchProjects$)", "Платформа и инструменты", "", "инфраструктура / агенты / шаблоны"),
    (r"^(DENIS_BANCHENKO_WORKSPACE|PERSONAL_LORD_GUARDIAN|TARO)$", "Рабочие пространства основателя", "denis-banchenko", "личное рабочее пространство"),
]


def submodule_paths():
    """имя репо → путь монтирования в asrp.memory (корневые и вложенные субмодули)."""
    out = {}
    for gm in [ROOT / ".gitmodules", *ROOT.glob("sources/**/.gitmodules")]:
        if ".git/" in gm.as_posix() or "/node_modules/" in gm.as_posix():
            continue
        base = gm.parent.relative_to(ROOT).as_posix()
        text = gm.read_text(encoding="utf-8", errors="ignore")
        for path, url in re.findall(r"path\s*=\s*(\S+)\s*\n\s*url\s*=\s*(\S+)", text):
            name = url.rstrip("/").rsplit("/", 1)[-1].removesuffix(".git")
            out.setdefault(name, (path if base == "." else f"{base}/{path}"))
    return out


def main():
    snap = json.loads(SNAP.read_text(encoding="utf-8"))
    mounts = submodule_paths()
    ents = {f.stem for f in (ROOT / "maps" / "entities").glob("*.md")}
    groups = defaultdict(list)
    for r in snap["repos"]:
        if r["fork"]:
            groups["Внешние форки (не память ASRP)"].append((r, "", "форк чужого open-source"))
            continue
        for rx, grp, slug, role in RULES:
            if re.search(rx, r["name"]):
                groups[grp].append((r, slug if slug in ents else "", role))
                break
        else:
            groups["Не классифицировано (назначение не установлено)"].append((r, "", "—"))
    n = len(snap["repos"])
    mounted = sum(1 for r in snap["repos"] if r["name"] in mounts)
    linked = sum(1 for g in groups.values() for _r, s, _ in g if s)
    L = ["---", 'title: "Repositories Registry"', 'title_ru: "Реестр репозиториев организации"', "type: moc", "lang: en",
         'source: "materials/repositories.json"', "status: draft", f"updated: {date.today().isoformat()}", "---", "",
         "# materials/repositories.md — репозитории организации ↔ сущности памяти", "",
         "> Сгенерировано `scripts/gen-repositories.py` из `materials/repositories.json` + `.gitmodules`. НЕ редактировать руками.", "",
         f"**Что здесь:** все {n} репозиториев GitHub-организации `{snap['org']}` (снимок {snap['snapshot']}), каждый привязан к "
         "сущности памяти и к пути, по которому он подключён в `sources/` (если подключён).",
         "**Ключ:** имя репозитория. **Первичный источник:** GitHub API (`gh repo list`, см. `repositories.json`).",
         "**Как читать:** «в памяти» = путь субмодуля (контент доступен после `git submodule update --init --checkout`); "
         "пусто = репозиторий НЕ подключён, память знает о нём только то, что написано здесь. Код-репозитории в память "
         "не входят по политике (`memory-policy.md`), но перечислены, чтобы агент знал, где искать реализацию.",
         f"**Итого:** {n} репозиториев · подключено в память: {mounted} · привязано к сущности: {linked} · "
         f"форков: {len(groups.get('Внешние форки (не память ASRP)', []))} · не классифицировано: "
         f"{len(groups.get('Не классифицировано (назначение не установлено)', []))}. `status: draft` — привязка по правилам, "
         "владельцем не утверждена.", ""]
    order = [g for _rx, g, _s, _r in RULES]
    seen = []
    for g in order + ["Не классифицировано (назначение не установлено)", "Внешние форки (не память ASRP)"]:
        if g in seen or g not in groups:
            continue
        seen.append(g)
        L += [f"## {g} ({len(groups[g])})", "", "| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |", "|---|---|---|---|---|---|---|"]
        for r, slug, role in sorted(groups[g], key=lambda x: x[0]["name"].lower()):
            desc = re.sub(r"\s+", " ", r["description"]).replace("|", "/")[:110]
            m = mounts.get(r["name"], "")
            L.append(f"| `{r['name']}` | {r['visibility'][:3]}{' ·arch' if r['archived'] else ''} | {r['language']} | "
                     f"{'[[' + slug + ']]' if slug else '—'} | {role} | {'`' + m + '`' if m else ''} | {desc} |")
        L.append("")
    OUT.write_text("\n".join(L), encoding="utf-8")
    print(f"gen-repositories: {n} repos, {mounted} mounted, {linked} linked to entities, "
          f"{len(groups.get('Не классифицировано (назначение не установлено)', []))} unclassified → {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
