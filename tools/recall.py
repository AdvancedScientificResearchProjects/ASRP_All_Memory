#!/usr/bin/env python3
"""recall — ask the ASRP brain what is relevant to a question (spreading activation).

    python3 tools/recall.py "как школа связана с журналом?" [-n 12] [--hops 2] [--json] [--no-weak]

1. Seeds: neurons whose id/name/aliases occur in the question (RU stems + EN), plus neurons whose facts
   share rare words with the question (tf-idf-lite).
2. Spread: activation flows over synapses for `--hops` steps; strong links carry 1.0, weak links carry
   their learned `weight` × 0.6 (weak links never become facts — they only point where to look).
3. Output: top neurons with score, kind, home page, facts file and the path that activated them, plus the
   top matching facts. Read those files next — usually 1–3 reads answer the question.
After the task, append a line to usage/log.jsonl (see START.md) — that is how the brain learns.
"""
import argparse, json, math, re, sys
from collections import defaultdict
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
WORD = re.compile(r"[\w\-\.]+", re.U)
STOP = set("""и в во не что как на с со о об от до по за из у к ко а но ли же бы это эта этот эти то та тот
такое ли или для при про под над между где когда какой какая какие каких кто чем чего его её их ее ли
asrp the a an of to in on for and or is are was were be with by from how what which who does do""".split())


def stem(w: str) -> str:
    w = w.lower()
    if re.search("[а-яё]", w) and len(w) > 5:
        return w[: max(5, len(w) - 3)]
    return w


def toks(text: str):
    return [stem(w) for w in WORD.findall(text or "") if w.lower() not in STOP and len(w) > 1]


def load():
    ents = {e["id"]: e for e in (yaml.safe_load((ROOT / "entities.yaml").read_text()) or [])}
    facts = defaultdict(list)
    fdir = ROOT / "facts"
    if fdir.exists():
        for f in fdir.glob("*.yaml"):
            d = yaml.safe_load(f.read_text()) or {}
            for x in d.get("facts") or []:
                facts[d.get("entity", f.stem)].append(x)
    edges = defaultdict(list)
    for name, w_default in (("strong", 1.0), ("weak", None)):
        p = ROOT / "links" / f"{name}.yaml"
        if p.exists():
            for l in yaml.safe_load(p.read_text()) or []:
                w = w_default if w_default is not None else 0.6 * float(l.get("weight", 0.3))
                label = l.get("type") or l.get("kind")
                edges[l["from"]].append((l["to"], w, label, name))
                edges[l["to"]].append((l["from"], w * 0.8, label, name))
    return ents, facts, edges


LEX = None


def expand(q):
    """RU stems → EN words (rules/lexicon.yaml) so RU questions reach the EN canon."""
    global LEX
    if LEX is None:
        p = ROOT / "rules/lexicon.yaml"
        LEX = yaml.safe_load(p.read_text()) if p.exists() else {}
    words = [w.lower() for w in WORD.findall(q)]
    extra = [e for w in words for k, v in LEX.items() if w.startswith(k) for e in v]
    return q + " " + " ".join(extra)


def seeds(q, ents, facts):
    q = expand(q)
    ql, qt = q.lower(), set(toks(q))
    s = defaultdict(float)
    for i, e in ents.items():
        names = [i.replace("-", " "), e.get("name", ""), e.get("name_ru") or ""] + list(e.get("aliases") or [])
        for n in names:
            n = str(n).strip()
            if len(n) < 3:
                continue
            if re.fullmatch(r"[A-Z0-9\.\-]{2,6}", n):
                if re.search(rf"(?<![\w]){re.escape(n)}(?![\w])", q):
                    s[i] = max(s[i], 1.0)
            elif n.lower() in ql:
                s[i] = max(s[i], 1.0)
            else:
                nt = set(toks(n))
                if nt and len(nt & qt) / len(nt) >= 0.67:
                    s[i] = max(s[i], 0.7)
    # tf-idf-lite over fact claims
    docs = {i: toks(" ".join(str(x.get("claim", "")) + " " + str(x.get("say_en", "")) for x in fs))
            for i, fs in facts.items()}
    for i, e in ents.items():   # story pages carry the meaning — index them too (weighted x2 via repetition)
        if e.get("home") and (ROOT / e["home"]).exists():
            pt = toks((ROOT / e["home"]).read_text(errors="ignore"))
            docs[i] = docs.get(i, []) + pt
    df = defaultdict(int)
    for t in docs.values():
        for w in set(t):
            df[w] += 1
    n = max(1, len(docs))
    for i, t in docs.items():
        if not t:
            continue
        sc = sum(math.log(1 + n / df[w]) for w in set(t) & qt)
        if sc:
            s[i] = max(s[i], min(0.9, sc / (8 + math.log(1 + len(t)))))
    return s


PRIORS = [  # (question regex, kinds, factor) — what kind of neuron a question is about
    (r"связ|как .* (с|и) |построен|основан|поток|flow|connect|relat|built on|whole|в целом|эпох|era", {"direction", "flow", "company", "era"}, 1.5),
    (r"патент|заявк|patent|applica|правообладат|владе|принадлеж", {"patent-application", "ip-record"}, 1.4),
    (r"\bdoi\b|стать|публикац|article|paper|журнал", {"work"}, 1.5),
    (r"курс|course|школ|school", {"work", "project"}, 1.2),
    (r"кто|who|роль|role|основател|founder", {"person"}, 1.4),
]


def apply_priors(q, seed, ents):
    ql = expand(q).lower()
    for rx, kinds, fac in PRIORS:
        if re.search(rx, ql):
            for i in seed:
                if ents.get(i, {}).get("kind") in kinds:
                    seed[i] *= fac
    if not re.search(r"патент|patent|заявк|applica", ql):
        for i in seed:
            if ents.get(i, {}).get("kind") == "patent-application":
                seed[i] *= 0.7
    # "ASRP" is in almost every question — the company node only leads when the question is about the whole
    if "asrp" in seed and not re.search(r"компани|company|в целом|whole|холдинг|эпох|era|зарабат|money|деньг", ql):
        seed["asrp"] *= 0.4
    return seed


def spread(seed, edges, hops):
    act, via = dict(seed), {k: [k] for k in seed}
    frontier = dict(seed)
    for _ in range(hops):
        nxt = defaultdict(float)
        for u, a in frontier.items():
            for v, w, label, layer in edges.get(u, []):
                inc = a * w * 0.5
                if inc > 0.02 and inc > nxt[v]:
                    nxt[v] = inc
                    if inc > act.get(v, 0):
                        via[v] = via[u] + [f"-{label}{'?' if layer == 'weak' else ''}->", v]
        for v, a in nxt.items():
            act[v] = act.get(v, 0) + a
        frontier = nxt
    return act, via


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q"); ap.add_argument("-n", type=int, default=12); ap.add_argument("--hops", type=int, default=2)
    ap.add_argument("--json", action="store_true"); ap.add_argument("--no-weak", action="store_true")
    a = ap.parse_args()
    ents, facts, edges = load()
    if a.no_weak:
        edges = {k: [e for e in v if e[3] == "strong"] for k, v in edges.items()}
    act, via = spread(apply_priors(a.q, seeds(a.q, ents, facts), ents), edges, a.hops)
    top = sorted(act.items(), key=lambda x: -x[1])[: a.n]
    qt = set(toks(expand(a.q)))
    res = []
    for i, sc in top:
        e = ents.get(i, {})
        fs = sorted(facts.get(i, []), key=lambda x: -len(set(toks(str(x.get("claim", "")))) & qt))[:3]
        res.append({"id": i, "score": round(sc, 3), "kind": e.get("kind"), "name": e.get("name"),
                    "home": e.get("home"), "facts": f"facts/{i}.yaml" if i in facts else None,
                    "path": " ".join(via.get(i, [i])),
                    "top_facts": [{"id": x.get("id"), "status": x.get("status"), "claim": x.get("claim"),
                                   "source": x.get("source")} for x in fs]})
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
        return
    if not res:
        print("no neurons matched — try other words (EN/RU), or grep facts/ and sources/")
    for r in res:
        print(f"{r['score']:.2f} {r['id']} [{r['kind']}] {r['name']}")
        print(f"     read: {r['home'] or '-'} | {r['facts'] or '-'}   via: {r['path']}")
        for x in r["top_facts"]:
            print(f"     · ({x['status']}) {str(x['claim'])[:150]}  ⟵ {x['source']}")


if __name__ == "__main__":
    sys.exit(main())
