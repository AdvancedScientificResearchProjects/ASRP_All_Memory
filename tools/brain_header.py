# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""brain_header — the hero-banner of the ASRP memory map: a brain whose lobes are directions, with the memory's own
connectome inside and one synapse (a fact and the line of its source) below. Accepted by the owner on 2026-12-24.

render(memory, lang, mobile, layout) -> str   SVG text; `memory` is the exported memory.json dict
place(memory, stored) -> dict                 node places, kept in docs/data/header-layout.json

Places are stored so that the picture stays the same picture: a neuron that is already in the file keeps its place, a new
one gets free space in its lobe (near the neurons it is linked to), a removed one is dropped. `build_public.py` writes the
file; when nothing is new, nothing is computed. A new direction tag needs a lobe and a name here, else the build stops.
"""
from __future__ import annotations

import hashlib
import math
import re

from public_figures import STATUSES, T, _title_lines, link_glyph
from svg_engine import C, DESKTOP_W, PHONE_W, THEME, Canvas, LayoutError, text_w, wrap

# Fixed order front -> top -> back: (lobe, direction tags). Neurons without a tag are in the cerebellum ("none").
LOBES = [("rnd", ["rnd"]), ("business", ["business-ip", "uap"]), ("education", ["education"]), ("commerce", ["commerce"]),
         ("media", ["media"]), ("hyperbolic", ["hyperbolic-field"]), ("dreams", ["consciousness-dreams", "consciousness"]),
         ("science", ["science"]), ("journal", ["school-media-journal"])]
NAMES = {
    "rnd": ("Research and development", "Исследования и разработки"),
    "business": ("Business, IP and UAP", "Бизнес, ИС и UAP"),
    "education": ("Education and courses", "Обучение и курсы"),
    "commerce": ("Commerce", "Коммерция"),
    "media": ("Media and channels", "Медиа и каналы"),
    "hyperbolic": ("Hyperbolic field", "Гиперболическое поле"),
    "dreams": ("Consciousness and dreams", "Сознание и сновидения"),
    "science": ("Science and publications", "Наука и публикации"),
    "journal": ("School, media, journal", "Школа, медиа, журнал"),
    "none": ("Company, people and general", "Компания, люди и общее"),
}
LOBE_OF = {t: k for k, ts in LOBES for t in ts} | {None: "none"}
KEYS = [k for k, _ in LOBES] + ["none"]
ST_COL = {"proven": C["accent"], "stated": C["text"], "open": C["planned"], "refuted": C["blocked"]}
X = {"en": {"fact": "FACT", "source": "SOURCE", "neur": "neurons", "dot": "Dot = neuron, by its most frequent status"}, "ru": {"fact": "ФАКТ", "source": "ИСТОЧНИК", "neur": "нейроны", "dot": "Точка = нейрон; вид = частый статус"}}
K = .0044    # node radius per sqrt(facts + 1), brain units
R_MIN = .0135  # the smallest node with facts: its status shape must stay visible (2.7 px on the desktop)
TWIST = .30  # lobe borders bend like sulci


def h01(s: str, k: int = 0) -> float:
    d = hashlib.sha256(s.encode()).digest()
    return int.from_bytes(d[4 * k:4 * k + 4], "big") / 2 ** 32


def node_r(nf: int) -> float:
    """Node radius in brain units: area grows with the public facts, above the floor R_MIN."""
    return max(K * math.sqrt(nf + 1), R_MIN) if nf else K * 1.5


def _cerebrum():
    pts = []
    for i in range(240):
        t = 2 * math.pi * i / 240
        s, c = math.sin(t), math.cos(t)
        g = 1 + (.028 * math.sin(9 * t) if s < 0 else 0)
        pts.append((c * g, s * (.74 if s < 0 else .44) * g))
    return pts


CEREBRUM = _cerebrum()
FAN = (.08, .17)
CB = (.56, .60, .50, .29)  # cerebellum ellipse: cx, cy, rx, ry
STEM = [(.02, .36), (.26, .36), (.30, .93), (.16, .93)]


def _inside(poly, x, y):
    ins = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            ins = not ins
    return ins


def _seg_d(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy or 1)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def phi(x, y):
    return (math.atan2(y - FAN[1], x - FAN[0]) - math.pi / 2) % (2 * math.pi)  # 0 = down, grows front -> top -> back


RIM = sorted((phi(x, y), math.hypot(x - FAN[0], y - FAN[1])) for x, y in CEREBRUM)


def rim_r(a):
    a %= 2 * math.pi
    for i in range(len(RIM)):
        a1, r1 = RIM[i]
        a0, r0 = RIM[i - 1] if i else (RIM[-1][0] - 2 * math.pi, RIM[-1][1])
        if a0 <= a <= a1:
            return r0 + (r1 - r0) * (a - a0) / ((a1 - a0) or 1)
    return RIM[0][1]


def at(a, r):
    return FAN[0] + r * math.cos(a + math.pi / 2), FAN[1] + r * math.sin(a + math.pi / 2)


def bend(a, t):
    """Point of border `a` at relative depth t (0 = centre, 1 = rim)."""
    b = a + TWIST * math.sin(math.pi * t)
    return at(b, rim_r(b) * t)


def unbent(x, y):
    a = phi(x, y)
    t = min(1.0, math.hypot(x - FAN[0], y - FAN[1]) / rim_r(a))
    return (a - TWIST * math.sin(math.pi * t)) % (2 * math.pi)


def grid() -> tuple[list, list]:
    """Candidate places: all points of a fixed lattice, and those inside the cerebrum with their lobe angle."""
    pts = [(i * .0125 + (.00625 if j % 2 else 0), j * .0108) for j in range(-74, 90) for i in range(-84, 86)]
    return pts, [(x, y, unbent(x, y)) for x, y in pts if _inside(CEREBRUM, x, y)]


def cut_angles(mem: dict) -> list:
    """Lobe area ~ number of neurons, with a floor so that a small lobe stays readable."""
    ang = sorted(a for _, _, a in grid()[1])
    w = [max(len(mem[k]), 9) for k, _ in LOBES]
    out, acc = [0.0], 0
    for v in w[:-1]:
        acc += v
        out.append(round(ang[round(acc / sum(w) * len(ang))], 4))
    return out + [2 * math.pi]


def borders(cuts: list) -> list:
    return [[bend(a, t / 14) for t in range(15)] for a in cuts]


def members(memory: dict) -> dict:
    """{lobe: [neuron ids]} in KEYS order; stops on a direction tag that has no lobe."""
    unknown = sorted({str(n["direction"]) for n in memory["neurons"]} - {str(t) for t in LOBE_OF})
    if unknown:
        raise LayoutError(f"tools/brain_header.py: direction tag without a lobe and a name: {', '.join(unknown)}")
    return {k: [n["id"] for n in memory["neurons"] if LOBE_OF[n["direction"]] == k] for k in KEYS}


def facts_of(memory: dict) -> dict:
    return {n["id"]: sum(n["facts"].values()) for n in memory["neurons"]}


def pairs(memory: dict, links: list) -> list:
    """Unique neuron pairs; a link to a fact counts for the fact's neuron (as on the link map)."""
    home = {n["id"]: n["id"] for n in memory["neurons"]} | {f["id"]: f["neuron"] for f in memory["facts"]}
    return sorted({tuple(sorted((home[l["from"]], home[l["to"]]))) for l in links if home[l["from"]] != home[l["to"]]})


def lobe_cells(cuts: list) -> dict:
    """{lobe: [(x, y, distance to the nearest edge)]}"""
    out, bs = {k: [] for k in KEYS}, borders(cuts)
    seg = lambda x, y, pts: min(_seg_d(x, y, *pts[i], *pts[i + 1]) for i in range(len(pts) - 1))
    ring = CEREBRUM[::2] + [CEREBRUM[0]]
    pts, inside = grid()
    for x, y, a in inside:
        i = max(j for j in range(len(LOBES)) if cuts[j] <= a)
        d = min(seg(x, y, ring), seg(x, y, bs[i]), seg(x, y, bs[(i + 1) % len(LOBES)]),
                math.hypot(x - FAN[0], y - FAN[1]) - .05)
        out[LOBES[i][0]].append((x, y, d))
    for x, y in pts:
        q = math.hypot((x - CB[0]) / CB[2], (y - CB[1]) / CB[3])
        if q < 1 and not _inside(CEREBRUM, x, y):
            out["none"].append((x, y, min((1 - q) * CB[3], seg(x, y, ring))))
    return out


def place(memory: dict, stored: dict | None) -> dict:
    """The layout file: stored places first; each new neuron goes to the best free cell of its lobe."""
    mem, nf = members(memory), facts_of(memory)
    lobe = {i: k for k, ids in mem.items() for i in ids}
    if stored and len(stored["cuts"]) != len(LOBES):
        stored = None  # the set of lobes changed: a new picture
    cuts = stored["cuts"] if stored else cut_angles(mem)[:-1]   # start angle of each lobe
    pos = {i: (v["x"], v["y"]) for i, v in (stored["nodes"] if stored else {}).items() if lobe.get(i) == v["lobe"]}
    if len(pos) < len(lobe):
        cells = lobe_cells(cuts)
        nb = {i: set() for i in lobe}
        for a, b in pairs(memory, memory["links"]):
            nb[a].add(b)
            nb[b].add(a)
        r = {i: node_r(nf[i]) for i in lobe}
        for k, ids in mem.items():
            for i in sorted((i for i in ids if i not in pos), key=lambda i: (-nf[i], -len(nb[i]), i)):
                near = [(*pos[j], r[j]) for j in ids if j in pos]
                pull = [pos[j] for j in sorted(nb[i]) if j in pos]
                best, top, room = None, -1e9, 0.0
                for x, y, edge in cells[k]:
                    gap = min([edge - r[i] - .012] + [math.hypot(x - qx, y - qy) - r[i] - qr - .008 for qx, qy, qr in near])
                    s = min(gap, .038)  # beyond a comfortable gap only the links decide: clusters, not a lattice
                    if gap >= 0:
                        s += (.012 * sum(math.exp(-3 * math.hypot(x - px, y - py)) for px, py in pull) / max(1, len(pull))
                              + .006 * h01(f"{i}|{x:.3f}|{y:.3f}"))
                    if s > top:
                        best, top, room = (x, y), s, gap
                if room < 0:
                    raise LayoutError(f"header: no free place for {i!r} in lobe {k!r}; delete docs/data/header-layout.json to lay out again")
                pos[i] = (round(best[0], 4), round(best[1], 4))
    return {"about": "Node places of the header picture (tools/brain_header.py), brain units. Written by tools/build_public.py; "
                     "known neurons do not move.",
            "cuts": cuts, "nodes": {i: {"lobe": lobe[i], "x": pos[i][0], "y": pos[i][1]} for i in sorted(pos)}}


def node(cv: Canvas, x: float, y: float, r: float, st: str | None) -> None:
    if st is None:
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(r * .8, 1.3):.1f}" fill="{C["muted"]}" fill-opacity=".55"/>')
    elif st == "proven":
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 2:.1f}" fill="{C["accent"]}" fill-opacity=".10"/>'
               f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{C["accent"]}" stroke="{C["bg"]}" stroke-width=".8"/>')
    elif st == "stated":
        sw = max(1.1, r * .34)
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(r - sw / 2, 1):.1f}" fill="{C["bg"]}" stroke="{C["text"]}" '
               f'stroke-width="{sw:.1f}"/>')
    elif st == "open":
        sw = max(1.1, r * .3)
        cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(r - sw / 2, 1):.1f}" fill="{C["bg"]}" stroke="{C["planned"]}" '
               f'stroke-width="{sw:.1f}" stroke-dasharray="2.4 1.8"/>')
    else:
        q = r * 1.2
        cv.add(f'<path d="M{x:.1f} {y - q:.1f}L{x + q:.1f} {y:.1f}L{x:.1f} {y + q:.1f}L{x - q:.1f} {y:.1f}Z" '
               f'fill="{C["blocked"]}" stroke="{C["bg"]}" stroke-width=".8"/>')


def flow_chips(cv: Canvas, items, x0: float, y: float, maxx: float) -> float:
    """items: (glyph(cv, gx, gy) | None, label, colour). Returns the bottom y."""
    x = x0
    for glyph, label, col in items:
        wc = text_w(label, 14, True) + (40 if glyph else 26)
        if x > x0 and x + wc > maxx:
            x, y = x0, y + 38
        cv.add(f'<rect x="{x:.0f}" y="{y:.0f}" width="{wc:.0f}" height="30" rx="15" fill="{C["bg"]}" '
               f'stroke="{col}" stroke-opacity=".65" stroke-width="1.4"/>')
        if glyph:
            glyph(cv, x + 16, y + 15)
        cv.text(x + (30 if glyph else 13), y + 20, label, 14, weight=700, fill=col)
        x += wc + 8
    return y + 30


def soma(cv: Canvas, x: float, y: float, r: float, col: str, seed: str, a0: float, a1: float, nb: int, ln: float) -> None:
    d1 = d2 = ""
    for i in range(nb):
        a = math.radians(a0 + (a1 - a0) * (i + .5 + (h01(seed, i) - .5) * .5) / nb)
        L_ = ln * (.75 + .5 * h01(seed + "l", i))
        sx, sy = x + r * .9 * math.cos(a), y + r * .9 * math.sin(a)
        b = a + (h01(seed + "b", i) - .5) * .7
        mx_, my_ = x + (r + L_ * .6) * math.cos(b), y + (r + L_ * .6) * math.sin(b)
        d1 += f'M{sx:.1f} {sy:.1f}Q{x + (r + L_ * .3) * math.cos(a):.1f} {y + (r + L_ * .3) * math.sin(a):.1f} {mx_:.1f} {my_:.1f}'
        for sg in (-1, 1):
            c = b + sg * (.35 + .3 * h01(seed + "t", i + (5 if sg > 0 else 0)))
            d2 += f'M{mx_:.1f} {my_:.1f}L{mx_ + L_ * .42 * math.cos(c):.1f} {my_ + L_ * .42 * math.sin(c):.1f}'
    cv.add(f'<path d="{d1}" fill="none" stroke="{col}" stroke-opacity=".8" stroke-width="3.2" stroke-linecap="round"/>'
           f'<path d="{d2}" fill="none" stroke="{col}" stroke-opacity=".65" stroke-width="1.7" stroke-linecap="round"/>'
           f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 1.5:.1f}" fill="{col}" fill-opacity=".08"/>'
           f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{C["panel"]}" stroke="{col}" stroke-width="3"/>'
           f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .42:.1f}" fill="{col}"/>')


def axon(cv: Canvas, x1, y1, x2, y2) -> None:
    """Fact soma edge (x1,y1) -> source soma edge (x2,y2): myelinated axon, terminal bulb, cleft, receptor."""
    L_ = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L_, (y2 - y1) / L_
    P = lambda t, o=0: (x1 + ux * t - uy * o, y1 + uy * t + ux * o)
    cleft = L_ * .62
    a, b = P(0), P(cleft - 16)
    cv.add(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{C["accent"]}" stroke-width="3"/>')
    n = max(2, int((cleft - 40) // 46))
    seg = (cleft - 40) / n
    for i in range(n):
        p, q = P(14 + i * seg), P(14 + (i + 1) * seg - 8)
        cv.add(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{C["accent"]}" '
               f'stroke-opacity=".55" stroke-width="9" stroke-linecap="round"/>')
    bx, by = P(cleft - 10)
    cv.add(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="9" fill="{C["accent"]}"/>')
    for t, o in ((3, -5), (5, 1), (3, 6), (8, -2), (8, 4)):
        vx, vy = P(cleft + t, o)
        cv.add(f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="1.6" fill="{C["text"]}"/>')
    c0, c1, cm = P(cleft + 14, -12), P(cleft + 14, 12), P(cleft + 22)
    cv.add(f'<path d="M{c0[0]:.1f} {c0[1]:.1f}Q{cm[0]:.1f} {cm[1]:.1f} {c1[0]:.1f} {c1[1]:.1f}" fill="none" '
           f'stroke="{C["accent2"]}" stroke-width="4" stroke-linecap="round"/>')
    r0, r1 = P(cleft + 18), P(L_)
    cv.add(f'<line x1="{r0[0]:.1f}" y1="{r0[1]:.1f}" x2="{r1[0]:.1f}" y2="{r1[1]:.1f}" stroke="{C["accent2"]}" stroke-width="3.2"/>')


def example(memory: dict) -> dict:
    """The documented project fact, sayable outside, with a path:line source, whose wording + path is shortest (tie: id)."""
    kind = {n["id"]: n["kind"] for n in memory["neurons"]}
    c = [f for f in memory["facts"] if f["status"] == "proven" and f["external"] == "ok" and kind[f["neuron"]] == "project"
         and f["say_en"] and f["say_ru"] and re.fullmatch(r"[^ ]+:\d+", f["source"] or "")]
    if not c:
        raise LayoutError("tools/brain_header.py: no documented project fact with a path:line source for the synapse strip")
    return min(c, key=lambda f: (len(f["say_en"]) + len(f["source"]), f["id"]))


# label places on the desktop, hand-set for the fixed lobe order; the build stops if two labels overlap
SPOT = {"rnd": (36, 372, "start"), "business": (24, 236, "start"), "education": (24, 128, "start"), "commerce": (128, 62, "start"),
        "media": (252, 34, "start"), "hyperbolic": (404, 34, "start"), "dreams": (562, 104, "start"),
        "science": (580, 208, "start"), "journal": (580, 290, "start"), "none": (580, 384, "start")}


class Header:
    """One picture: data, language and canvas width."""

    def __init__(self, memory: dict, lang: str, layout: dict):
        self.lang, self.L, self.t, self.x = lang, int(lang == "ru"), T[lang], X[lang]
        self.n, self.as_of = memory["meta"]["counts"], memory["meta"]["as_of"]
        self.nf, self.mem = facts_of(memory), members(memory)
        # plurality of a neuron's facts; a tie goes to the first in STATUSES
        self.st = {n["id"]: max(STATUSES, key=lambda s: n["facts"][s]) if self.nf[n["id"]] else None for n in memory["neurons"]}
        self.strong, self.weak = pairs(memory, memory["links"]), pairs(memory, memory["hypotheses"])
        self.cuts = layout["cuts"] + [2 * math.pi]
        self.borders = borders(layout["cuts"])
        self.pos = {i: (v["x"], v["y"]) for i, v in layout["nodes"].items()}
        self.ex = example(memory)
        self.say = re.sub(r"(\d) г\.", "\\1\u00a0г.", self.ex[f"say_{lang}"].replace(" - ", " — "))

    def rim_point(self, j: int, depth: float, part: float = .5) -> tuple[float, float]:
        a = self.cuts[j] + (self.cuts[j + 1] - self.cuts[j]) * part
        return at(a, rim_r(a) * depth)

    def brain(self, cv: Canvas, ox: float, oy: float, s: float, badges: bool) -> None:
        U = lambda p: (ox + p[0] * s, oy + p[1] * s)
        path = lambda pts: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in map(U, pts))
        cv.add(f'<path d="{path(STEM)}Z" fill="{C["panel"]}" stroke="{C["border"]}" stroke-width="1.5" stroke-linejoin="round"/>')
        cx, cy = U(CB[:2])
        cv.add(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{CB[2] * s:.1f}" ry="{CB[3] * s:.1f}" fill="{C["panel"]}" '
               f'stroke="{C["border"]}" stroke-width="1.5"/>')
        for i in range(len(LOBES)):
            a0, a1 = self.cuts[i], self.cuts[i + 1]
            nxt = self.borders[(i + 1) % len(LOBES)]
            pts = self.borders[i] + [at(a, r) for a, r in RIM if a0 < a < a1] + nxt[::-1]
            cv.add(f'<path d="{path(pts)}Z" fill="{C["panel_hi"] if i % 2 else C["panel"]}" stroke="{C["border"]}" '
                   f'stroke-width="1.2" stroke-linejoin="round"/>')
        cv.add(f'<path d="{path(CEREBRUM)}Z" fill="none" stroke="{C["accent2"]}" stroke-opacity=".55" stroke-width="2" stroke-linejoin="round"/>')
        P = {i: U(p) for i, p in self.pos.items()}

        def curves(links, b):
            d = ""
            for a, c in links:
                (ax, ay), (bx, by) = P[a], P[c]
                g = b if h01(a + c) < .5 else -b
                d += f'M{ax:.1f} {ay:.1f}Q{(ax + bx) / 2 - (by - ay) * g:.1f} {(ay + by) / 2 + (bx - ax) * g:.1f} {bx:.1f} {by:.1f}'
            return d
        w = s / 210
        cv.add(f'<path d="{curves(self.weak, .12)}" fill="none" stroke="{C["planned"]}" stroke-opacity=".34" stroke-width="{.7 * w:.2f}" '
               f'stroke-dasharray="3 3"/>')
        cv.add(f'<path d="{curves(self.strong, .10)}" fill="none" stroke="{C["accent2"]}" stroke-opacity=".30" stroke-width="{1.0 * w:.2f}"/>')
        for b in self.borders:  # sulci again above the links, so that the lobes stay visible
            cv.add(f'<path d="{path(b)}" fill="none" stroke="{C["accent"]}" stroke-opacity=".5" stroke-width="{1.3 * w:.2f}" stroke-linecap="round"/>')
        for i in sorted(P, key=lambda i: (-self.nf[i], i)):
            node(cv, *P[i], node_r(self.nf[i]) * s, self.st[i])
        if badges:
            for j, k in enumerate(KEYS):
                p = self.rim_point(j, .9) if k != "none" else (.80, .72)
                x, y = U(p)
                cv.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9.5" fill="{C["bg"]}" stroke="{C["implemented"]}" stroke-width="1.3"/>')
                cv.text(x, y + 4.4, str(j + 1), 12, weight=700, fill=C["implemented"], anchor="middle")

    def labels(self, cv: Canvas, ox: float, oy: float, s: float) -> None:
        U = lambda p: (ox + p[0] * s, oy + p[1] * s)
        boxes = []
        for j, k in enumerate(KEYS):
            x, y, anchor = SPOT[k]
            lines = wrap(NAMES[k][self.L], 14, max([132] + [text_w(w, 14, True) + 2 for w in NAMES[k][self.L].split()]), True)
            num = self.t["neurons"](len(self.mem[k]))
            wd = max([text_w(t, 14, True) for t in lines] + [text_w(num, 14)])
            box = (x - 3, y - 14, x + wd + 3, y + 17 * len(lines) + 5)
            for b in boxes:
                if box[0] < b[2] and b[0] < box[2] and box[1] < b[3] and b[1] < box[3]:
                    raise LayoutError(f"header: the label of lobe {k!r} overlaps another one")
            boxes.append(box)
            tx, ty = U(self.rim_point(j, .97, .14 if k == "journal" else .5)) if k != "none" else U((1.03, .64))
            sx = min(max(tx, box[0]), box[2]); sy = min(max(ty, box[1]), box[3])
            cv.add(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{C["muted"]}" stroke-opacity=".7" stroke-width="1"/>'
                   f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="2.6" fill="{C["muted"]}"/>')
            for t in lines:
                cv.text(x, y, t, 14, weight=700, anchor=anchor)
                y += 17
            cv.text(x, y, num, 14, fill=C["muted"], anchor=anchor)

    def short_source(self) -> str:
        """The source shown in the strip: the last folder, the file and the line; the full path is in the description."""
        path, line = self.ex["source"].rsplit(":", 1)
        return "…/" + "/".join(path.split("/")[-2:]) + ":" + line

    def strip(self, cv: Canvas, y: float) -> float:
        """One thin synapse: fact -> source:line."""
        x_, W = self.x, cv.w
        cv.add(f'<line x1="{28 if W > 400 else 20}" y1="{y:.1f}" x2="{W - (28 if W > 400 else 20)}" y2="{y:.1f}" stroke="{C["border"]}"/>')
        if W == DESKTOP_W:
            ay = y + 62
            cv.text(28, y + 26, x_["fact"], 14, weight=700, fill=C["accent"], spacing=1.2)
            xf = 28 + text_w(x_["fact"], 14, True) + 1.2 * len(x_["fact"]) + 10
            cv.text(xf, y + 26, self.say, 15, weight=700, maxw=480)
            src = self.short_source()
            cv.text(W - 28, y + 26, src, 14, mono=True, fill=C["text"], anchor="end", maxw=360)
            cv.text(W - 28 - text_w(src, 14, mono=True) - 12, y + 26, x_["source"], 14, weight=700, fill=C["accent2"], anchor="end", spacing=1.2)
            axon(cv, 60, ay, W - 60, ay)
            soma(cv, 48, ay, 12, C["accent"], "fact", 110, 250, 4, 13)
            soma(cv, W - 48, ay, 12, C["accent2"], "source", -70, 70, 4, 13)
            return ay + 30
        p = 20
        cv.text(p, y + 26, x_["fact"], 13, weight=700, fill=C["accent"], spacing=1.2)
        yy = cv.para(p, y + 46, self.say, 14, W - 2 * p, 19, weight=700)
        ay = yy + 6
        axon(cv, p + 28, ay, W - p - 28, ay)
        soma(cv, p + 17, ay, 11, C["accent"], "fact", 110, 250, 4, 8)
        soma(cv, W - p - 17, ay, 11, C["accent2"], "source", -70, 70, 4, 8)
        cv.text(p, ay + 40, x_["source"], 13, weight=700, fill=C["accent2"], spacing=1.2)
        cv.text(p, ay + 60, self.short_source(), 12, mono=True, maxw=W - 2 * p)
        return ay + 72

    def items(self) -> list:
        st = [((lambda cv, gx, gy, s=s: node(cv, gx, gy, 5.5, s)), f'{self.n[s]} {self.t["st"][s]}', ST_COL[s]) for s in STATUSES]
        return st + [((lambda cv, gx, gy: link_glyph(cv, False, gx - 8, gy, 16)), self.t["links"](self.n["strong"]), C["accent2"]),
                     ((lambda cv, gx, gy: link_glyph(cv, True, gx - 8, gy, 16)), self.t["hyp"](self.n["weak"]), C["planned"])]

    def column(self, cv: Canvas, x: float, y: float) -> float:
        for it in self.items():
            y = flow_chips(cv, [it], x, y, cv.w) + 8
        return y

    def asof(self, cv: Canvas, x: float, y: float) -> float:
        cv.text(x, y, self.t["asof"](self.as_of), 14, weight=700, fill=C["implemented"])
        return y + 8

    def desc(self) -> str:
        t, n, ru = self.t, self.n, self.lang == "ru"
        lob = "; ".join(f'{NAMES[k][self.L]}: {t["neurons"](len(self.mem[k]))}, {t["facts"](sum(self.nf[i] for i in self.mem[k]))}' for k in KEYS)
        st = "; ".join(f'{t["st_long"][s]}: {n[s]}' for s in STATUSES)
        how = ("Мозг, вид сбоку; внутри — коннектом памяти. Доли — направления: при раскладке доля тем больше, чем больше в ней "
               "нейронов, у малых есть нижний предел; нейроны без метки направления (компания, люди и общее) — в мозжечке. Точка — "
               "нейрон: площадь растёт с числом публичных фактов (у самых малых — один размер), форма и цвет — самый частый статус его "
               "фактов, при равенстве — первый по порядку: голубой диск — задокументировано, белое кольцо — заявлено, серое пунктирное "
               "кольцо — открыто, красный ромб — опровергнуто; малая серая точка — нет публичных фактов. Фиолетовые линии — "
               "курируемые связи, серые пунктирные — предполагаемые связи; несколько связей одной пары — одна линия. Внизу синапс: факт и строка "
               "его источника" if ru else
               "A side view of a brain with the memory's connectome inside. Lobes are directions: at layout time more neurons gave a "
               "larger lobe, small lobes have a minimum; neurons without a direction tag (company, people and general) are in the "
               "cerebellum. A dot is a neuron: its area grows with its public facts (the smallest share one size), shape and colour "
               "show the most frequent status of its facts, a tie goes to the first in this order: cyan disc documented, white ring "
               "stated, grey dashed ring open, red diamond refuted; a small grey dot has no public facts. Violet lines are curated "
               "links, grey dashed lines are suggested links; several links of one pair are one line. Below, one synapse: a fact and the "
               "line of its source")
        return (f'{t["title"]}. {t["sub"]}. {t["neurons"](n["neurons"])}, {t["facts"](n["facts"])} ({st}); {t["links"](n["strong"])}; '
                f'{t["hyp"](n["weak"])}. {how}: {self.say.rstrip(".")} ({self.ex["id"]}) — {self.ex["source"]}. {lob}. {t["asof"](self.as_of)}.')

    def desktop(self) -> str:
        cv, t = Canvas(DESKTOP_W, THEME), self.t
        ox, oy, s = 344, 236, 204
        self.brain(cv, ox, oy, s, False)
        self.labels(cv, ox, oy, s)
        x0 = 724
        y = 40
        cv.text(DESKTOP_W - 28, y, t["corner"], 15, weight=700, fill=C["accent"], anchor="end")
        for ln in _title_lines(t["title"], 32, DESKTOP_W - x0 - 24):
            cv.text(x0, y + 38, ln, 32, weight=700, maxw=DESKTOP_W - x0 - 20)
            y += 40
        y = cv.para(x0, y + 28, t["sub"], 14, DESKTOP_W - x0 - 24, 19, fill=C["muted"])
        y = self.column(cv, x0, y - 4)
        y = max(self.asof(cv, x0, y + 16), oy + .93 * s)
        cv.text(28, y - 4, self.x["dot"], 14, fill=C["muted"], maxw=330)
        return cv.svg(self.strip(cv, y + 12), t["title"], self.desc())

    def mobile(self) -> str:
        cv, t = Canvas(PHONE_W, THEME), self.t
        y = 36
        cv.text(PHONE_W - 20, y, t["corner"], 15, weight=700, fill=C["accent"], anchor="end")
        for ln in _title_lines(t["title"], 32, PHONE_W - 90):
            cv.text(20, y + 8, ln, 32, weight=700, maxw=PHONE_W - 90)
            y += 37
        y = cv.para(20, y + 2, t["sub"], 14, PHONE_W - 40, 19, fill=C["muted"])
        s = 166
        self.brain(cv, 186, y + .76 * s, s, True)
        y = flow_chips(cv, self.items(), 20, y + 1.72 * s, PHONE_W - 16) + 24
        cv.text(20, y, self.x["dot"], 13, fill=C["muted"], maxw=PHONE_W - 40)
        y += 26
        cv.text(PHONE_W - 20, y, self.x["neur"], 13, fill=C["muted"], anchor="end")
        for j, k in enumerate(KEYS):
            y += 23
            cv.add(f'<circle cx="30" cy="{y - 4.5:.1f}" r="9.5" fill="{C["bg"]}" stroke="{C["implemented"]}" stroke-width="1.2"/>')
            cv.text(30, y, str(j + 1), 12, weight=700, fill=C["implemented"], anchor="middle")
            cv.text(48, y, NAMES[k][self.L], 14, maxw=270)
            cv.text(PHONE_W - 20, y, str(len(self.mem[k])), 14, weight=700, anchor="end")
        y = self.asof(cv, 20, y + 30)
        return cv.svg(self.strip(cv, y + 6), t["title"], self.desc())


def render(memory: dict, lang: str, mobile: bool, layout: dict) -> str:
    h = Header(memory, lang, layout)
    return h.mobile() if mobile else h.desktop()
