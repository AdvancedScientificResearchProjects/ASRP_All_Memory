# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""howbuilt — the "How the memory is built" figure of the ASRP memory map (from reports/proto/howbuilt.py, 2026-12-20).

Pure core: ``howbuilt_svg(data, lang, mobile=False, theme=None) -> str`` where ``data`` is the dict of
``docs/data/memory.json``. Every count is computed from ``data``; colours come from the theme by token name only
(``tools/theme/asrp-dark.json``). Dark canvas only (hub family; the brief forbids light paper).

Run as a script to write sample SVGs to ``svg/`` and PNG renders (Playwright, 1280 / 390 viewport) to ``png/``, with a
render audit (text-text overlap, text outside the canvas, min font).
"""
from __future__ import annotations

import json
import math
import sys
from collections import Counter
from html import escape
from pathlib import Path

import fact_support

THEME_PATH = Path(__file__).resolve().parent / "theme" / "asrp-dark.json"

# ------------------------------------------------------------------ text metrics (port of hub build_hub_figures.py)
_CH = ' !"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдежзийклмнопрстуфхцчшщъыьэюяёЁ·—–→←↔…×✓○●◆▲■□◇△“”«»№'
_WR = [318, 401, 460, 838, 636, 950, 780, 275, 390, 390, 500, 838, 318, 361, 318, 337, 636, 636, 636, 636, 636, 636, 636, 636, 636, 636, 337, 337, 838, 838, 838, 531, 1000, 684, 686, 698, 770, 632, 575, 775, 752, 295, 295, 656, 557, 863, 748, 787, 603, 787, 695, 635, 611, 732, 684, 989, 685, 611, 685, 390, 337, 390, 838, 500, 500, 613, 635, 550, 635, 615, 352, 635, 634, 278, 278, 579, 278, 974, 634, 612, 635, 635, 411, 521, 392, 634, 592, 818, 592, 592, 525, 636, 337, 636, 838, 684, 686, 686, 610, 781, 632, 1077, 641, 748, 748, 710, 752, 863, 752, 787, 752, 603, 698, 611, 609, 861, 685, 776, 686, 1069, 1094, 833, 882, 686, 698, 1080, 695, 613, 617, 589, 525, 691, 615, 901, 532, 650, 650, 604, 639, 754, 654, 612, 654, 635, 550, 583, 592, 855, 592, 681, 591, 915, 942, 707, 790, 589, 549, 842, 602, 615, 632, 318, 1000, 500, 838, 838, 838, 1000, 838, 838, 873, 873, 769, 769, 945, 945, 769, 769, 518, 518, 612, 612, 1040]
_WB = [348, 456, 521, 838, 696, 1002, 872, 306, 457, 457, 523, 838, 380, 415, 380, 365, 696, 696, 696, 696, 696, 696, 696, 696, 696, 696, 400, 400, 838, 838, 838, 580, 1000, 774, 762, 734, 830, 683, 683, 821, 837, 372, 372, 775, 637, 995, 837, 850, 733, 850, 770, 720, 682, 812, 774, 1103, 771, 724, 725, 457, 365, 457, 838, 500, 500, 675, 716, 593, 716, 678, 435, 716, 712, 343, 343, 665, 343, 1042, 712, 687, 716, 716, 493, 595, 478, 712, 652, 924, 645, 652, 582, 712, 365, 712, 838, 774, 762, 762, 637, 891, 683, 1224, 710, 837, 837, 817, 831, 995, 837, 850, 837, 733, 734, 682, 771, 992, 771, 928, 808, 1235, 1326, 939, 1036, 762, 734, 1174, 770, 675, 698, 633, 522, 808, 678, 995, 581, 701, 701, 679, 732, 817, 691, 687, 691, 716, 593, 580, 652, 992, 645, 741, 687, 1062, 1105, 751, 904, 632, 593, 972, 642, 678, 683, 380, 1000, 500, 838, 838, 838, 1000, 838, 838, 873, 873, 769, 769, 945, 945, 769, 769, 657, 657, 646, 646, 1203]
_W_REG, _W_BOLD = dict(zip(_CH, _WR)), dict(zip(_CH, _WB))

FLOOR = {"desktop": 14, "mobile": 13}


class LayoutError(SystemExit):
    pass


def text_w(s: str, size: float, bold: bool = False, mono: bool = False) -> float:
    if mono:
        return len(s) * 0.602 * size * 1.02
    tab = _W_BOLD if bold else _W_REG
    return sum(tab.get(" " if ch == "\u00a0" else ch, 1000) for ch in s) * size / 1000 * 1.03


def _tokens(s: str, mono: bool) -> list:
    """Words; a mono token (a path) may also break after '/' (never inside a name). None = end of glued run."""
    out = []
    for w in s.split(" "):
        if mono and "/" in w:
            parts = w.split("/")
            out += [p + "/" for p in parts[:-1]] + ([parts[-1]] if parts[-1] else [])
            out.append(None)
        else:
            out.append(w)
    return out


def wrap(s: str, size: float, maxw: float, bold: bool = False, mono: bool = False) -> list[str]:
    lines, cur, glue = [], "", False
    for w in _tokens(s, mono):
        if w is None:
            glue = False
            continue
        cand = (cur + w if glue else f"{cur} {w}") if cur else w
        glue = mono and w.endswith("/")
        if text_w(cand, size, bold, mono) <= maxw:
            cur = cand
            continue
        if cur:
            lines.append(cur)
        cur = w
        if text_w(cur, size, bold, mono) > maxw:
            raise LayoutError(f"token too long for {maxw:.0f}px: {cur!r}")
    if cur:
        lines.append(cur)
    return lines


def plural_ru(n: int, one: str, few: str, many: str) -> str:
    if n % 10 == 1 and n % 100 != 11:
        return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return few
    return many


# ------------------------------------------------------------------------------------------------ canvas
def _style(C: dict) -> str:
    """Dark canvas only (hub family rule); colour is never the only signal."""
    return (
        "<style>"
        f".bgc{{fill:url(#bgg)}}.frm{{fill:none;stroke:{C['border']}}}"
        f".ink{{fill:{C['text']}}}.mut{{fill:{C['muted']}}}.kick{{fill:{C['accent2']}}}.gold{{fill:{C['implemented']}}}"
        f".on{{fill:{C['bg']}}}"
        f".pan{{fill:{C['panel']};stroke:{C['border']}}}.panhi{{fill:{C['panel_hi']};stroke:{C['border']}}}"
        f".f-ac{{fill:{C['accent']}}}.f-pl{{fill:{C['planned']}}}.f-bl{{fill:{C['blocked']}}}.f-ac2{{fill:{C['accent2']}}}"
        f".f-src{{fill:{C['accent']};fill-opacity:.55}}.f-st{{fill:{C['panel_hi']};stroke:{C['text']}}}.f-n{{fill:{C['text']}}}.f-n2{{fill:{C['text']};fill-opacity:.45}}"
        f".ring{{fill:none;stroke:{C['accent']}}}"
        f".s-ac2{{stroke:{C['accent2']}}}.s-pl{{stroke:{C['planned']}}}.s-mut{{stroke:{C['muted']}}}"
        f".s-ink{{stroke:{C['text']}}}.s-ac{{stroke:{C['accent']}}}.s-bl{{stroke:{C['blocked']}}}"
        f".hpr{{fill:{C['panel']}}}.hpl{{stroke:{C['border']}}}"
        "</style>"
    )


class Canvas:
    def __init__(self, w: int, theme: dict, mode: str):
        self.w, self.els, self.floor = w, [], FLOOR[mode]
        self.C, self.F = theme["colors"], theme["fonts"]

    def add(self, s: str) -> None:
        self.els.append(s)

    def mark(self) -> int:
        return len(self.els)

    def insert(self, i: int, s: str) -> None:
        self.els.insert(i, s)

    def text(self, x, y, s, size, *, cls="ink", weight=400, anchor="start", mono=False, maxw=None,
             spacing=0.0) -> float:
        if size < self.floor:
            raise LayoutError(f"font {size} below floor {self.floor}: {s!r}")
        w = text_w(s, size, weight >= 600, mono) + spacing * len(s)
        if maxw is not None and w > maxw + 0.01:
            raise LayoutError(f"TEXT DOES NOT FIT ({w:.0f} > {maxw:.0f}): {s!r}")
        x0 = x if anchor == "start" else x - w / 2 if anchor == "middle" else x - w
        if x0 < 8 or x0 + w > self.w - 8:
            raise LayoutError(f"text leaves canvas ({x0:.0f}..{x0 + w:.0f} of {self.w}): {s!r}")
        fam = self.F["mono"] if mono else self.F["sans"]
        sp = f' letter-spacing="{spacing}"' if spacing else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-family="{escape(fam)}" font-size="{size}" '
                 f'font-weight="{weight}" text-anchor="{anchor}"{sp}>{escape(s)}</text>')
        return w

    def para(self, x, y, s, size, maxw, lh, **kw) -> float:
        """Wrapped paragraph; y = first baseline; returns the baseline after the last line."""
        for ln in wrap(s, size, maxw, kw.get("weight", 400) >= 600, kw.get("mono", False)):
            self.text(x, y, ln, size, maxw=maxw, **kw)
            y += lh
        return y

    def svg(self, h: float, title: str, desc: str) -> str:
        h, C = int(math.ceil(h)), self.C
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {h}" width="{self.w}" height="{h}" '
                f'role="img" aria-labelledby="t d"><title id="t">{escape(title)}</title><desc id="d">{escape(desc)}'
                f'</desc>{_style(C)}<defs><linearGradient id="bgg" x1="0" y1="0" x2="1" y2="1">'
                f'<stop offset="0" stop-color="{C["bg"]}"/><stop offset="1" stop-color="{C["bg2"]}"/></linearGradient>'
                f'<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                f'<rect width="6" height="6" class="hpr"/><line x1="0" y1="0" x2="0" y2="6" class="hpl" '
                f'stroke-width="2"/></pattern></defs>'
                f'<rect width="{self.w}" height="{h}" rx="18" class="bgc"/>'
                f'<rect x="0.5" y="0.5" width="{self.w - 1}" height="{h - 1}" rx="18" class="frm"/>')
        return head + "".join(self.els) + "</svg>\n"


# ------------------------------------------------------------------------------------------------ data
SRC_KINDS = ["sources", "web", "v1", "ext", "closed", "owner", "other"]


def _src_kind(s: str) -> str:
    s = str(s or "")
    if s.startswith("sources/"):
        return "sources"
    if s.startswith(("http://", "https://")):
        return "web"
    if s.startswith("v1:"):
        return "v1"
    if s.startswith("ext/"):
        return "ext"
    if s.startswith(("[source held", "closed ASRP materials")):
        return "closed"
    if s.startswith("owner:"):
        return "owner"
    return "other"


PAGE_DIRS = ["company.md", "directions", "ideas", "projects", "flows", "people"]


def stats(d: dict) -> dict:
    F, N, L, H = d["facts"], d["neurons"], d["links"], d["hypotheses"]
    st = Counter(f["status"] for f in F)
    homes = [n["home"] for n in N if n.get("home")]
    pages = Counter(h.split("/")[1] for h in set(homes))  # two neurons may share one page
    ex = sorted((f for f in F if f["status"] == "proven" and str(f["source"]).startswith("sources/")
                 and f.get("external") in ("ok", "caveat")), key=lambda f: (len(f["source"]), f["id"]))
    pref = [f for f in ex if f["id"] == "asrp-science.three-doi-articles"]
    return {
        "as_of": d["meta"]["as_of"], "fp": d["meta"].get("fingerprint", ""),
        "n": len(N), "f": len(F), "l": len(L), "h": len(H), "pages": len(set(homes)),
        "status": {k: st.get(k, 0) for k in ("proven", "stated", "open", "refuted")},
        "kinds": Counter(n["kind"] for n in N).most_common(),
        "with_page": len(homes),
        "page_dirs": [(k, pages.get(k, 0)) for k in PAGE_DIRS],
        "ltypes": Counter(l["type"] for l in L).most_common(),
        "lstatus": Counter(l["status"] for l in L),
        "hkinds": Counter(h["kind"] for h in H).most_common(),
        "src": Counter(_src_kind(f["source"]) for f in F),
        "ext": Counter(f.get("external") for f in F),
        "refuted_no": sum(1 for f in F if f["status"] == "refuted" and f.get("external") == "no"),
        "example": (pref or ex or [None])[0],
    }


# ------------------------------------------------------------------------------------------------ words
def words(lang: str, s: dict) -> dict:
    st = s["status"]
    kinds_top = " · ".join(f"{k} {v}" for k, v in s["kinds"][:5])
    rest = sum(v for _, v in s["kinds"][5:])
    nk = len(s["kinds"])
    if lang == "en":
        return dict(
            kicker="ASRP MEMORY MAP · HOW IT IS BUILT",
            title="How the memory is built",
            sub=("Five layers, from the thing to its proof. Each number lives in one fact, each fact names its "
                 "source as path:line, and pages only cite facts."),
            L=[
                dict(name="Neurons", path="brain/entities.yaml", unit="public neurons",
                     rules=["One row per thing: a project, a work, an idea, a person in a public role.",
                            "id: kebab-case, stable, never reused; it also names the fact file.",
                            "kind comes from a closed list (rules/schema.md §1)."]),
                dict(name="Facts", path="brain/facts/<id>.yaml", unit="facts",
                     rules=["One home per fact: claim, status, source path:line, as_of, checked, external, "
                            "say_en / say_ru.",
                            "documented means a document says so, not that the claim is true.",
                            "A change is a new version with supersedes; history is kept."]),
                dict(name="Links", path="brain/links/strong.yaml · weak.yaml", unit="links",
                     rules=["Curated links use a closed list of types (schema §3); each has a source and a status.",
                            "A suggested link has a weight, a why and evidence; only tools/learn.py changes weights.",
                            "A suggested link says where to look. It is never evidence."]),
                dict(name="Pages", path="pages/company.md · directions/ · ideas/ · projects/ · flows/ · people/",
                     unit="story pages",
                     rules=["The EN story of one neuron: what it is, Built on, Leads to, honest status.",
                            "Every number, date, status or ID cites a fact: [f:<fact-id>].",
                            "Unknown means \"not documented\" plus an open fact. No placeholders."]),
                dict(name="Sources", path="sources/<x> (submodules) · ext/<repo>", unit="fact sources",
                     rules=["Memory is not canonical: if a source disagrees, the source wins and the fact gets "
                            "a new version.",
                            "Trust: live source > document > owner decision > memory > archive.",
                            "ext/<repo> is a GitHub repo of the organisation, not a folder here."]),
            ],
            conn=["each fact has one home neuron: brain/facts/<neuron-id>.yaml",
                  "a link joins two neurons; a curated link carries its own source and status",
                  "a page tells one neuron's story along its links and cites facts as [f:<id>]",
                  "the fact behind each [f:<id>] points to a line in a document"],
            n_page=f"neurons with a page {s['with_page']}", n_nopage=f"no page {s['n'] - s['with_page']}",
            n_kinds=f"{nk} kinds in use: {kinds_top} · other {rest}",
            st_lbl=[f"documented {st['proven']} (stored as proven) — a document says so",
                    f"stated {st['stated']} — someone says so",
                    f"open {st['open']} — not settled",
                    f"refuted {st['refuted']} — a document contradicts it"],
            ex_head="example fact",
            l_strong=f"{s['l']} curated links", l_hyp=f"{s['h']} suggested links",
            l_types="types: " + " · ".join(f"{k} {v}" for k, v in s["ltypes"][:5])
                    + f" · {len(s['ltypes']) - 5} more types",
            l_stat="status: " + " · ".join(f"{fact_support.label(k, 'en')} {s['lstatus'][k]}" for k in ("proven", "stated", "open")
                                           if s["lstatus"].get(k)),
            h_kinds="kinds: " + " · ".join(f"{k} {v}" for k, v in s["hkinds"]),
            src_lbl=dict(sources="sources/ (submodules)", web="web address", v1="v1 snapshot in git history",
                         ext="ext/<repo> on GitHub", closed="closed ASRP repo, named only",
                         owner="owner decision (log)", other="other"),
            src_note="Where the source of each public fact points.",
            show_t="Show ≠ say: two separate questions",
            vis_h="visibility", vis_q="may it be shown?", vis_v="public\u00a0· internal\u00a0· closed",
            vis_n="This tree holds public only.",
            ext_h="external", ext_q="may ASRP say it?", ext_v="ok · caveat · no",
            ext_n="Checked per fact.",
            ext_bar="external of the {f} public facts:",
            ext_lbl=[f"ok {s['ext'].get('ok', 0)}", f"caveat {s['ext'].get('caveat', 0)}",
                     f"no {s['ext'].get('no', 0)}"],
            show_ex=(f"Example: {s['refuted_no']} refuted facts are shown here with external: no. The verdict "
                     f"is visible; the false claim is never said."),
            show_out=("Text for outside uses say_en / say_ru of facts with external ok or caveat; "
                      "tools/check.py <file> applies rules/speech.yaml."),
            pp_t="Public tree vs private/",
            pub_h="Public tree", pub_v="visibility: public only",
            pub_c=[f"{s['n']} neurons", f"{s['f']} facts", f"{s['l']} links", f"{s['h']} suggested links",
                   f"{s['pages']} pages"],
            prv_h="private/", prv_v="closed submodule",
            prv_c=["internal + closed", "facts, neurons, pages", "owner/ questions", "absent for most readers"],
            stub="[f:private]",
            pp_rules=["A public page points to a closed fact only as [f:private]: no id, no text, no number.",
                      "A link to a closed neuron is not shipped.",
                      "views/, graph/, llms.txt and docs/data/ are built from the public tree only.",
                      "tools/check_visibility.py checks it (V1–V5)."],
            foot=f"Counts: docs/data/memory.json · tools/build_public.py · fingerprint {s['fp']}",
            asof=f"As of {s['as_of']}",
        )
    return dict(
        kicker="КАРТА ПАМЯТИ ASRP · КАК ОНА УСТРОЕНА",
        title="Как устроена память",
        sub=("Пять слоёв: от вещи к её доказательству. Каждое число живёт в одном факте, каждый факт называет "
             "источник как путь:строка, а страницы только ссылаются на факты."),
        L=[
            dict(name="Нейроны", path="brain/entities.yaml",
                 unit=plural_ru(s["n"], "публичный нейрон", "публичных нейрона", "публичных нейронов"),
                 rules=["Одна строка на вещь: проект, работа, идея, человек в публичной роли.",
                        "id: kebab-case, стабильный, не переиспользуется; это и имя файла фактов.",
                        "kind — из закрытого списка (rules/schema.md §1)."]),
            dict(name="Факты", path="brain/facts/<id>.yaml",
                 unit=plural_ru(s["f"], "факт", "факта", "фактов"),
                 rules=["У факта один дом: claim, status, источник путь:строка, as_of, checked, external, "
                        "say_en / say_ru.",
                        "задокументировано значит «так написано в документе», а не «это правда».",
                        "Изменение — новая версия с supersedes; история сохраняется."]),
            dict(name="Связи", path="brain/links/strong.yaml · weak.yaml",
                 unit=plural_ru(s["l"], "связь", "связи", "связей"),
                 rules=["Курированные связи — из закрытого списка типов (схема §3), у каждой источник и статус.",
                        "У предполагаемой связи есть вес, «почему» и улики; вес меняет только tools/learn.py.",
                        "Предполагаемая связь подсказывает, где искать. Доказательством она не бывает."]),
            dict(name="Страницы", path="pages/company.md · directions/ · ideas/ · projects/ · flows/ · people/",
                 unit=plural_ru(s["pages"], "страница-рассказ", "страницы-рассказа", "страниц-рассказов"),
                 rules=["EN-рассказ об одном нейроне: что это, на чём построено, к чему ведёт, честный статус.",
                        "Каждое число, дата, статус или ID ссылается на факт: [f:<fact-id>].",
                        "Неизвестно — пишем «не задокументировано» и заводим open-факт. Заглушек нет."]),
            dict(name="Источники", path="sources/<x> (сабмодули) · ext/<repo>",
                 unit=plural_ru(s["f"], "источник факта", "источника фактов", "источников фактов"),
                 rules=["Память не канонична: если источник расходится с ней, прав источник, а факт получает "
                        "новую версию.",
                        "Доверие: живой источник > документ > решение владельца > память > архив.",
                        "ext/<repo> — GitHub-репозиторий организации, а не папка здесь."]),
        ],
        conn=["у каждого факта один дом-нейрон: brain/facts/<neuron-id>.yaml",
              "связь соединяет два нейрона; у курированной связи свой источник и статус",
              "страница рассказывает о нейроне по его связям и ссылается на факты [f:<id>]",
              "факт за каждой ссылкой [f:<id>] указывает на строку документа"],
        n_page=f"нейронов со страницей {s['with_page']}", n_nopage=f"без страницы {s['n'] - s['with_page']}",
        n_kinds=f"{nk} {plural_ru(nk, 'вид', 'вида', 'видов')} в деле: {kinds_top} · прочие {rest}",
        st_lbl=[f"задокументировано {st['proven']} (в данных proven) — так написано в документе",
                f"заявлено {st['stated']} — так кто-то говорит",
                f"открыто {st['open']} — не решено",
                f"опровергнуто {st['refuted']} — документ это опровергает"],
        ex_head="пример факта",
        l_strong=f"{s['l']} {plural_ru(s['l'], 'курированная связь', 'курированные связи', 'курированных связей')}",
        l_hyp=f"{s['h']} {plural_ru(s['h'], 'слабая', 'слабые', 'слабых')}",
        l_types="типы: " + " · ".join(f"{k} {v}" for k, v in s["ltypes"][:5])
                + f" · ещё {len(s['ltypes']) - 5} {plural_ru(len(s['ltypes']) - 5, 'тип', 'типа', 'типов')}",
        l_stat="статус: " + " · ".join(f"{fact_support.label(k, 'ru')} {s['lstatus'][k]}" for k in ("proven", "stated", "open")
                                       if s["lstatus"].get(k)),
        h_kinds="виды: " + " · ".join(f"{k} {v}" for k, v in s["hkinds"]),
        src_lbl=dict(sources="sources/ (сабмодули)", web="веб-адрес", v1="снимок v1 в истории git",
                     ext="ext/<repo> на GitHub", closed="закрытый репозиторий ASRP", owner="решение владельца (лог)",
                     other="прочее"),
        src_note="Куда указывает источник каждого публичного факта.",
        show_t="Показать ≠ сказать: два разных вопроса",
        vis_h="visibility", vis_q="можно ли показывать?", vis_v="public\u00a0· internal\u00a0· closed",
        vis_n="Здесь лежит только public.",
        ext_h="external", ext_q="можно ли сказать от ASRP?", ext_v="ok · caveat · no",
        ext_n="Решается для каждого факта.",
        ext_bar="external у {f} публичных фактов:",
        ext_lbl=[f"ok {s['ext'].get('ok', 0)}", f"caveat {s['ext'].get('caveat', 0)}",
                 f"no {s['ext'].get('no', 0)}"],
        show_ex=(f"Пример: {s['refuted_no']} refuted-{plural_ru(s['refuted_no'], 'факт показан', 'факта показаны', 'фактов показаны')} здесь с external: no. Вердикт виден, "
                 f"а ложное утверждение не произносится."),
        show_out=("Текст наружу берёт say_en / say_ru фактов с external ok или caveat; "
                  "tools/check.py <файл> применяет rules/speech.yaml."),
        pp_t="Публичное дерево и private/",
        pub_h="Публичное дерево", pub_v="visibility: только public",
        pub_c=[f"{s['n']} {plural_ru(s['n'], 'нейрон', 'нейрона', 'нейронов')}",
               f"{s['f']} {plural_ru(s['f'], 'факт', 'факта', 'фактов')}",
               f"{s['l']} {plural_ru(s['l'], 'связь', 'связи', 'связей')}",
               f"{s['h']} {plural_ru(s['h'], 'слабая', 'слабые', 'слабых')}",
               f"{s['pages']} {plural_ru(s['pages'], 'страница', 'страницы', 'страниц')}"],
        prv_h="private/", prv_v="закрытый сабмодуль",
        prv_c=["internal + closed", "факты, нейроны, страницы", "owner/: вопросы", "у большинства читателей нет"],
        stub="[f:private]",
        pp_rules=["Публичная страница ссылается на закрытый факт только как [f:private]: без id, текста и числа.",
                  "Связь с закрытым нейроном в публичное дерево не попадает.",
                  "views/, graph/, llms.txt и docs/data/ строятся только из публичного дерева.",
                  "Проверяет tools/check_visibility.py (V1–V5)."],
        foot=f"Счёт: docs/data/memory.json · tools/build_public.py · отпечаток {s['fp']}",
        asof=f"На {s['as_of']}",
    )


# ------------------------------------------------------------------------------------------------ drawing
def _bullets(c, x, y, items, size, maxw, lh, gap) -> float:
    for it in items:
        c.add(f'<circle cx="{x + 3:.1f}" cy="{y - size * 0.33:.1f}" r="2.6" class="mut"/>')
        y = c.para(x + 14, y, it, size, maxw - 14, lh) + gap
    return y - gap


def _col_a(c, x, y, w, i, L, count, M):
    c.add(f'<circle cx="{x + 16}" cy="{y - 7}" r="16" class="f-ac"/>')
    c.text(x + 16, y - 1, str(i + 1), M["badge"], cls="on", weight=700, anchor="middle")
    c.text(x + 44, y, L["name"], M["h"], weight=700, maxw=w - 44)
    y = c.para(x, y + M["lh"] + 8, L["path"], M["mono"], w, M["lh"] - 2, cls="mut", mono=True)
    y += M["big"] - 6
    c.text(x, y, str(count), M["big"], weight=700)
    yb = c.para(x, y + M["lh"] + 2, L["unit"], M["body"], w, M["lh"], cls="mut")
    return yb - M["lh"] + 8


def _viz_neurons(c, x, y, w, s, T, M):
    cols = 25
    step = min(15, (w - 4) / cols)
    r = step * 0.3
    rows = math.ceil(s["n"] / cols)
    y0 = y - 6
    for k in range(s["n"]):
        cx, cy = x + r + 1 + (k % cols) * step, y0 + r + (k // cols) * step
        cls = "f-ac" if k < s["with_page"] else "ring"
        c.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" class="{cls}" stroke-width="1.4"/>')
    y = y0 + rows * step + M["body"] + 8
    c.add(f'<circle cx="{x + 6}" cy="{y - 5}" r="5" class="f-ac"/>')
    wa = c.text(x + 18, y, T["n_page"], M["body"])
    if x + 18 + wa + 34 + text_w(T["n_nopage"], M["body"]) + 18 <= x + w:
        x2, y2 = x + 18 + wa + 22, y
    else:
        x2, y2 = x, y + M["lh"]
    c.add(f'<circle cx="{x2 + 6}" cy="{y2 - 5}" r="5" class="ring" stroke-width="1.6"/>')
    c.text(x2 + 18, y2, T["n_nopage"], M["body"])
    return c.para(x, y2 + M["lh"] + 2, T["n_kinds"], M["small"], w, M["lh"] - 2, cls="mut") - M["lh"] + 2


def _glyph(c, x, y, k, sz=12):
    """Status glyph, top-left at (x, y): proven filled, stated hollow, open dashed, refuted cross."""
    if k == "proven":
        c.add(f'<rect x="{x}" y="{y}" width="{sz}" height="{sz}" rx="2" class="f-ac"/>')
    elif k == "stated":
        c.add(f'<rect x="{x + .75}" y="{y + .75}" width="{sz - 1.5}" height="{sz - 1.5}" rx="2" class="f-st" '
              f'stroke-width="1.5"/>')
    elif k == "open":
        c.add(f'<rect x="{x + .75}" y="{y + .75}" width="{sz - 1.5}" height="{sz - 1.5}" rx="2" fill="none" '
              f'class="s-pl" stroke-width="1.6" stroke-dasharray="3 2"/>')
    else:
        c.add(f'<path d="M{x + 1} {y + 1}L{x + sz - 1} {y + sz - 1}M{x + sz - 1} {y + 1}L{x + 1} {y + sz - 1}" '
              f'class="s-bl" stroke-width="2.6" stroke-linecap="round"/>')


def _viz_facts(c, x, y, w, s, T, M):
    st, tot, bh = s["status"], s["f"], 30
    y0, cx = y - 8, x
    for k in ("proven", "stated", "open", "refuted"):
        sw = w * st[k] / tot
        if k == "stated":
            c.add(f'<rect x="{cx + .75:.1f}" y="{y0 + .75}" width="{sw - 1.5:.1f}" height="{bh - 1.5}" '
                  f'class="f-st" stroke-width="1.5"/>')
        else:
            cls = {"proven": "f-ac", "open": "f-pl", "refuted": "f-bl"}[k]
            c.add(f'<rect x="{cx:.1f}" y="{y0}" width="{sw:.1f}" height="{bh}" class="{cls}"/>')
        num = str(st[k])
        if text_w(num, M["small"], True) + 10 < sw:
            c.text(cx + sw / 2, y0 + bh / 2 + 5, num, M["small"], weight=700, anchor="middle",
                   cls="on" if k != "stated" else "ink")
        cx += sw
    y = y0 + bh + 26
    for k, lbl in zip(("proven", "stated", "open", "refuted"), T["st_lbl"]):
        _glyph(c, x, y - 11, k)
        y = c.para(x + 20, y, lbl, M["body"], w - 20, M["lh"]) + 2
    ex = s["example"]
    if not ex:
        return y - M["lh"]
    y += 4
    mark, top = c.mark(), y - M["lh"] + 6
    c.text(x + 12, y + 10, T["ex_head"], M["small"], cls="mut", weight=700)
    yy = y + 10 + M["lh"]
    yy = c.para(x + 12, yy, ex["id"], M["mono"], w - 24, M["lh"] - 2, mono=True)
    yy = c.para(x + 12, yy, f"status: {fact_support.label(ex['status'])} · external: {ex['external']}", M["mono"], w - 24,
                M["lh"] - 2, mono=True, cls="mut")
    yy = c.para(x + 12, yy, f"source: {ex['source']}", M["mono"], w - 24, M["lh"] - 2, mono=True)
    yy = c.para(x + 12, yy, f"say_en: \"{ex['say_en']}\"", M["small"], w - 24, M["lh"] - 2, cls="mut")
    bot = yy - M["lh"] + 2 + 12
    c.insert(mark, f'<rect x="{x}" y="{top}" width="{w}" height="{bot - top:.1f}" rx="8" class="panhi"/>')
    return bot


def _viz_links(c, x, y, w, s, T, M):
    mx, lw = max(s["l"], s["h"]), w * 0.55
    for cls, n, lbl, dash, extra in (("s-ac2", s["l"], T["l_strong"], "", [T["l_types"], T["l_stat"]]),
                                     ("s-pl", s["h"], T["l_hyp"], ' stroke-dasharray="7 5"', [T["h_kinds"]])):
        ln, cy = lw * n / mx, y - 5
        c.add(f'<line x1="{x + 6}" y1="{cy}" x2="{x + 6 + ln:.1f}" y2="{cy}" class="{cls}" stroke-width="3.5"{dash}/>')
        circ = "f-ac2" if cls == "s-ac2" else "f-pl"
        c.add(f'<circle cx="{x + 6}" cy="{cy}" r="6" class="{circ}"/>')
        c.add(f'<circle cx="{x + 6 + ln:.1f}" cy="{cy}" r="6" class="{circ}"/>')
        tx = x + 6 + ln + 14
        if tx + text_w(lbl, M["body"], True) <= x + w:
            c.text(tx, y, lbl, M["body"], weight=700)
            y += M["lh"] + 2
        else:
            y = c.para(x, y + M["lh"] + 2, lbl, M["body"], w, M["lh"], weight=700)
        for e in extra:
            y = c.para(x, y, e, M["small"], w, M["lh"] - 2, cls="mut")
        y += 18
    return y - 18 - M["lh"] + 2


def _viz_pages(c, x, y, w, s, T, M):
    rows = [(k if k.endswith(".md") else k + "/", n) for k, n in s["page_dirs"]]
    lab_w = max(text_w(l, M["body"], mono=True) for l, _ in rows) + 14
    # one sheet per page; when the longest row would not fit, all rows shrink by the same step (rows stay comparable)
    mx = max((n for _, n in rows), default=0) or 1
    num_w = text_w(str(mx), M["body"], True) + 8
    step = min(18.0, (w - lab_w - num_w) / mx)
    if step < 4:
        raise LayoutError(f"page rows do not fit: {mx} pages in {w - lab_w - num_w:.0f}px")
    tw, cut = (13, 4) if step >= 18 else (round(max(2.0, step * 0.72), 1), round(min(4.0, step * 0.25), 1))
    for lbl, n in rows:
        c.text(x, y, lbl, M["body"], mono=True, maxw=lab_w)
        for k in range(n):
            tx = round(x + lab_w + k * step, 1)
            c.add(f'<path d="M{tx:g} {y - 14}h{tw - cut:g}l{cut:g} {cut:g}v{18 - cut:g}h{-tw:g}z" class="f-ac"/>')
        end = x + lab_w + max(n, 0) * step
        c.text(end + 4, y, str(n), M["body"], weight=700, maxw=x + w - end - 4)
        y += M["lh"] + 4
    return y - M["lh"] - 4


def _viz_sources(c, x, y, w, s, T, M):
    rows = [(T["src_lbl"][k], s["src"][k]) for k in SRC_KINDS if s["src"].get(k)]
    y = c.para(x, y, T["src_note"], M["small"], w, M["lh"] - 2, cls="mut") + 6
    lab_w = max(text_w(l, M["body"]) for l, _ in rows) + 14
    stacked = lab_w > w * 0.55
    mx = max(n for _, n in rows) or 1
    num_w = text_w(str(mx), M["body"], True) + 10
    for lbl, n in rows:
        if stacked:
            c.text(x, y, lbl, M["body"], maxw=w)
            y += M["lh"] - 2
            bx = x
        else:
            c.text(x, y, lbl, M["body"], maxw=lab_w)
            bx = x + lab_w
        bw = max(2, (x + w - bx - num_w) * n / mx)
        c.add(f'<rect x="{bx:.1f}" y="{y - 13}" width="{bw:.1f}" height="14" rx="3" class="f-src"/>')
        c.text(bx + bw + 8, y, str(n), M["body"], weight=700)
        y += M["lh"] + 4
    return y - M["lh"] - 4


VIZ = [_viz_neurons, _viz_facts, _viz_links, _viz_pages, _viz_sources]


def _layer(c, top, i, s, T, M, mobile):
    L, P = T["L"][i], M["pad"]
    counts = [s["n"], s["f"], s["l"], s["pages"], s["f"]]
    mark = c.mark()
    x0, wcard = M["m"], c.w - 2 * M["m"]
    if mobile:
        x, w = x0 + P, wcard - 2 * P
        y = _col_a(c, x, top + P + 18, w, i, L, counts[i], M)
        y = VIZ[i](c, x, y + 28, w, s, T, M)
        bot = y + P  # phone: the rules of each layer are in the figure description (height <= 3000)
    else:
        (xa, wa), (xb, wb), (xc, wc) = M["cols"]
        ya = _col_a(c, xa, top + P + 18, wa, i, L, counts[i], M)
        yb = VIZ[i](c, xb, top + P + 18, wb, s, T, M)
        yc = _bullets(c, xc, top + P + 18, L["rules"], M["body"], wc, M["lh"], 8)
        bot = max(ya, yb, yc) + P - 6
    c.insert(mark, f'<rect x="{x0}" y="{top}" width="{wcard}" height="{bot - top:.1f}" rx="12" class="pan"/>')
    return bot


def _connector(c, y, label, M):
    x, g = M["m"] + M["pad"] + 16, M["gap"]
    lines = wrap(label, M["small"], c.w - x - 18 - M["m"] - 8)
    g = max(g, 18 + len(lines) * (M["lh"] - 2) + 8)
    c.add(f'<line x1="{x}" y1="{y + 4}" x2="{x}" y2="{y + g - 10}" class="s-mut" stroke-width="2"/>')
    c.add(f'<path d="M{x - 5} {y + g - 12}L{x} {y + g - 4}L{x + 5} {y + g - 12}z" class="mut"/>')
    yy = y + g / 2 + 5 - (len(lines) - 1) * (M["lh"] - 2) / 2
    for ln in lines:
        c.text(x + 18, yy, ln, M["small"], cls="mut")
        yy += M["lh"] - 2
    return y + g


def _show_say(c, x, y, w, s, T, M, mobile):
    P, top = M["pad"], y
    y = top + P + 18
    c.para(x + P, y, T["show_t"], M["h2"], w - 2 * P, M["lh"] + 2, weight=700)
    y += 22 + (M["lh"] + 2) * (len(wrap(T["show_t"], M["h2"], w - 2 * P, True)) - 1)
    iw = w - 2 * P
    half = (iw - 12) / 2
    boxes = [(T["vis_h"], T["vis_q"], T["vis_v"], T["vis_n"]), (T["ext_h"], T["ext_q"], T["ext_v"], T["ext_n"])]
    ends, m2 = [], c.mark()
    for k, (h, q, v, n) in enumerate(boxes):
        bx, yy = x + P + k * (half + 12), y + 24
        c.text(bx + 12, yy, h, M["body"], mono=True, weight=700, maxw=half - 24)
        yy = c.para(bx + 12, yy + M["lh"], q, M["body"], half - 24, M["lh"], weight=700)
        yy = c.para(bx + 12, yy, v, M["small"], half - 24, M["lh"] - 2, mono=True, cls="mut")
        yy = c.para(bx + 12, yy, n, M["small"], half - 24, M["lh"] - 2, cls="mut")
        ends.append(yy)
    bb = max(ends) - M["lh"] + 2 + 14
    for k in range(2):
        bx = x + P + k * (half + 12)
        c.insert(m2, f'<rect x="{bx:.1f}" y="{y}" width="{half:.1f}" height="{bb - y:.1f}" rx="8" class="panhi"/>')
    y = bb + 30
    y = c.para(x + P, y, T["ext_bar"].format(f=s["f"]), M["small"], iw, M["lh"] - 2, cls="mut") + 6
    ex = s["ext"]
    tot = sum(ex.get(k, 0) for k in ("ok", "caveat", "no")) or 1
    fills = {"ok": 'class="f-n"', "caveat": 'class="f-n2"', "no": 'fill="url(#hatch)"'}
    cx = x + P
    for k in ("ok", "caveat", "no"):
        sw = iw * ex.get(k, 0) / tot
        c.add(f'<rect x="{cx:.1f}" y="{y - 14}" width="{sw:.1f}" height="20" {fills[k]}/>')
        cx += sw
    y += 12 + M["lh"]
    cx = x + P
    for k, lbl in zip(("ok", "caveat", "no"), T["ext_lbl"]):
        c.add(f'<rect x="{cx:.1f}" y="{y - 12}" width="14" height="14" {fills[k]}/>')
        cx += 20 + c.text(cx + 20, y, lbl, M["body"]) + 18
    y += M["lh"] + 10
    y = c.para(x + P, y, T["show_ex"], M["body"], iw, M["lh"]) + 6
    y = c.para(x + P, y, T["show_out"], M["small"], iw, M["lh"] - 2, cls="mut")
    return y - M["lh"] + 2 + P


def _pub_priv(c, x, y, w, s, T, M, mobile):
    P, top = M["pad"], y
    y = top + P + 18
    c.text(x + P, y, T["pp_t"], M["h2"], weight=700, maxw=w - 2 * P)
    y += 22
    iw = w - 2 * P
    stub_w = text_w(T["stub"], M["small"], mono=True) + 20
    bw = (iw - stub_w - 24) / 2 if not mobile else iw
    bx1, by = x + P, y
    m2 = c.mark()
    yy = c.para(bx1 + 12, by + 24, T["pub_h"], M["body"], bw - 24, M["lh"], weight=700)
    yy = c.para(bx1 + 12, yy, T["pub_v"], M["small"], bw - 24, M["lh"] - 2, mono=True, cls="mut") + 2
    for ln in T["pub_c"]:
        yy = c.para(bx1 + 12, yy, ln, M["small"], bw - 24, M["lh"] - 2)
    e1 = yy
    if mobile:
        sx, sy = x + P, e1 - M["lh"] + 16
        bx2, by2 = x + P, sy + 48
    else:
        sx = bx1 + bw + 12
        bx2, by2 = bx1 + bw + stub_w + 24, by
    yy = c.para(bx2 + 12, by2 + 24, T["prv_h"], M["body"], bw - 24, M["lh"], weight=700, mono=True)
    yy = c.para(bx2 + 12, yy, T["prv_v"], M["small"], bw - 24, M["lh"] - 2, cls="mut") + 2
    for ln in T["prv_c"]:
        yy = c.para(bx2 + 12, yy, ln, M["small"], bw - 24, M["lh"] - 2)
    e2 = yy
    if mobile:
        h1, h2 = e1 - M["lh"] + 16 - by, e2 - M["lh"] + 16 - by2
    else:
        h1 = h2 = max(e1, e2) - M["lh"] + 16 - by
    c.insert(m2, f'<rect x="{bx1}" y="{by}" width="{bw:.1f}" height="{h1:.1f}" rx="8" class="panhi"/>')
    c.insert(m2 + 1, f'<rect x="{bx2:.1f}" y="{by2:.1f}" width="{bw:.1f}" height="{h2:.1f}" rx="8" '
                     f'fill="url(#hatch)" class="s-mut" stroke-width="1" stroke-dasharray="5 4"/>')
    c.insert(m2 + 2, f'<rect x="{bx2 + 6:.1f}" y="{by2 + 6:.1f}" width="{bw - 12:.1f}" height="{h2 - 12:.1f}" '
                     f'rx="6" class="pan" stroke-width="0"/>')
    if mobile:
        ax = sx + 14
        c.add(f'<line x1="{ax}" y1="{sy}" x2="{ax}" y2="{by2 - 8}" class="s-mut" stroke-width="2" '
              f'stroke-dasharray="4 3"/>')
        c.add(f'<path d="M{ax - 5} {by2 - 10}L{ax} {by2 - 2}L{ax + 5} {by2 - 10}z" class="mut"/>')
        c.text(ax + 16, (sy + by2) / 2 + 5, T["stub"], M["small"], mono=True, weight=700)
        y = by2 + h2
    else:
        midy = by + h1 / 2
        c.add(f'<line x1="{sx}" y1="{midy + 12}" x2="{sx + stub_w - 6}" y2="{midy + 12}" class="s-mut" '
              f'stroke-width="2" stroke-dasharray="4 3"/>')
        c.add(f'<path d="M{sx + stub_w - 8} {midy + 7}L{sx + stub_w} {midy + 12}L{sx + stub_w - 8} {midy + 17}z" '
              f'class="mut"/>')
        c.text(sx + stub_w / 2, midy, T["stub"], M["small"], mono=True, weight=700, anchor="middle")
        y = by + h1
    y = _bullets(c, x + P, y + 30, T["pp_rules"], M["body"], iw, M["lh"], 6)
    return y + P


def howbuilt_svg(data: dict, lang: str = "en", mobile: bool = False, theme: dict | None = None, part: str = "layers") -> str:
    """memory.json dict + lang ('en'|'ru') -> SVG string. Desktop 1000 wide, phone 390 wide."""
    if lang not in ("en", "ru"):
        raise ValueError(lang)
    theme = theme or json.loads(THEME_PATH.read_text())
    s = stats(data)
    T = words(lang, s)
    if part == "rules":  # the second figure: show != say, public tree vs private/
        T = dict(T, title=RULES[lang][0], sub=RULES[lang][1])
    if mobile:
        W = 380
        M = dict(m=12, pad=16, gap=58, h=20, h2=18, badge=15, big=30, body=14, small=13, mono=13, lh=20)
        c = Canvas(W, theme, "mobile")
    else:
        W = 1000
        M = dict(m=28, pad=20, gap=46, h=22, h2=19, badge=15, big=32, body=15, small=14, mono=14, lh=22)
        x0 = M["m"] + M["pad"]
        M["cols"] = [(x0, 200), (x0 + 216, 366), (x0 + 600, W - M["m"] - M["pad"] - (x0 + 600))]
        c = Canvas(W, theme, "desktop")
    m = M["m"]
    y = 44 if not mobile else 36
    ks = 14 if not mobile else 13
    for ln in wrap(T["kicker"], ks, c.w - 2 * m - 8 - 1.5 * len(T["kicker"]), True):
        c.text(m + 4, y, ln, ks, cls="kick", weight=700, spacing=1.5, maxw=c.w - 2 * m - 8)
        y += 20
    y += 20 if not mobile else 14
    y = c.para(m + 4, y, T["title"], 30 if not mobile else 26, c.w - 2 * m - 8, 36, weight=700)
    y = c.para(m + 4, y - 4, T["sub"], 16 if not mobile else 14, c.w - 2 * m - 8, 24 if not mobile else 20,
               cls="mut") + 4
    for i in range(5 if part == "layers" else 0):
        y = _layer(c, y, i, s, T, M, mobile)
        if i < 4:
            y = _connector(c, y, T["conn"][i], M)
    y += 32 if part == "layers" else 8
    if part == "layers":
        y -= 32
    elif mobile:
        w = c.w - 2 * m
        for fn in (_show_say, _pub_priv):
            mk = c.mark()
            bot = fn(c, m, y, w, s, T, M, True)
            c.insert(mk, f'<rect x="{m}" y="{y}" width="{w}" height="{bot - y:.1f}" rx="12" class="pan"/>')
            y = bot + 24
        y -= 24
    else:
        w = (c.w - 2 * m - 24) / 2
        k1 = c.mark()
        b1 = _show_say(c, m, y, w, s, T, M, False)
        k2 = c.mark()
        b2 = _pub_priv(c, m + w + 24, y, w, s, T, M, False)
        bot = max(b1, b2)
        c.insert(k2, f'<rect x="{m + w + 24:.1f}" y="{y}" width="{w:.1f}" height="{bot - y:.1f}" rx="12" class="pan"/>')
        c.insert(k1, f'<rect x="{m}" y="{y}" width="{w:.1f}" height="{bot - y:.1f}" rx="12" class="pan"/>')
        y = bot
    y += 34
    fs = 14 if not mobile else 13
    if mobile:
        y = c.para(m + 4, y, T["foot"], fs, c.w - 2 * m - 8, 18, mono=True, cls="mut")
        c.text(m + 4, y + 2, T["asof"], fs, cls="gold", weight=700, mono=True)
        y += 24
    else:
        c.text(m + 4, y, T["foot"], fs, mono=True, cls="mut")
        c.text(c.w - m - 4, y, T["asof"], fs, cls="gold", weight=700, anchor="end", mono=True)
        y += 26
    return c.svg(y, f"{T['kicker']} — {T['title']}", _desc(T, s, part))


RULES = {"en": ("What may be shown, and what may be said",
               "Two rules across the five layers: visibility decides what this public tree holds; external decides what ASRP may say outside."),
         "ru": ("Что можно показывать и что можно говорить",
               "Два правила поверх пяти слоёв: visibility решает, что лежит в публичном дереве; external — что ASRP может говорить наружу.")}


def _desc(T: dict, s: dict, part: str = "layers") -> str:
    if part == "rules":
        return (f"{T['title']}. {T['sub']} {T['show_t']}. {T['vis_h']}: {T['vis_q']} ({T['vis_v'].replace(chr(160), ' ')}). {T['vis_n']} "
                f"{T['ext_h']}: {T['ext_q']} ({T['ext_v']}). {T['ext_bar'].format(f=s['f'])} {', '.join(T['ext_lbl'])}. "
                f"{T['show_ex']} {T['show_out']} {T['pp_t']}. {T['pub_h']}: {T['pub_v']}; {', '.join(T['pub_c'])}. "
                f"{T['prv_h']} {T['prv_v']}: {', '.join(T['prv_c'])}. " + " ".join(T["pp_rules"]) + f" {T['foot']}. {T['asof']}.")
    parts = [T["sub"]]
    for i, L in enumerate(T["L"]):
        parts.append(f"{i + 1}. {L['name']} ({L['path']}): " + " ".join(L["rules"]))
        if i < 4:
            parts.append(T["conn"][i] + ".")
    parts.append(T["n_page"] + "; " + T["n_nopage"] + "; " + T["n_kinds"] + ".")
    parts.append("; ".join(T["st_lbl"]) + ".")
    parts.append(f"{T['l_strong']} ({T['l_types']}; {T['l_stat']}); {T['l_hyp']} ({T['h_kinds']}).")
    parts.append(", ".join(f"{k} {n}" for k, n in s["page_dirs"]) + ".")
    parts.append(T["src_note"] + " " + "; ".join(f"{T['src_lbl'][k]} {s['src'][k]}" for k in SRC_KINDS
                                                  if s["src"].get(k)) + ".")
    parts.append(f"{T['foot']}. {T['asof']}.")
    return " ".join(parts)
