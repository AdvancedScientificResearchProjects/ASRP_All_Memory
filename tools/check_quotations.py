"""Check each quote in isolation. Never print the rejected wording."""
import json
import re


def unsafe(text):
    t = str(text or "").casefold()
    if re.search(r"critical premise\s*;|критичн\w* посылка\s*;|\(claim record:", t):
        return True
    if "jgt3h" in t and re.search("registr|регистр", t):
        if not re.search("project|проект", t):
            return True
    if "m9h6g" in t and re.search("registr|регистр|protocol|протокол", t):
        if not re.search("user account|users|уч[её]тн|аккаунт|пользовател", t):
            return True
    return False


def check(root):
    errors = []
    data = root / "docs/data"
    facts = json.loads((data / "memory.json").read_text())["facts"]
    graph = json.loads((data / "memory.jsonld").read_text())["@graph"]
    texts = {n["identifier"]: n.get("text") for n in graph if n.get("@type") == "Claim"}
    for x in facts:
        fid = x["id"]
        for key in ("say_en", "say_ru", "claim"):
            if unsafe(x.get(key)):
                errors.append(f"{fid}.{key}: missing standalone correction")
        text = texts.get(fid)
        if not text or unsafe(text):
            errors.append(f"{fid}: missing or unsafe JSON-LD text")
        prefix = ("Refuted: " if x["status"] == "refuted" else
                  "Not for outside use (" if x["external"] == "no" else None)
        if prefix and (not str(text).startswith(prefix) or text != x["claim"] or
                       (x.get("say_en") and " ".join(x["say_en"].split()) not in text)):
            errors.append(f"{fid}: verdict or wording lost on export")
    for folder in ("views/briefs", "views/ru/briefs"):
        for path in (root / folder).glob("*.md"):
            for i, line in enumerate(path.read_text().splitlines(), 1):
                if unsafe(line.partition("<sub>")[0]):
                    errors.append(f"{folder}/{path.name}:{i}: unsafe quotation")
    return errors
