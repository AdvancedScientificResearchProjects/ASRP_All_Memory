#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Migrate claim-checks stored as `unconfirmed` + "partly" in a note to `check.result: partly` (ADR-0008 amendment A13).

    python3 tools/migrate_partly.py <corner-repo>                       # dry run: counts (default; writes nothing)
    python3 tools/migrate_partly.py <corner-repo> --list                # dry run + one line per record
    python3 tools/migrate_partly.py <corner-repo> --emit-kinds k.yaml   # dry run + proposed kinds for a reviewer
    python3 tools/migrate_partly.py <corner-repo> --write --kinds k.yaml   # convert the records the reviewer confirmed

A record is a candidate when check.result is `unconfirmed` and the record itself says its verdict was partly, in one of
the forms the 2026-12-11 integrations used:
  notes-verdict   verification.notes "… verdict partly …"            (school: reader note)
  ext-verdict     check.external_value "verdict partly; …"           (media)
  claim-prefix    claim_en "Source check (partly…"                     (press)
  source-check    verification.notes "source check <date>, <src>: partly (" (ecosystem); every verdict named so must be
                  partly
A record whose markers also name another verdict is ambiguous and is never converted.

The kind of difference (strength · scope · number · population · missing-caveat · wrong-work) is a judgement. The
dry run proposes kinds from keywords of the note; --write converts only records whose kinds come from a --kinds file
({finding id: [kind, …]}) that a verifier confirmed. Edits are line edits (`result: unconfirmed` → `result: partly`
plus a `difference:` line); the rest of each file stays byte-for-byte.
"""
from __future__ import annotations

import argparse
import collections
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_knowledge import Yaml12Loader, load  # noqa: E402  (same YAML 1.2 loader as the checker)

KINDS = ("strength", "scope", "number", "population", "missing-caveat", "wrong-work")
VERDICTS = ("supported", "partly", "contradicted", "not-in-text-read", "not-checkable")
# keyword hints for a proposal only; a verifier confirms the kinds before --write
HINTS = {
    "number": r"\d[\d,.]*\s*(%|percent|million|billion|times|hours|years)|\brounding\b|\bfigure\b|\bperiod\b|\bnot \d",
    "population": r"\b(mice|rats?|animals?|in vitro|cells?|cultured|patients|men|women|children|adults|cohorts?|"
                  r"participants|volunteers|species|sample)\b",
    "strength": r"\b(weaker|stronger|firmer|hedg\w*|may|might|suggests?|possible|association|associated|correlat\w*|"
                r"causal|odds ratio|observational|not proven|tentative)\b",
    "scope": r"\b(only|narrower|broader|segment|part of|one of|limited to|general\w*|not all|subset)\b",
    "missing-caveat": r"\b(caveat|omit\w*|leaves? out|does not mention|without (the|its)|limitations?)\b",
    "wrong-work": r"\b(different (work|paper|study|source)|another (work|paper|study)|not (this|the named) (work|paper)|"
                  r"misattribut\w*|wrong (work|paper|source)|work is not confirmed)\b",
}


def finding_files(corner: Path) -> list[Path]:
    k = corner / "knowledge"
    return ([k / "findings.yaml"] if (k / "findings.yaml").exists() else []) + \
        (sorted((k / "findings").glob("*.yaml")) if (k / "findings").is_dir() else [])


def markers(f: dict) -> tuple[list[str], set[str]]:
    """Which markers say 'partly', and every verdict the record's markers name."""
    notes = str((f.get("verification") or {}).get("notes") or "")
    ext = str((f.get("check") or {}).get("external_value") or "")
    claim = str(f.get("claim_en") or "")
    hit, named = [], set()
    for v in re.findall(r"\bverdict (" + "|".join(VERDICTS) + r")\b", notes):
        named.add(v)
        if v == "partly":
            hit.append("notes-verdict")
    m = re.match(r"^verdict (" + "|".join(VERDICTS) + r")\s*;", ext)
    if m:
        named.add(m.group(1))
        if m.group(1) == "partly":
            hit.append("ext-verdict")
    m = re.match(r"^Source check \((" + "|".join(VERDICTS) + r")\b", claim)
    if m:
        named.add(m.group(1))
        if m.group(1) == "partly":
            hit.append("claim-prefix")
    for v in re.findall(r"source check [^:\n]*: (" + "|".join(VERDICTS) + r") \(", notes):
        named.add(v)
        if v == "partly":
            hit.append("source-check")
    return sorted(set(hit)), named


def propose(f: dict) -> list[str]:
    notes = str((f.get("verification") or {}).get("notes") or "")
    if "Difference:" in notes:   # school reader note: the reader's own words on what differs
        text = notes.split("Difference:", 1)[1].split("Verifier:", 1)[0]
    else:
        text = " ".join([notes, str(f.get("claim_en") or ""), str(f.get("scope_en") or "")])
    text = re.sub(r"\bonly (partly|in part)\b|\bpartly\b|\bin part\b", " ", text, flags=re.I)   # the verdict itself
    return [k for k in KINDS if re.search(HINTS[k], text, re.I)]


def candidates(corner: Path):
    """Yield (file, finding, status, markers, proposed kinds); status: candidate | ambiguous."""
    for fp in finding_files(corner):
        for f in (load(fp) or {}).get("findings") or []:
            ch = f.get("check") if isinstance(f, dict) else None
            if not isinstance(ch, dict) or ch.get("result") != "unconfirmed":
                continue
            hit, named = markers(f)
            if not hit:
                continue
            yield fp, f, ("candidate" if named == {"partly"} else "ambiguous"), hit, propose(f)


def edit_record(lines: list[str], fid: str, kinds: list[str]) -> str | None:
    """Change `result: unconfirmed` inside the record's check to partly + difference; None if done, else a reason."""
    start = next((i for i, ln in enumerate(lines) if re.match(r"^(\s*)- id: ['\"]?" + re.escape(fid) + r"['\"]?\s*$", ln)),
                 None)
    if start is None:
        return "record line not found"
    ind = len(lines[start]) - len(lines[start].lstrip())
    end = next((i for i in range(start + 1, len(lines)) if lines[i].strip() and
                len(lines[i]) - len(lines[i].lstrip()) <= ind), len(lines))
    diff = "[" + ", ".join(kinds) + "]"
    for i in range(start + 1, end):
        m = re.match(r"^(\s*)check:\s*(.*)$", lines[i])
        if not m:
            continue
        if m.group(2).startswith("{"):   # flow style on one line
            if not m.group(2).rstrip().endswith("}") or len(re.findall(r"\bresult: unconfirmed\b", lines[i])) != 1:
                return "flow-style check spans lines"
            lines[i] = re.sub(r"\bresult: unconfirmed\b", f"result: partly, difference: {diff}", lines[i])
            return None
        cind = len(m.group(1))
        for j in range(i + 1, end):
            if lines[j].strip() and len(lines[j]) - len(lines[j].lstrip()) <= cind:
                break
            r = re.match(r"^(\s*)result: unconfirmed\s*$", lines[j])
            if r:
                lines[j] = f"{r.group(1)}result: partly\n"
                lines.insert(j + 1, f"{r.group(1)}difference: {diff}\n")
                return None
        return "result line not found in check block"
    return "check block not found"


def main() -> int:
    ap = argparse.ArgumentParser(description="Migrate unconfirmed+partly claim-checks to check.result: partly (A13).")
    ap.add_argument("corner")
    ap.add_argument("--list", action="store_true", help="one line per record")
    ap.add_argument("--emit-kinds", help="write proposed kinds {id: [kind, …]} for a reviewer")
    ap.add_argument("--kinds", help="reviewed kinds {id: [kind, …]}; required with --write")
    ap.add_argument("--write", action="store_true", help="change the files (default: dry run)")
    a = ap.parse_args()
    corner = Path(a.corner).resolve()
    if a.write and not a.kinds:
        ap.error("--write needs --kinds (kinds of difference confirmed by a verifier)")
    reviewed = (yaml.safe_load(Path(a.kinds).read_text(encoding="utf-8")) or {}) if a.kinds else {}

    rows = list(candidates(corner))
    cnt = collections.Counter(r[2] for r in rows)
    by_marker = collections.Counter(m for r in rows if r[2] == "candidate" for m in r[3])
    kinds_cnt = collections.Counter(k for r in rows if r[2] == "candidate" for k in r[4])
    no_prop = sum(1 for r in rows if r[2] == "candidate" and not r[4])
    print(f"{corner.name}: {cnt['candidate']} to convert, {cnt['ambiguous']} ambiguous (left as is)")
    print(f"  markers: {dict(sorted(by_marker.items()))}")
    print(f"  proposed kinds (keyword hints, to be confirmed): {dict(kinds_cnt.most_common())}; no proposal: {no_prop}")
    if a.list:
        for fp, f, st, hit, prop in rows:
            print(f"  {st:9} {f['id']}  [{', '.join(hit)}]  proposed={prop}  ({fp.relative_to(corner)})")
    if a.emit_kinds:
        out = {f["id"]: prop for _, f, st, _, prop in rows if st == "candidate"}
        Path(a.emit_kinds).write_text("# proposed kinds of difference (ADR-0008 A13) — a verifier confirms or corrects "
                                      "each list before --write\n" + yaml.safe_dump(out, allow_unicode=True,
                                                                                     sort_keys=True), encoding="utf-8")
        print(f"  proposals written to {a.emit_kinds}")
    if not a.write:
        print("  dry run: nothing written")
        return 0

    todo: dict[Path, list] = collections.defaultdict(list)
    skipped = collections.Counter()
    for fp, f, st, _, _ in rows:
        ks = reviewed.get(f["id"])
        if st != "candidate":
            continue
        if not ks or not isinstance(ks, list) or any(k not in KINDS for k in ks) or len(set(ks)) != len(ks):
            skipped["no confirmed kinds"] += 1
            continue
        todo[fp].append((f["id"], ks))
    done = 0
    for fp, items in todo.items():
        lines = fp.read_text(encoding="utf-8").splitlines(keepends=True)
        ok = []
        for fid, ks in items:
            why = edit_record(lines, fid, ks)
            if why:
                skipped[why] += 1
            else:
                ok.append((fid, ks))
        new = "".join(lines)
        got = {x.get("id"): x for x in (yaml.load(new, Loader=Yaml12Loader) or {})
               .get("findings") or []}
        bad = [fid for fid, ks in ok if (got.get(fid) or {}).get("check", {}).get("result") != "partly"
               or got[fid]["check"].get("difference") != ks]
        if bad:
            print(f"  ERROR {fp.relative_to(corner)}: edit did not round-trip for {bad}; file left unchanged")
            skipped["round-trip failed"] += len(ok)
            continue
        fp.write_text(new, encoding="utf-8")
        done += len(ok)
    print(f"  written: {done}; skipped: {dict(skipped)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
