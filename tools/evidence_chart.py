# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""evidence_chart — the two-axes figure of the ASRP memory map (evidence level and fact status, never one scale).
Integrated from the prototype reports/proto/evidence_chart.py (2026-12-20): dark theme only, theme tokens only,
desktop 1000 / phone 380 canvases like the other figures, text floor 14 / 12.

render(memory: dict, lang="en", mobile=False) -> str   (pure: memory.json dict in, SVG text out)

Panel A, axis 2 (evidence level E0-E4): findings of each knowledge corner, read from the
latest `<corner>.k-evidence*` fact in memory.json (the corner's own count, restated in memory,
status `stated`). Levels a corner does not list are printed "not listed", never 0.
Panel B, axis 1 (record status): the public memory facts by status, per direction tag.
`proven` is never shown, only "documented". Status != evidence level (rules/knowledge-standard.md section 5).

Colour: theme tokens only (tools/theme/asrp-dark.json via svg_engine.C); the card is always dark (no light variant).
Every segment carries a pattern or solid fill whose marks reach >= 3:1 on the card, an in-bar glyph when it fits and
a printed count, so colour is never the only cue. Green is not used.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict
from html import escape

from svg_engine import C as _C, FONTS, text_w  # noqa: E402

C = dict(_C, slate=_C["planned"], red=_C["blocked"])  # gold (implemented) is kept for the own imprint
SANS, MONO = FONTS["sans"], FONTS["mono"]
LBL = 14
LEVELS = ["E0", "E1", "E2", "E3", "E4"]
STATUSES = ["proven", "stated", "open", "refuted"]
GLYPH = {"proven": "■", "stated": "□", "open": "┄", "refuted": "✕"}
DIRS = ["consciousness-dreams", "hyperbolic-field", "school-media-journal", "uap"]

T = {
    "en": {
        "kicker": "ASRP MEMORY MAP · TWO AXES",
        "title": "Evidence level and fact status, by corner and direction",
        "sub": ["Two different scales, not one. E0–E4 grades what a corner's findings show; a fact status says",
                "whether a source document says it. Bars are 100 % of each row; every count is printed."],
        "a_h": "A · Evidence level of knowledge-corner findings (E0–E4)",
        "a_n": lambda: "Counts as each corner reports them (memory fact, status stated). Not listed ≠ 0.",
        "b_h": "B · Status of {n} public memory facts, by direction",
        "b_n": lambda: "documented = a document says so (path:line); it is not a verdict that the claim is true.",
        "lv": {"E0": "claimed only", "E1": "document, no data", "E2": "reproducible data",
               "E3": "pre-registered", "E4": "replicated / reviewed"},
        "st": {"proven": "documented", "stated": "stated", "open": "open", "refuted": "refuted"},
        "nl": "not listed", "all": "All public facts", "other": "Other direction tags ({k})",
        "none": "No direction tag", "tag": "tag", "findings": "findings", "facts": "facts",
        "zero_hi": "No corner reports a finding at E3 or E4.",
        "src": "Data: docs/data/memory.json · as of {d} · panel A from facts *.k-evidence (latest per corner).",
        "dir": {"consciousness-dreams": "Consciousness and dreams", "hyperbolic-field": "Hyperbolic field",
                "school-media-journal": "School, media and journal", "uap": "UAP",
                "rnd": "tag: rnd", "business-ip": "tag: business-ip", None: "no direction tag"},
    },
    "ru": {
        "kicker": "КАРТА ПАМЯТИ ASRP · ДВЕ ОСИ",
        "title": "Уровень опоры и статус фактов по уголкам и направлениям",
        "sub": ["Две разные шкалы, не одна. E0–E4 оценивает, что показывают выводы уголка; статус факта —",
                "говорит ли это документ-источник. Полоса = 100 % строки; каждое число напечатано."],
        "a_h": "A · Уровень опоры выводов уголков знаний (E0–E4)",
        "a_n": lambda: "Числа — как их сообщает сам уголок (факт памяти, статус stated). «Не указано» ≠ 0.",
        "b_h": "B · Статус {n} публичных фактов памяти по направлениям",
        "b_n": lambda: "задокументировано = так написано в документе (путь:строка); это не вердикт, что утверждение верно.",
        "lv": {"E0": "только заявлено", "E1": "документ без данных", "E2": "воспроизводимые данные",
               "E3": "пререгистрация", "E4": "репликация / рецензия"},
        "st": {"proven": "задокументировано", "stated": "заявлено", "open": "открыто", "refuted": "опровергнуто"},
        "nl": "не указано", "all": "Все публичные факты", "other": "Прочие теги направлений ({k})",
        "none": "Без тега направления", "tag": "тег", "findings": "выводов", "facts": "фактов",
        "zero_hi": "Ни один уголок не сообщает выводов уровня E3 или E4.",
        "src": "Данные: docs/data/memory.json · на {d} · панель A — факты *.k-evidence (последний по уголку).",
        "dir": {"consciousness-dreams": "Сознание и сновидения", "hyperbolic-field": "Гиперболическое поле",
                "school-media-journal": "Школа, медиа и журнал", "uap": "UAP",
                "rnd": "тег: rnd", "business-ip": "тег: business-ip", None: "без тега направления"},
    },
}
# short display names for corners (neuron id -> label); unknown ids fall back to the id
CORNER = {
    "en": {"arcanum12th-documents": "Arcanum12th school texts", "media-documents": "ASRP.media documents",
           "asrp-press": "Press corpus", "science-documents": "ASRP.science documents", "asrp-ecosystem-map": "Ecosystem map",
           "research-hub": "Research hub (reports)", "uap-reverse-engineering": "UAP reverse engineering",
           "hyperbolic-blood-plasma": "Hyperbolic · blood plasma", "hyperbolic-saccharomyces": "Hyperbolic · yeast",
           "hyperbolic-agricultural": "Hyperbolic · agricultural", "qtdsa": "QTDSA sensor array"},
    "ru": {"arcanum12th-documents": "Тексты школы Arcanum12th", "media-documents": "Документы ASRP.media",
           "asrp-press": "Корпус прессы", "science-documents": "Документы ASRP.science", "asrp-ecosystem-map": "Карта экосистемы",
           "research-hub": "Хаб исследований (отчёты)", "uap-reverse-engineering": "UAP: обратная разработка",
           "hyperbolic-blood-plasma": "Гиперб. поле · плазма крови", "hyperbolic-saccharomyces": "Гиперб. поле · дрожжи",
           "hyperbolic-agricultural": "Гиперб. поле · агро", "qtdsa": "QTDSA, массив датчиков"},
}


# ---------- data ----------
def corner_levels(mem: dict) -> list[dict]:
    """Latest k-evidence fact per corner -> {id, dir, levels{E: int|None}, n, fact, as_of}."""
    neur = {n["id"]: n for n in mem["neurons"]}
    best: dict[str, dict] = {}
    for f in mem["facts"]:
        if not re.search(r"\.k-evidence(-\d{4}-\d{2}-\d{2})?$", f["id"]):
            continue
        head = f["claim"].split("; core")[0].split(";")[0]
        lv = {f"E{a}": int(b) for a, b in re.findall(r"\bE([0-4]) (\d+)", head)}
        if not lv:
            continue
        # The day of a corner is the one in the fact id; an id without a day is the running record, which goes by its `as_of`.
        dated = re.search(r"-(\d{4}-\d{2}-\d{2})$", f["id"])
        rank = (dated.group(1) if dated else str(f["as_of"]), not dated)
        cur = best.get(f["neuron"])
        if cur is None or rank > cur["rank"]:
            best[f["neuron"]] = {"id": f["neuron"], "fact": f["id"], "as_of": f["as_of"], "rank": rank,
                                 "levels": {L: lv.get(L) for L in LEVELS}}
    out = []
    for c in best.values():
        c["dir"] = neur.get(c["id"], {}).get("direction")
        c["n"] = sum(v for v in c["levels"].values() if v)
        out.append(c)
    order = {"school-media-journal": 0, "rnd": 1, "business-ip": 2, None: 3}
    out.sort(key=lambda c: (order.get(c["dir"], 2), -c["n"]))
    return out


def status_rows(mem: dict, t: dict) -> list[tuple[str, Counter]]:
    neur = {n["id"]: n for n in mem["neurons"]}
    by = defaultdict(Counter)
    tot = Counter()
    for f in mem["facts"]:
        d = neur.get(f["neuron"], {}).get("direction")
        by[d][f["status"]] += 1
        tot[f["status"]] += 1
    rows = [(t["all"], tot)]
    rows += [(t["dir"][d], by[d]) for d in DIRS if d in by]
    other = [d for d in by if d not in DIRS and d is not None]
    oc = Counter()
    for d in other:
        oc.update(by[d])
    rows.append((t["other"].format(k=len(other)), oc))
    rows.append((t["none"], by[None]))
    return rows


# ---------- svg helpers ----------
def tw(s: str, size: float, mono=False, bold=False) -> float:
    return text_w(s, size, bold, mono)


def txt(x, y, s, size=15, cls="tx", weight=400, anchor="start", mono=False, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{escape(MONO if mono else SANS)}" font-size="{size}" '
            f'font-weight="{weight}" class="{cls}" text-anchor="{anchor}"{extra}>{escape(s)}</text>')


STYLE = f"""<style>
.bg{{fill:{C['bg']}}} .bd{{stroke:{C['border']}}} .tx{{fill:{C['text']}}} .mu{{fill:{C['muted']}}}
.ac{{fill:{C['accent']}}} .ac2{{fill:{C['accent2']}}} .dk{{fill:{C['bg']}}}
.track{{fill:{C['panel_hi']}}} .hl{{stroke:{C['bg']}}} .ln{{stroke:{C['accent2']}}}
.e0{{fill:url(#pe0)}} .e1{{fill:url(#pe1)}} .e2{{fill:{C['accent2']}}} .e3{{fill:url(#pe3)}} .e4{{fill:url(#pe4)}}
.s-proven{{fill:{C['accent']}}} .s-stated{{fill:{C['panel_hi']};stroke:{C['text']};stroke-width:1.5}} .s-open{{fill:url(#pop);stroke:{C['slate']};stroke-width:1.4;stroke-dasharray:3 2}} .s-refuted{{fill:url(#pre)}}
</style>"""

DEFS = f"""<defs>
<pattern id="pe0" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="{C['accent2']}" fill-opacity=".18"/><line x1="0" y1="0" x2="0" y2="7" stroke="{C['accent2']}" stroke-width="2.2"/></pattern>
<pattern id="pe1" width="5" height="5" patternUnits="userSpaceOnUse"><rect width="5" height="5" fill="{C['accent2']}" fill-opacity=".28"/><line x1="1.2" y1="0" x2="1.2" y2="5" stroke="{C['accent2']}" stroke-width="2"/></pattern>
<pattern id="pe3" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="{C['accent2']}"/><circle cx="3" cy="3" r="1.3" fill="{C['bg']}"/></pattern>
<pattern id="pe4" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="{C['accent2']}"/><path d="M0 3H6M3 0V6" stroke="{C['bg']}" stroke-width="1.2"/></pattern>
<pattern id="pop" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="{C['panel']}"/><line x1="0" y1="0" x2="0" y2="6" stroke="{C['border']}" stroke-width="2"/></pattern>
<pattern id="pre" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="{C['red']}"/><line x1="0" y1="0" x2="0" y2="6" stroke="{C['bg']}" stroke-width="1.6" stroke-opacity=".7"/></pattern>
</defs>"""

# open / refuted: the same patterns as the evidence strip (public_figures.evidence)
# in-segment label colour: dark text on solid fills; theme text on the light, patterned E0/E1/open fills
INK = {"e0": "tx", "e1": "tx", "e2": "dk", "e3": "dk", "e4": "dk",
       "s-proven": "dk", "s-stated": "tx", "s-open": "tx", "s-refuted": "dk"}


def bar(x, y, w, h, parts, min_label=34):
    """parts: [(cls, value, inlabel)]; 100 % stacked, exact proportions (no minimum width)."""
    total = sum(v for _, v, _ in parts) or 1
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="3" class="track"/>']
    cx = x
    for cls, v, lab in parts:
        if not v:
            continue
        sw = w * v / total
        out.append(f'<rect x="{cx:.2f}" y="{y:.1f}" width="{sw:.2f}" height="{h}" class="{cls}"/>')
        if cx > x:  # 1.5 px divider so adjacent patterns stay separable
            out.append(f'<line x1="{cx:.2f}" y1="{y:.1f}" x2="{cx:.2f}" y2="{y + h:.1f}" class="hl" stroke-width="1.5"/>')
        if lab and sw >= max(min_label, tw(lab, LBL, bold=True) + 10):
            out.append(txt(cx + 6, y + h / 2 + 4.6, lab, LBL, INK[cls], 700))
        cx += sw
    return "".join(out)


def legend_swatch(x, y, cls, size=14):
    return f'<rect x="{x:.1f}" y="{y - size + 2:.1f}" width="{size}" height="{size}" rx="2" class="{cls}"/>'


def _cnt_str(c, t):
    lv = c["levels"]
    counts = " · ".join(f"{L} {lv[L]}" for L in LEVELS if lv[L] is not None)
    missing = [L for L in LEVELS if lv[L] is None]
    if missing:
        counts += f" · {missing[0]}–{missing[-1]} {t['nl']}" if len(missing) > 1 else f" · {missing[0]} {t['nl']}"
    return counts


# ---------- figure ----------
def render(mem: dict, lang: str = "en", mobile: bool = False) -> str:
    t = T[lang]
    names = CORNER[lang]
    W = 380 if mobile else 1000
    M = 16 if mobile else 32
    corners = corner_levels(mem)
    srows = status_rows(mem, t)
    nfacts = len(mem["facts"])
    as_of = mem.get("meta", {}).get("as_of", "")
    global LBL
    S, B = (12, 13) if mobile else (14, 15)
    LBL = 12 if mobile else 14
    out = []
    y = 30 if mobile else 42
    out.append(txt(M, y, t["kicker"], 12 if mobile else 14, "ac", 700, extra=' letter-spacing="1.2"'))
    y += 28 if mobile else 36
    title = t["title"]
    ts = 20 if mobile else 26
    for ln in wrap(title, ts, W - 2 * M, bold=True):
        out.append(txt(M, y, ln, ts, "tx", 700)); y += round(ts * 1.25)
    y += 4
    sub = " ".join(t["sub"])
    for ln in wrap(sub, S if mobile else B, W - 2 * M):
        out.append(txt(M, y, ln, S if mobile else B, "mu")); y += 19 if mobile else 21

    # ----- panel A -----
    y += 14
    hs = 15 if mobile else 18
    for i, ln in enumerate(wrap(t["a_h"], hs, W - 2 * M, bold=True)):
        if i:
            y += 22
        out.append(txt(M, y + 6, ln, hs, "tx", 700))
    y += 24
    for ln in wrap(t["a_n"](), S, W - 2 * M):
        out.append(txt(M, y, ln, S, "mu")); y += 19
    # legend
    y += 10
    lx = M
    for i, L in enumerate(LEVELS):
        item = f"{L} {t['lv'][L]}"
        iw = 14 + 6 + tw(item, S) + 18
        if lx + iw > W - M:
            lx = M; y += 22
        out.append(legend_swatch(lx, y, L.lower()))
        out.append(txt(lx + 20, y, L, S, "tx", 700))
        out.append(txt(lx + 20 + tw(L, S) + 4, y, t["lv"][L], S, "mu"))
        lx += iw
    y += 22
    _labs = [names.get(c["id"], c["id"]) for c in corners] + [r[0] for r in srows]
    label_w = 0 if mobile else max(tw(x, B, bold=True) for x in _labs) + tw("n=0000", S, mono=True) + 30
    cnt_w = 0 if mobile else max(tw(_cnt_str(c, t), 14, mono=True) for c in corners) + 8
    bx = M + label_w
    bw = W - 2 * M - label_w - cnt_w - (0 if mobile else 16)
    bh = 20 if mobile else 22
    first = last_dir = object()
    for c in corners:
        if c["dir"] != last_dir:
            y += 14 if last_dir is first else 30
            out.append(txt(M, y, t["dir"].get(c["dir"], f"{t['tag']}: {c['dir']}").upper(), S, "ac2", 700,
                           extra=' letter-spacing="1"'))
            y += 8
            last_dir = c["dir"]
        lv = c["levels"]
        parts = [(L.lower(), lv[L] or 0, L) for L in LEVELS]
        counts = _cnt_str(c, t)
        name = names.get(c["id"], c["id"])
        if mobile:
            y += 18
            out.append(txt(M, y, name, B, "tx", 700))
            out.append(txt(W - M, y, f"{c['n']} {t['findings']}", S, "mu", anchor="end"))
            y += 7
            out.append(bar(bx, y, bw, bh, parts))
            y += bh + 17
            for ln in wrap(counts, 12, W - 2 * M, mono=True):
                out.append(txt(M, y, ln, 12, "mu", mono=True)); y += 16
            y -= 4
        else:
            y += 10
            out.append(txt(M, y + bh / 2 + 5, name, B, "tx", 700))
            out.append(txt(bx - 12, y + bh / 2 + 5, f"n={c['n']}", S, "mu", anchor="end", mono=True))
            out.append(bar(bx, y, bw, bh, parts))
            out.append(txt(bx + bw + 16, y + bh / 2 + 5, counts, 14, "mu", mono=True))
            y += bh
    y += 26
    for ln in wrap(t["zero_hi"], S, W - 2 * M - 8, bold=True):
        out.append(txt(M, y, ln, S, "tx", 700)); y += 19
    y -= 19

    # ----- panel B -----
    y += 40
    out.append(f'<line x1="{M}" y1="{y - 22}" x2="{W - M}" y2="{y - 22}" class="bd" stroke-width="1"/>')
    hb = t["b_h"].format(n=nfacts)
    for ln in wrap(hb, 15 if mobile else 18, W - 2 * M, bold=True):
        out.append(txt(M, y + 6, ln, 15 if mobile else 18, "tx", 700)); y += 22 if mobile else 24
    y += 4
    for ln in wrap(t["b_n"](), S, W - 2 * M):
        out.append(txt(M, y, ln, S, "mu")); y += 19
    y += 10
    lx = M
    for s in STATUSES:
        item = f"{GLYPH[s]} {t['st'][s]}"
        iw = 20 + tw(item, S) + 18
        if lx + iw > W - M:
            lx = M; y += 22
        out.append(legend_swatch(lx, y, f"s-{s}"))
        out.append(txt(lx + 20, y, item, S, "tx"))
        lx += iw
    y += 14
    for i, (label, cnt) in enumerate(srows):
        parts = [(f"s-{s}", cnt.get(s, 0), GLYPH[s]) for s in STATUSES]
        n = sum(cnt.values())
        counts = " · ".join(f"{GLYPH[s]} {cnt.get(s, 0)}" for s in STATUSES)
        strong = i == 0
        if mobile:
            y += 22
            out.append(txt(M, y, label, B, "tx", 700))
            out.append(txt(W - M, y, f"{n} {t['facts']}", S, "mu", anchor="end"))
            y += 7
            out.append(bar(bx, y, bw, bh, parts, min_label=18))
            y += bh + 17
            out.append(txt(M, y, counts, 12, "mu", mono=True))
        else:
            y += 12 if not strong else 10
            out.append(txt(M, y + bh / 2 + 5, label, B, "tx", 700))
            out.append(txt(bx - 12, y + bh / 2 + 5, f"n={n}", S, "mu", anchor="end", mono=True))
            out.append(bar(bx, y, bw, bh, parts, min_label=18))
            out.append(txt(bx + bw + 16, y + bh / 2 + 5, counts, 14, "mu", mono=True))
            y += bh
            if strong:
                y += 8
    y += 34
    for ln in wrap(t["src"].format(d=as_of), S, W - 2 * M, mono=True):
        out.append(txt(M, y, ln, S, "mu", mono=True)); y += 19
    H = int(y + (10 if mobile else 18))

    desc = describe(corners, srows, t, names, nfacts, as_of)
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-labelledby="t d"><title id="t">{escape(t["title"])}</title><desc id="d">{escape(desc)}</desc>')
    frame = (f'<rect width="{W}" height="{H}" rx="{12 if mobile else 18}" class="bg"/>'
             f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{12 if mobile else 18}" fill="none" class="bd"/>')
    return head + STYLE + DEFS + frame + "".join(out) + "</svg>"


def wrap(s: str, size: float, width: float, mono=False, bold=False) -> list[str]:
    words, line, lines = s.split(), "", []
    for wd in words:
        cand = (line + " " + wd).strip()
        if tw(cand, size, mono, bold) > width and line:
            lines.append(line); line = wd
        else:
            line = cand
    if line:
        lines.append(line)
    return lines


def describe(corners, srows, t, names, nfacts, as_of) -> str:
    a = "; ".join(
        f"{names.get(c['id'], c['id'])}: " + ", ".join(
            f"{L} {c['levels'][L] if c['levels'][L] is not None else t['nl']}" for L in LEVELS)
        for c in corners)
    b = "; ".join(f"{lab}: " + ", ".join(f"{cnt.get(s, 0)} {t['st'][s]}" for s in STATUSES) for lab, cnt in srows)
    return (f"{t['title']}. {' '.join(t['sub'])} {t['a_h']}: {a}. {t['zero_hi']} "
            f"{t['b_h'].format(n=nfacts)}: {b}. {t['b_n']()} {t['src'].format(d=as_of)}")


if __name__ == "__main__":  # sample run: python3 evidence_chart.py <memory.json> <outdir>
    import json, sys, pathlib
    mem = json.loads(pathlib.Path(sys.argv[1]).read_text())
    od = pathlib.Path(sys.argv[2]); od.mkdir(parents=True, exist_ok=True)
    for lang in ("en", "ru"):
        for mob in (False, True):
            p = od / f"evidence-chart{'-mobile' if mob else ''}.{lang}.svg"
            p.write_text(render(mem, lang, mob), encoding="utf-8")
            print(p)
