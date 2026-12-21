"""Render dated documentary milestones for the approved public research cards."""

from datetime import date
import re


PROJECTS = {
    "asrp-art": (),
    "asrp-drift": (),
    "global-forecasting-system": ("gfs.paper-2024-self-critique",),
    "gms": (),
    "hyperbolic-agricultural": ("hyperbolic-agricultural.c21-pilot",),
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

TITLE = ("Research project history", "Хронология исследований")
MILESTONES = {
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
    "media-interview": ("Dated media interview", "Датированное интервью"),
    "whitepaper-submitted": ("Whitepaper submission reported", "Указана подача программной статьи"),
    "whitepaper-accepted": ("Whitepaper acceptance reported", "Указано принятие программной статьи"),
    "related-article": ("Related article dated", "Датирована связанная статья"),
    "hypothesis-text": ("Related hypothesis text dated", "Датирован связанный текст гипотезы"),
    "article-header": ("Date in the article header", "Дата в шапке статьи"),
    "analysis-report": ("Dated analysis report", "Датированный отчёт об анализе"),
    "archive-release": ("Dated release of an external archive", "Датированный выпуск внешнего архива"),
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


def render_project_history(rows, visible_claims, tr, root_relative):
    groups = {key: [] for key in PROJECTS}
    for row in rows:
        if is_project_event(row):
            validate_project(row)
            for project in row["projects"]:
                groups[project].append(row)

    lines = [
        f"# {tr(*TITLE)}", "",
        tr("[Evidence history](../evolution.md)", "[История свидетельств](../evolution.md)"),
        "",
        tr("Dates refer to the named documentary events. This chronology does not assess effects.",
           "Даты относятся к указанным документальным событиям. Хронология не оценивает эффекты."),
        "",
    ]
    for key, group in groups.items():
        lines.extend([
            f"## {key}", "",
            tr("Project card", "Карточка проекта") + f" · [`{key}`]({root_relative}pages/projects/{key}.md)", "",
        ])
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
        links = [f"[`{claim}`]({claim}.md)" for claim in PROJECTS[key] if claim in visible_claims]
        if links:
            lines.extend([tr("Related claim history", "История связанных утверждений") + " · " + ", ".join(links), ""])
        if key == "hyperbolic-plants":
            lines.extend([tr("Related project", "Связанный проект") +
                          " · [`hyperbolic-agricultural`](#hyperbolic-agricultural)", ""])
    return "\n".join(lines)
