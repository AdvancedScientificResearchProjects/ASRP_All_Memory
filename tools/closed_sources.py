# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Which source references in the public tree point into closed ASRP material (ADR-0009 D9).

A reference is closed when it is a `sources/...` path outside rules/public-sources.yaml, an `ext/<repo>/...` path or a
github.com/AdvancedScientificResearchProjects/<repo> link to a repository not in rules/public-repos.yaml, or a
`private/...` path, or a `v1:` reference (memory v1 lives only in closed history). The descriptive id of a hub claim that is
not in the public registry, and `<corner>:<finding id>` of a non-public study, are closed references too. Public records carry `closed ASRP materials` instead; the exact reference is kept in
private/brain/closed-sources.yaml (tools/mask_closed_sources.py).
"""
import fnmatch
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
MASK = "closed ASRP materials"
MAP = ROOT / "private/brain/closed-sources.yaml"
ORG = "AdvancedScientificResearchProjects"

SRC_RE = re.compile(r"(?<![\w/.-])sources/[^\s'\"`)\]>|,;]+|(?<![\w-])private/[^\s'\"`)\]>|,;]+")   # private/ also after `./` and `/` (CLOSED_SRC prefix set)
EXT_RE = re.compile(r"(?<![\w/.-])ext/([A-Za-z0-9._-]+)/[^\s'\"`)\]>|,;]*")
V1_RE = re.compile(r"(?<![\w/.-])v1:[^\s'\"`)\]>|,;]+")   # memory v1: old history only (not public)
HUB_RE = re.compile(r"(?<![\w/:.-])(?:asrp\.)?research-hub:(c-[a-z0-9-]*[a-z0-9])")
HUB_LIST_RE = re.compile(r"(?<!passing )\bhub claim\(s\): ((?:(?:c-[a-z0-9-]*[a-z0-9]|closed ASRP materials)(?:,\s*)?)+)")   # note of a generated hub-claims link
CORNER_RE = re.compile(r"(?<![\w/:.-])([a-z0-9][a-z0-9-]*):[a-z]{1,3}-[a-z0-9…-]*[a-z0-9]")   # `…`: a shortened id still tells the finding
CLOSED_ID_RE = re.compile(r"([a-z0-9][a-z0-9.-]*):[a-z]{1,3}-[a-z0-9…-]+")   # `<corner>:<id>`; masked as `<corner>:(closed …)`
GH_RE = re.compile(r"(?<![\w.-])(?:https?://)?(?:www\.)?(?:github\.com|raw\.githubusercontent\.com|codeload\.github\.com|api\.github\.com/repos)/" + ORG + r"/([A-Za-z0-9._-]+)[^\s'\"`)\]>|,;]*", re.I)
GHIO_RE = re.compile(r"(?<![\w.-])(?:https?://)?" + ORG + r"\.github\.io/([A-Za-z0-9._-]+)[^\s'\"`)\]>|,;]*", re.I)   # GitHub Pages of a repository


def _ld(p):
    return yaml.safe_load(p.read_text()) if p.exists() else None


class Closed:
    """Closed-reference test with the public lists of `root` (rules/public-sources.yaml, rules/public-repos.yaml)."""

    def __init__(self, root=ROOT):
        root = Path(root)
        self.configured = (root / "rules/public-sources.yaml").exists()
        rules = _ld(root / "rules/public-sources.yaml") or {}
        ps = rules.get("public") or []
        self.hub_claims = set(rules["hub_claims"]) if "hub_claims" in rules else None   # None: rule not configured
        self.corners = set(rules.get("closed_corners") or [])
        self.roots = {e["path"].rstrip("/"): list(e.get("nested") or []) for e in ps}
        self.repos = {r.lower() for r in ((_ld(root / "rules/public-repos.yaml") or {}).get("public") or [])}

    def path_is_public(self, p: str) -> bool:
        p = p.split(":")[0].rstrip("/.")
        if p.startswith("private/") or p == "private":
            return False
        best = max((r for r in self.roots if p == r or p.startswith(r + "/")), key=len, default=None)
        if best is None:
            return False
        parts = p[len(best) + 1:].split("/") if p != best else []
        for pat in self.roots[best]:
            depth = pat.count("/") + 1
            head = "/".join(parts[:depth])
            if len(parts) >= depth and fnmatch.fnmatch(head, pat) and f"{best}/{head}" not in self.roots:
                return False
        return True

    def refs(self, text) -> list:
        """Every closed reference inside a string."""
        s = str(text or "")
        out = [m.group(0) for m in SRC_RE.finditer(s) if not self.path_is_public(m.group(0))]
        out += [m.group(0) for m in EXT_RE.finditer(s) if m.group(1).lower() not in self.repos]
        out += [m.group(0) for m in V1_RE.finditer(s)]
        out += [m.group(0) for m in list(GH_RE.finditer(s)) + list(GHIO_RE.finditer(s)) if re.sub(r"\.git$", "", m.group(1)).lower() not in self.repos]
        out += [m.group(0) for m in CORNER_RE.finditer(s) if m.group(1) in self.corners]
        if self.hub_claims is not None:
            out += [m.group(0) for m in HUB_RE.finditer(s) if m.group(1) not in self.hub_claims]
            out += [i for m in HUB_LIST_RE.finditer(s) for i in re.findall(r"c-[a-z0-9-]*[a-z0-9]", m.group(1))
                    if i not in self.hub_claims]
        return out


_DEFAULT = Closed()
path_is_public = _DEFAULT.path_is_public
closed_refs = _DEFAULT.refs


MAP_HEAD = ("# Exact closed references behind `closed ASRP materials` in the public tree (ADR-0009 D9).\n"
            "# Written by tools/mask_closed_sources.py; keys: fact id, or <strong|weak>:<from>|<type>|<to>.\n")


def read_map(path=None) -> dict:
    cmap = _ld(Path(path or MAP)) or {}
    cmap.setdefault("facts", {})
    cmap.setdefault("links", {})
    return cmap


def write_map(cmap: dict, path=None) -> None:
    path = Path(path or MAP)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(MAP_HEAD + yaml.safe_dump(cmap, allow_unicode=True, sort_keys=False, width=120))
