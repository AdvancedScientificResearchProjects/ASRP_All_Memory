#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Hypothesis registry brain/hypotheses.yaml (ADR-0019 D4): rules, share of predictions that came true, page.

  python3 tools/hypotheses.py                 # check the registry against the agenda cards and the journal
  python3 tools/hypotheses.py --sha CARD.N    # `revision` and `prediction_sha` for the journal event `predicted`

The text of a prediction stays in tools/research_agenda.json. The registry adds what decides it. The outcome is a journal
event `resolved` (rules/schema.md § 11), never a field here.
"""
import csv
import datetime
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evolution  # noqa: E402
from migrate_vnext import digest  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = "brain/hypotheses.yaml"
CARDS = "tools/research_agenda.json"
OUTCOMES = ("came_true", "failed", "undetermined")
REQUIRED = {"about", "posed", "criterion", "resolves_when", "prediction_sha"}
OPTIONAL = {"studies", "publications", "registration", "health"}
PERCENT_FROM = 10  # a percentage appears once this many hypotheses have an outcome
DATE = re.compile(r"\b(?:19|20)\d\d-\d\d(?:-\d\d)?\b")
WORDS = {"came_true": ("came true", "сбылось"), "failed": ("failed", "не сбылось"),
         "undetermined": ("undetermined", "не определено"), "open": ("open", "открыто"),
         "replaced": ("replaced before a decision", "заменено до решения")}


def prediction_sha(card):
    return digest([card["en"]["prediction"], card["ru"]["prediction"]])


def revision(row):
    """Hash of the prediction together with everything that decides it, or says who decides."""
    return digest([row["prediction_sha"], row["about"], row["posed"], row["criterion"], row["resolves_when"],
                   {k: str(v) for k, v in (row.get("registration") or {}).items()}, bool(row.get("health"))])


def outside(url):
    """An https address whose service is not GitHub: there the author can set the date of a commit."""
    try:
        parts = urlsplit(str(url))
        host = (parts.hostname or "").rstrip(".")
    except ValueError:
        return False
    return parts.scheme == "https" and "." in host and not re.search(r"\s", str(url)) and not re.search(r"(^|\.)(github|githubusercontent)\.(com|io)$", host)


def bilingual(value):
    return isinstance(value, dict) and set(value) == {"en", "ru"} and all(isinstance(v, str) and v.strip() for v in value.values())


def iso(value):
    try:
        return datetime.date.fromisoformat(str(value))
    except ValueError:
        return None


def prediction_errors(row):
    """The part a corner may also declare (standard 1.5, K35): posed, criterion, resolves_when, registration."""
    out = []
    if row.get("posed") not in ("before_data", "after_data"):
        out.append("posed must be before_data or after_data")
    rules = row.get("criterion")
    if not (isinstance(rules, dict) and set(rules) == set(OUTCOMES) and all(map(bilingual, rules.values()))):
        out.append("criterion needs came_true, failed and undetermined, each in en and ru")
    elif any(len({" ".join(rules[o][lang].lower().split()) for o in OUTCOMES}) < 3 for lang in ("en", "ru")):
        out.append("the three rules of the criterion must differ")
    if not bilingual(row.get("resolves_when")):
        out.append("resolves_when needs en and ru")
    elif any(DATE.search(v) for v in row["resolves_when"].values()):
        out.append("resolves_when is a condition, not a date")
    reg = row.get("registration")
    if row.get("posed") == "before_data":
        ok = isinstance(reg, dict) and set(reg) == {"url", "date", "data_collection_start"}
        dates = ok and (iso(reg["date"]), iso(reg["data_collection_start"]))
        if not (ok and outside(reg["url"]) and all(dates) and dates[0] < dates[1]):
            out.append("before_data needs an outside registration (not GitHub) dated before the start of data collection")
    elif reg is not None:
        out.append("registration belongs to before_data")
    return out


def row_errors(row, facts):
    if not isinstance(row, dict) or not REQUIRED <= set(row) or set(row) - REQUIRED - OPTIONAL:
        return ["fields: " + ", ".join(sorted(REQUIRED)) + "; optional: " + ", ".join(sorted(OPTIONAL))]
    out = prediction_errors(row)
    if row["about"] not in ("world", "record"):
        out.append("about must be world or record")
    if not re.fullmatch("[0-9a-f]{64}", str(row["prediction_sha"])):
        out.append("prediction_sha")
    for key in ("studies", "publications"):
        value = row.get(key, [])
        if not (isinstance(value, list) and all(isinstance(v, str) and v.strip() for v in value)):
            out.append(f"{key} must be a list of strings")
    for ref in row.get("studies") or []:
        if isinstance(ref, str) and re.fullmatch(r"[a-z0-9-]+\.[a-z0-9.-]+", ref) and ref not in facts:
            out.append(f"studies: {ref} is not a public fact")
    if type(row.get("health", False)) is not bool:
        out.append("health must be true or false")
    return out


def states(rows):
    """hypothesis id -> state from the journal: open, an outcome, or replaced."""
    out = {}
    for e in rows:
        if not e["claim"].startswith("hypothesis."):
            continue
        key, state = e["claim"][len("hypothesis."):], out.get(e["claim"][len("hypothesis."):], {})
        if e["event"] == "predicted":
            state = {"state": "open", "revision": e["revision"], "prediction_sha": e["prediction_sha"], "since": e["recorded"], "by": e["by"]}
        elif e["event"] == "resolved":
            state = state | {"state": e["outcome"], "resolved": e["date"], "event": e["id"], "resolved_by": e["by"], "approved_by": e.get("approved_by")}
        elif e["event"] == "superseded":
            state = state | {"state": "replaced"}
        elif e["event"] == "corrected" and state.get("event") == e["target"]:
            state = {k: v for k, v in state.items() if k not in ("resolved", "event", "resolved_by", "approved_by")} | {"state": "open"}
        out[key] = state
    return out


def check_rows(registry, cards, rows, facts):
    if not isinstance(registry, dict):
        return ["top level must map <card>.<n> to a hypothesis"]
    errs, journal, numbers = [], states(rows), {}
    for key, row in registry.items():
        m = re.fullmatch(r"([a-z0-9-]+)\.([1-9][0-9]*)", str(key))
        if not m or m.group(1) not in cards:
            errs.append(f"{key}: expected <card>.<n> of an agenda card")
            continue
        numbers.setdefault(m.group(1), []).append(int(m.group(2)))
        bad = row_errors(row, facts)
        errs += [f"{key}: {b}" for b in bad]
        if bad:
            continue
        state = journal.get(key)
        if not state:
            errs.append(f"{key}: no event `predicted` in the journal")
        elif state["revision"] != revision(row) or state["prediction_sha"] != row["prediction_sha"]:
            errs.append(f"{key}: changed after it was frozen; a changed prediction is a new hypothesis")
        elif state["state"] in OUTCOMES:
            if state["resolved_by"].strip().casefold() == state["by"].strip().casefold():
                errs.append(f"{key}: the outcome is set by a role that did not write the hypothesis")
            if row.get("health") and state["approved_by"] != "owner":
                errs.append(f"{key}: the outcome of a health topic needs approved_by: owner")
    errs += [f"journal: hypothesis.{key} is not in the registry" for key in journal if key not in registry]
    for card, found in numbers.items():
        if sorted(found) != list(range(1, len(found) + 1)):
            errs.append(f"{card}: numbers must run from 1 without gaps")
        last = registry.get(f"{card}.{max(found)}")
        if isinstance(last, dict) and last.get("prediction_sha") != prediction_sha(cards[card]):
            errs.append(f"{card}: the prediction of the card changed; add {card}.{max(found) + 1} and mark the old one superseded")
        for n in found:
            if n < max(found) and journal.get(f"{card}.{n}", {}).get("state") == "open":
                errs.append(f"{card}.{n}: open, but a later number exists; mark it superseded")
    errs += [f"{card}: no hypothesis for this card" for card in cards if card not in numbers]
    return errs


def share(registry, journal):
    """Counts for `world` and `before_data` only. The percentage is None until PERCENT_FROM have an outcome."""
    keys = [k for k, r in registry.items() if r["about"] == "world" and r["posed"] == "before_data" and k in journal]
    n = {s: sum(journal[k]["state"] == s for k in keys) for s in (*OUTCOMES, "open", "replaced")}
    decided = sum(n[o] for o in OUTCOMES)
    return n | {"total": len(keys), "percent": round(100 * n["came_true"] / decided) if decided >= PERCENT_FROM else None}


def load(root):
    path = Path(root) / REGISTRY
    return yaml.safe_load(path.read_text(encoding="utf-8")) if path.exists() else None


def context(root):
    root = Path(root)
    facts = set()
    for path in (root / "brain/facts").glob("*.yaml"):
        facts |= set(re.findall(r"^- id: ['\"]?([^\s'\"]+)", path.read_text(encoding="utf-8"), re.M))
    return json.loads((root / CARDS).read_text(encoding="utf-8")), evolution.journal(root / "brain/evidence-events.jsonl"), facts


def check(root=ROOT):
    try:
        registry = load(root)
        cards, rows, facts = context(root)
    except (yaml.YAMLError, ValueError, OSError) as exc:
        return [f"{REGISTRY}: {exc}"]
    if registry is None:
        return [f"journal: hypothesis.{k} without {REGISTRY}" for k in states(rows)]
    return [f"{REGISTRY}: {e}" for e in check_rows(registry, cards, rows, facts)]


def page(registry, cards, rows, releases, tr, prefix, computed=frozenset(), blocks=None):
    """views/hypotheses.md. `releases`: dates of the releases, for "stayed open in N releases". `computed`: cards with a row in
    arithmetic.tsv. `blocks`: card -> tested share of successful blocks, per cent, from power.tsv."""
    blocks, tables = blocks or {}, prefix + "docs/preregistration/"
    lang, journal = tr("en", "ru"), states(rows)
    esc = lambda s: " ".join(str(s).split()).replace("|", "\\|")
    n = share(registry, journal)
    lines = ["# " + tr("Hypothesis registry", "Реестр гипотез"), "",
             tr("Each entry is one prediction, or one check of a published record, with a rule for every result. Whether the rules were written before the data is stated "
                "for each group below. A prediction that came true does not make any fact documented and does not raise the strength of evidence: it can have another cause.",
                "Каждая запись — одно предсказание или одна сверка опубликованной записи с правилом для любого результата. Записаны ли правила до данных, сказано в каждой "
                "группе ниже. Сбывшееся предсказание не делает факт задокументированным и не повышает силу доказательства: у него может быть другая причина."), "",
             tr("Short forms used in the rules: FP, false positives; TN, true negatives; pp, percentage points; κ, Cohen's kappa, agreement beyond chance; "
                "Bin(n, p), the binomial distribution. A block is one independent, previously published aggregate comparison.",
                "Сокращения в правилах: FP — ложные срабатывания; TN — верные отрицательные; п. п. — процентные пункты; κ — каппа Коэна, согласие сверх случайного; "
                "Bin(n, p) — биномиальное распределение. Блок — одно независимое ранее опубликованное сводное сравнение."), "",
             f"[{tr('Research agenda', 'Исследовательская повестка')}]({prefix}pages/research-agenda{tr('.md', '.ru.md')})", "",
             "## " + tr("Share that came true", "Доля сбывшихся"), ""]
    if not n["total"]:
        lines.append(tr("No prediction was fixed before the data. The share is not calculated.",
                        "Ни одно предсказание не зафиксировано до получения данных. Доля не считается."))
    else:
        line = " · ".join(f"{tr(*WORDS[s])} {n[s]}" for s in (*OUTCOMES, "open", "replaced"))
        lines.append(line + (f" · {n['percent']} %" if n["percent"] is not None else ""))
        if n["percent"] is None:
            lines += ["", tr(f"A percentage appears once {PERCENT_FROM} hypotheses have an outcome.",
                             f"Процент появится, когда исход будет у {PERCENT_FROM} гипотез.")]
    groups = [(tr("Predictions fixed before the data", "Предсказания, зафиксированные до данных"), "", lambda r: r["posed"] == "before_data" and r["about"] == "world"),
              (tr("Written after the cited summaries were seen", "Записано после знакомства с цитируемыми сводками"),
               tr("These rules were not fixed in advance, so a match with the figures already known confirms nothing. Not counted in the share.",
                  "Эти правила не закреплены заранее, поэтому совпадение с уже известными числами ничего не подтверждает. В долю не входит."),
               lambda r: r["posed"] == "after_data" and r["about"] == "world"),
              (tr("Reconstructions: checks of a document or table", "Реконструкции: проверки документа или таблицы"),
               tr("Each entry recomputes or re-reads a published record. The rules were written after that record had been seen, so these are reconstructions, not predictions. "
                  "An entry stays open until a role that did not write it records the outcome. Not counted in the share.",
                  "Каждая запись пересчитывает или перечитывает опубликованные сведения. Правила написаны после знакомства с ними, поэтому это реконструкции, а не предсказания. "
                  "Запись остаётся открытой, пока исход не внесёт роль, которая её не писала. В долю не входит."),
               lambda r: r["about"] == "record" and r["posed"] == "after_data"),
              (tr("Checks of a document or table fixed in advance", "Проверки документа или таблицы, зафиксированные заранее"),
               tr("Not counted in the share.", "В долю не входит."), lambda r: r["about"] == "record" and r["posed"] == "before_data")]
    for title, note, wanted in groups:
        keys = [k for k, r in registry.items() if wanted(r) and k in journal]
        if not keys:
            continue
        lines += ["", "## " + title, ""]
        if note:
            lines += [note, ""]
        for key in keys:
            card_id = key.rsplit(".", 1)[0]
            row, state, card = registry[key], journal[key], cards[card_id]
            text = tr(*WORDS[state["state"]])
            if state["state"] == "open":
                passed = sum(str(d) >= state["since"] for d in releases)
                text = tr("no outcome recorded yet", "исход ещё не записан") + tr(f" · open in {passed} releases", f" · открыто в выпусках: {passed}")
            elif "resolved" in state:
                text += f" · {state['resolved']}"
            current = row["prediction_sha"] == prediction_sha(card)
            lines += [f"### `{key}` · {esc(card[lang]['title'])}", "", f"**{text}**", ""]
            if current:
                label = tr("Prediction", "Предсказание") if row["about"] == "world" or row["posed"] == "before_data" else tr("Statement", "Утверждение")
                lines += [f"- {label}: {esc(card[lang]['prediction'])}"]
                if blocks.get(card_id):
                    lines += [tr(f"- Tested share: more than {blocks[card_id]}% of blocks are clear wins. The block numbers in the rules come from the [power table]({tables}power.tsv).",
                                 f"- Проверяемая доля: больше {blocks[card_id]} % блоков с явным успехом. Числа блоков в правилах взяты из [таблицы мощности]({tables}power.tsv).")]
                if row["posed"] == "after_data" and card[lang].get("record"):
                    lines += [f"- {tr('Already known from the cited record', 'Уже известно из цитируемых записей')}: {esc(card[lang]['record'])}"
                              + (f" ([{tr('recalculation', 'пересчёт')}]({tables}arithmetic.tsv))" if card_id in computed and row["about"] == "record" else "")]
            lines += [f"- {tr(*WORDS[o]).capitalize()}: {esc(row['criterion'][o][lang])}" for o in OUTCOMES]
            lines += [f"- {tr('Can be decided when', 'Можно решить, когда')}: {esc(row['resolves_when'][lang])}"]
            if row.get("registration"):
                lines += [f"- {tr('Registration', 'Регистрация')}: <{row['registration']['url']}>, {row['registration']['date']}"]
            if row.get("health"):
                lines += [f"- {tr('Health topic: the owner approves the outcome', 'Тема здоровья: исход одобряет владелец')}"]
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render(root, tr, prefix):
    cards, rows, _ = context(root)
    releases = [r["date"] for r in yaml.safe_load((Path(root) / "changelog.yaml").read_text(encoding="utf-8"))]

    def table(name):
        with (Path(root) / "docs/preregistration" / name).open(encoding="utf-8", newline="") as stream:
            return list(csv.DictReader(stream, delimiter="\t"))

    blocks = {card: r["bound_pct"] for r in table("power.tsv") for card in r["cards"].split(",")}
    return page(load(root) or {}, cards, rows, releases, tr, prefix, {r["card"] for r in table("arithmetic.tsv")}, blocks)


def main(argv):
    if len(argv) == 2 and argv[0] == "--sha":
        row = (load(ROOT) or {})[argv[1]]
        print(json.dumps({"revision": revision(row), "prediction_sha": row["prediction_sha"]}))
        return 0
    errs = check(ROOT)
    for e in errs:
        print("ERROR", e)
    print(f"hypotheses: {len(load(ROOT) or {})} hypotheses, {len(errs)} errors")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
