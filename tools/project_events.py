# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Render dated documentary milestones for the approved public research cards."""

from datetime import date
import re


PROJECTS = {
    "asrp-art": (),
    "asrp-drift": (),
    "banchenko-dream-research": ("pub-dream-synchronisation.lucid-dreams-did-not-rise",),
    "global-forecasting-system": ("gfs.paper-2024-self-critique",),
    "gms": (),
    "hyperbolic-agricultural": ("hyperbolic-agricultural.c21-pilot",),
    "hyperbolic-blood-plasma": ("hyperbolic-blood-plasma.c19-data-unlocated",),
    "hyperbolic-daat-crystal": (),
    "hyperbolic-fish-caviar": (),
    "hyperbolic-plants": (),
    "hyperbolic-platform": (),
    "hyperbolic-saccharomyces": (
        "hyperbolic-saccharomyces.c20-flip",
        "hyperbolic-saccharomyces.c20-n2",
        "hyperbolic-saccharomyces.c20-prereg",
    ),
    "inspira-x": (),
    "qtdsa": ("qtdsa.c24-readme-only",),
    "uap-reverse-engineering": ("uap-reverse-engineering.s-uap-1",),
}

# The public Hub has one additional registry entry without a local project
# card. Link only to its public row. There is no dated milestone to replay.
REGISTRY_ONLY = {
    "hyperbolic-emitter-programs": "353b63eb93662feea057a93006ae67681517605e/metadata.yaml#L343",
}

TITLE = ("Research project history", "Хронология исследований")
MILESTONES = {
    "induction-paper-published": ("Lucid dream induction paper published (publisher's date; Crossref lists the issue under 2022)",
                                  "Опубликована статья об индукции осознанных сновидений (дата издателя; в Crossref выпуск отнесён к 2022 году)"),
    "synchrony-paper-published": ("Dream synchronisation paper published", "Опубликована статья о синхронизации сновидений"),
    "osf-record-date": ("OSF record dated after the reported start of data collection",
                        "Запись OSF датирована позже указанного начала сбора данных"),
    "forecasting-paper-received": ("Forecasting paper received", "Получена статья по прогнозированию"),
    "forecasting-paper-accepted": ("Forecasting paper accepted", "Принята статья по прогнозированию"),
    "forecasting-paper-published": ("Forecasting paper published", "Опубликована статья по прогнозированию"),
    "forecasting-precursor-interview": ("Interview containing an early formulation of GFS published",
                                        "Опубликовано интервью с ранней формулировкой идеи GFS"),
    "daat-name-mentioned": ("Reported mention of the name DAAT", "Указано упоминание названия DAAT"),
    "preregistration-plan": ("Target date in the stated OSF preregistration plan; status unrecorded",
                             "Целевая дата заявленного плана предрегистрации OSF, статус не зафиксирован"),
    "osf-interpretation-corrected": ("OSF interpretation corrected: JGT3H is a yeast project. Fish and plant registrations remain unconfirmed.",
                                     "Исправлена трактовка OSF: JGT3H — проект по дрожжам. Регистрация исследований рыбы и растений не подтверждена."),
    "media-interview": ("Dated media interview", "Датированное интервью в СМИ"),
    "whitepaper-submitted": ("Whitepaper submission reported", "Указана подача программной статьи"),
    "whitepaper-accepted": ("Whitepaper acceptance reported", "Указано принятие программной статьи"),
    "related-article": ("Related article dated", "Датирована связанная статья"),
    "hypothesis-text": ("Related hypothesis text dated", "Датирован связанный текст гипотезы"),
    "article-header": ("Date in the header of the ASRP.science article on Inspira-X; the journal record was created in April 2026",
                       "Дата в шапке статьи ASRP.science об Inspira-X; запись в журнале создана в апреле 2026 года"),
    "analysis-report": ("Dated analysis report", "Датированный отчёт об анализе"),
    "archive-release": ("Outside event: Release 02 of the PURSUE archive (64 records), used by the study as material",
                        "Внешнее событие: выпуск 02 архива PURSUE (64 записи), который исследование использует как материал"),
    "repository-showcase": ("Public documentation reorganised", "Реорганизована публичная документация"),
    "repository-observed": ("Repository observed publicly accessible", "Отмечена публичная доступность репозитория"),
}

PROJECT_FIELDS = {"projects", "milestone"}
REQUIRED = PROJECT_FIELDS | {
    "id", "claim", "event", "date", "recorded", "by", "source", "link", "revision", "external",
}
IDENTITY = re.compile(r"[a-z0-9.-]+")
SOURCE = re.compile(r"(?:brain/facts/[a-z0-9.-]+\.yaml|pages/projects/[a-z0-9.-]+\.md):[1-9][0-9]*")
MEMORY = "https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/"
RESEARCH_HUB = "https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub/blob/"
PLAN_SOURCES = {
    ("hyperbolic-plants",): "docs/families/hyperbolic-field.md:42",
    ("hyperbolic-fish-caviar",): "docs/families/hyperbolic-field.md:43",
}
# These records are dated by the named document, independently of the date of the review.
CARD_DATES = {
    "induction-paper-published": ("banchenko-dream-research", 53, "2023-03-24"),
    "synchrony-paper-published": ("banchenko-dream-research", 69, "2024-01-29"),
    "osf-record-date": ("hyperbolic-blood-plasma", 48, "2026-01-25"),
}
OSF_RECORD = "https://api.osf.io/v2/nodes/jgt3h/"


def is_project_event(row):
    return bool(PROJECT_FIELDS & row.keys()) or row["claim"].startswith("project.")


def validate_project(row):
    if row.keys() != REQUIRED:
        raise ValueError("unexpected project event fields")
    projects = row["projects"]
    if (not isinstance(projects, list) or not projects
            or any(not isinstance(key, str) or key not in PROJECTS for key in projects)
            or projects != sorted(set(projects))):
        raise ValueError("invalid public research project")
    if (row["event"] != "documented" or row["external"] != "caveat"
            or row.get("milestone") not in MILESTONES
            or row["id"] != row["claim"] or not IDENTITY.fullmatch(row["claim"])
            or not row["claim"].startswith("project.")):
        raise ValueError("invalid project milestone")
    expected = f"project.{projects[0]}.{row['milestone']}.{row['date']}"
    if row["id"] != expected:
        raise ValueError("project milestone does not match event identity")
    # Match the pinned citation in both directions. Renaming a milestone
    # and its identifier together cannot repurpose a dated source line.
    for kind, (card, number, when) in CARD_DATES.items():
        source = f"pages/projects/{card}.md:{number}"
        if row["milestone"] != kind and row["source"] != source:
            continue
        if (row["milestone"] != kind or projects != [card] or row["source"] != source
                or row["date"] != when or row["revision"] != "ebc97482672948d9381ff0131c0c395d44ce6157"):
            raise ValueError("project milestone does not match the pinned card")
    if row["milestone"] == "preregistration-plan":
        origin = RESEARCH_HUB
        valid_source = PLAN_SOURCES.get(tuple(projects)) == row["source"]
    else:
        origin = MEMORY
        valid_source = SOURCE.fullmatch(row["source"])
    if not re.fullmatch(r"[a-f0-9]{40}", row["revision"]) or not valid_source:
        raise ValueError("invalid project source locator")
    path, line = row["source"].rsplit(":", 1)
    if row["link"] != f"{origin}{row['revision']}/{path}#L{line}":
        raise ValueError("project source link disagrees with locator")
    if path.startswith("pages/projects/") and path.split("/")[-1][:-3] not in projects:
        raise ValueError("source card is not associated with the event")


def render_project_history(rows, visible_claims, tr, root_relative, pages=None, levels=None):
    groups = {key: [] for key in (*PROJECTS, *REGISTRY_ONLY)}
    for row in rows:
        if is_project_event(row):
            validate_project(row)
            for project in row["projects"]:
                groups[project].append(row)

    lines = [
        f"# {tr(*TITLE)}", "",
        tr("[Evidence history](../evolution.md)", "[История свидетельств](../evolution.md)"),
        "",
        tr("Selected documentary events with a full date; this is not the full history of a study. More dated facts are in the "
           "[timeline](../timeline.md) and on the project cards. The chronology does not assess effects.",
           "Избранные документальные события с полной датой; это не полная история исследования. Другие датированные факты — в "
           "[хронологии](../timeline.md) и в карточках проектов. Эффекты здесь не оцениваются."),
        "",
    ]
    for key, group in groups.items():
        journal = tr("Study history", "История исследования")
        lines.extend([f"## {key}", "", f"[{journal}](study-{key}.md)", ""])
        start = len(lines)
        if key in REGISTRY_ONLY:
            lines.extend([
                f"[{tr('Public registry entry', 'Запись публичного реестра')}]({RESEARCH_HUB}{REGISTRY_ONLY[key]})",
                "", tr("The Research Hub lists it as a planned study. Its repository is not published and no results are claimed. This memory has no separate card for it.",
                       "В реестре Research Hub это запланированное исследование. Его репозиторий не опубликован, о результатах не заявлено. Отдельной карточки в этой памяти нет."), "",
            ])
        else:
            lines.extend([tr("Project card", "Карточка проекта") +
                          f" · [`{key}`]({root_relative}pages/projects/{key}{tr('.md', '.ru.md')})", ""])
        if group:
            lines.extend([tr("| Date | Documentary event | Source |", "| Дата | Документальное событие | Источник |"),
                          "|---|---|---|"])
            for row in sorted(group, key=lambda row: (date.fromisoformat(row["date"]), row["id"])):
                event = tr(*MILESTONES[row["milestone"]])
                source = f"[`{row['source']}`]({row['link']})"
                if row["milestone"] == "osf-interpretation-corrected":
                    source += f" · [OSF JGT3H]({OSF_RECORD})"
                lines.append(f"| {row['date']} | {event} | {source} |")
        else:
            lines.append(tr("No eligible event with a full date in the checked sources.",
                            "В проверенных источниках нет подходящего события с полной датой."))
        lines.append("")
        links = [f"[`{claim}`]({claim}.md)" for claim in PROJECTS.get(key, ()) if claim in visible_claims]
        if links:
            lines.extend([tr("Related claim history", "История связанных утверждений") + " · " + ", ".join(links), ""])
        if key == "hyperbolic-plants":
            lines.extend([tr("Related project", "Связанный проект") +
                          " · [`hyperbolic-agricultural`](study-hyperbolic-agricultural.md)", ""])
        if pages is not None:
            if group:
                if not levels or any(levels[row["claim"]] != "E1" for row in group):
                    raise ValueError("expected documented project events")
                level = tr("E1 applies only to the listed documentary events. This page does not rate the study result.",
                           "E1 относится только к указанным документальным событиям. Ступень для результата исследования здесь не определена.")
            else:
                level = tr("Event history · level not set · No evidence level can be assigned from this timeline.",
                           "История событий · уровень не указан · По этой хронологии определить ступень доказательности нельзя.")
            pages[key] = "\n".join([
                f"# {journal} · {key}", "",
                f"[{tr(*TITLE)}](research-projects.md#{key})", "",
                level, "",
                *lines[start:],
                tr("Selected dated documents, not the full history of the study; more are in the [timeline](../timeline.md). Dates do not establish an effect.",
                   "Избранные датированные документы, а не полная история исследования; другие — в [хронологии](../timeline.md). Даты не подтверждают эффект."), "",
            ])
    return "\n".join(lines)
