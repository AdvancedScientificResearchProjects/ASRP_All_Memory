#!/usr/bin/env python3
"""Check a knowledge corner against the ASRP knowledge standard (rules/knowledge-standard.md, ADR-0006).

    python3 tools/check_knowledge.py <corner-repo>              # report, exit 1 on errors
    python3 tools/check_knowledge.py <corner-repo> --json       # machine-readable report
    python3 tools/check_knowledge.py --selftest                 # run on the built-in fixtures

Checks (rule ids are quoted in every message):
  K1 schema           each knowledge/*.yaml and runs/*.yaml validates against rules/knowledge/*.schema.json
  K2 ids              ids unique and kebab-case; header `corner` equals the folder's corner name
  K3 references       evidence sources and premise findings resolve (local ids; global ids are only format-checked
                      unless --corners maps them)
  K4 quote            for a `path:line` locator inside the corner, the quote is found verbatim (whitespace-normalised)
                      within lines line-1 .. line+3; for "p. N" locators the check is skipped with a warning
  K5 ai-cap           agent-only record without semantic pass → record_status <= stated and evidence_level <= E1
  K6 verifier         verified_by differs from the run in origin
  K7 sign-off         E3/E4 or external: ok → signed_by has both kapustin and banchenko
  K8 critical tier    a finding used by a critical premise has design, falsifiable_by_en/ru, alternatives, assumptions,
                      mechanical pass
  K9 bilingual        every *_en text has a non-empty *_ru twin (same list length for lists)
  K10 affiliation     a finding resting on an asrp-affiliated source has independence.asrp_affiliated: yes
  K11 files           stored file exists, sha256 matches, and access is open
  K12 core tier       tier: core needs basis, K8 fields, mechanical + semantic pass (ADR-0007 D1); > 50 core → warning
  K13 basis           proven is not allowed with basis: study-text (ADR-0007 D2)
  K15 appraisal       a source used by a core finding has `appraisal` (design, N, blinding, level, citation fidelity)
  K16 follow-up       a source under a critical premise has `followup` (replications, critiques) — warning
  K14 claims          hub claims.yaml members resolve and come from ≥ 2 corners (ADR-0007 D3)
YAML: only `true`/`false` are booleans (YAML 1.2 style); `yes`/`no` stay strings.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = {n: json.loads((ROOT / "rules" / "knowledge" / f"{n}.schema.json").read_text(encoding="utf-8"))
           for n in ("sources", "findings", "argument", "run", "claims")}
SIGNERS = {"kapustin", "banchenko"}
KEBAB = re.compile(r"^[a-z0-9][a-z0-9-]*$")
LEVEL = {"E0": 0, "E1": 1, "E2": 2, "E3": 3, "E4": 4}
STATUS_RANK = {"open": 0, "refuted": 0, "stated": 1, "proven": 2}


class Yaml12Loader(yaml.SafeLoader):
    """SafeLoader where only true/false are booleans (yes/no/on/off stay strings)."""


Yaml12Loader.yaml_implicit_resolvers = {
    k: [(tag, rx) for tag, rx in v if tag != "tag:yaml.org,2002:bool"]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()}
Yaml12Loader.add_implicit_resolver("tag:yaml.org,2002:bool", re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"),
                                   list("tTfF"))


def _dates_to_str(x):
    if isinstance(x, dict):
        return {k: _dates_to_str(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_dates_to_str(v) for v in x]
    if hasattr(x, "isoformat") and not isinstance(x, str):
        return x.isoformat()
    return x


def load(path: Path):
    return _dates_to_str(yaml.load(path.read_text(encoding="utf-8"), Loader=Yaml12Loader))


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def check(corner_dir: Path, corners: dict[str, Path] | None = None) -> dict:
    corner_dir = corner_dir.resolve()
    kdir = corner_dir / "knowledge"
    errors: list[str] = []
    warnings: list[str] = []
    stats = {"sources": 0, "findings": 0, "premises": 0, "runs": 0}

    def err(rule, msg):
        errors.append(f"{rule}: {msg}")

    def warn(rule, msg):
        warnings.append(f"{rule}: {msg}")

    if not kdir.is_dir():
        return {"corner": corner_dir.name, "errors": ["K1: knowledge/ folder missing"], "warnings": [], "stats": stats}

    docs = {}
    split = sorted((kdir / "findings").glob("*.yaml")) if (kdir / "findings").is_dir() else []
    for name, fname in (("sources", "sources.yaml"), ("findings", "findings.yaml"), ("argument", "argument.yaml")):
        p = kdir / fname
        if name == "findings" and split:   # ADR-0007 D4: findings split by document
            merged = {"findings": []}
            for sp in ([p] if p.exists() else []) + split:
                doc = load(sp) or {}
                for e in jsonschema.Draft202012Validator(SCHEMAS[name]).iter_errors(doc):
                    err("K1", f"{sp.relative_to(kdir)} {'/'.join(map(str, e.path)) or '<root>'}: {e.message}")
                merged.setdefault("corner", doc.get("corner"))
                merged["findings"] += doc.get("findings") or []
            docs[name] = merged
            continue
        if not p.exists():
            err("K1", f"knowledge/{fname} missing")
            continue
        doc = load(p) or {}
        for e in sorted(jsonschema.Draft202012Validator(SCHEMAS[name]).iter_errors(doc), key=lambda e: list(e.path)):
            err("K1", f"{fname} {'/'.join(map(str, e.path)) or '<root>'}: {e.message}")
        docs[name] = doc
    for rp in sorted((kdir / "runs").glob("*.yaml")) if (kdir / "runs").is_dir() else []:
        stats["runs"] += 1
        for e in jsonschema.Draft202012Validator(SCHEMAS["run"]).iter_errors(load(rp) or {}):
            err("K1", f"runs/{rp.name} {'/'.join(map(str, e.path)) or '<root>'}: {e.message}")

    corner = next((d.get("corner") for d in docs.values() if isinstance(d, dict) and d.get("corner")), None)
    for name, d in docs.items():
        if isinstance(d, dict) and d.get("corner") not in (None, corner):
            err("K2", f"{name}.yaml corner {d.get('corner')!r} differs from {corner!r}")

    sources = {s.get("id"): s for s in (docs.get("sources") or {}).get("sources", []) or [] if isinstance(s, dict)}
    findings = {f.get("id"): f for f in (docs.get("findings") or {}).get("findings", []) or [] if isinstance(f, dict)}
    arg = docs.get("argument") or {}
    premises = arg.get("premises", []) or []
    stats.update(sources=len(sources), findings=len(findings), premises=len(premises))

    for kind, items in (("source", (docs.get("sources") or {}).get("sources", []) or []),
                        ("finding", (docs.get("findings") or {}).get("findings", []) or []), ("premise", premises)):
        seen = set()
        for it in items:
            i = it.get("id") if isinstance(it, dict) else None
            if i in seen:
                err("K2", f"duplicate {kind} id {i!r}")
            seen.add(i)

    def resolve(ref: str, table: dict, what: str, where: str):
        if ":" in ref:
            c, local = ref.split(":", 1)
            if c == corner:
                if local not in table:
                    err("K3", f"{where}: {what} {ref!r} not found in this corner")
            elif corners and c in corners:
                other = check_ids(corners[c], "findings" if what == "finding" else "sources")
                if local not in other:
                    err("K3", f"{where}: {what} {ref!r} not found in corner {c}")
            return
        if ref not in table:
            err("K3", f"{where}: {what} {ref!r} not found")

    critical_findings = set()
    for p in premises:
        for r in p.get("rests_on", []) or []:
            ref = r.get("finding", "")
            resolve(ref, findings, "finding", f"premise {p.get('id')}")
            if p.get("critical") and ":" not in ref:
                critical_findings.add(ref)

    for fid, f in findings.items():
        where = f"finding {fid}"
        v = f.get("verification") or {}
        origin = str(f.get("origin", ""))
        for ev in f.get("evidence", []) or []:
            resolve(str(ev.get("source", "")), sources, "source", where)
            loc, quote = str(ev.get("locator", "")), str(ev.get("quote", ""))
            m = re.match(r"^(.+?):(\d+)$", loc)
            if m and not loc.startswith("http"):
                path = (corner_dir / m.group(1))
                if not path.exists():
                    err("K4", f"{where}: locator file {m.group(1)} does not exist")
                else:
                    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
                    n = int(m.group(2))
                    window = norm(" ".join(lines[max(0, n - 2): n + 3]))
                    if norm(quote) not in window:
                        err("K4", f"{where}: quote not found at {loc}")
            else:
                warn("K4", f"{where}: locator {loc!r} is not path:line — quote not machine-checked")
            src = sources.get(ev.get("source"))
            if src and src.get("publisher_affiliation") == "asrp-affiliated" and \
                    (f.get("independence") or {}).get("asrp_affiliated") != "yes":
                err("K10", f"{where}: rests on asrp-affiliated source {src['id']} but independence.asrp_affiliated is not yes")
        level, status = f.get("evidence_level", "E0"), f.get("record_status", "open")
        if origin.startswith("agent:") and v.get("semantic") != "pass":
            if LEVEL.get(level, 0) > 1 or STATUS_RANK.get(status, 0) > 1:
                err("K5", f"{where}: agent-only record without semantic pass must be <= stated / <= E1 (is {status}/{level})")
        vb = str(v.get("verified_by") or "")
        run_in_origin = origin.rsplit(":", 1)[-1] if origin.startswith("agent:") else None
        if v.get("semantic") == "pass" and (not vb or (run_in_origin and run_in_origin in vb)):
            err("K6", f"{where}: semantic pass needs a verifier different from the writer ({origin})")
        if LEVEL.get(level, 0) >= 3 or f.get("external") == "ok":
            if not SIGNERS <= set(v.get("signed_by") or []):
                err("K7", f"{where}: {level}/external={f.get('external')} needs signed_by kapustin and banchenko")
        if status == "proven" and f.get("basis") == "study-text":
            err("K13", f"{where}: proven needs basis source-text or own-data (basis is study-text)")
        if f.get("tier") == "core":
            miss = [k for k in ("basis", "falsifiable_by_en", "falsifiable_by_ru") if not f.get(k)]
            miss += [k for k in ("alternatives_en", "assumptions_en") if not f.get(k)]
            if v.get("mechanical") != "pass":
                miss.append("verification.mechanical=pass")
            if v.get("semantic") != "pass":
                miss.append("verification.semantic=pass")
            if miss:
                err("K12", f"{where}: tier core needs {', '.join(miss)}")
        if fid in critical_findings:
            missing = [k for k in ("design", "falsifiable_by_en", "falsifiable_by_ru") if not f.get(k)]
            missing += [k for k in ("alternatives_en", "assumptions_en") if not f.get(k)]
            if v.get("mechanical") != "pass":
                missing.append("verification.mechanical=pass")
            if missing:
                err("K8", f"{where}: used by a critical premise; missing {', '.join(missing)}")

    def bilingual(obj, where):
        for k, val in obj.items():
            if k.endswith("_en") and val not in (None, "", []):
                twin = obj.get(k[:-3] + "_ru")
                if twin in (None, "", []) or (isinstance(val, list) and len(val) != len(twin or [])):
                    err("K9", f"{where}: {k} has no matching {k[:-3]}_ru")
    for fid, f in findings.items():
        bilingual(f, f"finding {fid}")
    for p in premises:
        bilingual(p, f"premise {p.get('id')}")
    if isinstance(arg.get("thesis"), dict):
        bilingual(arg["thesis"], "thesis")

    for sid, s in sources.items():
        fp = s.get("file")
        if not fp:
            continue
        p = corner_dir / fp
        if s.get("access") != "open":
            err("K11", f"source {sid}: file stored but access is {s.get('access')!r}")
        if not p.exists():
            err("K11", f"source {sid}: file {fp} missing")
            continue
        head = p.read_bytes()[:200]
        if head.startswith(b"version https://git-lfs"):
            warn("K11", f"source {sid}: {fp} is an LFS pointer (not fetched) — sha256 not checked")
        elif s.get("sha256") and hashlib.sha256(p.read_bytes()).hexdigest() != s["sha256"]:
            err("K11", f"source {sid}: sha256 mismatch for {fp}")

    # ADR-0007 D7–D8: sources under core findings are appraised; sources under critical premises get a follow-up
    core_src = {ev.get("source") for f in findings.values() if f.get("tier") == "core" for ev in f.get("evidence") or []}
    crit_src = {ev.get("source") for fid in critical_findings for ev in (findings.get(fid) or {}).get("evidence") or []}
    for sid in sorted(x for x in core_src if x in sources):
        s_ = sources[sid]
        if s_.get("kind") in ("internal-experiment", "own-publication") and not s_.get("appraisal"):
            warn("K15", f"source {sid}: own work under a core finding has no appraisal")
        elif not s_.get("appraisal"):
            err("K15", f"source {sid}: used by a core finding but has no appraisal")
    if any(f.get("tier") == "core" for f in findings.values()):
        for sid in sorted(x for x in crit_src if x in sources):
            if not sources[sid].get("followup"):
                warn("K16", f"source {sid}: holds up a critical premise but has no follow-up (replications / critiques)")
    core = sum(1 for f in findings.values() if f.get("tier") == "core")
    stats["core"] = core
    if core > 50:
        warn("K12", f"{core} core findings — ADR-0007 recommends 20–50 per corner")
    cp = kdir / "claims.yaml"   # ADR-0007 D3: hub claim registry
    if cp.exists():
        cd = load(cp) or {}
        for e in jsonschema.Draft202012Validator(SCHEMAS["claims"]).iter_errors(cd):
            err("K1", f"claims.yaml {'/'.join(map(str, e.path)) or '<root>'}: {e.message}")
        cache: dict[str, set] = {}
        for c in cd.get("claims") or []:
            owners = set()
            for m in c.get("members") or []:
                g = str(m.get("finding", "")); co, _, local = g.partition(":")
                owners.add(co)
                if co == corner:
                    ok = local in findings
                elif corners and co in corners:
                    ok = local in cache.setdefault(co, check_ids(corners[co], "findings"))
                else:
                    warn("K14", f"claim {c.get('id')}: corner {co} not given with --corners — member not resolved"); continue
                if not ok:
                    err("K14", f"claim {c.get('id')}: member {g} not found")
            if len(owners) < 2:
                err("K14", f"claim {c.get('id')}: members must come from at least two corners")
        stats["claims"] = len(cd.get("claims") or [])
    return {"corner": corner or corner_dir.name, "errors": errors, "warnings": warnings, "stats": stats}


def check_ids(corner_dir: Path, which: str) -> set:
    k = corner_dir / "knowledge"
    files = [k / f"{which}.yaml"] + (sorted((k / which).glob("*.yaml")) if (k / which).is_dir() else [])
    return {x.get("id") for p in files if p.exists() for x in (load(p) or {}).get(which, []) or [] if isinstance(x, dict)}


def selftest() -> int:
    fx = ROOT / "tools" / "fixtures" / "knowledge"
    good, bad = check(fx / "good"), check(fx / "bad")
    expect = ["K3", "K4", "K5", "K7", "K8", "K9", "K10", "K12", "K13"]
    ok = not good["errors"] and all(any(e.startswith(r + ":") for e in bad["errors"]) for r in expect)
    print("good:", "PASS" if not good["errors"] else good["errors"])
    print("bad: ", "PASS" if ok else f"missing rules {[r for r in expect if not any(e.startswith(r + ':') for e in bad['errors'])]}")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Check a knowledge corner (ASRP knowledge standard 1.1).")
    ap.add_argument("corner", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--corners", help="JSON map {corner: path} to resolve global ids across corners")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.corner:
        ap.error("corner path required")
    corners = {k: Path(v) for k, v in json.loads(a.corners).items()} if a.corners else None
    r = check(Path(a.corner), corners)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        print(f"{r['corner']}: {r['stats']} — {len(r['errors'])} errors, {len(r['warnings'])} warnings")
        for e in r["errors"]:
            print("  ERROR", e)
        for w in r["warnings"][:50]:
            print("  warn ", w)
    return 1 if r["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
