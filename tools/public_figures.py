#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""public_figures — the SVG figures of the public ASRP memory map (EN + RU, desktop 1000 + phone 380).

Called by tools/build_public.py with the public data D (built from brain/, pages/ front matter, decisions/ only).
Every number drawn is counted from D; every position is computed (no randomness that is not seeded, no hand placing).
Text goes through svg_engine.Canvas, which aborts the build on overflow, text below the floor (14 desktop / 12 phone)
or a word that would have to break. Glyphs (brief §3): status is always a shape AND a word.

  hero-banner      neural field (clusters of neurons on panel islands, synapses, status rings) + title and chips
  memory-overview  curated links between kinds of neuron (desktop: bands; phone: matrix)
  link-map         static overview of the public graph (desktop: seeded force layout; phone: list of clusters)
  evidence-strip   facts by status per direction tag, 100 % stacked bars with every count printed
"""
from __future__ import annotations

import math
import re
from pathlib import Path
from collections import Counter

from svg_engine import (C, DESKTOP_W, PHONE_W, Canvas, LayoutError, THEME, est, footer, header, plural_ru, text_w,
                        wrap)

STATUSES = ["proven", "stated", "open", "refuted"]
GOLDEN = math.pi * (3 - math.sqrt(5))


T = {
    "en": {
        "title": "ASRP memory map",
        "kicker": "ADVANCED SCIENTIFIC RESEARCH PROJECTS · ASRP",
        "sub": "Who ASRP is, what it did and where each fact comes from",
        "corner": "ASRP",
        "st": {"proven": "documented", "stated": "stated", "open": "open", "refuted": "refuted"},
        "st_long": {"proven": "documented — a document says so (path:line)", "stated": "stated — someone says so",
                    "open": "open — not settled", "refuted": "refuted — a document contradicts it"},
        "links": lambda n: f"{n} curated {'link' if n == 1 else 'links'}",
        "hyp": lambda n: f"{n} {'hypothesis' if n == 1 else 'hypotheses'}",
        "asof": lambda d: f"As of {d}",
        "links_u": lambda n: f"{n} {'link' if n == 1 else 'links'}",
        "neurons": lambda n: f"{n} {'neuron' if n == 1 else 'neurons'}",
        "facts": lambda n: f"{n} {'fact' if n == 1 else 'facts'}",
        "note": ("Disc = neuron with a story page, ring = without; area grows with its public facts. "
                 "Ring = its facts by status: solid cyan documented (a document says so, not that the claim is true), "
                 "white dots stated, grey dashes open, red dash-dot refuted. Dashed grey line = hypothesis."),
        "drawn": ("Each dot is one neuron (a thing the memory knows), grouped by kind on an island; violet lines are "
                  "curated links, grey dashed lines are hypotheses (the lines show density; each link is on the link map); "
                  "the ring around a neuron with a story page shows its facts by status, in proportion, each status with "
                  "its own line pattern"),
        "src": "Source: brain/ (public tree) · tools/build_public.py",
        "ov_k": "LINKS BETWEEN KINDS",
        "ov_t": lambda n, k: f"{n} curated links between {k} kinds of neuron",
        "ov_s": ("Band width = number of curated links (brain/links/strong.yaml) from one kind to another; a link to a "
                 "fact counts for the fact's neuron. Kinds with no link are shown, not hidden. Hypotheses are not "
                 "counted here."),
        "ov_s_m": ("Number = curated links from the row kind to the column kind (brain/links/strong.yaml); lighter = "
                   "more. Hypotheses are not counted here."),
        "ov_from": "FROM", "ov_to": "TO", "ov_rc": "row from · col. to", "ov_hyp": lambda n: f"{n} hypotheses (weak links) are drawn on the link map, not here.",
        "ov_thin": "A thin band carries its count at the end where it arrives, named by where it comes from (\"Company → 3\").",
        "lm_k": "LINK MAP",
        "lm_t": lambda n, s, w: f"{n} neurons with public facts · {s} curated links · {w} hypotheses among them",
        "lm_s": ("Seeded force layout of the public graph: neurons with at least one public fact. Violet = curated "
                 "link, grey dashed = hypothesis. Node area grows with public facts; position is layout only, distance "
                 "means nothing. Label = name · public facts; the best-linked neurons are labelled."),
        "lm_iso": lambda n, k: (f"Outside the main graph: {n} neurons with facts" +
                                (f" ({k} of them in a small separate group, drawn side by side)" if k else "")),
        "lm_scope": lambda e, s, S, z: (f"Only neurons with at least one public fact are drawn; {z} neurons have none "
                                        f"(for example the patent applications) and are left out. So {s} of the {S} "
                                        f"curated links in memory-overview are drawn here ({e} links in all with "
                                        f"hypotheses). Each link is counted once, at the kind it starts from."),
        "lm_more": lambda n: f"{n} more neurons are drawn without a label; every neuron is named in the figure description.",
        "lm_s_m": "The phone version lists the link map by kind of neuron. Full graph: docs/graph/.",
        "lm_row": lambda n, N, s, S, w: f"{n} of {N} neurons drawn · curated links: {s} drawn of {S} · hypotheses: {w}",
        "ev_k": "FACT STATUS",
        "ev_t": lambda n: f"{n} public facts by status, per direction and tag",
        "ev_s": ("documented = a document says so (path:line); it is not a verdict that the claim is true. stated = "
                 "someone says so. Bars are 100 % of each row; every count is printed."),
        "ev_dirs": "Direction neurons (facts of the neurons tagged with the direction)",
        "ev_tags": "Other direction tags (no direction neuron of their own)",
        "ev_all": "All facts", "ev_none": "no direction tag", "ev_tag": lambda t: f"tag: {t}",
        "glyph": {"own": "ASRP's own imprint", "doi": "journal DOI", "patent": "application — not granted", "preprint": "preprint",
                  "page": "neuron with a story page", "nopage": "neuron without a page",
                  "strong": "curated link", "weak": "hypothesis"},
    },
    "ru": {
        "title": "Карта памяти ASRP",
        "kicker": "ПЕРСПЕКТИВНЫЕ НАУЧНО-ИССЛЕДОВАТЕЛЬСКИЕ РАЗРАБОТКИ",
        "sub": "Кто такой ASRP, что он сделал и откуда каждый факт",
        "corner": "ПНИР",
        "st": {"proven": "задокументировано", "stated": "заявлено", "open": "открыто", "refuted": "опровергнуто"},
        "st_long": {"proven": "задокументировано — так написано в документе (путь:строка)", "stated": "заявлено — так кто-то говорит",
                    "open": "открыто — не решено", "refuted": "опровергнуто — документ противоречит"},
        "links": lambda n: f"{n} {plural_ru(n, 'курируемая связь', 'курируемые связи', 'курируемых связей')}",
        "hyp": lambda n: f"{n} {plural_ru(n, 'гипотеза', 'гипотезы', 'гипотез')}",
        "asof": lambda d: f"Данные на {d}",
        "links_u": lambda n: f"{n} {plural_ru(n, 'связь', 'связи', 'связей')}",
        "neurons": lambda n: f"{n} {plural_ru(n, 'нейрон', 'нейрона', 'нейронов')}",
        "facts": lambda n: f"{n} {plural_ru(n, 'факт', 'факта', 'фактов')}",
        "note": ("Диск — нейрон со страницей, кольцо — без неё; площадь растёт с числом публичных фактов. "
                 "Кольцо — факты по статусам: сплошное голубое — задокументировано (так написано в документе, а не «это правда»), "
                 "белые точки — заявлено, серые штрихи — открыто, красный штрих-пунктир — опровергнуто. Серый пунктир-линия — гипотеза."),
        "drawn": ("Каждая точка — один нейрон (то, о чём знает память), нейроны сгруппированы по видам на островах; "
                  "фиолетовые линии — курируемые связи, серый пунктир — гипотезы (линии показывают плотность; каждая связь — "
                  "на карте связей); кольцо вокруг нейрона со страницей показывает его факты по статусам, пропорционально, "
                  "у каждого статуса свой рисунок линии"),
        "src": "Источник: brain/ (публичное дерево) · tools/build_public.py",
        "ov_k": "СВЯЗИ МЕЖДУ ВИДАМИ",
        "ov_t": lambda n, k: f"{n} {plural_ru(n, 'курируемая связь', 'курируемые связи', 'курируемых связей')} между {k} {plural_ru(k, 'видом', 'видами', 'видами')} нейронов",
        "ov_s": ("Ширина ленты = число курируемых связей (brain/links/strong.yaml) от одного вида к другому; связь с "
                 "фактом считается за нейрон этого факта. Виды без связей показаны, а не скрыты. Гипотезы здесь не "
                 "считаются."),
        "ov_s_m": ("Число = курируемые связи от вида строки к виду столбца (brain/links/strong.yaml); светлее — "
                   "больше. Гипотезы здесь не считаются."),
        "ov_from": "ОТКУДА", "ov_to": "КУДА", "ov_rc": "строка откуда",
        "ov_hyp": lambda n: f"Гипотезы (слабые связи, {n}) нарисованы на карте связей, а не здесь.",
        "ov_thin": "У тонкой ленты число стоит у конца, куда она приходит, с именем вида, откуда она идёт («Компания → 3»).",
        "lm_k": "КАРТА СВЯЗЕЙ",
        "lm_t": lambda n, s, w: f"{n} {plural_ru(n, 'нейрон', 'нейрона', 'нейронов')} с публичными фактами · курируемых связей: {s} · гипотез: {w}",
        "lm_s": ("Силовая раскладка публичного графа с фиксированным зерном: нейроны, у которых есть хотя бы один "
                 "публичный факт. Фиолетовая линия — курируемая связь, серый пунктир — гипотеза. Площадь узла растёт "
                 "с числом публичных фактов; положение — только раскладка, расстояние ничего не значит. Подпись — имя · "
                 "публичных фактов; подписаны самые связанные нейроны."),
        "lm_iso": lambda n, k: (f"Вне основного графа: {n} {plural_ru(n, 'нейрон', 'нейрона', 'нейронов')} с фактами" +
                                (f" ({k} из них — отдельная маленькая группа, нарисованы рядом)" if k else "")),
        "lm_scope": lambda e, s, S, z: (f"Нарисованы только нейроны, у которых есть хотя бы один публичный факт; у {z} "
                                        f"нейронов фактов нет (например, у патентных заявок), их здесь нет. Поэтому из {S} "
                                        f"курируемых связей memory-overview здесь нарисовано {s} (всего {e} связей вместе "
                                        f"с гипотезами). Каждая связь считается один раз — у вида, откуда она идёт."),
        "lm_more": lambda n: f"Ещё {n} {plural_ru(n, 'нейрон нарисован', 'нейрона нарисованы', 'нейронов нарисованы')} без подписи; все нейроны названы в описании рисунка.",
        "lm_s_m": "Телефонная версия — карта связей списком по видам нейронов. Полный граф: docs/graph/.",
        "lm_row": lambda n, N, s, S, w: f"нарисовано нейронов: {n} из {N} · курируемых связей: {s} из {S} · гипотез: {w}",
        "ev_k": "СТАТУС ФАКТА",
        "ev_t": lambda n: f"{n} {plural_ru(n, 'публичный факт', 'публичных факта', 'публичных фактов')} по статусам, направлениям и меткам",
        "ev_s": ("задокументировано = так написано в документе (путь:строка); это не вердикт, что утверждение верно. "
                 "заявлено = так кто-то говорит. Каждая полоса — 100 % своей строки; все числа подписаны."),
        "ev_dirs": "Нейроны-направления (факты нейронов с меткой направления)",
        "ev_tags": "Другие метки направлений (без своего нейрона-направления)",
        "ev_all": "Все факты", "ev_none": "без метки направления", "ev_tag": lambda t: f"метка: {t}",
        "glyph": {"own": "собственный импринт ASRP", "doi": "DOI журнала", "patent": "заявка — патент не выдан", "preprint": "препринт",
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
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{C["accent"]}" '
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
    elif kind == "preprint":  # hollow circle: an article, not peer-reviewed (hub glyph)
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - .6:.1f}" fill="{C["bg"]}" stroke="{C["text"]}" stroke-width="1.6"/>')
    else:
        cv.add(f'<path d="M{x:.1f} {y - r * 1.2:.1f}L{x + r * 1.15:.1f} {y + r * 0.9:.1f}'
               f'L{x - r * 1.15:.1f} {y + r * 0.9:.1f}Z" fill="{C["accent2"]}"/>')


def link_glyph(cv: Canvas, weak: bool, x: float, y: float, w: float = 18) -> None:
    if weak:
        cv.add(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + w:.1f}" y2="{y:.1f}" stroke="{C["planned"]}" stroke-width="2" '
               f'stroke-dasharray="4 3"/>')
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
    sw = 3.6  # >= 3 px at the 846 px column
    style = {"proven": f'stroke="{C["accent"]}" stroke-width="{sw}"',
             "stated": f'stroke="{C["text"]}" stroke-width="{sw}" stroke-dasharray="0.1 2.6" stroke-linecap="round"',
             "open": f'stroke="{C["planned"]}" stroke-width="{sw}" stroke-dasharray="3 2"',
             "refuted": f'stroke="{C["blocked"]}" stroke-width="{sw}" stroke-dasharray="4 1.5 1 1.5"'}
    cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="{C["bg"]}" stroke-width="{sw + 2}"/>')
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
    items = [("proven", f'{n["proven"]} {t["st"]["proven"]}', C["accent"]),
             ("stated", f'{n["stated"]} {t["st"]["stated"]}', C["text"]),
             ("open", f'{n["open"]} {t["st"]["open"]}', C["planned"]),
             ("refuted", f'{n["refuted"]} {t["st"]["refuted"]}', C["blocked"]),
             ("strong", t["links"](n["strong"]), C["accent2"]),
             ("weak", t["hyp"](n["weak"]), C["planned"])]
    na = len(D["patents"])  # the one source (build_public: kind patent-application)
    if na:
        items.append(("patent", (f"{na} application{'' if na == 1 else 's'} in this map, not granted" if lang == "en"
                                 else f"заявок в карте: {na}, не выданы"), C["accent2"]))
    x = x0
    for k, label, col in items:
        wc = est(label, 14, True) * 1.06 + 44
        if x > x0 and (x + wc > maxx or one_per_row):
            x, y = x0, y + 40
        cv.add(f'<rect x="{x:.0f}" y="{y:.0f}" width="{wc:.0f}" height="30" rx="15" fill="{C["bg"]}" '
               f'stroke="{col}" stroke-opacity=".65" stroke-width="1.4"/>')
        gx, gy = x + 17, y + 15
        if k in STATUSES:  # a sample of the status ring, so the chips are the key of the rings
            status_ring(cv, gx, gy, 6.5, Counter({k: 1}))
        elif k == "patent":
            pub_glyph(cv, "patent", gx, gy + 1, 6)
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
    pos, labels, panels, y, bottom = {}, [], [], y0, y0
    isl, cl_of = {}, {}
    fs = 14 if cv.w == DESKTOP_W else 12
    for i0 in range(0, len(packs), cols):
        row = packs[i0:i0 + cols]
        rmax = max(R for _, _, R in row)
        cy = y + rmax
        off = (cols - len(row)) * slot / 2
        for j, (cl, pk, R) in enumerate(row):
            cx = x0 + off + slot * (j + .5)
            panels.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" fill="{C["panel"]}" fill-opacity=".72" '
                          f'stroke="{C["border"]}" stroke-width="1"/>')
            isl[cl["id"]] = (cx, cy, R)
            for nid, (dx, dy, r) in pk.items():
                pos[nid] = (cx + dx, cy + dy, r)
                cl_of[nid] = cl["id"]
            ty = cy + rmax + 18
            name = cl["short_ru" if lang == "ru" else "short_en"]
            for ln in wrap(name, fs, slot - 8, True):
                labels.append((cx, ty, ln, 700, C["text"], slot - 8))
                ty += fs + 3
            labels.append((cx, ty, t["neurons"](len(pk)), 400, C["muted"], slot - 8))
            bottom = max(bottom, ty + 6)
        y = bottom + 16
    # synapses first, then the islands over them, then the neurons: links never run over a neuron.
    # Links inside an island are drawn one by one; links between islands are one bundle per island pair and kind,
    # its width growing with the count, which is printed on it.
    bund = Counter()
    for weak, links in ((True, D["weak_e"]), (False, D["strong_e"])):
        for a, b in links:
            if a in pos and b in pos and a != b and cl_of[a] != cl_of[b]:
                bund[tuple(sorted((cl_of[a], cl_of[b]))) + (weak,)] += 1
    blabels = []
    for (ca, cb, weak), k_ in sorted(bund.items(), key=lambda kv: (not kv[0][2], kv[0])):
        (ax, ay, _), (bx, by, _) = isl[ca], isl[cb]
        off = 5 if weak else -5  # curated and hypotheses side by side
        dx, dy = bx - ax, by - ay
        L_ = math.hypot(dx, dy) or 1
        ox, oy = -dy / L_ * off, dx / L_ * off
        sw = round(min(1 + .12 * k_, 6), 2)
        st = (f'stroke="{C["planned"]}" stroke-opacity=".75" stroke-dasharray="5 3.5"' if weak else
              f'stroke="{C["accent2"]}" stroke-opacity=".8"')
        cv.add(f'<line x1="{ax + ox:.1f}" y1="{ay + oy:.1f}" x2="{bx + ox:.1f}" y2="{by + oy:.1f}" {st} stroke-width="{sw}"/>')
        if not weak and k_ >= 3:
            blabels.append(((ax + bx) / 2 + ox, (ay + by) / 2 + oy, str(k_)))
    for weak, links in ((True, D["weak_e"]), (False, D["strong_e"])):
        for a, b in links:
            if a in pos and b in pos and a != b and cl_of[a] == cl_of[b]:
                (ax, ay, _), (bx, by, _) = pos[a], pos[b]
                if weak:
                    cv.add(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{C["planned"]}" '
                           f'stroke-opacity=".6" stroke-width=".7" stroke-dasharray="4 3"/>')
                else:
                    cv.add(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{C["accent2"]}" '
                           f'stroke-opacity=".65" stroke-width=".9"/>')
    for pnl in panels:
        cv.add(pnl)
    for nid, (x, y_, r) in pos.items():
        e = D["E"][nid]
        if e.get("_glyph"):
            pub_glyph(cv, e["_glyph"], x, y_, max(r, 2.6))
        else:
            neuron_glyph(cv, x, y_, r, bool(e.get("home")))
    for nid, (x, y_, r) in pos.items():  # status rings last, on a dark halo, so no neighbour covers them
        e = D["E"][nid]
        if e.get("home") and e["nf"]:
            status_ring(cv, x, y_, r + 3.4, D["cnt"][nid])
    taken_b = []
    for x, y_, s in blabels:  # bundle counts: on a plate, between the islands
        lw = text_w(s, fs, True)
        if any(math.hypot(x - cx_, y_ - cy_) < R_ + lw for cx_, cy_, R_ in isl.values()):
            continue  # the midpoint falls on an island: the count is in the figure description
        box = (x - lw / 2 - 9, y_ - fs / 2 - 8, x + lw / 2 + 9, y_ + fs / 2 + 8)
        occ = [(lx - text_w(ls, fs, lwt >= 600) / 2 - 4, ly - fs - 2, lx + text_w(ls, fs, lwt >= 600) / 2 + 4, ly + 6)
               for lx, ly, ls, lwt, _, _ in labels] + taken_b
        if any(box[0] < o[2] and o[0] < box[2] and box[1] < o[3] and o[1] < box[3] for o in occ):
            continue  # would cover a label or another count: the count is in the figure description
        taken_b.append(box)
        cv.add(f'<rect x="{x - lw / 2 - 5:.1f}" y="{y_ - fs / 2 - 4:.1f}" width="{lw + 10:.1f}" height="{fs + 8}" rx="6" '
               f'fill="{C["bg"]}" stroke="{C["accent2"]}" stroke-opacity=".8"/>')
        cv.text(x, y_ + fs * .36, s, fs, weight=700, fill=C["text"], anchor="middle")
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
            f'{t["links"](n["strong"])}; {t["hyp"](n["weak"])}. ' + "; ".join(parts) + f'. {t["drawn"]}. {t["note"]} '
            f'{t["asof"](D["as_of"])}.')


def _title_lines(s: str, size: float, maxw: float) -> list[str]:
    """Balanced title wrap: the break that makes the two lines most even (no orphan word)."""
    if text_w(s, size, True) <= maxw:
        return [s]
    w = s.split(" ")
    best = min(((abs(text_w(" ".join(w[:i]), size, True) - text_w(" ".join(w[i:]), size, True)), i)
                for i in range(1, len(w))))
    return [" ".join(w[:best[1]]), " ".join(w[best[1]:])]


def _kicker(cv: Canvas, lang: str, x: float, y: float, maxw: float) -> float:
    """The family kicker, wrapped as the hub does (14 u, letter-spacing 1.5). Returns the next baseline."""
    kw = lambda line: text_w(line, 14, True) + 1.5 * len(line)
    lines, cur = [], ""
    for w in T[lang]["kicker"].replace(" · ", "\u00a7·\u00a7").split(" "):
        cand = f"{cur} {w}".strip()
        if cur and kw(cand.replace("\u00a7", " ")) > maxw:
            lines.append(cur)
            cand = w
        cur = cand
    lines.append(cur)
    for ln in lines:
        cv.text(x, y, ln.replace("\u00a7", " "), 14, weight=700, fill=C["accent2"], spacing=1.5, maxw=maxw + 40)
        y += 20
    return y


def _title_size(s: str, maxw: float, top: float) -> float:
    size = top
    while size > 30 and text_w(s, size, True) > maxw:
        size -= 1
    return size


def _fit_field(lang: str, D: dict, x0: float, y0: float, width: float, cols: int, bottom: float, kmax: float) -> float:
    """Largest k (step .05) whose field ends above `bottom`; dry runs on a scratch canvas."""
    k = kmax
    while k > .6:
        if field(Canvas(DESKTOP_W if width > 400 else PHONE_W, THEME), lang, D, x0, y0, width, cols, k) <= bottom:
            return k
        k = round(k - .05, 2)
    return k


def hero(lang: str, D: dict) -> str:
    t = T[lang]
    cv = Canvas(DESKTOP_W, THEME)
    W, x0 = DESKTOP_W, 588
    cv.text(W - 28, 40, t["corner"], 15, weight=700, fill=C["accent"], anchor="end")
    y = _kicker(cv, lang, x0, 64, W - x0 - 90)
    ts = _title_size(t["title"], W - x0 - 28, 46)
    cv.text(x0, y + ts * .9, t["title"], ts, weight=700, maxw=W - x0 - 28)
    y = cv.para(x0, y + ts * .9 + 30, t["sub"], 16, W - x0 - 28, 21, fill=C["muted"])
    y = chips(cv, lang, D, x0, y + 2, W - 24)
    y = cv.para(x0, y + 26, t["asof"](D["as_of"]), 14, W - x0 - 28, 20, weight=700, fill=C["implemented"])
    h = max(352, y + 18)
    k = _fit_field(lang, D, 30, 30, 540 - 30, 4, h - 14, 1.5)
    fb = field(cv, lang, D, 30, 30, 540 - 30, 4, k)
    return cv.svg(max(h, fb + 14), t["title"], hero_desc(lang, D))


def hero_mobile(lang: str, D: dict) -> str:
    t = T[lang]
    cv = Canvas(PHONE_W, THEME)
    W, pad = PHONE_W, 20
    cv.text(W - pad, 36, t["corner"], 15, weight=700, fill=C["accent"], anchor="end")
    y = _kicker(cv, lang, pad, 36, W - 2 * pad - 60)
    for ln in _title_lines(t["title"], 34, W - 2 * pad):
        cv.text(pad, y + 34, ln, 34, weight=700, maxw=W - 2 * pad)
        y += 42
    y = cv.para(pad, y + 22, t["sub"], 14, W - 2 * pad, 19, fill=C["muted"])
    y = field(cv, lang, D, pad, y + 6, W - 2 * pad, 2, 1.1)
    y = chips(cv, lang, D, pad, y + 4, W - pad, one_per_row=True)
    y = cv.para(pad, y + 26, t["asof"](D["as_of"]), 14, W - 2 * pad, 19, weight=700, fill=C["implemented"])
    return cv.svg(y + 14, t["title"], hero_desc(lang, D))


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
    cv.text(LX + BW, y, t["ov_from"], 14, weight=700, fill=C["muted"], anchor="end")
    cv.text(RX, y, t["ov_to"], 14, weight=700, fill=C["muted"])
    y += 14
    ly, ry, lpos, rpos = y, y, {}, {}
    # thin bands (< 15 units) carry a label at their target: each target block is at least as tall as its label stack
    n_thin = Counter(b["id"] for a in cls for b in cls if M[a["id"]][b["id"]] and M[a["id"]][b["id"]] * sc < 15)
    btop, bbot = {}, {}
    for c in cls:
        h = out[c["id"]] * sc if out[c["id"]] else minh
        lpos[c["id"]] = [ly, ly]
        cv.add(f'<rect x="{LX}" y="{ly:.1f}" width="{BW}" height="{h:.1f}" rx="2" fill="{C["accent"]}" '
               f'fill-opacity="{".9" if out[c["id"]] else ".25"}"/>')
        cv.text(LX - 10, ly + min(h, 40) / 2 + 5, f'{nm(c)} · {t["links_u"](out[c["id"]])}', 14, weight=700, anchor="end",
                maxw=LX - 10 - 28)
        ly += h + gap
        h2 = inn[c["id"]] * sc if inn[c["id"]] else minh
        rpos[c["id"]] = [ry, ry]
        btop[c["id"]] = ry
        cv.add(f'<rect x="{RX}" y="{ry:.1f}" width="{BW}" height="{h2:.1f}" rx="2" fill="{C["accent"]}" '
               f'fill-opacity="{".9" if inn[c["id"]] else ".25"}"/>')
        cv.text(RX + BW + 10, ry + min(h2, 40) / 2 + 5, f'{nm(c)} · {t["links_u"](inn[c["id"]])}', 14, weight=700,
                maxw=DESKTOP_W - 28 - (RX + BW + 10))
        bbot[c["id"]] = ry + max(h2, n_thin[c["id"]] * 16 + 8)
        ry = bbot[c["id"]] + gap
    labels, ends = [], []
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
                   f'stroke="{C["accent2"]}" stroke-opacity=".62" stroke-width=".8"/>')
            if h >= 15:
                labels.append((x0 + 6, y0 + h / 2 + 4.5, str(v)))
            else:  # thin band: its count at the band's end, stacked so counts never overlap
                ends.append([y1 + h / 2 + 4.5, f"{nm(a)} → {v}", y1 + h / 2, cls.index(b)])
    for x, yy, s in labels:
        cv.add(f'<rect x="{x - 2:.1f}" y="{yy - 12:.1f}" width="{text_w(s, 14, True) + 4:.1f}" height="16" rx="3" '
               f'fill="{C["bg"]}" fill-opacity=".8"/>')
        cv.text(x, yy, s, 14, weight=700, fill=C["text"])
    # stacked per destination block (all thin bands into one kind sit together), blocks in order, 8 units apart
    ends.sort(key=lambda e: (e[3], e[0]))
    prev, last_b = -1e9, None
    for e in ends:  # clamped inside its target block: never next to another target's bar
        cid = cls[e[3]]["id"]
        if e[3] != last_b:  # first label of a block: as near its band as the block's stack allows
            e[0] = max(btop[cid] + 12, min(e[0], bbot[cid] - (n_thin[cid] - 1) * 16 - 2))
        else:
            e[0] = prev + 16
        prev, last_b = e[0], e[3]
    for yy, s, yb, _ in ends:
        tw = text_w(s, 14, True)
        xr = RX - 34
        if abs(yy - 4.5 - yb) > 2:
            cv.add(f'<line x1="{xr + 2:.1f}" y1="{yy - 4.5:.1f}" x2="{RX:.1f}" y2="{yb:.1f}" stroke="{C["muted"]}" stroke-width=".8"/>')
        cv.add(f'<rect x="{xr - tw - 2:.1f}" y="{yy - 12:.1f}" width="{tw + 4:.1f}" height="16" rx="3" '
               f'fill="{C["bg"]}" fill-opacity=".85"/>')
        cv.text(xr, yy, s, 14, weight=700, fill=C["text"], anchor="end")
    y = max(ly, ry, max((e[0] + 6 for e in ends), default=0)) + 10
    y = cv.para(28, y + 8, t["ov_hyp"](D["n"]["weak"]) + " " + t["ov_thin"], 14, DESKTOP_W - 56, 20, fill=C["muted"])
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
    cv.text(pad, y, t["ov_rc"], 12, weight=700, fill=C["muted"], maxw=lw - 4)
    for j, b in enumerate(cls):
        cv.text(pad + lw + cw * (j + .5), y, str(j + 1), 12, weight=700, fill=C["muted"], anchor="middle")
    y += 8
    for i, a in enumerate(cls):
        lab = wrap(f'{i + 1} {nm(a)}', 12, lw - 6, True)
        rh = 26 if len(lab) == 1 else 40
        for j, b in enumerate(cls):
            v = M[a["id"]][b["id"]]
            x = pad + lw + cw * j
            op = .12 + .48 * math.sqrt(v / vmax) if v else 0  # sqrt scale, capped at .60 so the number keeps >= 3:1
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
LM_X, LM_W, LM_H = 44, DESKTOP_W - 88, 760  # the link-map field spans the canvas (28 margin + 16 for node radius)


def layout(D: dict, w: float, h: float) -> dict:
    """Fruchterman–Reingold with a fixed start (grid per cluster, no randomness) and only + - * / sqrt, so two runs
    and two machines give the same numbers. Positions are rounded every step. Neurons with no link among the drawn
    ones are not pushed to the rim: they sit in a strip under the graph (`D["lm_isolated"]`)."""
    adj = {}
    for a, b in D["lm_edges"]:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    comps, seen = [], set()
    for n in D["lm_nodes"]:  # connected components, in sorted node order (deterministic)
        if n in seen or n not in adj:
            continue
        st, comp = [n], []
        seen.add(n)
        while st:
            x = st.pop()
            comp.append(x)
            for y_ in sorted(adj[x]):
                if y_ not in seen:
                    seen.add(y_)
                    st.append(y_)
        comps.append(sorted(comp))
    comps.sort(key=lambda c: (-len(c), c[0]))
    main = set(comps[0]) if comps else set()
    nodes = [n for n in D["lm_nodes"] if n in main]
    # the strip: small components first (kept side by side, so their links stay short), then neurons with no link
    iso = [n for c in comps[1:] for n in c] + [n for n in D["lm_nodes"] if n not in adj]
    per_row = int((w - 28) // 26) + 1
    hg = h - (26 + 24 * math.ceil(len(iso) / per_row) if iso else 0)
    idx = {n: i for i, n in enumerate(nodes)}
    edges = [(idx[a], idx[b]) for a, b in D["lm_edges"] if a in idx and b in idx]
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
    for k, n in enumerate(iso):  # the strip under the main graph
        pos[n] = (round(14 + (k % per_row) * 26, 1), round(hg + 38 + 24 * (k // per_row), 1))
    D["lm_isolated"] = iso
    D["lm_small"] = sum(len(c) for c in comps[1:])
    D["lm_strip_y"] = hg + 16
    return pos


def _lm_title(lang, D):
    s = sum(1 for wk in D["lm_edge_weak"] if not wk)
    return T[lang]["lm_t"](len(D["lm_nodes"]), s, len(D["lm_edges"]) - s)


def _lm_desc(lang, D):
    t = T[lang]
    deg = D["degree"]
    lk = (lambda k: f"{k} {'link' if k == 1 else 'links'}") if lang == "en" else \
        (lambda k: f"{k} {plural_ru(k, 'связь', 'связи', 'связей')}")
    names = "; ".join(f'{D["short"](n, lang)} ({t["facts"](D["E"][n]["nf"])}, {lk(deg[n])})'
                      for n in sorted(D["lm_nodes"], key=lambda n: (-deg[n], n)))
    return (f'{_lm_title(lang, D)}. {t["lm_s"]} ' +
            ("Neurons (public facts, links): " if lang == "en" else "Нейроны (публичные факты, связи): ") + names + ".")


def link_map(lang: str, D: dict) -> str:
    t, cv = T[lang], Canvas(DESKTOP_W, THEME)
    W = DESKTOP_W
    y = header(cv, lang, t["lm_k"], _lm_title(lang, D), t["lm_s"] + " " + t["asof"](D["as_of"]) + ".") + 10
    gx, gy, gw, gh = LM_X, y + 20, LM_W, LM_H
    pos = {n: (gx + x, gy + y_) for n, (x, y_) in D["lm_layout"].items()}
    for weak in (True, False):
        for (a, b), wk in zip(D["lm_edges"], D["lm_edge_weak"]):
            if wk != weak:
                continue
            (ax, ay), (bx, by) = pos[a], pos[b]
            if weak:
                cv.add(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{C["planned"]}" '
                       f'stroke-opacity=".72" stroke-width=".9" stroke-dasharray="4 3"/>')
            else:
                cv.add(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{C["accent2"]}" '
                       f'stroke-opacity=".78" stroke-width="1.3"/>')
    used = set()
    for n, (x, y_) in pos.items():
        e = D["E"][n]
        r = node_r(e["nf"], 1.6)
        if e.get("_glyph"):
            pub_glyph(cv, e["_glyph"], x, y_, max(r, 4))
            used.add(e["_glyph"])
        else:
            neuron_glyph(cv, x, y_, r, bool(e.get("home")))
            used.add("page" if e.get("home") else "nopage")
    used |= {"weak" if wk else "strong" for wk in D["lm_edge_weak"]}
    if D["lm_isolated"]:
        cv.text(gx - 14, gy + D["lm_strip_y"] + 2, t["lm_iso"](len(D["lm_isolated"]), D["lm_small"]), 14,
                fill=C["muted"], maxw=gw + 28)
    # labels: top neurons by degree on a plate. A plate covers no other label and no neuron; a label set off from
    # its neuron gets a leader line.
    rad = {n: (max(node_r(D["E"][n]["nf"], 1.6), 4) * 1.3 if D["E"][n].get("_glyph") else node_r(D["E"][n]["nf"], 1.6))
           for n in pos}

    def hit(box, m):
        return any(m2 != m and box[0] - rad[m2] - 1.5 < px < box[2] + rad[m2] + 1.5
                   and box[1] - rad[m2] - 1.5 < py < box[3] + rad[m2] + 1.5 for m2, (px, py) in pos.items())
    taken, shown, deg, lead, plates = [], 0, D["degree"], [], []
    for n in sorted((n for n in D["lm_nodes"] if n not in D["lm_isolated"]), key=lambda n: (-deg[n], n))[:80]:
        x, y_ = pos[n]
        r = rad[n]
        s = f'{D["short"](n, lang, 42)} · {t["facts"](D["E"][n]["nf"])}'
        w = text_w(s, 14, True)
        cands = []
        for d in (5, 22, 44, 66, 80):
            cands += [(x + r + d, y_ + 4), (x - r - d - w, y_ + 4), (x - w / 2, y_ - r - d - 2), (x - w / 2, y_ + r + d + 11)]
        for bx, by in cands:
            box = (bx - 3, by - 12, bx + w + 3, by + 4)
            if box[0] < 12 or box[2] > W - 12 or box[1] < gy - 14 or box[3] > gy + D["lm_strip_y"] - 8:
                continue
            if any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in taken):
                continue
            if hit(box, n) or (box[0] - r < x < box[2] + r and box[1] - r < y_ < box[3] + r):
                continue
            taken.append(box)
            qx, qy = min(max(x, box[0]), box[2]), min(max(y_, box[1]), box[3])
            d = math.hypot(qx - x, qy - y_) or 1
            if d - r > 8:  # leader from the neuron rim to the nearest point of the plate
                lead.append(f'<line x1="{x + (qx - x) * r / d:.1f}" y1="{y_ + (qy - y_) * r / d:.1f}" x2="{qx:.1f}" '
                            f'y2="{qy:.1f}" stroke="{C["text"]}" stroke-opacity=".7" stroke-width=".9"/>')
            plates.append((box, bx, by, s))
            shown += 1
            break
        if shown >= 24:
            break
    for ln in lead:
        cv.add(ln)
    for box, bx, by, s in plates:
        cv.add(f'<rect x="{box[0]:.1f}" y="{box[1]:.1f}" width="{box[2] - box[0]:.1f}" height="17" rx="3" '
               f'fill="{C["bg"]}" fill-opacity=".86"/>')
        cv.text(bx, by, s, 14, weight=700)
    y = gy + gh + 30
    y = legend_line(cv, lang, 28, y, W - 56, used)
    y = cv.para(28, y + 4, t["lm_more"](len(D["lm_nodes"]) - shown), 14, W - 56, 20, fill=C["muted"])
    y = footer(cv, lang, y + 6, t["src"])
    return cv.svg(y, _lm_title(lang, D), _lm_desc(lang, D))


def legend_line(cv: Canvas, lang: str, x: float, y: float, maxw: float, used: set) -> float:
    """Glyph + word for every mark that is drawn (and only those), flowing into lines. Returns the next baseline."""
    g = T[lang]["glyph"]
    size = 14 if cv.w == DESKTOP_W else 12
    items = [(k, g[k]) for k in ("page", "nopage", "own", "doi", "preprint", "patent", "strong", "weak") if k in used]
    cx = x
    for k, label in items:
        w = 26 + text_w(label, size) + 18
        if cx + w > x + maxw and cx > x:
            cx, y = x, y + 22
        if k in ("page", "nopage"):
            neuron_glyph(cv, cx + 7, y - 4.5, 5.5, k == "page")
        elif k in ("own", "doi", "preprint", "patent"):
            pub_glyph(cv, k, cx + 7, y - 4.5, 5)
        else:
            link_glyph(cv, k == "weak", cx, y - 4.5, 16)
        cv.text(cx + 24, y, label, size, fill=C["muted"], maxw=maxw)
        cx += w
    return y + 24


def link_map_mobile(lang: str, D: dict) -> str:
    t, cv = T[lang], Canvas(PHONE_W, THEME)
    pad, W = 20, PHONE_W
    y = header(cv, lang, t["lm_k"], _lm_title(lang, D), t["lm_s_m"] + " " + t["asof"](D["as_of"]) + ".") + 14
    for c, row_t in zip(D["clusters"], _lm_rows(lang, D)):  # each link counted once, at its source kind (as memory-overview)
        row = wrap(row_t, 12, W - 2 * pad - 40)
        hh = 40 + 17 * len(row)
        cv.add(f'<rect x="{pad}" y="{y:.1f}" width="{W - 2 * pad}" height="{hh}" rx="12" fill="{C["panel"]}" stroke="{C["border"]}"/>')
        cv.add(f'<rect x="{pad + 13}" y="{y + 15}" width="9" height="9" rx="2" fill="{C["muted"]}"/>')  # neutral bullet
        cv.text(pad + 32, y + 25, c["short_ru" if lang == "ru" else "short_en"], 14, weight=700, maxw=W - 2 * pad - 44)
        for k, ln in enumerate(row):
            cv.text(pad + 32, y + 47 + 17 * k, ln, 12, fill=C["muted"], maxw=W - 2 * pad - 40)
        y += hh + 8
    y = cv.para(pad, y + 14, _lm_scope(lang, D), 12, W - 2 * pad, 17, fill=C["muted"])
    y = footer(cv, lang, y + 2, t["src"])
    return cv.svg(y, _lm_title(lang, D), _lm_desc_m(lang, D))


def _lm_rows(lang, D):
    t, M = T[lang], D["kind_matrix"]
    cl_of = lambda n: D["E"][n]["_cl"]
    out = []
    for c in D["clusters"]:
        cid = c["id"]
        mem = [n for n in D["lm_nodes"] if cl_of(n) == cid]
        s = sum(1 for (a, b), wk in zip(D["lm_edges"], D["lm_edge_weak"]) if not wk and cl_of(a) == cid)
        w_ = sum(1 for (a, b), wk in zip(D["lm_edges"], D["lm_edge_weak"]) if wk and cl_of(a) == cid)
        out.append(t["lm_row"](len(mem), len(D["cluster_members"][cid]), s, sum(M[cid].values()), w_))
    return out


def _lm_scope(lang, D):
    drawn_s = sum(1 for wk in D["lm_edge_weak"] if not wk)
    return T[lang]["lm_scope"](len(D["lm_edges"]), drawn_s, D["n"]["strong"], D["n"]["neurons"] - len(D["lm_nodes"]))


def _lm_desc_m(lang, D):
    t = T[lang]
    rows = [f'{c["name_ru" if lang == "ru" else "name_en"]}: {r}' for c, r in zip(D["clusters"], _lm_rows(lang, D))]
    return f'{_lm_title(lang, D)}. {t["lm_s_m"]} ' + "; ".join(rows) + ". " + _lm_scope(lang, D)


# ------------------------------------------------------------------------------------------ evidence strip
def _ev_rows(lang, D):
    """[(label, counts, group header or None)]: all facts, then direction neurons, then other tags and "no tag"."""
    t = T[lang]
    rows = [(t["ev_all"], D["n_status"], None)]
    dirs = [(tag, c) for tag, c in D["by_dir"] if tag in D["E"]]
    rest = [(tag, c) for tag, c in D["by_dir"] if tag not in D["E"]]
    for k, (tag, cnt) in enumerate(dirs):
        rows.append((D["dir_label"](tag, lang), cnt, t["ev_dirs"] if k == 0 else None))
    for k, (tag, cnt) in enumerate(rest):
        rows.append((D["dir_label"](tag, lang), cnt, t["ev_tags"] if k == 0 else None))
    return rows


def _ev_counts(lang, cnt):
    t = T[lang]
    return " · ".join(f'{cnt[s]} {t["st"][s]}' for s in STATUSES)


def evidence(lang: str, D: dict, w: int) -> str:
    t, cv = T[lang], Canvas(w, THEME)
    pad = 28 if w == DESKTOP_W else 20
    fs = 14 if w == DESKTOP_W else 12
    y = header(cv, lang, t["ev_k"], t["ev_t"](D["n"]["facts"]), t["ev_s"]) + 14
    cv.add(f'<defs><pattern id="xhatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
           f'<line x1="0" y1="0" x2="0" y2="6" stroke="{C["bg"]}" stroke-width="1.6" stroke-opacity=".7"/></pattern></defs>')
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
    for label, cnt, grp in _ev_rows(lang, D):
        if grp:  # divider + group header
            cv.add(f'<line x1="{pad}" y1="{y - 6:.1f}" x2="{w - pad}" y2="{y - 6:.1f}" stroke="{C["border"]}" stroke-width="1"/>')
            for ln in wrap(grp, fs, w - 2 * pad, True):
                cv.text(pad, y + 14, ln, fs, weight=700, fill=C["accent2"], maxw=w - 2 * pad)
                y += 19
            y += 10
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
            else:  # refuted: red with cross-hatch, so it is not told apart by colour alone
                cv.add(f'<rect x="{x:.1f}" y="{by:.1f}" width="{sw:.1f}" height="20" fill="{C["blocked"]}"/>'
                       f'<rect x="{x:.1f}" y="{by:.1f}" width="{sw:.1f}" height="20" fill="url(#xhatch)"/>')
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
            "; ".join(f'{(grp + ": ") if grp else ""}{lab}: {_ev_counts(lang, cnt)}' for lab, cnt, grp in _ev_rows(lang, D)) + ".")
    return cv.svg(y, t["ev_t"](D["n"]["facts"]), desc)


# ------------------------------------------------------------------------------------------ driver
def _plug(mod: str):
    """A figure module in tools/ (integrated from a prototype); None while it has not arrived."""
    if not (Path(__file__).with_name(f"{mod}.py")).exists():
        return None
    import importlib
    return importlib.import_module(mod)


PLUGGED: set[str] = set()  # figures drawn by a plugged module: their description is the SVG's own <desc>


def plugged(D: dict, out: dict) -> None:
    """Figures from separate modules, fed with the exported memory.json dict (D["_mj"]).
    evidence_chart -> evidence-chart (new) · howbuilt -> howbuilt (new) · linkmap -> replaces link-map when it arrives."""
    mj = D.get("_mj")
    if mj is None:
        return
    for mod, name, fn in (("evidence_chart", "evidence-chart", lambda m, l, mob: m.render(mj, l, mob)),
                          ("howbuilt", "howbuilt", lambda m, l, mob: m.howbuilt_svg(mj, l, mob)),
                          ("howbuilt", "howbuilt-rules", lambda m, l, mob: m.howbuilt_svg(mj, l, mob, part="rules")),
                          ("linkmap", "link-map", lambda m, l, mob: (m.link_map_mobile_svg if mob else m.link_map_svg)(mj, l))):
        m = _plug(mod)
        if m is None:
            continue
        PLUGGED.add(name)
        for lang in ("en", "ru"):
            for mob in (False, True):
                svg = fn(m, lang, mob)
                out[f"{name}{'-mobile' if mob else ''}.{lang}.svg"] = svg if svg.endswith("\n") else svg + "\n"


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
    plugged(D, out)
    return out


DESCS = {"hero-banner": hero_desc, "memory-overview": _ov_desc, "link-map": _lm_desc}


def desc(name: str, lang: str, D: dict) -> str:
    """The figure's <desc>, repeated under it on the page as "Figure description"."""
    if name in PLUGGED:
        import html
        m = re.search(r"<desc[^>]*>(.*?)</desc>", D["_svg"][f"{name}.{lang}.svg"], re.S)
        return html.unescape(m.group(1))
    if name == "evidence-strip":
        t = T[lang]
        return (f'{t["ev_t"](D["n"]["facts"])}. {t["ev_s"]} ' +
                "; ".join(f'{(grp + ": ") if grp else ""}{lab}: {_ev_counts(lang, cnt)}' for lab, cnt, grp in _ev_rows(lang, D)) + ".")
    return DESCS[name](lang, D)


__all__ = ["build", "desc", "layout", "T", "STATUSES", "LayoutError"]
