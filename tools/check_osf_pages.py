# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Keep previously misidentified OSF records out of registration claims."""
import re

IDENTIFIER = re.compile(r"jgt3h|m9h6g", re.I)
POSITIVE = re.compile(r"regist(?:er|ration)|регистр|пререгист|protocol|протокол", re.I)
NEGATED = re.compile(
    r"not a protocol|does not identify a DAAT protocol|не указывает на протокол DAAT"
    r"|not (?:a )?(?:pre-?)?registration|не (?:является )?(?:пред|пре)?регистраци\w*"
    r"|does not establish pre-registration\b(?!\s+date\b)|neither record establishes (?:a )?registration\b(?!\s+date\b)"
    r"|не является протоколом|не подтвержда(?:ет|ют) (?:пред|пре)?регистраци\w*", re.I)


def violations(text):
    # Include wrapped prose but keep unrelated list items and table rows separate.
    paragraph = []
    for i, line in enumerate(text.splitlines() + [""], 1):
        if not line.strip() or line.lstrip().startswith(("|", "#", "- ")):
            if paragraph:
                joined = " ".join(paragraph)
                if IDENTIFIER.search(joined) and POSITIVE.search(NEGATED.sub("", joined)):
                    yield i - len(paragraph)
                paragraph = []
        if line.strip():
            paragraph.append(line.strip())


def check(root):
    return [f"{p.relative_to(root)}:{n}: check OSF record type (project or user account)"
            for p in sorted((root / "pages").rglob("*.md"))
            for n in violations(p.read_text(encoding="utf-8"))]
