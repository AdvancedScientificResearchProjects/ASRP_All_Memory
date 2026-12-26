# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Replay dated evidence events. Inputs are observations, never a stored rank."""
from datetime import date
import json
import hashlib
from pathlib import Path
import re

if __package__:
    from . import agenda_history, project_events
else:
    import agenda_history
    import project_events

EVENTS = {
    "claimed": "заявление", "documented": "документ", "data_published": "публикация данных",
    "preregistered": "предрегистрация", "reproduced_by_memory": "пересчёт совпал",
    "reproduction_failed": "пересчёт не совпал", "peer_reviewed": "рецензирование",
    "independent_replication": "независимый повтор", "replication_failed": "неудачный повтор",
    "disputed": "спор", "refuted": "опровержение", "corrected": "исправление",
    "retracted": "отзыв источника", "withdrawn": "отзыв утверждения",
    "reviewed": "сверка", "superseded": "замена", "revised": "новая редакция",
    "rated": "оценка силы", "predicted": "предсказание зафиксировано", "resolved": "исход предсказания",
}
# ADR-0019: each new type has its own kind of subject; facts, agenda cards and projects never carry them.
SUBJECTS = {
    "strength": (re.compile(r"strength\.[a-z0-9-]+\.[a-z0-9-]+"), {"rated", "revised", "corrected"}),
    "hypothesis": (re.compile(r"hypothesis\.[a-z0-9-]+\.[1-9][0-9]*"),
                   {"predicted", "resolved", "superseded", "corrected"}),
}
OWN_FIELDS = {"rated": {"strength", "raters"}, "predicted": {"prediction_sha"}, "resolved": {"outcome"}}
OPTIONAL_FIELDS = {"resolved": {"approved_by"}}  # required for health topics, see tools/hypotheses.py
GRADES = ("very_low", "low", "moderate", "high")  # ascending
DOWN = ("risk_of_bias", "inconsistency", "indirectness", "imprecision", "publication_bias")
UP = ("large_effect", "dose_response", "opposing_confounding")
STRENGTH = {*GRADES, "not_rated", "not_applicable"}
OUTCOMES = {"came_true", "failed", "undetermined"}
# Events on these subjects carry no axis of a fact: no support, access review, period or preference.
SUBJECT_FIELDS = {"id", "claim", "event", "date", "recorded", "by", "source", "link", "revision", "external", "kinds"}
SHA256 = re.compile(r"[0-9a-f]{64}")
NA = {"unknown", "not_applicable"}
KINDS = {"fact", "measurement", "plan", "hypothesis", "opinion", "marketing", "prediction", "definition"}
ACCESS = {"ok", "caveat", "no", "embargo", "legal_review"} | NA
SUPPORT = {"supports", "partial", "not_supported"} | NA
FIELDS = {"id", "claim", "event", "date", "recorded", "by", "source", "link", "revision",
          "support", "availability", "inferred", "external", "kinds", "target", "until",
          "review_due", "preferred", "valid_from", "historical", "registered_before_data", "analysis_reproducible"} | project_events.PROJECT_FIELDS | set().union(*OWN_FIELDS.values(), *OPTIONAL_FIELDS.values())


def require(test, reason):
    if not test:
        raise ValueError(reason)


def day(value):
    result = date.fromisoformat(value)
    require(result.isoformat() == value, "expected YYYY-MM-DD")
    return result


def steps_ok(steps):
    """Reasons of a grade, after GRADE: down one or two for a doubt, up only if nothing was lowered (ADR-0019 D2)."""
    return isinstance(steps, list) and all(
        isinstance(s, dict) and set(s) == {"domain", "change", "reason", "source"} and type(s["change"]) is int
        and (s["domain"] in DOWN and s["change"] in (-1, -2) or s["domain"] in UP and s["change"] in (1, 2))
        and all(isinstance(s[k], str) and s[k].strip() for k in ("reason", "source")) for s in steps
    ) and len({s["domain"] for s in steps}) == len(steps) and len({s["change"] > 0 for s in steps}) <= 1


def validate_subject(e, prior):
    """ADR-0019 D2, D4: subject, own fields and order of `rated`, `predicted`, `resolved`. `prior`: earlier events of the claim."""
    kind = e["event"]
    own = set().union(*OWN_FIELDS.values()) & set(e)
    require(own == OWN_FIELDS.get(kind, set()), "own fields of " + kind)
    pattern, allowed = SUBJECTS.get(e["claim"].split(".", 1)[0], (None, None))
    if pattern is None:
        require(kind not in OWN_FIELDS and "approved_by" not in e, kind + " needs its own kind of subject")
        return
    require(pattern.fullmatch(e["claim"]) and kind in allowed, "event does not fit the subject")
    needs_target = {"target"} if kind in {"revised", "corrected", "superseded"} else set()
    require(set(e) <= SUBJECT_FIELDS | own | needs_target | OPTIONAL_FIELDS.get(kind, set()), "field does not belong to this subject")
    require(SHA256.fullmatch(e["revision"]), "revision must be a sha256 of the definition")
    require(prior or kind in {"rated", "predicted"}, "history must start with rated or predicted")
    cancelled = {a["target"] for a in prior if a["event"] == "corrected"}
    active = [a for a in prior if a["id"] not in cancelled]
    # A cancelled event and its correction set no floor: the right outcome keeps its real date.
    require(all(a["date"] <= e["date"] for a in active if a["event"] != "corrected"), "event before its predecessor")
    if kind == "rated":
        raters = e["raters"]
        require(isinstance(raters, list) and len(raters) >= 2 and all(
            isinstance(x, dict) and set(x) - {"steps"} == {"by", "strength"} and isinstance(x["by"], str) and x["by"].strip()
            and isinstance(x["strength"], str) and x["strength"] in STRENGTH for x in raters), "raters")
        require(len({x["by"].strip().casefold() for x in raters}) == len(raters), "raters must differ")
        require(all(steps_ok(x.get("steps", [])) for x in raters), "steps: domain, change, reason, source")
        given = {x["strength"] for x in raters}
        # The lower grade stands. "not_rated" and "not_applicable" are not grades: they need agreement.
        lowest = min(given, key=GRADES.index) if given <= set(GRADES) else given.pop() if len(given) == 1 else None
        require(lowest is not None and e["strength"] == lowest, "strength must be the lowest grade given")
    elif kind == "predicted":
        require(not prior, "a changed prediction is a new hypothesis")
        require(isinstance(e["prediction_sha"], str) and SHA256.fullmatch(e["prediction_sha"]), "prediction_sha")
    elif kind == "resolved":
        require(isinstance(e["outcome"], str) and e["outcome"] in OUTCOMES, "outcome")
        require("approved_by" not in e or e["approved_by"] == "owner", "approved_by")
        require(not any(a["event"] in {"resolved", "superseded"} for a in active), "already decided or replaced")
    elif kind == "superseded":
        require(not any(a["event"] in {"resolved", "superseded"} for a in active), "already decided or replaced")
    elif kind == "corrected":
        require(any(a["id"] == e.get("target") and a["event"] in {"rated", "resolved"} for a in active),
                "only a rating or an outcome can be corrected")


def cancelled(events):
    """Ids that a correction or a retraction takes out. One that is itself cancelled takes out nothing: its target counts again."""
    out = set()
    for e in reversed(events):                  # a target always stands before the event that names it
        if e["event"] in {"corrected", "retracted"} and e["id"] not in out:
            out.add(e["target"])
    return out


def unique(pairs):
    """object_pairs_hook: a repeated key would hide its first value from every check."""
    require(len({k for k, _ in pairs}) == len(pairs), "repeated key")
    return dict(pairs)


def validate(events):
    seen = {}
    revisions = {}
    starts = {}
    previous = date.min
    by_claim = {}
    for e in events:
        require(set(e) <= FIELDS, "unknown event field or stored axis")
        for key in ("id", "claim", "event", "by", "source", "link", "revision"):
            require(isinstance(e.get(key), str) and e[key].strip(), "missing " + key)
        require(e["id"] not in seen and e["event"] in EVENTS, "event identity")
        require(day(e["date"]) <= day(e["recorded"]) and previous <= day(e["recorded"]), "event dates")
        previous = day(e["recorded"])
        require(e["link"].startswith("https://") and not re.search(r"[\s()<>]", e["link"]), "source link")
        require(e.get("support", "unknown") in SUPPORT, "support")
        require(e.get("availability", "unknown") in {"available", "unavailable", "pointer_off"} | NA, "availability")
        require(e.get("external", "unknown") in ACCESS, "external")
        kinds = e.get("kinds", ["unknown"])
        require(isinstance(kinds, list) and kinds and len(kinds) == len(set(kinds)) and
                (set(kinds) <= KINDS or (len(kinds) == 1 and kinds[0] in NA)), "kind")
        if project_events.is_project_event(e):
            project_events.validate_project(e)
        for flag in ("inferred", "preferred", "registered_before_data", "historical", "analysis_reproducible"):
            if flag in e:
                require(type(e[flag]) is bool, flag)
        for field in ("until", "valid_from", "review_due"):
            if field in e:
                day(e[field])
        if "until" in e and "valid_from" in e:
            require(e["valid_from"] <= e["until"], "validity interval")
        prior = by_claim.setdefault(e["claim"], [])
        validate_subject(e, prior)
        gone = cancelled(prior) if "target" in e else set()
        prior.append(e)
        if "target" in e:
            require(isinstance(e["target"], str), "target")
        if e["event"] in {"corrected", "retracted", "superseded", "revised"}:
            old = seen.get(e.get("target"))
            require(old and old["claim"] == e["claim"] and old["date"] <= e["date"], "invalid target")
            if e["event"] == "revised":
                require(e["revision"] != old["revision"], "revision unchanged")
            else:
                require(e["revision"] == old["revision"], "wrong revision")
        if e["event"] == "preregistered":
            require(e.get("registered_before_data") is True, "prospective registration evidence missing")
        if e["event"] in {"retracted", "corrected"}:
            require(e["target"] not in gone and not any(a.get("target") == e["target"] and a["id"] not in gone for a in seen.values()),
                    "inactive target")
        key, rev = e["claim"], e["revision"]
        if e["event"] == "revised":
            require(revisions.get(key) == old["revision"] and (key, rev) not in starts,
                    "revision must replace current version")
            revisions[key] = rev
            starts[key, rev] = e["date"]
        else:
            require(revisions.setdefault(key, rev) == rev, "missing revision event")
            require(starts.setdefault((key, rev), "0001-01-01") <= e["date"], "event before revision")
        seen[e["id"]] = e


def journal(path, base=b""):
    raw = Path(path).read_bytes()
    require(raw.startswith(base) and raw.endswith(b"\n"), "journal must be append-only")
    events = [json.loads(line, object_pairs_hook=unique) for line in raw.splitlines()]
    validate(events)
    return events


def lost_periods(events):
    """ADR-0019 D1: claims whose current revision dropped the valid time an earlier revision had."""
    out, by_claim = [], {}
    for e in events:
        by_claim.setdefault(e["claim"], []).append(e)
    for claim, group in by_claim.items():
        gone = cancelled(group)
        periods = []  # one set of period fields per revision, in order
        for e in group:
            if e["event"] == "revised" or not periods:
                periods.append(set())
            if e["id"] not in gone:
                periods[-1] |= {"valid_from", "until", "historical"} & set(e)
        # Compare with the last revision that had a period: a second rewording must not hide the loss.
        lost = next((p for p in reversed(periods[:-1]) if p), set()) - periods[-1]
        if lost:
            out.append(f"{claim}: the new revision does not repeat {', '.join(sorted(lost))}; valid time is unknown again")
    return out


def replay(events, at, disclosure="unknown", about=None):
    """One assertion. `at`: as known on this day (recording time). `about`: true on this day (valid time), `at` by default.
    `about` decides `life` only; rank and freshness stay those of `at`."""
    day(at)
    about = at if about is None else about
    day(about)
    validate(events)
    require(len({e["claim"] for e in events}) <= 1, "mixed assertions")
    require(disclosure in ACCESS, "disclosure")
    history = sorted((e for e in events if e["recorded"] <= at), key=lambda e: e["date"])
    unknown = dict.fromkeys(("support", "evidence", "kind", "life", "freshness", "external"), "unknown")
    if not history:
        return dict(unknown, rank=None, edges=[], events=[], kinds=[])
    version = history[0]["revision"]
    for e in history:
        if e["event"] == "revised":
            version = e["revision"]
    rows = [e for e in history if e["revision"] == version]
    removed = cancelled(rows)
    active = [e for e in rows if e["id"] not in removed]
    # A later review of one locator invalidates its previous editorial decision.
    latest_edges = {}
    for e in active:
        if "support" in e or "availability" in e or e["event"] == "reviewed":
            latest_edges[e["source"]] = e
    edges = list(latest_edges.values())
    def latest(field, default="unknown"):
        return next((e[field] for e in reversed(active) if field in e), default)
    types = {e["event"] for e in active}
    kinds = latest("kinds", ["unknown"])
    access = latest("external")
    blocked = next((e.get("external", "unknown") for e in history
                    if e.get("external") not in {"ok", "caveat"}), None)
    if blocked:
        access = blocked
    elif disclosure not in {"ok", "caveat"}:
        access = disclosure
    elif disclosure == "caveat" or any(e.get("external") == "caveat" for e in history):
        access = "caveat"
    # A broken locator is not counterevidence. Never infer verification from access.
    values = {e.get("support", "unknown") if e.get("availability") == "available"
              else "unknown" for e in edges}
    support = "unknown"
    if values == {"not_applicable"}:
        support = "not_applicable"
    elif values == {"supports"}:
        support = "supports"
    elif values == {"not_supported"}:
        support = "not_supported"
    elif values & {"partial", "supports"}:
        support = "partial"
    if "disputed" in types:
        support = "disputed"
    if "refuted" in types:
        support = "refuted"
    def life_on(moment):
        if "superseded" in types:
            return "superseded"
        if latest("until", moment) < moment:
            return "expired"
        if latest("valid_from", moment) > moment:
            return "future"
        if latest("historical", False):
            return "historical"
        return "current" if latest("valid_from", None) else "unknown"
    life = life_on(at)
    due = latest("review_due", None)
    fresh = ("fresh" if at < due else "due" if at == due else "overdue") if due else (
        "not_applicable" if life == "historical" else "unknown" if "reviewed" in types else "never_checked")
    # Process events are not interchangeable. A negative result is not a lower grade.
    level = "E0" if "claimed" in types else "unknown"
    if "documented" in types:
        level = "E1"
    if "reproduced_by_memory" in types:
        level = "E2r"
    if "reproduction_failed" in types:
        level = "E2f"
    if ("preregistered" in types and "data_published" in types and "reproduced_by_memory" in types
            and min(e["date"] for e in active if e["event"] == "preregistered")
            < min(e["date"] for e in rows if e["event"] in {
                "data_published", "reproduced_by_memory", "reproduction_failed",
                "replication_failed", "independent_replication"})
            and min(e["date"] for e in active if e["event"] == "data_published")
            <= min(e["date"] for e in active if e["event"] == "reproduced_by_memory")
            and "reproduction_failed" not in types):
        level = "E3"
    if "independent_replication" in types and not types & {"replication_failed", "reproduction_failed"}:
        level = "E4"
    if not (types & {"independent_replication", "reproduced_by_memory", "reproduction_failed"}) and (
            "data_published" in types and support == "supports"):
        level = "E2" if any(e["event"] == "data_published" and e.get("analysis_reproducible")
                            for e in active) else level
    rank = None
    if access in {"ok", "caveat"}:
        rank = "normal"
        if types & {"refuted", "withdrawn", "retracted"} or life in {"superseded", "expired"}:
            rank = "deprecated"
        elif (support == "supports" and life == "current" and fresh == "fresh"
              and not types & {"replication_failed", "reproduction_failed", "disputed"}
              and any(e.get("preferred") and e["event"] == "reviewed" and e.get("support") == "supports"
                      and e.get("availability") == "available"
                      # A newer review of another source cannot renew this choice.
                      and e.get("review_due", at) > at for e in edges)):
            rank = "preferred"
    if "refuted" in types or "withdrawn" in types or "retracted" in types:
        level = "unknown"
    return dict(support=support, evidence=level, life=life_on(about), freshness=fresh, external=access,
                rank=rank, kind="mixed" if len(kinds) > 1 else kinds[0], kinds=kinds,
                revision=version, edges=edges, events=sorted(types))


def period(rows, at, about, disclosure):
    """Valid time of one claim as known on `at`: what holds on `about`, its bounds, and since when that is on record."""
    state = replay(rows, at, disclosure, about)
    current = [e for e in rows if e["recorded"] <= at and e["revision"] == state.get("revision")]
    removed = cancelled(current)
    active = sorted((e for e in current if e["id"] not in removed), key=lambda e: e["date"])
    out = {"life": state["life"]}
    for field in ("valid_from", "until", "historical"):
        source = next((e for e in reversed(active) if field in e), None)
        if source:
            out[field] = source[field]
            out["period_on_record_since"] = max(out.get("period_on_record_since", ""), source["recorded"])
    return out


def known(repo, ref, events, fact_id, at, about=None):
    """ADR-0019 D1: what memory said about a fact on day `at` (UTC) and what it says now.
    Wording from git, valid time from the journal. The answer to a missing record is "no public record", never "false"."""
    import check_quotations
    import fact_versions
    import release_diff
    day(at)
    about = at if about is None else about
    day(about)
    nothing = "no public record on that day"
    out = {"fact": fact_id, "at": at, "about": about, "then": nothing, "now": "no public record"}
    current = repo.snapshot(ref).get(fact_id)
    if current is None:
        return out
    rows = fact_versions.history(repo, ref)[fact_id]
    events = [e for e in events if e["claim"] == fact_id]
    past = [r for r in rows if r["recorded"][:10] <= at]

    def shown(row, fact, cutoff, wording=True):
        part = {"recorded": row["recorded"], "commit": row["commit"], "status": fact["status"], "as_of": fact.get("as_of")}
        if wording:
            for lang, ru in (("say_en", False), ("say_ru", True)):
                part[lang] = check_quotations.verdict(fact, ru) + (check_quotations.say_text(fact, ru) or "")
        else:
            part["wording"] = "not repeated: closed to outside use or not public since then, wrong about someone else's work, or withheld by the editor of a list of changes"
        return part | period(events, cutoff, about, fact["external"])

    latest = max([at, *(e["recorded"] for e in events)])
    out["now"] = shown(rows[-1], current[0], latest)
    if past and past[-1]["state"] == "present":
        row = past[-1]
        # The wording that still stands is shown as it may be shown today. An older one is not repeated if the fact was
        # closed to outside use or left the public tree at any time since (ADR-0019 D5).
        same = row is rows[-1]
        # Nor is an old wording that a list of changes marks as wrong about someone else's work, withholds or has cleaned.
        kept_out = any(isinstance(e, dict) and e.get("id") == fact_id and ("others" in e or e.get("withheld") or e.get("redacted"))
                     for doc in release_diff.load(repo.root).values() if isinstance(doc, dict) for e in doc.get("entries") or [])
        out["then"] = shown(row, current[0] if same else row["fact"], at, same or not (row["closed"] or kept_out))
    return out


def record_dates(fact, cutoff, tr):
    """Keep the precision of the current fact, even if it only names a month or year."""
    value = str(fact.get("as_of") or "")
    if value:
        require(re.fullmatch(r"[0-9]{4}(?:-[0-9]{2}){0,2}", value), "invalid as_of")
        day(value + "-01" * (2 - value.count("-")))
    checked = fact.get("last_verified_at") or fact.get("checked")
    return " · ".join((
        tr("Fact as of", "Дата факта") + " (`as_of`) " + (value or "—"),
        tr("Source checked", "Сверка с источником") + " " + (str(day(str(checked))) if checked else "—"),
        tr("Journal cutoff", "Срез журнала") + " " + str(day(cutoff)),
    ))


def late_check(fact, group, tr):
    """The wording was read again after the last review in the journal: say which reading the source mark belongs to."""
    checked = str(fact.get("last_verified_at") or fact.get("checked") or "")
    reviews = [e["date"] for e in group if e["event"] == "reviewed"]
    if not reviews or not checked or max(reviews) >= checked:
        return []
    return [tr(f"The source mark above comes from the review of {max(reviews)}. The statement was checked again on {checked}; that check is not in the journal yet.",
               f"Отметка об источнике выше относится к сверке {max(reviews)}. Утверждение перепроверено {checked}; в журнале этой проверки ещё нет."), ""]


def history_levels(rows):
    """One level per draft or dated event, never a grade for a project."""
    groups = {}
    for row in rows:
        if row["claim"].startswith("agenda.") or project_events.is_project_event(row):
            groups.setdefault(row["claim"], []).append(row)
    levels = {}
    for claim, group in groups.items():
        state = replay(group, group[-1]["recorded"], "caveat")
        require(state["rank"] is not None, "restricted research event")
        # A reworded draft still only states a hypothesis (E0). Its journal takes nothing but `claimed` and `revised`.
        draft = claim.startswith("agenda.") and {e["event"] for e in group} <= {"claimed", "revised"}
        levels[claim] = "E0" if draft else state["evidence"]
    return levels


LEVEL_WORDS = {
    "E0": ("claimed only, no document shows data", "только заявлено, документа с данными нет"),
    "E1": ("a document exists; data not shown or not reproducible", "документ есть; данные не показаны или не воспроизводимы"),
    "E2": ("shown on data; the analysis is reproducible", "показано на данных; анализ воспроизводим"),
    "E2r": ("the memory's own recalculation matched", "пересчёт памяти совпал"),
    "E2f": ("the memory's own recalculation did not match", "пересчёт памяти не совпал"),
    "E3": ("registered before the data", "зарегистрировано до данных"),
    "E4": ("repeated independently", "независимо повторено"),
}


def state_words(state, card, tr):
    """The four axes of a claim in words: level, support, outside use, rank. `card`: link to the fact record."""
    import fact_support
    level = state["evidence"]
    shown = f"{level} ({tr(*LEVEL_WORDS[level])})" if level in LEVEL_WORDS else tr("not set", "не указан")
    own = {"refuted": ("the claim is refuted", "утверждение опровергнуто"), "disputed": ("disputed", "оспаривается")}
    support = tr(*own[state["support"]]) if state["support"] in own else tr("source: ", "источник: ") + fact_support.SUPPORT[tr("en", "ru")][state["support"]]
    outside = tr("allowed as worded", "можно в этой формулировке") if state["external"] == "ok" else (
        tr("only with the caveat of the ", "только с оговоркой из ") + f"[{tr('fact record', 'карточки факта')}]({card})")
    record = tr("replaced or withdrawn", "заменена или снята") if state["rank"] == "deprecated" else tr("in use", "действует")
    return (f"{tr('Evidence level', 'Уровень свидетельства')}: {shown} · {support} · "
            f"{tr('outside use', 'вовне')}: {outside} · {tr('record', 'запись')}: {record}")


def level_word(level, tr):
    return tr("level not set", "уровень не указан") if level == "unknown" else level


def support_word(support, tr):
    """Words of tools/fact_support.py; `disputed` and `refuted` exist only in this replay."""
    own = {"disputed": ("disputed", "оспаривается"), "refuted": ("contradicts", "противоречит")}
    if support in own:
        return tr(*own[support])
    import fact_support
    return tr(fact_support.SUPPORT["en"][support], fact_support.SUPPORT["ru"][support])


def render(root, facts, public, out, write, tr):
    """Expose only permitted card IDs. No free-form source text is interpolated."""
    path = root / "brain/evidence-events.jsonl"
    import check_quotations
    rows = journal(path)
    verify_prefix(path)
    items = {f["id"]: f for f in facts if (f["_e"], f["id"]) in public}
    as_at = max(e["recorded"] for e in rows)
    title = tr("Evidence history", "История свидетельств")
    index = [f"# {title}", "", tr(
        "Each line is one recorded statement with a link to its history. After it stand two marks. First, the evidence level: "
        "E0, claimed only, no document shows data; E1, a document exists, but the data are not shown or not reproducible; E2, shown on "
        "data with a reproducible analysis; E3, shown with a preregistration made before the data; E4, independent replication. "
        "Then what the cited source does for the recorded wording. A source check does not establish the effect.",
        "Каждая строка — одна записанная формулировка со ссылкой на её историю. После неё две пометки. Сначала уровень свидетельства: "
        "E0 — только заявлено, документа с данными нет; E1 — документ есть, но данные не показаны или не воспроизводимы; E2 — показано на "
        "данных, анализ воспроизводим; E3 — показано с предрегистрацией, сделанной до данных; E4 — независимый повтор. "
        "Затем — что даёт для этой формулировки указанный источник. Сверка с источником не "
        "доказывает эффект."), ""]
    ext = tr(".md", ".ru.md")
    project_path = out / "evolution" / "research-projects.md"
    index.extend([f"[{tr(*project_events.TITLE)}](evolution/research-projects.md)", ""])
    visible_claims = set()
    for key in sorted({e["claim"] for e in rows}):
        f = items.get(key)
        if not f or f["external"] not in ("ok", "caveat"):
            continue
        group = [e for e in rows if e["claim"] == key]
        state = replay(group, as_at, f["external"])
        if state["rank"] is None or any(e.get("external") not in ("ok", "caveat") for e in group):
            continue
        require(re.fullmatch(r"[a-z0-9.-]+", key), "bad page id")
        visible_claims.add(key)
        said = tr(check_quotations.verdict(f) + check_quotations.say_text(f), check_quotations.verdict(f, True) + check_quotations.say_text(f, True))
        index.append(f"- {said} ([{tr('history', 'история')}](evolution/{key}.md)) · {level_word(state['evidence'], tr)} · "
                     f"{tr('source', 'источник')}: {support_word(state['support'], tr)}")
        lines = [f"# {title} · {key}", "", f"[{title}](../evolution.md)", "",
                 tr(check_quotations.verdict(f) + f["say_en"], check_quotations.verdict(f, True) + f["say_ru"]), "",
                 record_dates(f, as_at, tr), "",
                 state_words(state, "../" * (len(out.relative_to(root).parts) + 1) + f"docs/facts/{f['_e']}{ext}#{key}", tr), "",
                 *late_check(f, group, tr),
                 tr("Documentary support concerns the recorded statement. Replication requires its own event.",
                    "Опора относится к формулировке записи. Для повтора нужно отдельное событие."), "",
                 tr("| Date | Event | Source |", "| Дата | Событие | Источник |"), "|---|---|---|"]
        for e in sorted(group, key=lambda e: e["date"]):
            require(re.fullmatch(r"https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/[a-f0-9]{40}/brain/facts/[a-z0-9.-]+\.yaml#L[0-9]+", e["link"]), "unapproved public source")
            action = tr(e["event"].replace("_", " "), EVENTS[e["event"]])
            lines.append(f"| {e['date']} | {action} | [`{key}`]({e['link']}) |")
        write(out / "evolution" / (key + ".md"), "\n".join(lines) + "\n")
    root_relative = "../" * len(project_path.parent.relative_to(root).parts)
    levels = history_levels(rows)
    agenda_history.render(root, rows, visible_claims, tr, root_relative, project_path.parent, write, levels)
    agenda = "../" * len(out.relative_to(root).parts) + "pages/research-agenda" + tr(".md", ".ru.md")
    index.extend(["", f"[{tr('Hypothesis histories in the research agenda', 'Истории гипотез в повестке')}]({agenda})"])
    study_pages = {}
    summary = project_events.render_project_history(rows, visible_claims, tr, root_relative, study_pages, levels)
    write(project_path, summary)
    for key, text in study_pages.items():
        write(project_path.parent / f"study-{key}.md", text)
    write(out / "evolution.md", "\n".join(index) + "\n")

# Append a checkpoint for each accepted batch. Older prefixes must still match.
CHECKPOINTS = [
    (8976, "4c56c3eb5883b1a6241d8bf647fef2395e8533928f523e12eaa4b1b159e81800"),
    (15987, "f51fed712b767c880d90c35a3419f5f17f37cace8f5c34312c28992e1e33045a"),
    (21540, "e1ebbafa746c24670c1aa34964209eb8942055f79e5d4ceb21a6d95dec8aef9e"),
    (38319, "cf9d0b1289fa0edba52fac5338335957ef00cc81b3ebee673bc53519f43d18d0"),
    (38803, "c7614d4964b5aaf37148be937f3be8d49bab3cef271172eefd6cf969120a74e2"),
    (39287, "847009bd5a3934c4bcd845b2cd9cd9d20b4d190700ce6e2ce11effde502e7083"),
    (39761, "302cb4a3dd61df98c54e2159d110f10ca89c636c0a3ea8bdf9642f23d1dcd5a0"),
    (53817, "76cc9f718680756928eadff03d93a7356c17bee15a339ce8e2daba596b85e144"),
    (56439, "02cf7836fca2b8ddae9da7b9a5a45fff075fbe3671d2eb6b405981c319611714"),
    (56918, "103b54c9a10c5bd9cbb2f4b13fe1da97f3ef6689b0128da05463e4d20254865c"),
    (68469, "055d63d817be3b31d421931877610171afca46c74e4678d3738464533ad57a2a"),
    (69921, "c90ff4b1dd52d03228fc3ad017928218de71b409ed1cb2c5a1cc8d66de76a870"),
    (70400, "3e6ae640b52b8dbe2495f8830acc4290d3b2675e486952d5544129bacd21f76d"),
    (72307, "0325a8de90836091534ee6982b4ef4346cfca6cea41bcecd66578fde77eea977"),
]


def verify_prefix(path):
    raw = Path(path).read_bytes()
    for length, expected in CHECKPOINTS:
        require(hashlib.sha256(raw[:length]).hexdigest() == expected, "accepted event history changed")
    require(len(raw) == CHECKPOINTS[-1][0], "append a checkpoint for the new batch")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", type=Path, help="previous accepted JSONL")
    parser.add_argument("--at", help="as known on YYYY-MM-DD")
    parser.add_argument("--about", help="true on YYYY-MM-DD (valid time); --at by default")
    parser.add_argument("--fact", metavar="ID", help="what memory said about this fact on --at and what it says now; needs git history")
    parser.add_argument("--ref", help="with --fact: branch to read, origin/main by default")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1] / "brain/evidence-events.jsonl"
    rows = journal(path, args.base.read_bytes() if args.base else b"")
    verify_prefix(path)
    if args.fact:
        import fact_versions
        try:
            with fact_versions.Repo() as repo:
                answer = known(repo, args.ref or fact_versions.default_ref(repo), rows, args.fact,
                               args.at or date.today().isoformat(), args.about)
        except (fact_versions.Problem, ValueError) as exc:
            parser.exit(2, f"evolution: {exc}\n")
        print(json.dumps(answer, ensure_ascii=False, indent=1))
        raise SystemExit(0)
    cutoff = args.at or max(e["recorded"] for e in rows)
    for key in sorted({e["claim"] for e in rows}):
        group = [e for e in rows if e["claim"] == key]
        print(json.dumps({"claim": key, **replay(group, cutoff, about=args.about)}, ensure_ascii=False))
