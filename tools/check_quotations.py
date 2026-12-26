# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Check each quote in isolation. Never print the rejected wording."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fact_support import LABEL  # noqa: E402

OSF_ID = re.compile(r"\b(?:jgt3h|m9h6g)\b")
OSF_ASSERTION = re.compile(r"regist|pre[- ]?reg|регистр|пререг|предрег|protocol|протокол")
# Remove the locally qualified phrases only. A project or account label elsewhere
# in the quote cannot cancel a separate assertion about registration.
OSF_QUALIFIER = re.compile(
    r"\bdoes not confirm a registration, version or date of the protocol\b"
    r"|\b(?:not (?:an? )?|no |does not (?:establish|confirm|identify) (?:an? )?)"
    r"(?:(?:pre[- ]?)?regist(?:ration|ered)\b|(?:daat crystal )?protocol\b(?: registration\b)?)"
    r"|\bне подтверждает регистрацию, версию или дату протокола\b"
    r"|\bno registration identifier for the (?:fish-caviar|plants) study is documented\b"
    r"|\b0 registrations attached\b"
    r"|\bnone of the three identifiers shows a publicly readable registration\b"
    r"|\bvxkum is a registration identifier whose record is not publicly readable\b"
    r"|\bcited as the daat protocol\b"
    r"|\bwhich hyperbolic-field studies have a publicly readable osf registration is not confirmed\b"
    r"|\b(?:а )?не (?:является )?(?:(?:пред|пре)?регистраци\w*|протокол\w*)"
    r"|\bне подтверждает регистрацию протокола\b"
    r"|\bне (?:был[аио]? )?зарегистрирован\w*\b"
    r"|\bидентификатор регистрации для исследования (?:икры|растений) не задокументирован\b"
    r"|\bкакие исследования гиперболического поля имеют публично читаемую регистрацию osf, не подтверждено\b"
)
UNQUALIFIED_CLINICAL = re.compile(r"\bclinically validated\b|клинически валидирован\w*")
CLINICAL_DENIAL = re.compile(
    r"\b(?:no claim here is |(?:is|are) not )clinically validated\b|не клинически валидирован\w*"
)
CELL_DIVIDER = re.compile(r"(?<!\\)(?:\\\\)*\|")


def unsafe(text):
    t = " ".join(str(text or "").casefold().split())
    if re.search(r"critical premise\s*;|критичн\w* посылка\s*;|\(claim record:", t):
        return True
    if UNQUALIFIED_CLINICAL.search(CLINICAL_DENIAL.sub("", t)):
        return True
    return bool(OSF_ID.search(t) and OSF_ASSERTION.search(OSF_QUALIFIER.sub("", t)))


def say_text(fact, ru=False):
    text = fact.get("say_ru" if ru else "say_en")
    if text and fact.get("status") == "refuted":
        # A second bare verdict would negate the correction that follows it.
        # Keep attributions such as "Contradicted by the article's own Table 1".
        return text.removeprefix("Опровергнуто: " if ru else "Contradicted: ")
    return text


def verdict(fact, ru=False):
    if fact["status"] == "refuted":
        return "Исходное утверждение опровергнуто. Поправка — " if ru else "Original claim refuted. Correction — "
    if fact["external"] == "no":
        status = fact["status"]
        if ru:
            status = {"proven": "задокументировано", "open": "открыто", "stated": "заявлено"}[status]
            return f"Не для внешнего использования (статус: {status}): "
        return f"Not for outside use (status: {'documented' if status == 'proven' else status}): "
    return ""


STATUS_OF = {LABEL[lang][s]: s for lang in LABEL for s in ("refuted", "stated")}  # the word on the page -> the stored status


def quotation_errors(path, text):
    for line_no, line in enumerate(text.splitlines(), 1):
        line = line.lstrip()
        if line.startswith("|"):
            # Ignore the empty leading segment, preserve empty cells for numbering.
            cells = [cell.strip() for cell in CELL_DIVIDER.split(line)]
            if len(cells) >= 7 and cells[3] in STATUS_OF:
                prefix = verdict({"status": STATUS_OF[cells[3]], "external": cells[4]}, "ru" in str(path).split("/"))
                if prefix and (not cells[2].startswith(prefix) or
                               (cells[5] and not cells[5].startswith(prefix))):
                    yield f"{path}:{line_no}: missing verdict in claim cell"
            for column, cell in enumerate(cells[1:], 1):
                if unsafe(cell):
                    yield f"{path}:{line_no}: cell {column}: unsafe quotation"
        elif unsafe(line.partition("<sub>")[0] if "/briefs/" in str(path) else line):
            yield f"{path}:{line_no}: unsafe quotation"


def index_correction(line, facts, ru=False, timeline=False):
    """The verdict and correction must precede titles and links in refuted entries."""
    ext = r"\.ru\.md" if ru else r"\.md"
    matches = re.findall(rf"\]\(((?:\.\./)+)docs/facts/([a-z0-9.-]+){ext}#([a-z0-9.-]+)\)", line)
    if len(matches) != 1:
        return False
    up, neuron, fid = matches[0]
    if up != ("../../" if ru else "../"):
        return False
    fact = facts.get(fid)
    if not fact or fact.get("neuron") != neuron:
        return False
    marker = f"_({LABEL['ru' if ru else 'en']['refuted']})_"
    if fact["status"] != "refuted":
        return f" {marker} " not in line
    expected = say_text(fact, ru)
    if not expected:
        expected = verdict(fact, ru) + ("См. источник записи." if ru else "See the linked record.")
    quote = expected.replace("|", r"\|").replace("\n", " ").strip()
    if timeline:
        return line.startswith(f"- **{fact['as_of']}** · {quote} {marker} · ")
    return line.startswith(f"- {quote} [")


CLOSED_SOURCE = "source held in a closed ASRP repository"
RU_CLOSED_SOURCE = "источник хранится в закрытом репозитории ASRP"


def ru_card_text(fact, exported_say):
    if exported_say:
        return exported_say.replace(CLOSED_SOURCE, RU_CLOSED_SOURCE)
    return verdict(fact, True) + "Русская формулировка отсутствует."


def check(root):
    errors = []
    data = root / "docs/data"
    facts = json.loads((data / "memory.json").read_text())["facts"]
    graph = json.loads((data / "memory.jsonld").read_text())["@graph"]
    texts = {n["identifier"]: n.get("text") for n in graph if n.get("@type") == "Claim"}
    cards = {}
    for x in facts:
        fid = x["id"]
        if verdict(x) and x.get("neuron"):
            path = root / "docs/facts" / (x["neuron"] + ".md")
            if path not in cards:
                cards[path] = path.read_text()
            section = cards[path].partition("### `" + fid + "`")[2].split("\n### `", 1)[0].strip()
            if section.partition("\n\n- **Status:**")[0].strip() != x["claim"].strip() or any(
                label + str(x[key]) not in section for key, label in (
                    ("say_en", "- **Say (EN):** "), ("say_ru", "- **Говорить (RU):** "))
                if x.get(key)):
                errors.append(f"{fid}: missing verdict in fact card")
            ru_path = path.with_suffix(".ru.md")
            if ru_path not in cards:
                cards[ru_path] = ru_path.read_text() if ru_path.is_file() else ""
            ru_section = cards[ru_path].partition("### `" + fid + "`")[2]
            wording, status_line, _ = ru_section.partition("\n\n- **Статус:**")
            if not status_line or wording.strip() != ru_card_text(x, x.get("say_ru")).strip():
                errors.append(f"{fid}: missing verdict or wording in Russian fact card")
        for key in ("say_en", "say_ru", "claim"):
            value = x.get(key)
            prefix = verdict(x, ru=key == "say_ru")
            if unsafe(value) or (value and prefix and not value.startswith(prefix)):
                errors.append(f"{fid}.{key}: missing standalone correction or verdict")
        text = texts.get(fid)
        if not text or unsafe(text):
            errors.append(f"{fid}: missing or unsafe JSON-LD text")
        say = x.get("say_en")
        if verdict(x) and (text != x["claim"] or
                           (say and text != " ".join(say.split()))):
            errors.append(f"{fid}: verdict or wording lost on export")
    paths = [root / name for name in ("llms.txt", "views/claims.md", "views/ru/claims.md")]
    by_id = {f["id"]: f for f in facts}
    for name in ("views/identifiers.md", "views/timeline.md", "views/ru/timeline.md"):
        path = root / name
        if path.is_file():
            for number, line in enumerate(path.read_text().splitlines(), 1):
                # Keep obsolete identifiers in links, check the standalone visible statement.
                statement = re.sub(r"\]\([^)]*\)", "]", line)
                if line.startswith("- ") and unsafe(statement):
                    errors.append(f"{name}:{number}: unsafe index quotation")
                if line.startswith("- ") and not index_correction(line, by_id, "/ru/" in name, name.endswith("timeline.md")):
                    errors.append(f"{name}:{number}: missing correction in index")
    for folder in ("views/briefs", "views/ru/briefs"):
        paths.extend(sorted((root / folder).glob("*.md")))
    for path in paths:
        errors.extend(quotation_errors(path.relative_to(root), path.read_text()))
    return errors
