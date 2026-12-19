#!/usr/bin/env python3
"""public_figures — the SVG figures of the public ASRP memory map (EN + RU, desktop 1000 + phone 380).

Called by tools/build_public.py with the public data D (built from brain/, pages/ front matter, decisions/ only).
Every number drawn is counted from D; every position is computed (no randomness that is not seeded, no hand placing).
Text goes through svg_engine.Canvas, which aborts the build on overflow, text below the floor (13 desktop / 12 phone)
or a word that would have to break. Glyphs (brief §3): status is always a shape AND a word.

  hero-banner      neural field (clusters of neurons on panel islands, synapses, status rings) + title and chips
  memory-overview  curated links between kinds of neuron (desktop: bands; phone: matrix)
  link-map         static overview of the public graph (desktop: seeded force layout; phone: list of clusters)
  evidence-strip   facts by status per direction tag, 100 % stacked bars with every count printed
"""
from __future__ import annotations

import math
from collections import Counter

from svg_engine import (C, DESKTOP_W, PHONE_W, Canvas, LayoutError, THEME, est, footer, header, plural_ru, text_w,
                        wrap)

STATUSES = ["proven", "stated", "open", "refuted"]
GOLDEN = math.pi * (3 - math.sqrt(5))


T = {
    "en": {
        "title": "ASRP memory map",
        "sub": "Who ASRP is, what it did and where each fact comes from",
        "corner": "ASRP",
        "st": {"proven": "proven", "stated": "stated", "open": "open", "refuted": "refuted"},
        "st_long": {"proven": "proven — a document says so (path:line)", "stated": "stated — someone says so",
                    "open": "open — not settled", "refuted": "refuted — a document contradicts it"},
        "links": lambda n: f"{n} curated {'link' if n == 1 else 'links'}",
        "hyp": lambda n: f"{n} {'hypothesis' if n == 1 else 'hypotheses'}",
        "asof": lambda d: f"As of {d}",
        "neurons": lambda n: f"{n} {'neuron' if n == 1 else 'neurons'}",
        "facts": lambda n: f"{n} {'fact' if n == 1 else 'facts'}",
        "note": ("Disc = neuron with a story page, ring = without; area grows with its public facts. "
                 "proven means a document says so, not that the claim is true. Dashed grey = hypothesis."),
        "drawn": ("Each dot is one neuron (a thing the memory knows), grouped by kind on an island; violet lines are "
                  "curated links, grey dashed lines are hypotheses; the ring around a neuron with a story page shows "
                  "its facts by status, in proportion"),
        "src": "Source: brain/ (public tree) · tools/build_public.py",
        "ov_k": "LINKS BETWEEN KINDS",
        "ov_t": lambda n, k: f"{n} curated links between {k} kinds of neuron",
        "ov_s": ("Band width = number of curated links (brain/links/strong.yaml) from one kind to another; a link to a "
                 "fact counts for the fact's neuron. Kinds with no link are shown, not hidden. Hypotheses are not "
                 "counted here."),
        "ov_s_m": ("Number = curated links from the row kind to the column kind (brain/links/strong.yaml). "
                   "Hypotheses are not counted here."),
        "ov_from": "FROM", "ov_to": "TO", "ov_hyp": lambda n: f"{n} hypotheses (weak links) are drawn on the link map, not here.",
        "ov_thin": "Bands thinner than 15 links carry their count in the figure description.",
        "lm_k": "LINK MAP",
        "lm_t": lambda n, e: f"{n} neurons with public facts and {e} links between them",
        "lm_s": ("Seeded force layout of the public graph: neurons with at least one public fact. Violet = curated "
                 "link, grey dashed = hypothesis. Node area grows with public facts."),
        "lm_iso": lambda n: f"Not linked to another drawn neuron yet: {n} neurons with facts",
        "lm_more": lambda n: f"{n} more neurons are drawn without a label; every neuron is named in the figure description.",
        "lm_s_m": "Neurons with at least one public fact, by kind, with their links. Full graph: docs/graph/.",
        "lm_row": lambda n, s, w: f"{n} · {s} curated links · {w} hypotheses",
        "ev_k": "EVIDENCE LEVELS",
        "ev_t": lambda n: f"{n} public facts by status, per direction tag",
        "ev_s": ("proven = a document says so (path:line); it is not a verdict that the claim is true. stated = "
                 "someone says so. Bars are 100 % of each row; every count is printed."),
        "ev_all": "All facts", "ev_none": "no direction tag", "ev_tag": lambda t: f"tag: {t}",
        "glyph": {"own": "ASRP's own imprint", "doi": "journal DOI", "patent": "application — not granted",
                  "page": "neuron with a story page", "nopage": "neuron without a page",
                  "strong": "curated link", "weak": "hypothesis"},
    },
    "ru": {
        "title": "Карта памяти ASRP",
        "sub": "Кто такой ASRP, что он сделал и откуда каждый факт",
        "corner": "ПНИР",
        "st": {"proven": "proven", "stated": "stated", "open": "open", "refuted": "refuted"},
        "st_long": {"proven": "proven — так написано в документе (путь:строка)", "stated": "stated — так кто-то говорит",
                    "open": "open — не решено", "refuted": "refuted — документ противоречит"},
        "links": lambda n: f"{n} {plural_ru(n, 'курируемая связь', 'курируемые связи', 'курируемых связей')}",
        "hyp": lambda n: f"{n} {plural_ru(n, 'гипотеза', 'гипотезы', 'гипотез')}",
        "asof": lambda d: f"Данные на {d}",
        "neurons": lambda n: f"{n} {plural_ru(n, 'нейрон', 'нейрона', 'нейронов')}",
        "facts": lambda n: f"{n} {plural_ru(n, 'факт', 'факта', 'фактов')}",
        "note": ("Диск — нейрон со страницей, кольцо — без неё; площадь растёт с числом публичных фактов. "
                 "proven значит «так написано в документе», а не «это правда». Серый пунктир — гипотеза."),
        "drawn": ("Каждая точка — один нейрон (то, о чём знает память), нейроны сгруппированы по видам на островах; "
                  "фиолетовые линии — курируемые связи, серый пунктир — гипотезы; кольцо вокруг нейрона со страницей "
                  "показывает его факты по статусам, пропорционально"),
        "src": "Источник: brain/ (публичное дерево) · tools/build_public.py",
        "ov_k": "СВЯЗИ МЕЖДУ ВИДАМИ",
        "ov_t": lambda n, k: f"{n} {plural_ru(n, 'курируемая связь', 'курируемые связи', 'курируемых связей')} между {k} {plural_ru(k, 'видом', 'видами', 'видами')} нейронов",
        "ov_s": ("Ширина ленты = число курируемых связей (brain/links/strong.yaml) от одного вида к другому; связь с "
                 "фактом считается за нейрон этого факта. Виды без связей показаны, а не скрыты. Гипотезы здесь не "
                 "считаются."),
        "ov_s_m": ("Число = курируемые связи от вида строки к виду столбца (brain/links/strong.yaml). "
                   "Гипотезы здесь не считаются."),
        "ov_from": "ОТКУДА", "ov_to": "КУДА",
        "ov_hyp": lambda n: f"Гипотезы (слабые связи, {n}) нарисованы на карте связей, а не здесь.",
        "ov_thin": "Число у лент тоньше 15 связей — в описании рисунка.",
        "lm_k": "КАРТА СВЯЗЕЙ",
        "lm_t": lambda n, e: f"{n} {plural_ru(n, 'нейрон', 'нейрона', 'нейронов')} с публичными фактами и {e} {plural_ru(e, 'связь', 'связи', 'связей')} между ними",
        "lm_s": ("Силовая раскладка публичного графа с фиксированным зерном: нейроны, у которых есть хотя бы один "
                 "публичный факт. Фиолетовая линия — курируемая связь, серый пунктир — гипотеза. Площадь узла растёт "
                 "с числом публичных фактов."),
        "lm_iso": lambda n: f"Пока не связаны с другими нарисованными нейронами: {n} {plural_ru(n, 'нейрон', 'нейрона', 'нейронов')} с фактами",
        "lm_more": lambda n: f"Ещё {n} {plural_ru(n, 'нейрон нарисован', 'нейрона нарисованы', 'нейронов нарисованы')} без подписи; все нейроны названы в описании рисунка.",
        "lm_s_m": "Нейроны, у которых есть хотя бы один публичный факт, по видам, с их связями. Полный граф: docs/graph/.",
        "lm_row": lambda n, s, w: f"{n} · курируемых связей: {s} · гипотез: {w}",
        "ev_k": "УРОВНИ ДОКАЗАННОСТИ",
        "ev_t": lambda n: f"{n} {plural_ru(n, 'публичный факт', 'публичных факта', 'публичных фактов')} по статусам и меткам направлений",
        "ev_s": ("proven = так написано в документе (путь:строка); это не вердикт, что утверждение верно. stated = "
                 "так кто-то говорит. Каждая полоса — 100 % своей строки; все числа подписаны."),
        "ev_all": "Все факты", "ev_none": "без метки направления", "ev_tag": lambda t: f"метка: {t}",
        "glyph": {"own": "собственный импринт ASRP", "doi": "DOI журнала", "patent": "заявка — патент не выдан",
                  "page": "нейрон со страницей", "nopage": "нейрон без страницы",
                  "strong": "курируемая связь", "weak": "гипотеза"},
    },
}


# ------------------------------------------------------------------------------------------ glyphs
def status_glyph(cv: Canvas, st: str, x: float, y: float, s: float = 5.0) -> None:
    """proven = filled cyan square · stated = hollow text square · open = dashed grey square · refuted = red cross."""
    if st == "proven":
        cv.add(f'<rect x="{x - s:.1f}" y="{y - s:.1f}" width="{2 * s:.1f}" height="{2 * s:.1f}" rx="1" fill="{C["accent"]}"/>')
    elif st == "stated":
        cv.add(f'<rect x="{x - s + .8:.1f}" y="{y - s + .8:.1f}" width="{2 * s - 1.6:.1f}" height="{2 * s - 1.6:.1f}" rx="1" '
               f'fill="none" stroke="{C["text"]}" stroke-width="1.6"/>')
    elif st == "open":
        cv.add(f'<rect x="{x - s + .8:.1f}" y="{y - s + .8:.1f}" width="{2 * s - 1.6:.1f}" height="{2 * s - 1.6:.1f}" rx="1" '
               f'fill="none" stroke="{C["planned"]}" stroke-width="1.6" stroke-dasharray="2.2 1.6"/>')
    else:
        cv.add(f'<path d="M{x - s:.1f} {y - s:.1f}L{x + s:.1f} {y + s:.1f}M{x + s:.1f} {y - s:.1f}L{x - s:.1f} {y + s:.1f}" '
               f'stroke="{C["blocked"]}" stroke-width="2.2" stroke-linecap="round"/>')


def neuron_glyph(cv: Canvas, x: float, y: float, r: float, page: bool) -> None:
    if page:
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{C["accent"]}" fill-opacity=".9" '
               f'stroke="{C["text"]}" stroke-opacity=".6" stroke-width="1"/>')
    else:
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(r - .6, .9):.1f}" fill="{C["bg"]}" stroke="{C["accent"]}" '
               f'stroke-width="1.2"/>')


def pub_glyph(cv: Canvas, kind: str, x: float, y: float, r: float = 5.0) -> None:
    """own = gold diamond (ASRP's own imprint) · doi = cyan circle with a ring · patent = triangle (application)."""
    if kind == "own":
        cv.add(f'<path d="M{x:.1f} {y - r * 1.25:.1f}L{x + r * 1.25:.1f} {y:.1f}L{x:.1f} {y + r * 1.25:.1f}'
               f'L{x - r * 1.25:.1f} {y:.1f}Z" fill="{C["implemented"]}"/>')
    elif kind == "doi":
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .55:.1f}" fill="{C["accent"]}"/>'
               f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="{C["accent"]}" stroke-width="1.3"/>')
    else:
        cv.add(f'<path d="M{x:.1f} {y - r * 1.2:.1f}L{x + r * 1.15:.1f} {y + r * 0.9:.1f}'
               f'L{x - r * 1.15:.1f} {y + r * 0.9:.1f}Z" fill="{C["accent2"]}"/>')


def link_glyph(cv: Canvas, weak: bool, x: float, y: float, w: float = 18) -> None:
    if weak:
        cv.add(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + w:.1f}" y2="{y:.1f}" stroke="{C["planned"]}" stroke-width="2" '
               f'stroke-dasharray="3 2.5"/>')
    else:
        cv.add(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + w:.1f}" y2="{y:.1f}" stroke="{C["accent2"]}" stroke-width="2.4"/>')


def node_r(n_facts: int, k: float = 1.25) -> float:
    return k * math.sqrt(n_facts + 1)  # AREA is proportional to (public facts + 1)


def _arc(cx, cy, r, a0, a1):
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    large = 1 if a1 - a0 > math.pi else 0
    return f"M{x0:.1f} {y0:.1f}A{r:.1f} {r:.1f} 0 {large} 1 {x1:.1f} {y1:.1f}"


def status_ring(cv: Canvas, x: float, y: float, r: float, cnt: Counter) -> None:
    """Facts of one neuron by status, as arcs proportional to the counts (stated: thin text line, open: dashed)."""
    tot = sum(cnt[s] for s in STATUSES)
    if not tot:
        return
    a = -math.pi / 2
    style = {"proven": f'stroke="{C["accent"]}" stroke-width="2.2"',
             "stated": f'stroke="{C["text"]}" stroke-width="1.2"',
             "open": f'stroke="{C["planned"]}" stroke-width="1.8" stroke-dasharray="2 1.6"',
             "refuted": f'stroke="{C["blocked"]}" stroke-width="2.4"'}
    for s in STATUSES:
        if not cnt[s]:
            continue
        b = a + 2 * math.pi * cnt[s] / tot
        if cnt[s] == tot:
            cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" {style[s]}/>')
        else:
            cv.add(f'<path d="{_arc(x, y, r, a, b)}" fill="none" {style[s]}/>')
        a = b


# ------------------------------------------------------------------------------------------ chips (hub legend_chips)
def chips(cv: Canvas, lang: str, D: dict, x0: float, y: float, maxx: float, one_per_row: bool = False) -> float:
    """The hero's legend doubles as its key numbers: every chip carries its glyph and a word."""
    t, n = T[lang], D["n"]
    items = [("proven", f'{n["proven"]} {t["st"]["proven"]}' if lang == "en" else f'proven: {n["proven"]}', C["accent"]),
             ("stated", f'{n["stated"]} {t["st"]["stated"]}' if lang == "en" else f'stated: {n["stated"]}', C["text"]),
             ("open", f'{n["open"]} {t["st"]["open"]}' if lang == "en" else f'open: {n["open"]}', C["planned"]),
             ("refuted", f'{n["refuted"]} {t["st"]["refuted"]}' if lang == "en" else f'refuted: {n["refuted"]}', C["blocked"]),
             ("strong", t["links"](n["strong"]), C["accent2"]),
             ("weak", t["hyp"](n["weak"]), C["planned"])]
    x = x0
    for k, label, col in items:
        wc = est(label, 14, True) * 1.06 + 44
        if x > x0 and (x + wc > maxx or one_per_row):
            x, y = x0, y + 40
        cv.add(f'<rect x="{x:.0f}" y="{y:.0f}" width="{wc:.0f}" height="30" rx="15" fill="{C["bg"]}" '
               f'stroke="{col}" stroke-opacity=".65" stroke-width="1.4"/>')
        gx, gy = x + 17, y + 15
        if k in STATUSES:
            status_glyph(cv, k, gx, gy, 5)
        else:
            link_glyph(cv, k == "weak", gx - 8, gy, 16)
        cv.text(x + 32, y + 20, label, 14, weight=700, fill=col, maxw=wc - 36)
        x += wc + 10
    return y + 30


# ------------------------------------------------------------------------------------------ hero: neural field
def _pack(members: list, k: float) -> tuple[dict, float]:
    """Deterministic spiral packing, largest first; returns ({id: (dx, dy, r)}, island radius)."""
    pos, placed = {}, []
    for e in members:
        r = node_r(e["nf"], k)
        i = 0
        while True:
            rad, ang = 2.0 * math.sqrt(i), i * GOLDEN
            px, py = rad * math.cos(ang), rad * math.sin(ang)
            if all(math.hypot(px - qx, py - qy) >= r + qr + 1.6 for qx, qy, qr in placed):
                break
            i += 1
        placed.append((px, py, r))
        pos[e["id"]] = (px, py, r)
    R = max((math.hypot(px, py) + r for px, py, r in placed), default=4) + 7
    return pos, R


def field(cv: Canvas, lang: str, D: dict, x0: float, y0: float, width: float, cols: int, k: float) -> float:
    """Clusters as panel islands in a grid of `cols`; returns the bottom y. Draws synapses between real positions."""
    t = T[lang]
    slot = width / cols
    packs = [(cl, *_pack(D["cluster_members"][cl["id"]], k)) for cl in D["clusters"]]
    pos, labels, y, bottom = {}, [], y0, y0
    fs = 13 if cv.w == DESKTOP_W else 12
    for i0 in range(0, len(packs), cols):
        row = packs[i0:i0 + cols]
        rmax = max(R for _, _, R in row)
        cy = y + rmax
        off = (cols - len(row)) * slot / 2
        for j, (cl, pk, R) in enumerate(row):
            cx = x0 + off + slot * (j + .5)
            cv.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" fill="{C["panel"]}" fill-opacity=".75" '
                   f'stroke="{C["border"]}" stroke-width="1"/>')
            for nid, (dx, dy, r) in pk.items():
                pos[nid] = (cx + dx, cy + dy, r)
            ty = cy + rmax + 18
            name = cl["short_ru" if lang == "ru" else "short_en"]
            for ln in wrap(name, fs, slot - 8, True):
                labels.append((cx, ty, ln, 700, C["text"], slot - 8))
                ty += fs + 3
            labels.append((cx, ty, t["neurons"](len(pk)), 400, C["muted"], slot - 8))
            bottom = max(bottom, ty + 6)
        y = bottom + 16
    # synapses under the neurons: hypotheses (dashed grey), then curated links (violet)
    for weak, links in ((True, D["weak_e"]), (False, D["strong_e"])):
        for a, b in links:
            if a in pos and b in pos and a != b:
                (ax, ay, _), (bx, by, _) = pos[a], pos[b]
                if weak:
                    cv.add(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{C["planned"]}" '
                           f'stroke-opacity=".32" stroke-width=".7" stroke-dasharray="2 2"/>')
                else:
                    cv.add(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{C["accent2"]}" '
                           f'stroke-opacity=".38" stroke-width=".8"/>')
    for nid, (x, y_, r) in pos.items():
        e = D["E"][nid]
        if e.get("_glyph") in ("own", "doi", "patent"):
            pub_glyph(cv, e["_glyph"], x, y_, max(r, 2.6))
        else:
            neuron_glyph(cv, x, y_, r, bool(e.get("home")))
        if e.get("home") and e["nf"]:
            status_ring(cv, x, y_, r + 2.6, D["cnt"][nid])
    for x, y_, s, wt, col, mw in labels:  # a background plate keeps synapses from running through the words
        lw = text_w(s, fs, wt >= 600)
        cv.add(f'<rect x="{x - lw / 2 - 4:.1f}" y="{y_ - fs:.1f}" width="{lw + 8:.1f}" height="{fs + 5}" rx="4" '
               f'fill="{C["bg"]}" fill-opacity=".82"/>')
        cv.text(x, y_, s, fs, weight=wt, fill=col, anchor="middle", maxw=mw)
    return bottom


def hero_desc(lang: str, D: dict) -> str:
    t, n = T[lang], D["n"]
    parts = []
    for cl in D["clusters"]:
        mem = D["cluster_members"][cl["id"]]
        parts.append(f'{cl["name_ru" if lang == "ru" else "name_en"]}: {t["neurons"](len(mem))}, '
                     f'{t["facts"](sum(e["nf"] for e in mem))}')
    st = "; ".join(f'{t["st_long"][s]}: {n[s]}' for s in STATUSES)
    return (f'{t["title"]}. {t["sub"]}. {t["neurons"](n["neurons"])}, {t["facts"](n["facts"])} ({st}); '
            f'{t["links"](n["strong"])}; {t["hyp"](n["weak"])}. ' + "; ".join(parts) + f'. {t["drawn"]}. '
            f'{t["asof"](D["as_of"])}.')


def _title_lines(s: str, size: float, maxw: float) -> list[str]:
    """Balanced title wrap: the break that makes the two lines most even (no orphan word)."""
    if text_w(s, size, True) <= maxw:
        return [s]
    w = s.split(" ")
    best = min(((abs(text_w(" ".join(w[:i]), size, True) - text_w(" ".join(w[i:]), size, True)), i)
                for i in range(1, len(w))))
    return [" ".join(w[:best[1]]), " ".join(w[best[1]:])]


def hero(lang: str, D: dict) -> str:
    t = T[lang]
    cv = Canvas(DESKTOP_W, THEME)
    W, x0 = DESKTOP_W, 588
    fb = field(cv, lang, D, 36, 34, 540 - 36, 3, 1.5)
    cv.text(W - 28, 40, t["corner"], 15, weight=700, fill=C["accent"], anchor="end")
    y = 64
    cv.text(x0, y, "ASRP MEMORY MAP" if lang == "en" else "КАРТА ПАМЯТИ ASRP", 14, weight=700, fill=C["accent2"],
            spacing=1.5, maxw=W - x0 - 90)
    y += 54
    for ln in _title_lines(t["title"], 46, W - x0 - 28):
        cv.text(x0, y, ln, 46, weight=700, maxw=W - x0 - 28)
        y += 50
    y = cv.para(x0, y - 8, t["sub"], 16, W - x0 - 28, 21, fill=C["muted"])
    y = chips(cv, lang, D, x0, y + 4, W - 24)
    y = cv.para(x0, y + 28, t["asof"](D["as_of"]), 14, W - x0 - 28, 20, weight=700, fill=C["implemented"])
    y = cv.para(x0, y + 2, t["note"], 13, W - x0 - 28, 18, fill=C["muted"])
    return cv.svg(max(340, fb + 10, y + 8), t["title"], hero_desc(lang, D))


def hero_mobile(lang: str, D: dict) -> str:
    t = T[lang]
    cv = Canvas(PHONE_W, THEME)
    W, pad = PHONE_W, 20
    cv.text(W - pad, 36, t["corner"], 15, weight=700, fill=C["accent"], anchor="end")
    y = 36
    cv.text(pad, y, "ASRP MEMORY MAP" if lang == "en" else "КАРТА ПАМЯТИ ASRP", 13, weight=700, fill=C["accent2"],
            spacing=1.5, maxw=W - 2 * pad - 60)
    y += 44
    for ln in _title_lines(t["title"], 34, W - 2 * pad):
        cv.text(pad, y, ln, 34, weight=700, maxw=W - 2 * pad)
        y += 38
    y = cv.para(pad, y - 6, t["sub"], 14, W - 2 * pad, 19, fill=C["muted"])
    y = field(cv, lang, D, pad, y + 6, W - 2 * pad, 2, 1.1)
    y = chips(cv, lang, D, pad, y + 4, W - pad, one_per_row=True)
    y = cv.para(pad, y + 26, t["asof"](D["as_of"]), 14, W - 2 * pad, 19, weight=700, fill=C["implemented"])
    y = cv.para(pad, y + 2, t["note"], 12, W - 2 * pad, 17, fill=C["muted"])
    return cv.svg(y + 8, t["title"], hero_desc(lang, D))


# ------------------------------------------------------------------------------------------ memory overview
def _ov_desc(lang, D):
    t, M = T[lang], D["kind_matrix"]
    cls = D["clusters"]
    nm = lambda c: c["short_ru" if lang == "ru" else "short_en"]
    rows = []
    for a in cls:
        cells = [f'{nm(b)} {M[a["id"]][b["id"]]}' for b in cls if M[a["id"]][b["id"]]]
        rows.append(f'{nm(a)} → ' + (", ".join(cells) if cells else "0"))
    return f'{t["ov_t"](D["n"]["strong"], len(cls))}. ' + "; ".join(rows) + f'. {t["ov_hyp"](D["n"]["weak"])}'


def overview(lang: str, D: dict) -> str:
    t, cv = T[lang], Canvas(DESKTOP_W, THEME)
    cls, M = D["clusters"], D["kind_matrix"]
    nm = lambda c: c["short_ru" if lang == "ru" else "short_en"]
    y = header(cv, lang, t["ov_k"], t["ov_t"](D["n"]["strong"], len(cls)), t["ov_s"]) + 18
    out = {c["id"]: sum(M[c["id"]].values()) for c in cls}
    inn = {c["id"]: sum(M[a["id"]][c["id"]] for a in cls) for c in cls}
    total = sum(out.values()) or 1
    gap, avail = 14, 520
    sc = (avail - gap * (len(cls) - 1)) / total
    minh = 4
    LX, RX, BW = 330, 670, 14
    cv.text(LX + BW, y, t["ov_from"], 13, weight=700, fill=C["muted"], anchor="end")
    cv.text(RX, y, t["ov_to"], 13, weight=700, fill=C["muted"])
    y += 14
    ly, ry, lpos, rpos = y, y, {}, {}
    for c in cls:
        h = max(out[c["id"]] * sc, minh)
        lpos[c["id"]] = [ly, ly]
        cv.add(f'<rect x="{LX}" y="{ly:.1f}" width="{BW}" height="{h:.1f}" rx="2" fill="{C["accent"]}" '
               f'fill-opacity="{".9" if out[c["id"]] else ".25"}"/>')
        cv.text(LX - 10, ly + min(h, 40) / 2 + 5, f'{nm(c)} · {out[c["id"]]}', 13, weight=700, anchor="end",
                maxw=LX - 10 - 28)
        ly += h + gap
        h2 = max(inn[c["id"]] * sc, minh)
        rpos[c["id"]] = [ry, ry]
        cv.add(f'<rect x="{RX}" y="{ry:.1f}" width="{BW}" height="{h2:.1f}" rx="2" fill="{C["accent"]}" '
               f'fill-opacity="{".9" if inn[c["id"]] else ".25"}"/>')
        cv.text(RX + BW + 10, ry + min(h2, 40) / 2 + 5, f'{nm(c)} · {inn[c["id"]]}', 13, weight=700,
                maxw=DESKTOP_W - 28 - (RX + BW + 10))
        ry += h2 + gap
    labels = []
    for a in cls:
        for b in cls:
            v = M[a["id"]][b["id"]]
            if not v:
                continue
            h = v * sc
            y0, y1 = lpos[a["id"]][1], rpos[b["id"]][1]
            lpos[a["id"]][1] += h
            rpos[b["id"]][1] += h
            x0, x1, mx = LX + BW, RX, (LX + BW + RX) / 2
            cv.add(f'<path d="M{x0} {y0:.1f}C{mx} {y0:.1f} {mx} {y1:.1f} {x1} {y1:.1f}L{x1} {y1 + h:.1f}'
                   f'C{mx} {y1 + h:.1f} {mx} {y0 + h:.1f} {x0} {y0 + h:.1f}Z" fill="{C["accent2"]}" fill-opacity=".38" '
                   f'stroke="{C["accent2"]}" stroke-opacity=".55" stroke-width=".6"/>')
            if h >= 15:
                labels.append((x0 + 6, y0 + h / 2 + 4.5, str(v)))
    for x, yy, s in labels:
        cv.add(f'<rect x="{x - 2:.1f}" y="{yy - 12:.1f}" width="{text_w(s, 13, True) + 4:.1f}" height="16" rx="3" '
               f'fill="{C["bg"]}" fill-opacity=".8"/>')
        cv.text(x, yy, s, 13, weight=700, fill=C["text"])
    y = max(ly, ry) + 10
    y = cv.para(28, y + 8, t["ov_hyp"](D["n"]["weak"]) + " " + t["ov_thin"], 13, DESKTOP_W - 56, 18, fill=C["muted"])
    y = footer(cv, lang, y + 6, t["src"])
    return cv.svg(y, t["ov_t"](D["n"]["strong"], len(cls)), _ov_desc(lang, D))


def overview_mobile(lang: str, D: dict) -> str:
    t, cv = T[lang], Canvas(PHONE_W, THEME)
    cls, M = D["clusters"], D["kind_matrix"]
    pad, W = 20, PHONE_W
    y = header(cv, lang, t["ov_k"], t["ov_t"](D["n"]["strong"], len(cls)), t["ov_s_m"]) + 14
    nm = lambda c: c["short_ru" if lang == "ru" else "short_en"]
    lw = 148
    cw = (W - 2 * pad - lw) / len(cls)
    vmax = max(max(r.values()) for r in M.values()) or 1
    cv.text(pad, y, f'{t["ov_from"]} ↓  {t["ov_to"]} →', 12, weight=700, fill=C["muted"], maxw=lw - 4)
    for j, b in enumerate(cls):
        cv.text(pad + lw + cw * (j + .5), y, str(j + 1), 12, weight=700, fill=C["muted"], anchor="middle")
    y += 8
    for i, a in enumerate(cls):
        lab = wrap(f'{i + 1} {nm(a)}', 12, lw - 6, True)
        rh = 26 if len(lab) == 1 else 40
        for j, b in enumerate(cls):
            v = M[a["id"]][b["id"]]
            x = pad + lw + cw * j
            op = .15 + .75 * v / vmax if v else 0
            cv.add(f'<rect x="{x + 1:.1f}" y="{y + 1:.1f}" width="{cw - 2:.1f}" height="{rh - 2}" rx="3" '
                   f'fill="{C["accent2"] if v else C["panel"]}" fill-opacity="{op if v else 1:.2f}" stroke="{C["border"]}" stroke-width=".6"/>')
            cv.text(x + cw / 2, y + rh / 2 + 5, str(v), 12, weight=400, fill=C["text"] if v else C["muted"],
                    anchor="middle", maxw=cw - 2)
        for k, ln in enumerate(lab):
            cv.text(pad, y + 18 + k * 15, ln, 12, weight=700, maxw=lw - 6)
        y += rh
    y = cv.para(pad, y + 22, t["ov_hyp"](D["n"]["weak"]), 12, W - 2 * pad, 17, fill=C["muted"])
    y = footer(cv, lang, y + 6, t["src"])
    return cv.svg(y, t["ov_t"](D["n"]["strong"], len(cls)), _ov_desc(lang, D))


# ------------------------------------------------------------------------------------------ link map
def layout(D: dict, w: float, h: float) -> dict:
    """Fruchterman–Reingold with a fixed start (grid per cluster, no randomness) and only + - * / sqrt, so two runs
    and two machines give the same numbers. Positions are rounded every step. Neurons with no link among the drawn
    ones are not pushed to the rim: they sit in a strip under the graph (`D["lm_isolated"]`)."""
    linked = {n for e in D["lm_edges"] for n in e}
    nodes = [n for n in D["lm_nodes"] if n in linked]
    iso = [n for n in D["lm_nodes"] if n not in linked]
    hg = h - (24 + 22 * math.ceil(len(iso) / 36) if iso else 0)
    idx = {n: i for i, n in enumerate(nodes)}
    edges = [(idx[a], idx[b]) for a, b in D["lm_edges"]]
    ncl = len(D["clusters"])
    cl_i = {c["id"]: i for i, c in enumerate(D["clusters"])}
    per = Counter()
    X, Y = [], []
    cols = 4
    for n in nodes:
        ci = cl_i[D["E"][n]["_cl"]]
        cx = (ci % cols + .5) * w / cols
        cy = (ci // cols + .5) * hg / math.ceil(ncl / cols)
        k = per[ci]
        per[ci] += 1
        X.append(round(cx + (k % 9 - 4) * 9.0, 2))
        Y.append(round(cy + (k // 9 - 3) * 9.0, 2))
    N = len(nodes)
    kk = math.sqrt(w * hg / max(N, 1)) * .55
    temp = w / 8
    for it in range(300):
        dx, dy = [0.0] * N, [0.0] * N
        for i in range(N):
            xi, yi = X[i], Y[i]
            for j in range(i + 1, N):
                ex, ey = xi - X[j], yi - Y[j]
                d2 = ex * ex + ey * ey or .01
                f = kk * kk / d2
                dx[i] += ex * f; dy[i] += ey * f
                dx[j] -= ex * f; dy[j] -= ey * f
        for a, b in edges:
            ex, ey = X[a] - X[b], Y[a] - Y[b]
            d = math.sqrt(ex * ex + ey * ey) or .01
            f = d / kk
            dx[a] -= ex * f; dy[a] -= ey * f
            dx[b] += ex * f; dy[b] += ey * f
        for i in range(N):  # pull to the centre keeps the leaves close to the body of the graph
            dx[i] += (w / 2 - X[i]) * .15
            dy[i] += (hg / 2 - Y[i]) * .15 * w / hg
            d = math.sqrt(dx[i] * dx[i] + dy[i] * dy[i]) or .01
            s = min(d, temp) / d
            X[i] = round(X[i] + dx[i] * s, 2)
            Y[i] = round(Y[i] + dy[i] * s, 2)
        temp = max(temp * .975, 1.0)
    x0, x1, y0, y1 = min(X), max(X), min(Y), max(Y)
    sx, sy = w / max(x1 - x0, 1), hg / max(y1 - y0, 1)
    pos = {n: (round((X[i] - x0) * sx, 1), round((Y[i] - y0) * sy, 1)) for n, i in idx.items()}
    for k, n in enumerate(iso):  # the strip of neurons with facts but no drawn link
        pos[n] = (round(14 + (k % 36) * (w - 28) / 35, 1), round(hg + 34 + 22 * (k // 36), 1))
    D["lm_isolated"] = iso
    D["lm_strip_y"] = hg + 14
    return pos


def _lm_desc(lang, D):
    t = T[lang]
    deg = D["degree"]
    names = "; ".join(f'{D["short"](n, lang)} ({t["facts"](D["E"][n]["nf"])}, {deg[n]})'
                      for n in sorted(D["lm_nodes"], key=lambda n: (-deg[n], n)))
    return (f'{t["lm_t"](len(D["lm_nodes"]), len(D["lm_edges"]))}. {t["lm_s"]} ' +
            ("Neurons (facts, links): " if lang == "en" else "Нейроны (факты, связи): ") + names + ".")


def link_map(lang: str, D: dict) -> str:
    t, cv = T[lang], Canvas(DESKTOP_W, THEME)
    W = DESKTOP_W
    y = header(cv, lang, t["lm_k"], t["lm_t"](len(D["lm_nodes"]), len(D["lm_edges"])), t["lm_s"]) + 10
    gx, gy, gw, gh = 60, y + 20, W - 120, 760
    pos = {n: (gx + x, gy + y_) for n, (x, y_) in D["lm_layout"].items()}
    for weak in (True, False):
        for (a, b), wk in zip(D["lm_edges"], D["lm_edge_weak"]):
            if wk != weak:
                continue
            (ax, ay), (bx, by) = pos[a], pos[b]
            if weak:
                cv.add(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{C["planned"]}" '
                       f'stroke-opacity=".4" stroke-width=".8" stroke-dasharray="3 2.5"/>')
            else:
                cv.add(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{C["accent2"]}" '
                       f'stroke-opacity=".5" stroke-width="1"/>')
    for n, (x, y_) in pos.items():
        e = D["E"][n]
        r = node_r(e["nf"], 1.6)
        if e.get("_glyph") in ("own", "doi", "patent"):
            pub_glyph(cv, e["_glyph"], x, y_, max(r, 4))
        else:
            neuron_glyph(cv, x, y_, r, bool(e.get("home")))
    if D["lm_isolated"]:
        cv.text(gx - 30, gy + D["lm_strip_y"] + 2, t["lm_iso"](len(D["lm_isolated"])), 13, fill=C["muted"], maxw=gw + 60)
    # labels: top neurons by degree on a background plate; a label never covers another label or leaves the canvas
    taken, shown = [], 0
    deg = D["degree"]
    for n in sorted((n for n in D["lm_nodes"] if n not in D["lm_isolated"]), key=lambda n: (-deg[n], n))[:60]:
        x, y_ = pos[n]
        r = node_r(D["E"][n]["nf"], 1.6)
        s = f'{D["short"](n, lang, 26)} · {D["E"][n]["nf"]}'
        w = text_w(s, 13, True)
        for bx, by in ((x + r + 5, y_ + 4), (x - r - 5 - w, y_ + 4), (x - w / 2, y_ - r - 6), (x - w / 2, y_ + r + 15)):
            box = (bx - 3, by - 12, bx + w + 3, by + 4)
            if bx < 12 or bx + w > W - 12 or box[3] > gy + D["lm_strip_y"] - 6:
                continue
            if any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in taken):
                continue
            taken.append(box)
            cv.add(f'<rect x="{box[0]:.1f}" y="{box[1]:.1f}" width="{box[2] - box[0]:.1f}" height="16" rx="3" '
                   f'fill="{C["bg"]}" fill-opacity=".82"/>')
            cv.text(bx, by, s, 13, weight=700)
            shown += 1
            break
        if shown >= 24:
            break
    y = gy + gh + 30
    y = legend_line(cv, lang, 28, y, W - 56)
    y = cv.para(28, y + 4, t["lm_more"](len(D["lm_nodes"]) - shown), 13, W - 56, 18, fill=C["muted"])
    y = footer(cv, lang, y + 6, t["src"])
    return cv.svg(y, t["lm_t"](len(D["lm_nodes"]), len(D["lm_edges"])), _lm_desc(lang, D))


def legend_line(cv: Canvas, lang: str, x: float, y: float, maxw: float) -> float:
    """Glyph + word for every mark of the map, flowing into as many lines as needed. Returns the next baseline."""
    g = T[lang]["glyph"]
    size = 13 if cv.w == DESKTOP_W else 12
    items = [("page", g["page"]), ("nopage", g["nopage"]), ("own", g["own"]), ("doi", g["doi"]),
             ("patent", g["patent"]), ("strong", g["strong"]), ("weak", g["weak"])]
    cx = x
    for k, label in items:
        w = 26 + text_w(label, size) + 18
        if cx + w > x + maxw and cx > x:
            cx, y = x, y + 22
        if k in ("page", "nopage"):
            neuron_glyph(cv, cx + 7, y - 4.5, 5.5, k == "page")
        elif k in ("own", "doi", "patent"):
            pub_glyph(cv, k, cx + 7, y - 4.5, 5)
        else:
            link_glyph(cv, k == "weak", cx, y - 4.5, 16)
        cv.text(cx + 24, y, label, size, fill=C["muted"], maxw=maxw)
        cx += w
    return y + 24


def link_map_mobile(lang: str, D: dict) -> str:
    t, cv = T[lang], Canvas(PHONE_W, THEME)
    pad, W = 20, PHONE_W
    y = header(cv, lang, t["lm_k"], t["lm_t"](len(D["lm_nodes"]), len(D["lm_edges"])), t["lm_s_m"]) + 14
    for c in D["clusters"]:
        cid = c["id"]
        mem = [n for n in D["lm_nodes"] if D["E"][n]["_cl"] == cid]
        s = sum(1 for (a, b), wk in zip(D["lm_edges"], D["lm_edge_weak"]) if not wk and cid in (D["E"][a]["_cl"], D["E"][b]["_cl"]))
        w_ = sum(1 for (a, b), wk in zip(D["lm_edges"], D["lm_edge_weak"]) if wk and cid in (D["E"][a]["_cl"], D["E"][b]["_cl"]))
        row = wrap(t["lm_row"](t["neurons"](len(mem)), s, w_), 12, W - 2 * pad - 40)
        hh = 40 + 17 * len(row)
        cv.add(f'<rect x="{pad}" y="{y:.1f}" width="{W - 2 * pad}" height="{hh}" rx="12" fill="{C["panel"]}" stroke="{C["border"]}"/>')
        neuron_glyph(cv, pad + 18, y + 20, 6, True)
        cv.text(pad + 32, y + 25, c["short_ru" if lang == "ru" else "short_en"], 14, weight=700, maxw=W - 2 * pad - 44)
        link_glyph(cv, False, pad + 12, y + 42, 12)
        for k, ln in enumerate(row):
            cv.text(pad + 32, y + 47 + 17 * k, ln, 12, fill=C["muted"], maxw=W - 2 * pad - 40)
        y += hh + 8
    y = legend_line(cv, lang, pad, y + 16, W - 2 * pad)
    y = footer(cv, lang, y + 2, t["src"])
    return cv.svg(y, t["lm_t"](len(D["lm_nodes"]), len(D["lm_edges"])), _lm_desc(lang, D))


# ------------------------------------------------------------------------------------------ evidence strip
def _ev_rows(lang, D):
    t = T[lang]
    rows = [(t["ev_all"], D["n_status"])]
    for tag, cnt in D["by_dir"]:
        rows.append((D["dir_label"](tag, lang), cnt))
    return rows


def _ev_counts(lang, cnt):
    t = T[lang]
    return " · ".join(f'{cnt[s]} {t["st"][s]}' for s in STATUSES)


def evidence(lang: str, D: dict, w: int) -> str:
    t, cv = T[lang], Canvas(w, THEME)
    pad = 28 if w == DESKTOP_W else 20
    fs = 13 if w == DESKTOP_W else 12
    y = header(cv, lang, t["ev_k"], t["ev_t"](D["n"]["facts"]), t["ev_s"]) + 14
    # key: glyph + long word for each status
    cx = pad
    for s in STATUSES:
        lab = t["st_long"][s]
        ww = 22 + text_w(lab, fs) + 20
        if cx + ww > w - pad and cx > pad:
            cx, y = pad, y + 22
        status_glyph(cv, s, cx + 6, y - 4.5, 5)
        lines = wrap(lab, fs, w - 2 * pad - 18)
        for k, ln in enumerate(lines):
            cv.text(cx + 18, y + 18 * k, ln, fs, fill=C["muted"], maxw=w - 2 * pad - 18)
        if len(lines) > 1:  # a wrapped key item takes its own rows
            cx, y = pad, y + 18 * (len(lines) - 1) + 22
            continue
        cx += ww
    y += 30
    LW = 250 if w == DESKTOP_W else 0
    bw = w - 2 * pad - LW
    for label, cnt in _ev_rows(lang, D):
        tot = sum(cnt[s] for s in STATUSES)
        if w == DESKTOP_W:
            lines = wrap(label, fs, LW - 16, True)
            for i, ln in enumerate(lines):
                cv.text(pad, y + 15 + i * 17, ln, fs, weight=700, maxw=LW - 16)
            bx, by = pad + LW, y
        else:
            for ln in wrap(label, fs, w - 2 * pad, True):
                cv.text(pad, y + 12, ln, fs, weight=700, maxw=w - 2 * pad)
                y += 17
            bx, by = pad, y
        cv.add(f'<rect x="{bx}" y="{by:.1f}" width="{bw}" height="20" rx="4" fill="{C["panel"]}" stroke="{C["border"]}"/>')
        x = bx
        for s in STATUSES:
            if not tot or not cnt[s]:
                continue
            sw = bw * cnt[s] / tot
            if s == "proven":
                cv.add(f'<rect x="{x:.1f}" y="{by:.1f}" width="{sw:.1f}" height="20" fill="{C["accent"]}"/>')
            elif s == "stated":
                cv.add(f'<rect x="{x + .8:.1f}" y="{by + .8:.1f}" width="{max(sw - 1.6, .4):.1f}" height="18.4" fill="{C["panel_hi"]}" '
                       f'stroke="{C["text"]}" stroke-width="1.4"/>')
            elif s == "open":
                cv.add(f'<rect x="{x + .8:.1f}" y="{by + .8:.1f}" width="{max(sw - 1.6, .4):.1f}" height="18.4" fill="url(#hatch)" '
                       f'stroke="{C["planned"]}" stroke-width="1.4" stroke-dasharray="3 2"/>')
            else:
                cv.add(f'<rect x="{x:.1f}" y="{by:.1f}" width="{sw:.1f}" height="20" fill="{C["blocked"]}"/>')
            x += sw
        cy = by + 38
        cx = bx
        for s in STATUSES:
            lab = f'{cnt[s]} {t["st"][s]}'
            ww = 16 + text_w(lab, fs) + 14
            if cx + ww > bx + bw and cx > bx:
                cx, cy = bx, cy + 19
            status_glyph(cv, s, cx + 5, cy - 4.5, 4.5)
            cv.text(cx + 14, cy, lab, fs, fill=C["muted"] if cnt[s] else C["planned"], maxw=bw)
            cx += ww
        y = max(cy, y + 17 * (len(wrap(label, fs, LW - 16, True)) if LW else 0)) + 16
    y = footer(cv, lang, y + 4, t["src"])
    desc = (f'{t["ev_t"](D["n"]["facts"])}. {t["ev_s"]} ' +
            "; ".join(f'{lab}: {_ev_counts(lang, cnt)}' for lab, cnt in _ev_rows(lang, D)) + ".")
    return cv.svg(y, t["ev_t"](D["n"]["facts"]), desc)


# ------------------------------------------------------------------------------------------ driver
def build(D: dict) -> dict[str, str]:
    """{file name: svg} for docs/assets/visuals/."""
    out = {}
    for lang in ("en", "ru"):
        out[f"hero-banner.{lang}.svg"] = hero(lang, D)
        out[f"hero-banner-mobile.{lang}.svg"] = hero_mobile(lang, D)
        out[f"memory-overview.{lang}.svg"] = overview(lang, D)
        out[f"memory-overview-mobile.{lang}.svg"] = overview_mobile(lang, D)
        out[f"link-map.{lang}.svg"] = link_map(lang, D)
        out[f"link-map-mobile.{lang}.svg"] = link_map_mobile(lang, D)
        out[f"evidence-strip.{lang}.svg"] = evidence(lang, D, DESKTOP_W)
        out[f"evidence-strip-mobile.{lang}.svg"] = evidence(lang, D, PHONE_W)
    return out


DESCS = {"hero-banner": hero_desc, "memory-overview": _ov_desc, "link-map": _lm_desc}


def desc(name: str, lang: str, D: dict) -> str:
    """The figure's <desc>, repeated under it on the page as "Figure description"."""
    if name == "evidence-strip":
        t = T[lang]
        return (f'{t["ev_t"](D["n"]["facts"])}. {t["ev_s"]} ' +
                "; ".join(f'{lab}: {_ev_counts(lang, cnt)}' for lab, cnt in _ev_rows(lang, D)) + ".")
    return DESCS[name](lang, D)


__all__ = ["build", "desc", "layout", "T", "STATUSES", "LayoutError"]
