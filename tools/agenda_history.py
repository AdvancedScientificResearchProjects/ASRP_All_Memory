# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Index editorial records separately from evidence about a prediction."""
import csv
import hashlib
import json
import re
from collections import defaultdict

BLOB = "https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/"
SOURCE = "tools/research_agenda.json"

# Editorial changes and their verified key lines. Build and CI work without Git history.
REVISIONS = {
    "b44b6b63a58d2e3a89d0ed3dd0e0a6dcab7ee79b": ("2026-12-21", {
        "field": 2, "density": 20, "composition": 41, "morphology": 62, "plasma": 80, "detector": 98,
        "priming": 116, "radish": 134, "frames": 155, "plants": 176, "fish": 194, "daat": 212,
        "motifs": 230, "synchrony": 248, "lucidity": 266, "induction": 284, "percentages": 302,
        "inspira": 320, "gfs": 338, "gms": 356, "art": 374, "neuro": 392, "ecp": 410, "artifact": 428,
        "qtdsa": 446,
    }),
    "a19e844239adcacf88e0ec9936f481ea68a971c7": ("2026-12-21", {
        "composition": 41, "radish": 134, "frames": 155,
    }),
    "f801687b94a58936457b5f8a7c6d08f097487c85": ("2026-12-21", {
        "field": 2, "inspira": 320, "gms": 356, "art": 374,
    }),
    "56ffac10bd1afb1a8b8aa4706db7f3aaca4ea3dc": ("2026-12-22", {
        "plasma": 80,
    }),
    "e805e99f8f803d48d4e3b2ea430683143247e90c": ("2026-12-22", {"inspira": 320}),
    "7b711a5c1c00e6bfd392058aded8468bda4a20c6": ("2026-12-22", {"inspira": 320}),
    "d8c7581f1c719763a41e43ea2dfa2e515e8da183": ("2026-12-24", {"field": 2}),
    "30808f8f2cf40bcd53f5a0e0992f85dc97da0163": ("2026-12-24", {"plasma": 80}),
    "10544c210706b631ff51c5ff5d085807aa42fee7": ("2026-12-25", {
        "field": 2, "density": 20, "composition": 41, "morphology": 62, "plasma": 80, "detector": 98,
        "priming": 116, "radish": 134, "frames": 155, "plants": 176, "fish": 194, "daat": 212,
        "motifs": 230, "lucidity": 266, "induction": 284, "percentages": 302, "inspira": 320, "gfs": 338,
        "gms": 356, "art": 374, "neuro": 392, "ecp": 410, "artifact": 428, "qtdsa": 446,
    }),
    "a19387bb880fcfa48b602f830d6722223f790cac": ("2026-12-25", {"induction": 284, "inspira": 320, "neuro": 392}),
    "f6551b58763702e62e8019e1766c58c402c19a18": ("2026-12-26", {"plasma": 80}),
    "a176101fb1e6a4f9b359c86a91adb29fbc8740c3": ("2026-12-26", {"detector": 98, "art": 374, "neuro": 392, "ecp": 410}),
}


# Canonical content at the last revision. Full-history tests compare it to
# Git. The schema job also needs to detect unrecorded edits in shallow clones.
LATEST_CARDS_SHA256 = "84d24b85d3476c94ea704d8e3c32ee03f8853ca55b2a29f18600c94dca9b85d8"


# Revisions that changed the prediction itself, in words. Every other revision left the prediction as it was;
# tests/test_project_events.py compares this list with Git.
PREDICTION_CHANGES = {
    ("a19e844239adcacf88e0ec9936f481ea68a971c7", "radish"): (
        "the prediction changed from \"Both reported methods favor the same side\" to \"Both methods report a positive contrast against the control side\"",
        "предсказание «Оба метода выделяют одну и ту же сторону» заменено на «Оба метода показывают положительную разность относительно контрольной стороны»"),
    ("56ffac10bd1afb1a8b8aa4706db7f3aaca4ea3dc", "plasma"): (
        "the prediction is now marked as a tested statement and gives the recalculated value 0.024072",
        "предсказание помечено как проверяемое утверждение и называет пересчитанное значение 0,024072"),
}


def cards_digest(cards):
    data = json.dumps(cards, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def histories(root, rows):
    cards = json.loads((root / SOURCE).read_text(encoding="utf-8"))
    if cards_digest(cards) != LATEST_CARDS_SHA256:
        raise ValueError("unrecorded agenda change: pin the revision, append its events and update LATEST_CARDS_SHA256")
    grouped = {key: [] for key in cards}
    for row in rows:
        if not row["claim"].startswith("agenda."):
            continue
        key = row["claim"][len("agenda."):]
        if key not in cards or not re.fullmatch("[a-z0-9-]+", key):
            raise ValueError("unknown agenda card")
        group = grouped[key]
        revision = row["revision"]
        if row["id"] != f"agenda.{key}.{revision[:12]}":
            raise ValueError("agenda event ID must match the card and revision")
        source, _, line = row["source"].rpartition(":")
        day, locations = REVISIONS.get(revision, (None, {}))
        if (day != row["date"] or source != SOURCE or key not in locations
                or line != str(locations[key])
                or row["link"] != f"{BLOB}{revision}/{SOURCE}#L{line}"):
            raise ValueError("invalid agenda source")
        # A draft edit cannot silently become a registration, review or result.
        allowed = {"id", "claim", "event", "date", "recorded", "by", "source",
                   "link", "revision", "external", "kinds"}
        if group:
            allowed.add("target")
        if (set(row) != allowed or row["external"] != "caveat" or row["kinds"] != ["hypothesis"]
                or row["event"] != ("revised" if group else "claimed")
                or (group and row["target"] != group[-1]["id"])):
            raise ValueError("invalid agenda draft history")
        group.append(row)
    if not all(grouped.values()):
        raise ValueError("missing agenda history")
    for key, events in grouped.items():
        if [e["revision"] for e in events] != [r for r, (_, changed) in REVISIONS.items() if key in changed]:
            raise ValueError("incomplete agenda revision sequence")
    return cards, grouped


def render(root, rows, visible, tr, prefix, directory, write, levels):
    import hypotheses
    cards, grouped = histories(root, rows)
    registry = hypotheses.states(rows)
    related = defaultdict(list)
    with (root / "docs/preregistration/sources.tsv").open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            if row["fact"] in visible and row["external"] in {"ok", "caveat"}:
                related[row["card"]].append(row["fact"])

    ext = tr(".md", ".ru.md")
    title = tr("Hypothesis history", "История гипотезы")
    notes = {
        "E0": tr("Current draft · E0 · The hypothesis has been stated. No test result is recorded here.",
                 "Текущий черновик · E0 · Гипотеза сформулирована. Результат проверки здесь не зафиксирован."),
        "unknown": tr("Current draft · unknown · No evidence level is recorded for this revision.",
                      "Текущий черновик · unknown · Для этой редакции ступень доказательности не указана."),
    }
    for key, group in grouped.items():
        label = cards[key][tr("en", "ru")]["title"]
        number, state = max(((int(k.rsplit(".", 1)[1]), s) for k, s in registry.items() if k.rsplit(".", 1)[0] == key), key=lambda x: x[0], default=(None, None))
        fixed = ""
        if number:
            outcome = (tr("no outcome is recorded", "исход не записан") if state["state"] == "open"
                       else tr("outcome: ", "исход: ") + tr(*hypotheses.WORDS[state["state"]]))
            fixed = tr(f" On {state['since']} the prediction and the rules for every outcome were fixed as `{key}.{number}` in the "
                       f"[hypothesis registry](../hypotheses.md), after the cited summaries had been seen; {outcome}.",
                       f" {state['since']} предсказание и правила для любого исхода закреплены под номером `{key}.{number}` в "
                       f"[реестре гипотез](../hypotheses.md), уже после знакомства с цитируемыми сводками; {outcome}.")
        last = max(e["recorded"] for e in rows if e["claim"] == "agenda." + key or e["claim"].rsplit(".", 1)[0] == "hypothesis." + key)
        lines = [
            f"# {title} · {label}", "",
            tr("[Evidence history](../evolution.md)", "[История свидетельств](../evolution.md)") + " · "
            + f"[{tr('Research agenda', 'Повестка')}]({prefix}pages/research-agenda{ext}) · "
            + f"[{tr('Draft', 'Черновик')}]({prefix}docs/preregistration/{key}{ext})", "",
            tr("Recorded through", "Записи по") + " " + last + " · "
            + tr("Draft history only", "Только история черновика"), "",
            notes[levels["agenda." + key]], "",
            tr("The dates below track edits to the draft. No registration or test outcome follows from an edit.",
               "Даты относятся к редакциям черновика. Изменение текста не подтверждает регистрацию или результат проверки.") + fixed, "",
            tr("| Commit date | Draft | Source |", "| Дата коммита | Черновик | Источник |"), "|---|---|---|",
        ]
        for event in group:
            action = (tr("First draft in memory", "Первая редакция черновика в памяти") if event["event"] == "claimed"
                      else tr("Revised draft", "Новая редакция черновика") + ": "
                      + tr(*PREDICTION_CHANGES.get((event["revision"], key), ("the prediction is unchanged", "предсказание прежнее"))))
            lines.append(f"| {event['date']} | {action} | [`{event['revision'][:7]}`]({event['link']}) |")
        lines += ["", tr("## History of cited statements", "## История цитируемых утверждений"), ""]
        if related[key]:
            lines += [f"- [`{fid}`]({fid}.md)" for fid in dict.fromkeys(related[key])]
        else:
            lines.append(tr("No public event history is linked to the cited statements.",
                            "У цитируемых утверждений нет связанного публичного журнала событий."))
        write(directory / f"agenda-{key}.md", "\n".join(lines) + "\n")
