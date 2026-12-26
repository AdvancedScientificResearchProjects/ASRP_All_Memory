#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""What is happening with a project or channel now: views/current-state.md (EN) and views/ru/current-state.md.

The state is the neuron's `status` (brain/entities.yaml, values of rules/schema.md § 1). What it rests on is one fact,
`<neuron>.current-status`: one sentence, date, source. This tool joins the two and checks that they agree; it decides nothing.
Written by tools/gen_views.py, checked by tools/check.py --schema.
"""
KINDS = ("project", "product", "study", "channel")
KEY = "current-status"
VALUES = ("active", "planned", "dormant", "closed", "refuted", "unknown")  # rules/schema.md § 1
WORDS = {"active": ("active", "действует"), "planned": ("planned", "запланировано"), "dormant": ("dormant", "затихло"),
         "closed": ("closed", "закрыто"), "refuted": ("refuted", "опровергнуто"),
         "unknown": ("not established", "не установлено")}
HEADS = {"project": ("Projects", "Проекты"), "product": ("Products", "Продукты"),
         "study": ("Studies", "Исследования"), "channel": ("Channels", "Каналы")}


def word(status, ru=False):
    """The state of a neuron in an index: Russian pages show the Russian word, English pages the stored value."""
    return WORDS[status][1] if ru and status in WORDS else status or ""


def errors(ents, facts):
    """A state without a fact that carries it, or a fact that leaves the state open, is an error."""
    err = []
    for e in ents:
        i, st = e.get("id"), e.get("status")
        if st is not None and st not in VALUES:
            err.append(f"entities:{i}: status {st!r} not in schema")
        if e.get("kind") not in KINDS or e.get("visibility") != "public":
            continue
        x = facts.get(f"{i}.{KEY}")
        if x is None:
            err.append(f"entities:{i}: no fact {i}.{KEY} (date, source and one sentence for the state)")
        elif (st == "unknown") != (x.get("status") == "open"):
            err.append(f"entities:{i}: status {st} disagrees with {i}.{KEY} ({x.get('status')}): unknown goes with an open fact")
        elif x.get("status") == "refuted":
            err.append(f"entities:{i}: {i}.{KEY} is refuted; write the state that holds")
    return err


def render(ents, facts, T, esc, name, card, words):
    """The page. `card(x, text)` links a fact, `words(x)` is the display word of its status."""
    by_id = {x["id"]: x for x in facts}
    mem = [e for e in ents.values() if e.get("kind") in KINDS]
    count = {v: sum(1 for e in mem if e.get("status") == v) for v in VALUES}
    w = lambda v: T(*WORDS[v])
    L = [f"# {T('Current state of projects and channels', 'Текущее состояние проектов и каналов')} ({len(mem)})\n",
         " · ".join(f"{w(v)}: {count[v]}" for v in VALUES if count[v]) + "\n",
         T("How to read a state:", "Как читать состояние:"), "",
         T("- **active**: a service whose page opened at the check, a channel or media outlet that published within a year, or a study whose repository calls itself under way and has work dated within a year. It does not mean that an effect or a benefit is shown.",
           "- **действует**: сервис, чья страница открылась при проверке; канал или издание, где публиковали в течение года; исследование, чей репозиторий называет себя идущим и содержит работу за последний год. Это не значит, что эффект или польза показаны."),
         T("- **planned**: a plan, a concept or an empty account; the launch or the main study has not started, though pilot material may exist.",
           "- **запланировано**: план, концепция или пустой аккаунт; запуска или основного исследования ещё не было, пилотные материалы возможны."),
         T("- **dormant**: exists, but published nothing for more than a year.",
           "- **затихло**: существует, но больше года ничего не публиковало."),
         T("- **not established**: the sources do not document a state, or only a label says so.",
           "- **не установлено**: источники не документируют состояние, или о нём говорит только метка."), "",
         T("*Documented*, *stated* and *open* say what the sentence rests on: a document of the owning hub; a web page or the project's own list; or nothing yet that settles the state. \"Source: not checked\" means that a second, separate check of the source is not recorded. Quote the state with its date.",
           "Слова «задокументировано», «заявлено» и «открыто» говорят, на чём держится фраза: на документе профильного хаба; на веб-странице или собственном списке проекта; или на том, что состояние пока ничем не установлено. Пометка «источник: не проверено» значит, что вторая, отдельная сверка с источником не записана. Приводите состояние вместе с датой."), "",
         T("Names used below: the *Research Hub* is ASRP's public repository of studies and reports; the *ecosystem map* is ASRP's own public description of its projects; the *channel inventory* is the list of media and channels in that map; *the site* is asrp.tech.",
           "Названия в таблицах: Research Hub — публичный репозиторий исследований и отчётов ASRP; карта экосистемы — собственное публичное описание проектов ASRP; перечень каналов — список медиа и каналов в этой карте; «сайт» — asrp.tech.")]
    for k in KINDS:
        rows = sorted((e for e in mem if e["kind"] == k), key=lambda e: name(e).lower())
        if not rows:
            continue
        L += [f"\n## {T(*HEADS[k])} ({len(rows)})\n",
              T("| Name, state | What is known | As of, basis |", "| Имя, состояние | Что известно | На дату, основание |"), "|---|---|---|"]
        for e in rows:
            x = by_id.get(f"{e['id']}.{KEY}")
            cell = f"{esc(name(e) if e.get('kind') == 'channel' else name(e).replace('_', ' '))}<br>**{w(e.get('status') or 'unknown')}**"
            if x is None:
                L.append(f"| {cell} | {T('no state is recorded', 'состояние не записано')} | — |")
                continue
            L.append(f"| {cell} | {esc(T(x['say_en'], x['say_ru']))} | {x['as_of']}<br>{card(x, words(x))} |")
    return "\n".join(L) + "\n"
