# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""linkmap — the ASRP memory map "link map" figure (desktop 1000 wide + phone 380 wide, the engine canvases).
Integrated from reports/proto/linkmap.py (2026-12-20): engine floors 14 / 12, height <= 1400, no leader over a node
(a label that would need one is listed under the map instead).

Drop-in: `link_map_svg(data, lang)` and `link_map_mobile_svg(data, lang)` take the dict of docs/data/memory.json and
return an SVG string. Pure stdlib, deterministic (fixed sunflower start, fixed iteration counts, coordinates rounded
each step, ties broken by id), colours only by token name from tools/theme/asrp-dark.json.

Method (desktop, 1200 wide):
  1. Scope: neurons with >= 1 public fact; links and suggested links whose two ends (a fact counts for its neuron) are drawn.
  2. Clusters = the corners in data["clusters"], on panels in two rows around a central channel (bus). Every order x
     split is scored (bus length weighted by links + shape + row balance) under a required width per panel.
  3. Inside a panel: Fruchterman-Reingold from a sunflower start, a pull toward the panel's root, then rank-normalised
     and snapped to a hexagonal grid (no overlaps by construction), hubs first.
  4. Hierarchical bundling: every link that leaves a panel runs neuron -> root -> trunk -> lane -> trunk -> root ->
     neuron; one lane per pair of panels and link kind, lanes by interval colouring; never through a header.
  5. Labels: the top 28 neurons by degree. Panels with >= 3 of them get side label columns (excentric labelling,
     1-D stacking, leaders); others place locally (16 directions x 10 distances, then any free spot, with a leader).
  6. Edges: curated solid violet, suggested links dashed grey; opacity = lowest giving >= 3:1 on bg/bg2/panel/panel_hi.
Phone (390 wide): one card per corner (dot strip, inside/outside link counts, top hubs): a summary, not a hairball.
Run: python3 linkmap.py [--ru]   -> writes the SVGs next to this file and prints the metrics (JSON).
"""
from __future__ import annotations

import itertools
import json
import math
import re
import sys
from collections import Counter, defaultdict
from html import escape
from pathlib import Path

MEM = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(MEM / "tools"))
from svg_engine import text_w  # noqa: E402  (DejaVu width tables, read-only use)

THEME = json.loads((MEM / "tools/theme/asrp-dark.json").read_text(encoding="utf-8"))
C, FONTS = THEME["colors"], THEME["fonts"]
OWN_DOI, PREPRINT_DOI = "10.66082/", "10.31219/"
LABEL_GAP = 6.0
BASE = "09ec9c8"  # feat/public-map commit of the data and of the "before" figure
FLOOR = {1000: 14, 380: 12}  # the engine floors (svg_engine.FLOOR)
FS, LH = 14, 18  # desktop label size and line step

T = {
    "en": {
        "kicker": "ASRP MEMORY MAP · LINK MAP",
        "title": lambda n, s, w: f"{n} neurons on the map · {s} curated links · {w} suggested links",
        "sub": ("Each panel is one corner of the memory. Inside a panel every link is drawn; links between panels run "
                "as bundles through the channel between the two rows. Node area grows with public facts; position is layout only, distance means "
                "nothing. The best-linked neurons are labelled: name · public facts."),
        "sub_m": "One card per corner of the memory: its neurons as dots (area = public facts), its links and its hubs. "
                 "Full graph: docs/graph/.",
        "asof": lambda d: f"As of {d}.",
        "count": lambda n, s, w: f"{n} {'neuron' if n == 1 else 'neurons'} · inside: {s} curated, {w} {'suggested link' if w == 1 else 'suggested links'}",
        "count_m": lambda n, N: f"{n} of {N} neurons have public facts and are drawn",
        "inside_m": lambda s, w: f"Inside: {s} curated {'link' if s == 1 else 'links'} · {w} {'suggested link' if w == 1 else 'suggested links'}",
        "out_m": "To other corners: ",
        "hubs_m": "Hubs (links): ",
        "nohub_m": "No links among its drawn neurons.",
        "scope_m": lambda z: (f"Only neurons with at least one public fact are counted; {z} neurons have none. A link "
                              "between two corners is listed on both cards."),
        "facts": lambda n: f"{n} {'fact' if n == 1 else 'facts'}",
        "more": lambda n: f"{n} more neurons are drawn without a label; every neuron is named in the figure description.",
        "recon": lambda s, S, w, W: (f"{s} of the {S} curated links and {w} of the {W} suggested links join two drawn neurons; "
                                     f"the other {S - s} and {W - w} touch a neuron without public facts. "),
        "scope": lambda z: (f"Only neurons with at least one public fact, and the patent applications, are drawn; {z} neurons are left out. "
                            "Each link is counted once."),
        "glyph": {"page": "neuron with a story page", "nopage": "neuron without a page", "own": "ASRP's own imprint",
                  "doi": "journal DOI", "preprint": "preprint", "patent": "patent application — not granted",
                  "strong": "curated link", "weak": "suggested link"},
        "src": "Source: docs/data/memory.json (public tree) · tools/build_public.py",
        "own_note": " (ASRP's own imprint)",
        "key": "Numbered neurons: ",
        "listed": "Also among the 20 best-linked (no room for a label): ",
        "bus": ("Bundles: each line in the middle channel joins two panels; its width grows with the number of links "
                "it carries (counts per pair are in the figure description). Inside a panel, each link that leaves it runs "
                "from its neuron to one gathering point on the channel side, then into the bundle."),
        "desc_n": "Neurons by corner (public facts, links): ",
        "desc_b": "Bundles between corners (links carried): ",
        "bun": lambda s_, w_: f"{s_} curated, {w_} {'suggested link' if w_ == 1 else 'suggested links'}",
    },
    "ru": {
        "kicker": "КАРТА ПАМЯТИ ASRP · КАРТА СВЯЗЕЙ",
        "title": lambda n, s, w: f"Нейронов на карте: {n} · курируемых связей: {s} · предполагаемых связей: {w}",
        "sub": ("Панель — один угол памяти. Внутри панели нарисована каждая связь; связи между панелями идут пучками "
                "через канал между рядами. Площадь узла — число публичных фактов; положение — только раскладка. "
                "Подписаны самые связанные нейроны: имя · фактов."),
        "sub_m": "Одна карточка на угол памяти: нейроны точками (площадь = публичные факты), связи и узлы-хабы. "
                 "Полный граф: docs/graph/.",
        "asof": lambda d: f"Данные на {d}.",
        "count": lambda n, s, w: f"нейронов: {n} · внутри: курируемых {s}, предполагаемых {w}",
        "count_m": lambda n, N: f"с публичными фактами и нарисовано: {n} из {N} нейронов",
        "inside_m": lambda s, w: f"Внутри: курируемых связей {s} · предполагаемых связей {w}",
        "out_m": "К другим углам: ",
        "hubs_m": "Хабы (связей): ",
        "nohub_m": "Связей между нарисованными нейронами нет.",
        "scope_m": lambda z: (f"Учтены только нейроны, у которых есть хотя бы один публичный факт; у {z} нейронов "
                              "фактов нет. Связь между двумя углами указана в обеих карточках."),
        "facts": lambda n: f"фактов: {n}",
        "more": lambda n: f"Ещё {n} нейронов без подписи; все нейроны названы в описании рисунка.",
        "recon": lambda s, S, w, W: (f"Курируемых связей между нарисованными нейронами {s} из {S}, предполагаемых связей {w} из {W}; "
                                     f"остальные {S - s} и {W - w} касаются нейронов без публичных фактов. "),
        "scope": lambda z: (f"Нарисованы только нейроны, у которых есть хотя бы один публичный факт, и патентные заявки; "
                            f"не нарисовано нейронов: {z}. Каждая связь считается один раз."),
        "glyph": {"page": "нейрон со страницей", "nopage": "нейрон без страницы", "own": "собственный импринт ASRP",
                  "doi": "DOI журнала", "preprint": "препринт", "patent": "заявка — патент не выдан",
                  "strong": "курируемая связь", "weak": "предполагаемая связь"},
        "src": "Источник: docs/data/memory.json (публичное дерево) · tools/build_public.py",
        "own_note": " (собственный импринт ASRP)",
        "key": "Нейроны под номерами: ",
        "listed": "Также среди 20 самых связанных (нет места для подписи): ",
        "bus": ("Пучки: линия в среднем канале соединяет две панели, толщина — число связей (числа по парам — в описании "
                "рисунка). Связь, уходящая из панели, идёт от нейрона к точке сбора у канала, а оттуда в пучок."),
        "desc_n": "Нейроны по углам (публичные факты, связи): ",
        "desc_b": "Пучки между углами (сколько связей несут): ",
        "bun": lambda s_, w_: f"курируемых {s_}, предполагаемых {w_}",
    },
}


# ------------------------------------------------------------------------------------------ helpers
def _lum(hexc: str) -> float:
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)


def _blend(fg: str, bg: str, a: float) -> str:
    p = [round(int(fg[i:i + 2], 16) * a + int(bg[i:i + 2], 16) * (1 - a)) for i in (1, 3, 5)]
    return "#" + "".join(f"{v:02X}" for v in p)


def contrast(fg: str, bg: str, a: float = 1.0) -> float:
    l1, l2 = _lum(_blend(fg, bg, a)), _lum(bg)
    return (max(l1, l2) + .05) / (min(l1, l2) + .05)


def min_opacity(fg: str, target: float = 3.0) -> float:
    a = .40
    while any(contrast(fg, C[s], a) < target for s in ("bg", "bg2", "panel", "panel_hi")) and a < 1:
        a = round(a + .02, 2)
    return a


def _open_quote(s, i):
    pre = s[:i]
    return pre.count('"') % 2 == 1 or pre.count("«") > pre.count("»") or pre.count("“") > pre.count("”")


def short_name(n: dict, lang: str, maxw: float, size: float) -> str:
    s = (n.get("name_ru") if lang == "ru" and n.get("name_ru") else n.get("name")) or n["id"]
    for sep in (" (", " — ", " / ", ": "):
        i = s.find(sep, 3)
        if i > 0 and not _open_quote(s, i) and len(s[:i].split()) >= 2:
            s = s[:i]
    i = s.find(" - ")
    if i > 0 and s[:i].isupper() and len(s[:i]) >= 3:  # "ASRP - Advanced …" -> "ASRP"
        s = s[:i]
    s = s.replace("_", " ").strip()
    s = " ".join(re.sub(r"(?<=[a-z]{3})(?=[A-Z][a-z])", " ", w) if len(w) > 12 and "." not in w else w for w in s.split())
    if s.isupper() and len(s.split()) >= 3:
        s = s[0] + s[1:].lower()
    if re.search(r"asrp\.science", n.get("name") or "", re.I):
        s += T[lang]["own_note"]
    while text_w(s, size, True) > maxw and " " in s:
        s = s[:s.rindex(" ")].rstrip(" ,.;:-–—«“\"…") + "…"
    if s.count('"') % 2:
        s += '"'
    return s + "»" * (s.count("«") - s.count("»"))


def wrap(s: str, size: float, maxw: float, bold: bool = False, mono: bool = False) -> list[str]:
    tw = (lambda x, sz, b: len(x) * .602 * sz * 1.02) if mono else text_w
    out, cur = [], ""
    for w in s.split(" "):
        cand = f"{cur} {w}" if cur else w
        if tw(cand, size, bold) <= maxw:
            cur = cand
        else:
            if cur:
                out.append(cur)
            if tw(w, size, bold) > maxw:
                raise SystemExit(f"word too long ({maxw:.0f}): {w!r}")
            cur = w
    return out + ([cur] if cur else [])


class Svg:
    def __init__(self, w: int):
        self.w, self.els, self.floor, self.texts = w, [], FLOOR[w], []

    def add(self, s):
        self.els.append(s)

    def text(self, x, y, s, size, weight=400, fill=None, mono=False, spacing=0.0, maxw=None):
        if size < self.floor:
            raise SystemExit(f"text below floor {size} < {self.floor}: {s!r}")
        w = (len(s) * .602 * size * 1.02 if mono else text_w(s, size, weight >= 600)) + spacing * len(s)
        if (maxw and w > maxw + .01) or x < 8 or x + w > self.w - 8:
            raise SystemExit(f"text does not fit ({x:.0f}+{w:.0f} of {self.w}): {s!r}")
        fam = FONTS["mono"] if mono else FONTS["sans"]
        sp = f' letter-spacing="{spacing}"' if spacing else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{escape(fam)}" font-size="{size}" font-weight="{weight}" '
                 f'fill="{fill or C["text"]}"{sp}>{escape(s)}</text>')
        self.texts.append((x, y - size * .8, x + w, y + size * .22))
        return w

    def para(self, x, y, s, size, maxw, lh, **kw):
        for ln in wrap(s, size, maxw, kw.get("weight", 400) >= 600, kw.get("mono", False)):
            self.text(x, y, ln, size, maxw=maxw, **kw)
            y += lh
        return y

    def svg(self, h, title, desc):
        h = int(math.ceil(h))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {h}" width="{self.w}" height="{h}" '
                f'role="img" aria-labelledby="t d"><title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>'
                f'<defs><linearGradient id="bgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{C["bg"]}"/>'
                f'<stop offset="1" stop-color="{C["bg2"]}"/></linearGradient></defs>'
                f'<rect width="{self.w}" height="{h}" rx="18" fill="url(#bgg)"/><rect x=".5" y=".5" width="{self.w - 1}" '
                f'height="{h - 1}" rx="18" fill="none" stroke="{C["border"]}"/>' + "".join(self.els) + "</svg>\n")


# ------------------------------------------------------------------------------------------ data
def prepare(data: dict) -> dict:
    N = {n["id"]: n for n in data["neurons"]}
    fact_of = {f["id"]: f["neuron"] for f in data["facts"]}
    nf = {i: sum(n["facts"].values()) for i, n in N.items()}
    nodes = sorted(i for i in N if nf[i] > 0 or N[i]["kind"] == "patent-application")  # applications: always drawn (▲)
    keep = set(nodes)
    res = lambda x: x if x in N else fact_of.get(x)
    edges = []
    for weak, L in ((False, data["links"]), (True, data["hypotheses"])):
        for l in L:
            a, b = res(l["from"]), res(l["to"])
            if a in keep and b in keep and a != b:
                edges.append((a, b, weak))
    edges.sort(key=lambda e: (e[2], e[0], e[1]))
    deg = Counter()
    for a, b, _ in edges:
        deg[a] += 1
        deg[b] += 1
    cl = {i: N[i]["cluster"] for i in N}
    # the link map keeps patent applications and IP records apart: a panel named "Patent applications" holds only them
    all_c = []
    for c in data["clusters"]:
        if c["id"] == "ip":
            all_c.append(dict(c, id="patents", short_en="Applications", short_ru="Заявки",
                              name_en="Patent applications (not granted)", name_ru="Патентные заявки (патенты не выданы)"))
            all_c.append(dict(c, id="ip", short_en="IP records", short_ru="Записи ИС",
                              name_en="IP records (copyrights, trademarks, licences)",
                              name_ru="Записи об интеллектуальной собственности"))
        else:
            all_c.append(c)
    for i in N:
        if N[i]["kind"] == "patent-application":
            cl[i] = "patents"
    clusters = [c for c in all_c if any(cl[i] == c["id"] for i in nodes)]
    glyph = {}
    for i in nodes:
        doi = str(N[i].get("doi") or "")
        glyph[i] = (("own" if doi.startswith(OWN_DOI) else "preprint" if doi.startswith(PREPRINT_DOI) else "doi")
                    if doi and N[i]["kind"] == "work" else "patent" if N[i]["kind"] == "patent-application"
                    else "page" if N[i].get("home") else "nopage")
    return {"N": N, "nf": nf, "nodes": nodes, "edges": edges, "deg": deg, "cl": cl, "clusters": clusters,
            "glyph": glyph, "meta": data["meta"], "all_clusters": all_c,
            "n_links": len(data["links"]), "n_hyp": len(data["hypotheses"])}


def node_r(nf: int) -> float:
    return round(2.1 * math.sqrt(nf + 1), 2)  # AREA proportional to (public facts + 1)




def _seg_x(p1, p2, p3, p4):
    d = (p2[0] - p1[0]) * (p4[1] - p3[1]) - (p2[1] - p1[1]) * (p4[0] - p3[0])
    if abs(d) < 1e-9:
        return False
    t = ((p3[0] - p1[0]) * (p4[1] - p3[1]) - (p3[1] - p1[1]) * (p4[0] - p3[0])) / d
    u = ((p3[0] - p1[0]) * (p2[1] - p1[1]) - (p3[1] - p1[1]) * (p2[0] - p1[0])) / d
    return 1e-6 < t < 1 - 1e-6 and 1e-6 < u < 1 - 1e-6


def crossings(polys: list) -> int:
    """Edge pairs that cross (counted once per pair); pairs that share an end are excluded."""
    boxes = [(min(p[0] for p in pl), min(p[1] for p in pl), max(p[0] for p in pl), max(p[1] for p in pl)) for pl in polys]
    n = 0
    for i in range(len(polys)):
        A, ba = polys[i], boxes[i]
        for j in range(i + 1, len(polys)):
            bb = boxes[j]
            if ba[2] < bb[0] or bb[2] < ba[0] or ba[3] < bb[1] or bb[3] < ba[1]:
                continue
            B = polys[j]
            if min(math.dist(p, q) for p in (A[0], A[-1]) for q in (B[0], B[-1])) < .5:
                continue
            if any(_seg_x(A[s], A[s + 1], B[t], B[t + 1]) for s in range(len(A) - 1) for t in range(len(B) - 1)):
                n += 1
    return n


def _seg_box(p, q, b):
    if max(p[0], q[0]) < b[0] or min(p[0], q[0]) > b[2] or max(p[1], q[1]) < b[1] or min(p[1], q[1]) > b[3]:
        return False
    if b[0] <= p[0] <= b[2] and b[1] <= p[1] <= b[3]:
        return True
    cs = [(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])]
    return any(_seg_x(p, q, cs[k], cs[(k + 1) % 4]) for k in range(4))


def _circ_box_gap(cx, cy, r, b):
    qx, qy = min(max(cx, b[0]), b[2]), min(max(cy, b[1]), b[3])
    return math.hypot(cx - qx, cy - qy) - r


def _box_gap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    return math.hypot(dx, dy) if dx or dy else -min(a[2] - b[0], b[2] - a[0], a[3] - b[1], b[3] - a[1])


# ------------------------------------------------------------------------------------------ labels


# ------------------------------------------------------------------------------------------ glyphs
def glyph(sv, kind, x, y, r):
    if kind == "page":
        sv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{C["accent"]}" stroke="{C["text"]}" stroke-opacity=".6"/>')
    elif kind == "nopage":
        sv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(r - .6, 1.6):.1f}" fill="{C["bg"]}" stroke="{C["accent"]}" stroke-width="1.5"/>')
    elif kind == "own":
        r = max(r, 4.5) * 1.25
        sv.add(f'<path d="M{x:.1f} {y - r:.1f}L{x + r:.1f} {y:.1f}L{x:.1f} {y + r:.1f}L{x - r:.1f} {y:.1f}Z" fill="{C["implemented"]}"/>')
    elif kind == "doi":
        r = max(r, 4.5)
        sv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{C["bg"]}" stroke="{C["accent"]}" stroke-width="1.4"/>'
               f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .55:.1f}" fill="{C["accent"]}"/>')
    elif kind == "preprint":
        sv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(r, 4.5) - .6:.1f}" fill="{C["bg"]}" stroke="{C["text"]}" stroke-width="1.6"/>')
    else:  # patent application
        r = max(r, 4.5)
        sv.add(f'<path d="M{x:.1f} {y - r * 1.2:.1f}L{x + r * 1.15:.1f} {y + r * .9:.1f}L{x - r * 1.15:.1f} {y + r * .9:.1f}Z" fill="{C["accent2"]}"/>')


def _draw_r(kind, r):
    if kind in ("page", "nopage"):
        return r
    return max(r, 4.5) * (1.25 if kind == "own" else 1.2 if kind == "patent" else 1)


def legend(sv, lang, x, y, maxw, used, size):
    g = T[lang]["glyph"]
    cx = x
    for k in ("page", "nopage", "own", "doi", "preprint", "patent", "strong", "weak"):
        if k not in used:
            continue
        w = 30 + text_w(g[k], size) + 22
        if cx + w > x + maxw and cx > x:
            cx, y = x, y + size + 12
        if k in ("strong", "weak"):
            col, dash = (C["planned"], ' stroke-dasharray="5 3"') if k == "weak" else (C["accent2"], "")
            sv.add(f'<line x1="{cx:.1f}" y1="{y - 5:.1f}" x2="{cx + 22:.1f}" y2="{y - 5:.1f}" stroke="{col}" stroke-width="2.4"{dash}/>')
        else:
            glyph(sv, k, cx + 9, y - 5, 5.5)
        sv.text(cx + 30, y, g[k], size, fill=C["muted"])
        cx += w
    return y + size + 14




# ------------------------------------------------------------------------------------------ panels
GAP, BUS_LANE, BUS_PAD = 14, 6, 12
N_LABELS = 20


def _top_hubs(P):
    return sorted(P["nodes"], key=lambda i: (-P["deg"][i], i))[:N_LABELS]


def _pairs(P):
    """Inter-panel bundles: (panel A, panel B, weak) -> number of links, A < B."""
    pr = Counter()
    for a, b, wk in P["edges"]:
        ca, cb = P["cl"][a], P["cl"][b]
        if ca != cb:
            pr[tuple(sorted((ca, cb))) + (wk,)] += 1
    return pr


MIN_W, AREA_PER, HUB_W, COL_W, NODE_MIN_W = 160.0, 550.0, 12, 196.0, 170.0


def n_sides(hubs: int) -> int:
    """Label columns are off in the engine version: names are placed locally, or a numbered badge sits at the neuron
    and the name is in the key under the map, so no leader ever crosses a neuron."""
    return 0


def req_width(hubs: int) -> float:
    k = n_sides(hubs)
    return MIN_W if not k else 36 + k * COL_W + NODE_MIN_W


def row_widths(row, wt, W, req):
    """Widths proportional to weight, but never below the panel's required width (header, label columns)."""
    avail = W - GAP * (len(row) - 1)
    fixed = set()
    while True:
        rest = [c for c in row if c not in fixed]
        free = avail - sum(req[c] for c in fixed)
        rw = sum(wt[c] for c in rest)
        ws = {c: (req[c] if c in fixed else free * wt[c] / rw) for c in row}
        low = [c for c in rest if ws[c] < req[c]]
        if not low:
            return ws
        fixed |= set(low)


def arrange_panels(P: dict, x0: float, W: float):
    """Two rows of panels around a central bus. Every order x every split is scored: bus length weighted by the
    number of links, plus penalties for flat panels and unbalanced rows. Weight = neurons + 4 + 7 x hubs to label."""
    cids = [c["id"] for c in P["clusters"]]
    size = Counter(P["cl"][i] for i in P["nodes"])
    hubs = Counter(P["cl"][i] for i in _top_hubs(P))
    wt = {c: max(size[c] + 4 + HUB_W * hubs[c], 12) for c in cids}
    pair = Counter()
    for (a, b, _), k in _pairs(P).items():
        pair[(a, b)] += k
    req = {c: req_width(hubs[c]) for c in cids}
    tot, n, best = sum(wt.values()), len(cids), None
    for perm in itertools.permutations(cids):
        for k in range(1, n):
            rows = (perm[:k], perm[k:])
            if any(sum(req[c] for c in r) + GAP * (len(r) - 1) > W for r in rows):
                continue
            cen, pen = {}, 0.0
            for row in rows:
                ws = row_widths(row, wt, W, req)
                h = sum(wt[c] for c in row) * AREA_PER / W + 90
                x = x0
                for c in row:
                    w = ws[c]
                    cen[c] = x + w / 2
                    asp = max(w / h, h / w)
                    pen += wt[c] * 2 * math.log(asp / 1.8) ** 2 if asp > 1.8 else 0
                    x += w + GAP
            s = pen + sum(k_ * abs(cen[a] - cen[b]) / 40 for (a, b), k_ in pair.items())
            s += 60 * abs(sum(wt[c] for c in rows[0]) - sum(wt[c] for c in rows[1])) / tot
            key = (round(s, 6), perm, k)
            if best is None or key < best[0]:
                best = (key, rows)
    return best[1], wt, req


def place_rows(rows, wt, x0, y0, W, heights, bus_h, req):
    rects, y = {}, y0
    for r, row in enumerate(rows):
        ws = row_widths(row, wt, W, req)
        x = x0
        for c in row:
            w = ws[c]
            rects[c] = (round(x, 1), round(y, 1), round(w, 1), round(heights[r], 1))
            x += w + GAP
        y += heights[r] + (bus_h if r == 0 else 0)
    return rects


def head_lines(lang, c, w, cnt):
    t = T[lang]
    full = c["name_ru" if lang == "ru" else "name_en"]
    if w < 230:  # narrow panel: the cluster's own short name (as the hero); the full name is in the figure description
        full = c.get("short_ru" if lang == "ru" else "short_en") or full
    name = wrap(full, 15, w - 28, True)
    count = wrap(t["count"](*cnt), FS, w - 28)
    return name, count, 14 + 20 * len(name) + 19 * len(count)


# ------------------------------------------------------------------------------------------ layout inside panels
def layout(P: dict, inner: dict, anchors: dict) -> dict:
    """Per panel: Fruchterman-Reingold from a sunflower start (hubs in the middle), each node with links to other
    panels pulled gently toward the anchors of its bundles, then fitted to the interior and a hard no-overlap pass."""
    cl, deg, nf = P["cl"], P["deg"], P["nf"]
    R = {i: _draw_r(P["glyph"][i], node_r(nf[i])) for i in P["nodes"]}
    members = defaultdict(list)
    for i in P["nodes"]:
        members[cl[i]].append(i)
    adj_in, pulls = defaultdict(list), defaultdict(list)
    for a, b, wk in P["edges"]:
        if cl[a] == cl[b]:
            adj_in[a].append(b)
            adj_in[b].append(a)
        else:
            pulls[a].append(anchors[(cl[a], cl[b], wk)])
            pulls[b].append(anchors[(cl[b], cl[a], wk)])
    pos = {}
    for c in sorted(members):
        mem = sorted(members[c], key=lambda i: (-deg[i], i))
        ix, iy, iw, ih = inner[c]
        n = len(mem)
        cx, cy = ix + iw / 2, iy + ih / 2
        X, Y = {}, {}
        for k, i in enumerate(mem):
            rr = math.sqrt((k + .5) / n)
            a = k * math.pi * (3 - math.sqrt(5))
            X[i], Y[i] = round(cx + rr * iw * .4 * math.cos(a), 2), round(cy + rr * ih * .4 * math.sin(a), 2)
        k_ = math.sqrt(iw * ih / max(n, 1)) * .7
        temp = max(iw, ih) / 8
        for it in range(300):
            dx, dy = dict.fromkeys(mem, 0.0), dict.fromkeys(mem, 0.0)
            for p in range(n):
                i = mem[p]
                for q in range(p + 1, n):
                    j = mem[q]
                    ex, ey = X[i] - X[j], Y[i] - Y[j]
                    d2 = ex * ex + ey * ey or .01
                    f = k_ * k_ / d2
                    dx[i] += ex * f; dy[i] += ey * f
                    dx[j] -= ex * f; dy[j] -= ey * f
            for i in mem:
                for j in adj_in[i]:
                    ex, ey = X[i] - X[j], Y[i] - Y[j]
                    d = math.sqrt(ex * ex + ey * ey) or .01
                    dx[i] -= ex * d / k_ * .5; dy[i] -= ey * d / k_ * .5
                if pulls[i]:
                    tx = sum(p[0] for p in pulls[i]) / len(pulls[i])
                    ty = sum(p[1] for p in pulls[i]) / len(pulls[i])
                    ex, ey = tx - X[i], ty - Y[i]
                    d = math.sqrt(ex * ex + ey * ey) or .01
                    g = k_ * min(.3 * len(pulls[i]), 1.5)
                    dx[i] += ex / d * g; dy[i] += ey / d * g
                dx[i] += (cx - X[i]) * .006; dy[i] += (cy - Y[i]) * .006
            for i in mem:
                d = math.sqrt(dx[i] ** 2 + dy[i] ** 2) or .01
                s = min(d, temp) / d
                X[i] = round(X[i] + dx[i] * s, 2)
                Y[i] = round(Y[i] + dy[i] * s, 2)
            temp = max(temp * .985, .4)
        # spread: rank-normalise each axis (outliers no longer squeeze the core), then snap to a hexagonal grid
        # with ~2.4 cells per node, hubs first (each takes the free cell nearest its target)
        def norm(V):
            order = sorted(mem, key=lambda i: (V[i], i))
            lo, hi = min(V.values()), max(V.values())
            rk = {i: (k / (n - 1) if n > 1 else .5) for k, i in enumerate(order)}
            return {i: .6 * rk[i] + .4 * ((V[i] - lo) / (hi - lo) if hi > lo else .5) for i in mem}
        ux, uy = norm(X), norm(Y)
        m = max(R[i] for i in mem) + 3
        sp = max(math.sqrt((iw - 2 * m) * (ih - 2 * m) / (2.4 * n) / .866), 2 * m + 8)
        sp_min = 2 * m + 6
        while True:
            cells, r_ = [], 0
            yy = iy + m
            while yy <= iy + ih - m + .01:
                xx = ix + m + (sp / 2 if r_ % 2 else 0)
                while xx <= ix + iw - m + .01:
                    cells.append((round(xx, 2), round(yy, 2)))
                    xx += sp
                yy += sp * .866
                r_ += 1
            if len(cells) >= 1.15 * n:
                break
            sp *= .94
        free = set(range(len(cells)))
        for i in mem:  # mem is in degree order
            tx, ty = ix + m + ux[i] * (iw - 2 * m), iy + m + uy[i] * (ih - 2 * m)
            best = min(free, key=lambda c: ((cells[c][0] - tx) ** 2 + (cells[c][1] - ty) ** 2, c))
            free.discard(best)
            X[i], Y[i] = cells[best]
        for it in range(400):  # hard no-overlap pass, clamped to the interior
            moved = False
            for p in range(n):
                for q in range(p + 1, n):
                    i, j = mem[p], mem[q]
                    ex, ey = X[i] - X[j], Y[i] - Y[j]
                    d = math.sqrt(ex * ex + ey * ey)
                    if d < .01:
                        ex, ey, d = (1.0, .5, 1.12)
                    need = R[i] + R[j] + 8
                    if d < need:
                        mm = (need - d) / 2 + .2
                        X[i] += ex / d * mm; Y[i] += ey / d * mm
                        X[j] -= ex / d * mm; Y[j] -= ey / d * mm
                        moved = True
            for i in mem:
                X[i] = round(min(max(X[i], ix + R[i] + 1), ix + iw - R[i] - 1), 2)
                Y[i] = round(min(max(Y[i], iy + R[i] + 1), iy + ih - R[i] - 1), 2)
            if not moved:
                break
        for i in mem:
            pos[i] = (X[i], Y[i])
    return pos


# ------------------------------------------------------------------------------------------ bus routing
def route(P, rows, rects, inner, bus_y0, bus_h):
    """Hierarchical bundling. Each panel has one root on its bus side (centre of its node area): every link that
    leaves the panel runs neuron -> root, so spokes never cross each other. From the root two trunks drop into the
    bus (curated left, suggested links right); each pair of panels is one lane, and lanes are assigned by interval
    colouring (greedy by left end), so bundles that do not overlap in x share a lane."""
    row_of = {c: r for r, row in enumerate(rows) for c in row}
    pr = _pairs(P)
    ports, anchors = {}, {}
    for c in rects:
        x, y, w, h = rects[c]
        ix, iy, iw, ih = inner[c]
        edge_y = y + h if row_of[c] == 0 else y
        root = (round(ix + iw / 2, 1), round(iy + ih if row_of[c] == 0 else iy, 1))
        for (a, b, wk), k in pr.items():
            if c in (a, b):
                o = b if c == a else a
                ports[(c, o, wk)] = (round(root[0] + (4 if wk else -4), 1), edge_y)
                anchors[(c, o, wk)] = root
    spans = []
    for (a, b, wk), k in pr.items():
        xa, xb = ports[(a, b, wk)][0], ports[(b, a, wk)][0]
        spans.append((min(xa, xb), max(xa, xb), a, b, wk))
    spans.sort()
    lane_end, lane_of = [], {}
    for x0, x1, a, b, wk in spans:
        for li, e in enumerate(lane_end):
            if e + 10 < x0:
                lane_end[li] = x1
                break
        else:
            lane_end.append(x1)
            li = len(lane_end) - 1
        lane_of[(a, b, wk)] = li
    nl = len(lane_end)
    lane_y = {key: round(bus_y0 + BUS_PAD + (li + .5) * (bus_h - 2 * BUS_PAD) / max(nl, 1), 1) for key, li in lane_of.items()}
    return ports, anchors, lane_y, nl


def edge_poly(P, pos, ports, anchors, lane_y, a, b, wk):
    ca, cb = P["cl"][a], P["cl"][b]
    if ca == cb:
        return [pos[a], pos[b]]
    key = tuple(sorted((ca, cb))) + (wk,)
    ly = lane_y[key]
    pa, pb = ports[(ca, cb, wk)], ports[(cb, ca, wk)]
    return [pos[a], anchors[(ca, cb, wk)], pa, (pa[0], ly), (pb[0], ly), pb, anchors[(cb, ca, wk)], pos[b]]


# ------------------------------------------------------------------------------------------ labels
def place_labels(P, pos, inner, polys, lang, size=FS, areas=None, skip=(), taken0=(), leaders0=(), obst=()):
    """The top-N hubs by degree, in that order. Candidates: 16 directions x 9 distances; a plate keeps LABEL_GAP
    from every other plate and every node, stays in its panel interior, and is not crossed by an earlier leader (nor
    does its leader cross an earlier plate). Score = distance + 6 x edges under the plate."""
    cl, nf = P["cl"], P["nf"]
    R = {i: _draw_r(P["glyph"][i], node_r(nf[i])) for i in P["nodes"]}
    segs = [(pl[s], pl[s + 1]) for pl in polys for s in range(len(pl) - 1)]
    taken, leaders, out, missed = list(taken0), list(leaders0), [], []
    rank = {i: k + 1 for k, i in enumerate(_top_hubs(P))}
    for i in _top_hubs(P):
        if i in skip:
            continue
        ix, iy, iw, ih = inner[cl[i]]
        area = areas[cl[i]] if areas else (ix - 8, iy - 8, ix + iw + 8, iy + ih + 8)
        nx, ny = pos[i]
        r = R[i]
        best = None
        for maxw in (280, 200, 150, 0):
            # last try: a numbered badge right at the neuron (no leader); the name goes to the key under the map
            s = ([str(rank[i])] if not maxw else
                 _fit2(short_name(P['N'][i], lang, 10 ** 6, size), T[lang]['facts'](nf[i]), size,
                       min(maxw, area[2] - area[0] - 12)))
            tw = max(text_w(ln, size, True) for ln in s)
            bh = LH * len(s) + 7
            cands = []
            for d in ((3, 8, 16, 26, 38, 52, 70, 92, 120, 155) if maxw else (1, 3, 5, 8)):
                for st in range(16):
                    a = st * math.pi / 8
                    ca_, sa = math.cos(a), math.sin(a)
                    px, py = nx + (r + d) * ca_, ny + (r + d) * sa
                    cands.append((d, px if ca_ > .38 else px - tw - 8 if ca_ < -.38 else px - tw / 2 - 4,
                                  py - bh / 2 if abs(sa) < .38 else py if sa > 0 else py - bh))
            gx = area[0] if maxw else area[2]
            while gx + tw + 8 <= area[2]:  # last resort: anywhere free in the panel, with a leader
                gy = area[1]
                while gy + bh <= area[3]:
                    cands.append((160 + math.hypot(gx + tw / 2 - nx, gy + bh / 2 - ny), gx, gy))
                    gy += 12
                gx += 12
            for strict, d, bx, by in [(True, *c_) for c_ in sorted(cands)]:
                if best is None or (d < best[0] and best[4] == strict):
                    box = (round(bx, 1), round(by, 1), round(bx + tw + 8, 1), round(by + bh, 1))
                    if box[0] < area[0] or box[2] > area[2] or box[1] < area[1] or box[3] > area[3]:
                        continue
                    gap_ = LABEL_GAP if maxw else 2.0
                    if any(_box_gap(box, tb) < gap_ for tb in taken):
                        continue
                    if any(_circ_box_gap(pos[j][0], pos[j][1], R[j], box) < (gap_ if j != i else (2.5 if maxw else 1.0)) for j in P["nodes"]):
                        continue
                    if any(_seg_box(p, q, box) for p, q in leaders):
                        continue
                    if any(_circ_box_gap(ox, oy, 6, box) < 8 for ox, oy in obst):  # bundle roots stay visible
                        continue
                    qx, qy = min(max(nx, box[0]), box[2]), min(max(ny, box[1]), box[3])
                    dd = math.hypot(qx - nx, qy - ny) or 1
                    lead = None
                    if dd - r > 9:
                        lead = ((round(nx + (qx - nx) * r / dd, 1), round(ny + (qy - ny) * r / dd, 1)), (qx, qy))
                        shrink = lambda b_: (b_[0] + 1, b_[1] + 1, b_[2] - 1, b_[3] - 1)
                        if any(_seg_box(lead[0], lead[1], shrink(tb)) for tb in taken):
                            continue
                        if strict and any(_seg_circ(lead, pos[j], R[j]) for j in P["nodes"] if j != i):
                            continue
                    under = sum(1 for p, q in segs if _seg_box(p, q, box))
                    score = d + 12 * under
                    if best is None or score < best[0]:
                        best = (score, box, s, lead, strict)
            if best:
                break
        if best:
            taken.append(best[1])
            if best[3]:
                leaders.append(best[3])
            out.append((i, best[1], best[2], best[3]))
        else:
            missed.append(i)
    return out, missed


def _fit2(name, facts, size, maxw):
    """name · facts in at most 2 lines of maxw; a long name is cut on a word boundary with "…"."""
    while True:
        try:
            lines = wrap(f"{name} · {facts}", size, maxw, True)
        except SystemExit:
            lines = None
        if lines and len(lines) <= 3:
            return lines
        long = [w for w in name.split() if text_w(w, size, True) > maxw]
        if long or " " not in name:  # a single word wider than the column: cut it by characters
            w0 = (long or [name])[0]
            k = len(w0)
            while k > 1 and text_w(w0[:k] + "…", size, True) > maxw:
                k -= 1
            name = name[:name.index(w0)] + w0[:k] + "…"
            continue
        name = name[:name.rindex(" ")].rstrip(" ,.;:-–—…") + "…"


def column_labels(P, pos, inner, cols, lang, size=FS):
    """Excentric labels: in panels with >= 3 hubs to name, hub labels sit in a column at the panel side (wrapped to
    at most 2 lines), each on the side nearer its neuron, stacked by the neuron's height (1-D sweep down then up),
    joined to the neuron by a leader. Nodes never sit in a label column, so a plate cannot touch a node."""
    cl, nf = P["cl"], P["nf"]
    R_ = {i: _draw_r(P["glyph"][i], node_r(nf[i])) for i in P["nodes"]}
    out = []
    by = defaultdict(list)
    for i in _top_hubs(P):
        if cols[cl[i]]:
            by[cl[i]].append(i)
    for c, hubs in sorted(by.items()):
        ix, iy, iw, ih = inner[c]
        sides = cols[c]
        mid = ix + iw / 2
        side_of = {i: ("left" if pos[i][0] < mid and "left" in sides else "right") for i in hubs}
        if len(sides) == 2:  # balance: move the neurons nearest the middle to the emptier side
            cap = (len(hubs) + 1) // 2
            for a_, b_ in (("left", "right"), ("right", "left")):
                extra = sorted((i for i in hubs if side_of[i] == a_), key=lambda i: (abs(pos[i][0] - mid), i))
                while sum(1 for i in hubs if side_of[i] == a_) > cap:
                    side_of[extra.pop(0)] = b_
        for side in sides:
            mem = sorted((i for i in hubs if side_of[i] == side), key=lambda i: (pos[i][1], i))
            items = []
            for i in mem:
                facts = T[lang]["facts"](nf[i])
                name = short_name(P["N"][i], lang, 10 ** 6, size)
                maxw = COL_W - 18
                lines = _fit2(name, facts, size, maxw)
                h = LH * len(lines) + 7
                w = max(text_w(ln, size, True) for ln in lines) + 8
                items.append([i, lines, w, h, pos[i][1] - h / 2])
            gap, top, bot = LABEL_GAP + 2, iy - 6, iy + ih + 6
            for k in range(len(items)):  # sweep down
                if k:
                    items[k][4] = max(items[k][4], items[k - 1][4] + items[k - 1][3] + gap)
                items[k][4] = max(items[k][4], top)
            for k in range(len(items) - 1, -1, -1):  # sweep up
                lim = bot if k == len(items) - 1 else items[k + 1][4] - gap
                items[k][4] = min(items[k][4], lim - items[k][3])
            if items and items[0][4] < top - .5:
                return None, c  # the column does not fit: the caller makes the row taller
            for i, lines, w, h, y0 in items:
                x0 = ix + COL_W - 10 - w if side == "left" else ix + iw - COL_W + 10
                box = (round(x0, 1), round(y0, 1), round(x0 + w, 1), round(y0 + h, 1))
                nx, ny = pos[i]
                qx = box[2] if side == "left" else box[0]
                qy = min(max(ny, box[1] + 6), box[3] - 6)
                dd = math.hypot(qx - nx, qy - ny) or 1
                lead = ((round(nx + (qx - nx) * R_[i] / dd, 1), round(ny + (qy - ny) * R_[i] / dd, 1)), (qx, qy))
                out.append((i, box, lines, lead))
    return out, None


def _seg_circ(seg, c, r):
    (x1, y1), (x2, y2) = seg
    dx, dy = x2 - x1, y2 - y1
    L = dx * dx + dy * dy or 1e-9
    t = max(0, min(1, ((c[0] - x1) * dx + (c[1] - y1) * dy) / L))
    return math.hypot(x1 + t * dx - c[0], y1 + t * dy - c[1]) < r + 1


# ------------------------------------------------------------------------------------------ desktop
def build_desktop(data: dict, lang: str = "en", W: int = 1000):
    P, t = prepare(data), T[lang]
    sv = Svg(W)
    pad = 32
    s_cnt = sum(1 for e in P["edges"] if not e[2])
    title = t["title"](len(P["nodes"]), s_cnt, len(P["edges"]) - s_cnt)
    sv.text(pad, 42, t["kicker"], 14, 700, C["accent"], spacing=1.5)
    y = sv.para(pad, 78, title, 24, W - 2 * pad, 31, weight=700)
    y = sv.para(pad, y + 4, t["sub"] + " " + t["asof"](P["meta"]["as_of"]), 15, W - 2 * pad, 21, fill=C["muted"])
    fx, fw = 24, W - 48
    cmap = {c["id"]: c for c in P["clusters"]}
    size_c = Counter(P["cl"][i] for i in P["nodes"])
    inside = Counter()
    for a, b, wk in P["edges"]:
        if P["cl"][a] == P["cl"][b]:
            inside[(P["cl"][a], wk)] += 1
    cnt = {c: (size_c[c], inside[(c, False)], inside[(c, True)]) for c in cmap}
    area_per = AREA_PER  # canvas units^2 per unit of panel weight (interior)
    rows, wt, req = arrange_panels(P, fx, fw)
    # row heights: interior area per panel ~ weight * area_per, plus the tallest header of the row
    heights = []
    for row in rows:
        rw = sum(wt[c] for c in row)
        ws = row_widths(row, wt, fw, req)
        hh = max(head_lines(lang, cmap[c], ws[c], cnt[c])[2] for c in row)
        heights.append(round(rw * area_per / (fw - GAP * (len(row) - 1)) + hh + 24, 1))
    n_bundles = len(_pairs(P))
    bus_h = 2 * BUS_PAD + BUS_LANE * n_bundles  # upper bound; trimmed to the lanes used below
    fy = y + 12
    for attempt in range(40):
      for _ in range(2):
          rects = place_rows(rows, wt, fx, fy, fw, heights, bus_h, req)
          heads, inner = {}, {}
          for c, (x, y_, w, h) in rects.items():
              nm, ct, hh = head_lines(lang, cmap[c], w, cnt[c])
              heads[c] = (nm, ct, hh)
              if c in rows[0]:   # header on the outer (top) side, bus side free for ports
                  inner[c] = (x + 18, y_ + hh + 12, w - 36, h - hh - 30)
              else:              # header on the outer (bottom) side
                  inner[c] = (x + 18, y_ + 18, w - 36, h - hh - 30)
          hubs_c = Counter(P["cl"][i] for i in _top_hubs(P))
          cols, node_in = {}, {}
          for c, (ix, iy, iw, ih) in inner.items():  # label columns for panels with >= 3 hubs to name
              sides = ((), ("right",), ("left", "right"))[n_sides(hubs_c[c])]
              cols[c] = sides
              lx = ix + (COL_W if "left" in sides else 0)
              band = 0  # 1-2 hubs: a label band on the outer side, kept free of nodes
              ny0 = iy + band if c in rows[0] else iy
              node_in[c] = (lx, ny0, iw - COL_W * len(sides), ih - band)
          bus_y0 = fy + heights[0]
          ports, anchors, lane_y, nl = route(P, rows, rects, node_in, bus_y0, bus_h)
          new_bus = 2 * BUS_PAD + BUS_LANE * nl
          if new_bus == bus_h:
              break
          bus_h = new_bus
      pos = layout(P, node_in, anchors)
      labels, over = column_labels(P, pos, inner, cols, lang)
      if over is None:
          break
      heights[0 if over in rows[0] else 1] += 24
    op_s, op_w = min_opacity(C["accent2"]), min_opacity(C["planned"])
    for c in P["clusters"]:
        cid = c["id"]
        x, y_, w, h = rects[cid]
        sv.add(f'<rect x="{x:.1f}" y="{y_:.1f}" width="{w:.1f}" height="{h:.1f}" rx="12" fill="{C["panel"]}" stroke="{C["border"]}"/>')
        nm, ct, hh = heads[cid]
        ly = y_ + 28 if cid in rows[0] else y_ + h - hh + 14
        for ln in nm:
            sv.text(x + 14, ly, ln, 15, 700, maxw=w - 28)
            ly += 20
        for ln in ct:
            sv.text(x + 14, ly - 1, ln, FS, fill=C["muted"], maxw=w - 28)
            ly += 19
    polys = [edge_poly(P, pos, ports, anchors, lane_y, a, b, wk) for a, b, wk in P["edges"]]
    # intra-panel edges and node->anchor spokes, suggested links under curated
    for weak in (True, False):
        style = (f'stroke="{C["planned"]}" stroke-opacity="{op_w}" stroke-width="1.1" stroke-dasharray="4 3"' if weak else
                 f'stroke="{C["accent2"]}" stroke-opacity="{op_s}" stroke-width="1.2"')
        d = []
        for (a, b, wk), pl in zip(P["edges"], polys):
            if wk != weak:
                continue
            if len(pl) == 2:
                d.append(f"M{pl[0][0]:.1f} {pl[0][1]:.1f}L{pl[1][0]:.1f} {pl[1][1]:.1f}")
            else:
                d.append(f"M{pl[0][0]:.1f} {pl[0][1]:.1f}L{pl[1][0]:.1f} {pl[1][1]:.1f}")
                d.append(f"M{pl[-1][0]:.1f} {pl[-1][1]:.1f}L{pl[-2][0]:.1f} {pl[-2][1]:.1f}")
        sv.add(f'<path d="{" ".join(d)}" fill="none" {style}/>')
    # bundles: anchor -> port -> lane -> port -> anchor, width grows with the number of links
    for (a, b, wk), k in sorted(_pairs(P).items(), key=lambda kv: (kv[0][2] is False, kv[0])):
        pa, pb, ly = ports[(a, b, wk)], ports[(b, a, wk)], lane_y[(a, b, wk)]
        qa, qb = anchors[(a, b, wk)], anchors[(b, a, wk)]
        sw = round(min(1.4 + .09 * k, 6.5), 2)
        rr = min(6, abs(pb[0] - pa[0]) / 2, abs(ly - pa[1]))
        sx = 1 if pb[0] >= pa[0] else -1
        d = (f"M{qa[0]:.1f} {qa[1]:.1f}L{pa[0]:.1f} {ly - math.copysign(rr, ly - pa[1]):.1f}"
             f"Q{pa[0]:.1f} {ly:.1f} {pa[0] + sx * rr:.1f} {ly:.1f}L{pb[0] - sx * rr:.1f} {ly:.1f}"
             f"Q{pb[0]:.1f} {ly:.1f} {pb[0]:.1f} {ly - math.copysign(rr, ly - pb[1]):.1f}L{qb[0]:.1f} {qb[1]:.1f}")
        style = (f'stroke="{C["planned"]}" stroke-opacity="{max(op_w, .8)}" stroke-dasharray="5 3.5"' if wk else
                 f'stroke="{C["accent2"]}" stroke-opacity="{max(op_s, .85)}"')
        sv.add(f'<path d="{d}" fill="none" {style} stroke-width="{sw}" stroke-linejoin="round"/>')
    used = {"weak" if e[2] else "strong" for e in P["edges"]}
    for i in sorted(P["nodes"], key=lambda i: (-node_r(P["nf"][i]), i)):
        glyph(sv, P["glyph"][i], pos[i][0], pos[i][1], node_r(P["nf"][i]))
        used.add(P["glyph"][i])
    areas = {}
    for c, (x, y_, w, h) in rects.items():
        hh = heads[c][2]
        areas[c] = (x + 6, y_ + hh + 4, x + w - 6, y_ + h - 6) if c in rows[0] else (x + 6, y_ + 6, x + w - 6, y_ + h - hh - 4)
    labels_l, missed = place_labels(P, pos, node_in, polys, lang, areas=areas,
                                    skip={i for i, *_ in labels}, taken0=[b for _, b, _, _ in labels],
                                    leaders0=[ld for *_, ld in labels if ld], obst=list(anchors.values()))
    labels += labels_l
    R_ = {i: _draw_r(P["glyph"][i], node_r(P["nf"][i])) for i in P["nodes"]}
    listed = [i for i, b_, s_, ld in labels if ld and any(_seg_circ(ld, pos[j], R_[j]) for j in P["nodes"] if j != i)]
    listed += [i for i in missed if i not in listed]
    labels = [lb for lb in labels if lb[0] not in listed]
    for i, box, s, lead in labels:
        if lead:
            sv.add(f'<line x1="{lead[0][0]:.1f}" y1="{lead[0][1]:.1f}" x2="{lead[1][0]:.1f}" y2="{lead[1][1]:.1f}" '
                   f'stroke="{C["text"]}" stroke-opacity=".75" stroke-width="1"/>')
    for i, box, s, lead in labels:
        sv.add(f'<rect x="{box[0]:.1f}" y="{box[1]:.1f}" width="{box[2] - box[0]:.1f}" height="{box[3] - box[1]:.1f}" rx="4" '
               f'fill="{C["bg"]}" fill-opacity=".94" stroke="{C["border"]}"/>')
        for k, ln in enumerate(s):
            sv.text(box[0] + 4, box[1] + 15 + LH * k, ln, FS, 700)
    y = fy + heights[0] + bus_h + heights[1] + 26
    y = legend(sv, lang, pad, y, W - 2 * pad, used, FS)
    y = sv.para(pad, y + 2, t["bus"], FS, W - 2 * pad, 20, fill=C["muted"])
    badges = sorted((lb for lb in labels if len(lb[2]) == 1 and lb[2][0].isdigit()), key=lambda lb: int(lb[2][0]))
    if badges:
        y = sv.para(pad, y + 2, t["key"] + "; ".join(f'{lb[2][0]} {short_name(P["N"][lb[0]], lang, 10 ** 6, FS)} · '
                                                     f'{t["facts"](P["nf"][lb[0]])}' for lb in badges) + ".",
                    FS, W - 2 * pad, 20, fill=C["text"])
    if listed:
        y = sv.para(pad, y + 2, t["listed"] + "; ".join(f'{short_name(P["N"][i], lang, 10 ** 6, FS)} · {t["facts"](P["nf"][i])}'
                                                       for i in sorted(listed, key=lambda i: (-P["deg"][i], i))) + ".",
                    FS, W - 2 * pad, 20, fill=C["text"])
    y = sv.para(pad, y + 2, t["more"](len(P["nodes"]) - len(labels) - len(listed)) + " " + _recon(P, t) + t["scope"](len(P["N"]) - len(P["nodes"])),
                FS, W - 2 * pad, 20, fill=C["muted"])
    sv.add(f'<line x1="{pad}" y1="{y:.1f}" x2="{W - pad}" y2="{y:.1f}" stroke="{C["border"]}"/>')
    y = sv.para(pad, y + 26, t["src"], FS, W - 2 * pad, 19, mono=True, fill=C["muted"]) + 6
    out = sv.svg(y, title, desc(P, lang, title))
    hdr = {}
    for c, (x, y_, w, h) in rects.items():
        hh = heads[c][2]
        hdr[c] = (x, y_, x + w, y_ + hh) if c in rows[0] else (x, y_ + h - hh, x + w, y_ + h)
    return out, {"P": P, "pos": pos, "rects": rects, "inner": node_in, "labels": labels, "missed": missed, "listed": listed,
                 "polys": polys, "op": (op_s, op_w), "headers": hdr}


def _recon(P, t) -> str:
    s = sum(1 for e in P["edges"] if not e[2])
    return t["recon"](s, P["n_links"], len(P["edges"]) - s, P["n_hyp"])


def link_map_svg(data: dict, lang: str = "en") -> str:
    return build_desktop(data, lang)[0]


def desc(P, lang, title):
    t = T[lang]
    parts = []
    for c in P["clusters"]:
        mem = sorted((i for i in P["nodes"] if P["cl"][i] == c["id"]), key=lambda i: (-P["deg"][i], i))
        names = ", ".join(f'{short_name(P["N"][i], lang, 10 ** 6, 16)} ({P["nf"][i]}, {P["deg"][i]})' for i in mem)
        parts.append(f'{c["name_ru" if lang == "ru" else "name_en"]}: {names}')
    nm = {c["id"]: c["name_ru" if lang == "ru" else "name_en"] for c in P["clusters"]}
    pr = _pairs(P)
    keys = sorted({(a, b) for a, b, _ in pr})
    bun = "; ".join(f"{nm[a]} — {nm[b]}: {t['bun'](pr[(a, b, False)], pr[(a, b, True)])}" for a, b in keys)
    return f"{title}. {t['sub']} {t['desc_n']}" + "; ".join(parts) + f". {t['desc_b']}{bun}."


# ------------------------------------------------------------------------------------------ phone
def link_map_mobile_svg(data: dict, lang: str = "en", W: int = 380) -> str:
    P, t = prepare(data), T[lang]
    sv = Svg(W)
    pad = 16
    s_cnt = sum(1 for e in P["edges"] if not e[2])
    title = t["title"](len(P["nodes"]), s_cnt, len(P["edges"]) - s_cnt)
    sv.text(pad, 36, t["kicker"], 13, 700, C["accent"], spacing=1.0)
    y = sv.para(pad, 68, title, 21, W - 2 * pad, 27, weight=700)
    y = sv.para(pad, y + 2, t["sub_m"] + " " + t["asof"](P["meta"]["as_of"]), 13, W - 2 * pad, 19, fill=C["muted"]) + 6
    cl, deg = P["cl"], P["deg"]
    inside, out = Counter(), defaultdict(Counter)
    for a, b, wk in P["edges"]:
        if cl[a] == cl[b]:
            inside[(cl[a], wk)] += 1
        else:
            out[cl[a]][cl[b]] += 1
            out[cl[b]][cl[a]] += 1
    short_c = {c["id"]: c.get("short_ru" if lang == "ru" else "short_en") or c["name_ru" if lang == "ru" else "name_en"]
               for c in P["all_clusters"]}
    tot_c = Counter("patents" if n["kind"] == "patent-application" else n["cluster"] for n in data["neurons"])
    used = set()
    iw = W - 2 * pad - 24
    for c in P["clusters"]:
        cid = c["id"]
        mem = sorted((i for i in P["nodes"] if cl[i] == cid), key=lambda i: (-deg[i], i))
        head = wrap(c["name_ru" if lang == "ru" else "name_en"], 14, iw, True)
        lines = [(t["count_m"](len(mem), tot_c[cid]), C["muted"]),
                 (t["inside_m"](inside[(cid, False)], inside[(cid, True)]), C["muted"])]
        if out[cid]:
            lines.append((t["out_m"] + " · ".join(f"{short_c[k]} {v}" for k, v in sorted(out[cid].items(), key=lambda kv: (-kv[1], kv[0]))), C["muted"]))
        hubs = [i for i in mem[:3] if deg[i] > 0]
        lines.append((t["hubs_m"] + ", ".join(f"{short_name(P['N'][i], lang, 10 ** 6, 13)} ({deg[i]})" for i in hubs)
                      if hubs else t["nohub_m"], C["text"]))
        body = [(ln, col) for s, col in lines for ln in wrap(s, 13, iw)]
        rows, cx, row_h, xs = 0, 0, 14, []
        for i in mem:
            r = min(node_r(P["nf"][i]) * .62, 5.5)
            wdt = 2 * _draw_r(P["glyph"][i], r) + 4
            if cx + wdt > iw:
                rows += 1
                cx = 0
            xs.append((i, cx + wdt / 2, rows, r))
            cx += wdt
        dots_h = (rows + 1) * row_h
        hh = 16 + 20 * len(head) + 8 + dots_h + 8 + 18 * len(body) + 6
        sv.add(f'<rect x="{pad}" y="{y:.1f}" width="{W - 2 * pad}" height="{hh:.1f}" rx="12" fill="{C["panel"]}" stroke="{C["border"]}"/>')
        ly = y + 24
        for ln in head:
            sv.text(pad + 12, ly, ln, 14, 700)
            ly += 20
        for i, dx, rw, r in xs:
            glyph(sv, P["glyph"][i], pad + 12 + dx, ly + 2 + rw * row_h, r)
            used.add(P["glyph"][i])
        ly += dots_h + 12
        for ln, col in body:
            sv.text(pad + 12, ly, ln, 13, fill=col)
            ly += 18
        y += hh + 10
    y = legend(sv, lang, pad, y + 18, W - 2 * pad, used, 13) + 2
    y = sv.para(pad, y, _recon(P, t) + t["scope_m"](len(P["N"]) - len(P["nodes"])), 13, W - 2 * pad, 19, fill=C["muted"])
    sv.add(f'<line x1="{pad}" y1="{y:.1f}" x2="{W - pad}" y2="{y:.1f}" stroke="{C["border"]}"/>')
    y = sv.para(pad, y + 22, t["src"], 13, W - 2 * pad, 19, mono=True, fill=C["muted"]) + 6
    return sv.svg(y, title, desc(P, lang, title))


# ------------------------------------------------------------------------------------------ metrics


# ------------------------------------------------------------------------------------------ metrics
def drawn_segments(polys):
    """The line pieces a reader sees: every polyline cut into segments, identical segments drawn once (a bundle is
    one line however many links it carries)."""
    seen = {}
    for pl in polys:
        for k in range(len(pl) - 1):
            a, b = tuple(pl[k]), tuple(pl[k + 1])
            if a != b:
                seen.setdefault(tuple(sorted((a, b))), None)
    return [list(sg) for sg in sorted(seen)]


def metrics(info: dict, before_svg: str | None = None) -> dict:
    P, pos, labels, inner = info["P"], info["pos"], info["labels"], info["inner"]
    R = {i: _draw_r(P["glyph"][i], node_r(P["nf"][i])) for i in P["nodes"]}
    boxes = [b for _, b, _, _ in labels]
    ll = [_box_gap(a, b) for a, b in itertools.combinations(boxes, 2)]
    ln = [_circ_box_gap(pos[j][0], pos[j][1], R[j], b) for i, b, _, _ in labels for j in P["nodes"] if j != i]
    nn = [math.dist(pos[a], pos[b]) - R[a] - R[b] for a, b in itertools.combinations(P["nodes"], 2)]
    outside = sum(1 for i in P["nodes"] if not (inner[P["cl"][i]][0] <= pos[i][0] - R[i] and
                                                pos[i][0] + R[i] <= inner[P["cl"][i]][0] + inner[P["cl"][i]][2] and
                                                inner[P["cl"][i]][1] <= pos[i][1] - R[i] and
                                                pos[i][1] + R[i] <= inner[P["cl"][i]][1] + inner[P["cl"][i]][3]))
    hdr_hits = sum(1 for pl in info["polys"] for s in range(len(pl) - 1) for h in info["headers"].values()
                   if _seg_box(pl[s], pl[s + 1], (h[0] + 1, h[1] + 1, h[2] - 1, h[3] - 1)))
    lead_hits = sum(1 for i, b, _, ld in labels if ld for j, b2, _, _ in labels if j != i and
                    _seg_box(ld[0], ld[1], (b2[0] + 1, b2[1] + 1, b2[2] - 1, b2[3] - 1)))
    top = _top_hubs(P)
    m = {"neurons": len(P["nodes"]), "edges": len(info["polys"]), "labels": len(labels),
         "top_hubs_labelled": f"{sum(1 for i, *_ in labels if i in top)}/{len(top)}",
         "missed": info["missed"], "nodes_outside_panel": outside, "edge_segments_through_headers": hdr_hits,
         "leader_through_label": lead_hits,
         "leaders_over_other_nodes": sum(1 for i, b, _, ld in labels if ld for j in P["nodes"] if j != i and _seg_circ(ld, pos[j], R[j])),
         "overlap_label_label": sum(g < 0 for g in ll), "overlap_label_node": sum(g < 0 for g in ln),
         "overlap_node_node": sum(g < 0 for g in nn), "min_label_gap": round(min(ll), 1),
         "min_label_node_gap": round(min(ln), 1), "min_node_gap": round(min(nn), 1),
         "crossings_drawn_after": crossings(drawn_segments(info["polys"])),
         "crossings_per_edge_after": crossings(info["polys"]),
         "opacity_strong": info["op"][0], "opacity_weak": info["op"][1],
         "contrast_strong_min": round(min(contrast(C["accent2"], C[s], info["op"][0]) for s in ("bg", "bg2", "panel", "panel_hi")), 2),
         "contrast_weak_min": round(min(contrast(C["planned"], C[s], info["op"][1]) for s in ("bg", "bg2", "panel", "panel_hi")), 2)}
    if before_svg:
        segs = []
        for mt in re.finditer(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="(#[0-9A-Fa-f]+)" '
                              r'stroke-opacity="[.\d]+" stroke-width="(?:\.9|1)"', before_svg):
            if mt.group(5).upper() in (C["accent2"], C["planned"]):
                x1, y1, x2, y2 = map(float, mt.groups()[:4])
                segs.append([(x1, y1), (x2, y2)])
        m["edges_before"] = len(segs)
        m["crossings_drawn_before"] = crossings(drawn_segments(segs))
        m["crossings_per_edge_before"] = crossings(segs)
    return m


