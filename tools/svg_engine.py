#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""svg_engine — the ASRP figure engine, ported from ASRP_Research_Hub (no change to its logic).

Ported verbatim (hub commit 733df40):
  * tools/build_hub_figures.py L47–164: DejaVu Sans width tables, text_w, wrap, plural_ru, Canvas (floor and fit guards
    that ABORT the build — never clip), and header()/footer() L446–464 (only the kicker text differs);
  * tools/build_visuals.py: est, est_label, txt, _icon (navigation icons) and the icon set.
Colours and fonts come by token name from tools/theme/asrp-dark.json (a byte copy of the hub theme). No hex literal
lives in this file: every colour is THEME["colors"][<token>].
"""
from __future__ import annotations

import json
import math
from html import escape
from pathlib import Path

THEME = json.loads((Path(__file__).resolve().parent / "theme" / "asrp-dark.json").read_text(encoding="utf-8"))
C, FONTS = THEME["colors"], THEME["fonts"]

# DejaVu Sans advance widths (1/1000 em), regular and bold — the widest common fallback font,
# so a label that fits here also fits in Arial/Helvetica/Liberation. Measured once from DejaVuSans*.ttf.
_CH = ' !"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдежзийклмнопрстуфхцчшщъыьэюяёЁ·—–→←↔…×✓○●◆▲■□◇△“”«»№'
_WR = [318, 401, 460, 838, 636, 950, 780, 275, 390, 390, 500, 838, 318, 361, 318, 337, 636, 636, 636, 636, 636, 636, 636, 636, 636, 636, 337, 337, 838, 838, 838, 531, 1000, 684, 686, 698, 770, 632, 575, 775, 752, 295, 295, 656, 557, 863, 748, 787, 603, 787, 695, 635, 611, 732, 684, 989, 685, 611, 685, 390, 337, 390, 838, 500, 500, 613, 635, 550, 635, 615, 352, 635, 634, 278, 278, 579, 278, 974, 634, 612, 635, 635, 411, 521, 392, 634, 592, 818, 592, 592, 525, 636, 337, 636, 838, 684, 686, 686, 610, 781, 632, 1077, 641, 748, 748, 710, 752, 863, 752, 787, 752, 603, 698, 611, 609, 861, 685, 776, 686, 1069, 1094, 833, 882, 686, 698, 1080, 695, 613, 617, 589, 525, 691, 615, 901, 532, 650, 650, 604, 639, 754, 654, 612, 654, 635, 550, 583, 592, 855, 592, 681, 591, 915, 942, 707, 790, 589, 549, 842, 602, 615, 632, 318, 1000, 500, 838, 838, 838, 1000, 838, 838, 873, 873, 769, 769, 945, 945, 769, 769, 518, 518, 612, 612, 1040]
_WB = [348, 456, 521, 838, 696, 1002, 872, 306, 457, 457, 523, 838, 380, 415, 380, 365, 696, 696, 696, 696, 696, 696, 696, 696, 696, 696, 400, 400, 838, 838, 838, 580, 1000, 774, 762, 734, 830, 683, 683, 821, 837, 372, 372, 775, 637, 995, 837, 850, 733, 850, 770, 720, 682, 812, 774, 1103, 771, 724, 725, 457, 365, 457, 838, 500, 500, 675, 716, 593, 716, 678, 435, 716, 712, 343, 343, 665, 343, 1042, 712, 687, 716, 716, 493, 595, 478, 712, 652, 924, 645, 652, 582, 712, 365, 712, 838, 774, 762, 762, 637, 891, 683, 1224, 710, 837, 837, 817, 831, 995, 837, 850, 837, 733, 734, 682, 771, 992, 771, 928, 808, 1235, 1326, 939, 1036, 762, 734, 1174, 770, 675, 698, 633, 522, 808, 678, 995, 581, 701, 701, 679, 732, 817, 691, 687, 691, 716, 593, 580, 652, 992, 645, 741, 687, 1062, 1105, 751, 904, 632, 593, 972, 642, 678, 683, 380, 1000, 500, 838, 838, 838, 1000, 838, 838, 873, 873, 769, 769, 945, 945, 769, 769, 657, 657, 646, 646, 1203]

_W_REG = dict(zip(_CH, _WR))
_W_BOLD = dict(zip(_CH, _WB))
_W_REG['\u00a0'], _W_BOLD['\u00a0'] = _W_REG[' '], _W_BOLD[' ']

DESKTOP_W, PHONE_W = 1000, 380
# GitHub README column: ~846 px at a 1440 desktop (13 units = 11 px). Phone twin 380 wide: 12 units = 12.3 px on a
# 390 px screen, the same density as the hub's other twins (14 units at 440; tests/test_mobile.py).
FLOOR = {DESKTOP_W: 14, PHONE_W: 12}  # 14 u = 11.6 px at an 830 px column (owner decision 2026-12-20)


class LayoutError(SystemExit):
    pass


def text_w(s: str, size: float, bold: bool = False, mono: bool = False) -> float:
    if mono:
        return len(s) * 0.602 * size * 1.02
    tab = _W_BOLD if bold else _W_REG
    return sum(tab.get(ch, 1000) for ch in s) * size / 1000 * 1.03  # 3 % safety margin


def wrap(s: str, size: float, maxw: float, bold: bool = False, mono: bool = False) -> list[str]:
    words, lines, cur = [], [], ""
    for w in s.split(" "):  # a word too long for the line may break only after its own hyphen
        if "-" in w[1:-1] and text_w(w, size, bold, mono) > maxw and not mono:
            parts = w.split("-")
            words += [p + "-" for p in parts[:-1]] + [parts[-1]]
            words.append(None)  # marker: glue the hyphen pieces without a space
        else:
            words.append(w)
    words = _glue(words)
    for w in words:
        cand = (cur + w if cur.endswith("-") else f"{cur} {w}") if cur else w
        if text_w(cand, size, bold, mono) <= maxw:
            cur = cand
            continue
        if cur:
            lines.append(cur)
        cur = w
        if not mono and text_w(cur, size, bold) > maxw:
            raise LayoutError(f"word too long to wrap without breaking it ({maxw:.0f}px): {cur!r}")
        while text_w(cur, size, bold, mono) > maxw:  # very long mono token (repo name): break by char
            k = len(cur)
            while k > 1 and text_w(cur[:k], size, bold, mono) > maxw:
                k -= 1
            lines.append(cur[:k])
            cur = cur[k:]
    if cur:
        lines.append(cur)
    return lines


def _glue(words):
    """Hyphen pieces carry a trailing '-' and are joined without a space when they share a line."""
    return [w for w in words if w is not None]


def plural_ru(n: int, one: str, few: str, many: str) -> str:
    if n % 10 == 1 and n % 100 != 11:
        return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return few
    return many


# ---------------------------------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w: int, theme: dict):
        self.w, self.els, self.floor = w, [], FLOOR[w]
        self.C, self.F = theme["colors"], theme["fonts"]

    def add(self, s: str) -> None:
        self.els.append(s)

    def text(self, x, y, s, size, *, weight=400, fill=None, anchor="start", mono=False,
             maxw=None, spacing=0.0) -> float:
        if size < self.floor:
            raise LayoutError(f"font {size}px below floor {self.floor}px: {s!r}")
        w = text_w(s, size, weight >= 600, mono) + spacing * len(s)
        if maxw is not None and w > maxw + 0.01:
            raise LayoutError(f"TEXT DOES NOT FIT ({w:.0f} > {maxw:.0f}px): {s!r}")
        x0 = x if anchor == "start" else x - w / 2 if anchor == "middle" else x - w
        if x0 < 8 or x0 + w > self.w - 8:
            raise LayoutError(f"text leaves canvas ({x0:.0f}..{x0 + w:.0f} of {self.w}): {s!r}")
        fam = self.F["mono"] if mono else self.F["sans"]
        sp = f' letter-spacing="{spacing}"' if spacing else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{escape(fam)}" font-size="{size}" '
                 f'font-weight="{weight}" fill="{fill or self.C["text"]}" text-anchor="{anchor}"{sp}>'
                 f'{escape(s)}</text>')
        return w

    def para(self, x, y, s, size, maxw, lh, **kw) -> float:
        """Wrapped paragraph; y is the first baseline; returns the baseline after the last line."""
        for ln in wrap(s, size, maxw, kw.get("weight", 400) >= 600, kw.get("mono", False)):
            self.text(x, y, ln, size, maxw=maxw, **kw)
            y += lh
        return y

    def svg(self, h: float, title: str, desc: str) -> str:
        h = int(math.ceil(h))
        C = self.C
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {h}" width="{self.w}" '
                f'height="{h}" role="img" aria-labelledby="t d"><title id="t">{escape(title)}</title>'
                f'<desc id="d">{escape(desc)}</desc><defs><linearGradient id="bgg" x1="0" y1="0" x2="1" '
                f'y2="1"><stop offset="0" stop-color="{C["bg"]}"/><stop offset="1" stop-color="{C["bg2"]}"/>'
                f'</linearGradient><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" '
                f'patternTransform="rotate(45)"><rect width="6" height="6" fill="{C["panel"]}"/>'
                f'<line x1="0" y1="0" x2="0" y2="6" stroke="{C["border"]}" stroke-width="2"/></pattern></defs>'
                f'<rect width="{self.w}" height="{h}" rx="18" fill="url(#bgg)"/>'
                f'<rect x="0.5" y="0.5" width="{self.w - 1}" height="{h - 1}" rx="18" fill="none" '
                f'stroke="{C["border"]}"/>')
        return head + "".join(self.els) + "</svg>\n"


# ---------------------------------------------------------------- header / footer (hub L446–464)
KICKER = {"en": "ASRP MEMORY MAP", "ru": "КАРТА ПАМЯТИ ASRP"}


def header(cv: Canvas, lang: str, kicker: str, title: str, sub: str) -> float:
    pad = 28 if cv.w == DESKTOP_W else 20
    maxw = cv.w - 2 * pad
    k = f'{KICKER[lang]} · {kicker}'
    ks = 14 if cv.w == DESKTOP_W else 13
    if text_w(k, ks, True) + 1.2 * len(k) > maxw:
        k = kicker
    cv.text(pad, 40, k, ks, weight=700, fill=cv.C["accent"], spacing=1.2, maxw=maxw)
    tsize = 26 if cv.w == DESKTOP_W else 21
    y = cv.para(pad, 40 + tsize + 10, title, tsize, maxw, round(tsize * 1.22), weight=700)
    return cv.para(pad, y + 2, sub, 15 if cv.w == DESKTOP_W else 13, maxw, 21, fill=cv.C["muted"]) + 4


def footer(cv: Canvas, lang: str, y: float, src: str) -> float:
    pad = 28 if cv.w == DESKTOP_W else 20
    cv.add(f'<line x1="{pad}" y1="{y:.1f}" x2="{cv.w - pad}" y2="{y:.1f}" stroke="{cv.C["border"]}"/>')
    return cv.para(pad, y + 22, src, 14 if cv.w == DESKTOP_W else 12, cv.w - 2 * pad, 19, mono=True,
                   fill=cv.C["muted"]) + 4


# ---------------------------------------------------------------- build_visuals.py primitives
def est(s: str, size: float, bold=False) -> float:
    """Conservative width estimate for DejaVu-class fonts."""
    return len(s) * size * (0.64 if bold else 0.6)


WIDE = set("MWЖШЩЮФЫ")


def est_label(s: str, size: float) -> float:
    """Conservative width of a bold label in capitals (DejaVu Sans Bold is first in the theme's font stack)."""
    w = 0.0
    for ch in s:
        if ch in WIDE:
            w += 1.0
        elif ch.isupper():
            w += 0.82 if "\u0400" <= ch <= "\u04ff" else 0.72
        else:
            w += 0.64
    return w * size


def txt(x, y, s, size=14, anchor="start", weight=400, fill=None, mono=False, extra="") -> str:
    fam = FONTS["mono"] if mono else FONTS["sans"]
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" '
            f'font-family="{escape(fam, quote=True)}" fill="{fill or C["text"]}" {extra}>{escape(str(s))}</text>')


# ---------------------------------------------------------------- navigation icons (64x64, no text inside)
def _icon(body: str, stroke: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" aria-hidden="true">'
            f'<rect x="2" y="2" width="60" height="60" rx="12" fill="{C["panel"]}" stroke="{stroke}" stroke-width="3"/>'
            f'{body}</svg>')


def icons() -> dict[str, str]:
    a, a2, v, im, mu, tx = C["accent"], C["accent2"], C["verified"], C["implemented"], C["muted"], C["text"]
    sw = 'fill="none" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
    out = {
        "overview": _icon(f'<circle cx="32" cy="32" r="17" stroke="{a}" {sw}/><path d="M32 18 L36 32 L32 46 L28 32 Z" fill="{im}"/>'
                          f'<circle cx="32" cy="32" r="3" fill="{tx}"/>', a),
        "studies": _icon(f'<path d="M26 14 H38 M28 14 V28 L17 47 Q15 51 20 51 H44 Q49 51 47 47 L36 28 V14" stroke="{v}" {sw}/>'
                         f'<path d="M21 42 H43" stroke="{v}" stroke-width="2" stroke-dasharray="3 3"/>'
                         f'<circle cx="29" cy="46" r="2.4" fill="{v}"/><circle cx="36" cy="44" r="1.8" fill="{v}"/>', v),
        "publications": _icon(f'<path d="M19 12 H38 L46 20 V52 H19 Z" stroke="{a2}" {sw}/><path d="M38 12 V20 H46" stroke="{a2}" {sw}/>'
                              f'<path d="M25 28 H40 M25 35 H40 M25 42 H34" stroke="{mu}" stroke-width="2.4" stroke-linecap="round"/>', a2),
        "families": _icon(f'<path d="M32 22 V30 M32 30 L18 42 M32 30 V42 M32 30 L46 42" stroke="{mu}" {sw}/>'
                          f'<circle cx="32" cy="17" r="6" fill="{a}"/><circle cx="18" cy="46" r="5" fill="{v}"/>'
                          f'<circle cx="32" cy="46" r="5" fill="{im}"/><circle cx="46" cy="46" r="5" fill="{a2}"/>', a),
        "streams": _icon(f'<path d="M12 18 C30 18 30 32 44 32 M12 32 H44 M12 46 C30 46 30 32 44 32" stroke="{mu}" {sw}/>'
                         f'<circle cx="12" cy="18" r="3.5" fill="{v}"/><circle cx="12" cy="32" r="3.5" fill="none" stroke="{mu}" stroke-width="2" stroke-dasharray="2 2"/>'
                         f'<circle cx="12" cy="46" r="3.5" fill="{a2}"/><circle cx="48" cy="32" r="7" fill="{a}"/>', a),
        "team": _icon(f'<circle cx="24" cy="24" r="6" stroke="{a2}" {sw}/><path d="M13 47 Q13 34 24 34 Q35 34 35 47" stroke="{a2}" {sw}/>'
                      f'<circle cx="41" cy="26" r="5" stroke="{a}" {sw}/><path d="M33 47 Q34 36 41 36 Q51 36 51 47" stroke="{a}" {sw}/>', a2),
        "structure": _icon(f'<path d="M14 18 H25 L28 22 H40 V30 H14 Z" stroke="{im}" {sw}/>'
                           f'<path d="M20 30 V48 M20 38 H30 M20 48 H30" stroke="{mu}" {sw}/>'
                           f'<rect x="31" y="34" width="16" height="8" rx="2" stroke="{a}" {sw}/><rect x="31" y="44" width="16" height="8" rx="2" stroke="{a}" {sw}/>', im),
        "security": _icon(f'<path d="M32 12 L48 18 V31 Q48 45 32 52 Q16 45 16 31 V18 Z" stroke="{v}" {sw}/>'
                          f'<path d="M25 32 L30 37 L40 26" stroke="{v}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>', v),
        "knowledge": _icon(f'<path d="M14 50 H50" stroke="{mu}" {sw}/>'
                           f'<rect x="16" y="38" width="6" height="10" rx="1.5" fill="{mu}"/><rect x="25" y="32" width="6" height="16" rx="1.5" fill="{a2}"/>'
                           f'<rect x="34" y="24" width="6" height="24" rx="1.5" fill="{a}"/><rect x="43" y="16" width="6" height="32" rx="1.5" fill="none" stroke="{v}" stroke-width="2" stroke-dasharray="3 2"/>', a),
        "ecosystem": _icon(f'<path d="M32 32 L17 19 M32 32 L47 19 M32 32 L17 45 M32 32 L47 45 M17 19 L47 19 M17 45 L47 45" stroke="{mu}" stroke-width="2"/>'
                           f'<circle cx="32" cy="32" r="7" fill="{a}"/><circle cx="17" cy="19" r="4.5" fill="{v}"/><circle cx="47" cy="19" r="4.5" fill="{a2}"/>'
                           f'<circle cx="17" cy="45" r="4.5" fill="{im}"/><circle cx="47" cy="45" r="4.5" fill="{v}"/>', a),
        "patent": _icon(f'<circle cx="32" cy="27" r="13" stroke="{im}" {sw}/><circle cx="32" cy="27" r="6" fill="{im}"/>'
                        f'<path d="M24 37 L20 52 L27 48 L31 53 M40 37 L44 52 L37 48 L33 53" stroke="{im}" {sw}/>', im),
        "contact": _icon(f'<rect x="13" y="19" width="38" height="26" rx="4" stroke="{a}" {sw}/>'
                         f'<path d="M14 21 L32 35 L50 21" stroke="{a}" {sw}/>', a),
        "disclaimer": _icon(f'<path d="M32 13 L52 49 H12 Z" stroke="{im}" {sw}/><path d="M32 26 V38" stroke="{im}" stroke-width="3.4" stroke-linecap="round"/>'
                            f'<circle cx="32" cy="44" r="2.4" fill="{im}"/>', im),
    }
    # new for the memory map, same grammar: panel tile, rx 12, 3 px stroke, one hub colour, no text
    out.update({
        "neuron": _icon(f'<path d="M32 32 L15 18 M32 32 L50 22 M32 32 L28 51" stroke="{mu}" {sw}/>'
                        f'<circle cx="15" cy="18" r="4" fill="{a2}"/><circle cx="50" cy="22" r="4" fill="{a2}"/>'
                        f'<circle cx="28" cy="51" r="4" fill="{a2}"/><circle cx="32" cy="32" r="8" fill="{a}"/>', a),
        "direction": _icon(f'<circle cx="32" cy="32" r="18" stroke="{a2}" {sw}/>'
                           f'<path d="M32 18 L37 32 L32 46 L27 32 Z" fill="{a2}"/><path d="M32 14 V18 M32 46 V50 M14 32 H18 M46 32 H50" '
                           f'stroke="{mu}" stroke-width="2.4" stroke-linecap="round"/>', a2),
        "project": _icon(f'<path d="M13 20 H27 L31 25 H51 V47 H13 Z" stroke="{a}" {sw}/>'
                         f'<path d="M13 30 H51" stroke="{mu}" stroke-width="2.4"/>', a),
        "graph": _icon(f'<path d="M18 44 L32 18 L47 42 Z" stroke="{mu}" stroke-width="2.4" fill="none"/>'
                       f'<circle cx="32" cy="18" r="6" fill="{a}"/><circle cx="18" cy="44" r="6" fill="{a2}"/>'
                       f'<circle cx="47" cy="42" r="6" fill="{a}"/>', a),
        "standard": _icon(f'<path d="M17 12 H40 L47 19 V52 H17 Z" stroke="{a2}" {sw}/>'
                          f'<path d="M23 24 H40 M23 31 H40 M23 38 H32" stroke="{mu}" stroke-width="2.4" stroke-linecap="round"/>'
                          f'<circle cx="41" cy="44" r="6" fill="{im}"/>', a2),
        "changelog": _icon(f'<circle cx="22" cy="24" r="9" stroke="{im}" {sw}/><path d="M22 19 V24 L26 27" stroke="{im}" {sw}/>'
                           f'<path d="M35 22 H50 M35 32 H50 M17 42 H50 M17 50 H40" stroke="{mu}" stroke-width="2.4" stroke-linecap="round"/>', im),
        "views": _icon(f'<rect x="14" y="14" width="36" height="10" rx="3" stroke="{a}" {sw}/>'
                       f'<rect x="14" y="28" width="36" height="10" rx="3" stroke="{a2}" {sw}/>'
                       f'<rect x="14" y="42" width="36" height="10" rx="3" stroke="{mu}" {sw}/>'
                       f'<circle cx="20" cy="19" r="2.2" fill="{a}"/><circle cx="20" cy="33" r="2.2" fill="{a2}"/>'
                       f'<circle cx="20" cy="47" r="2.2" fill="{mu}"/>', a),
        "data": _icon(f'<path d="M25 15 Q18 15 18 22 V28 Q18 32 13 32 Q18 32 18 36 V42 Q18 49 25 49 '
                      f'M39 15 Q46 15 46 22 V28 Q46 32 51 32 Q46 32 46 36 V42 Q46 49 39 49" stroke="{a}" {sw}/>'
                      f'<circle cx="32" cy="32" r="3" fill="{tx}"/>', a),
    })
    return out
