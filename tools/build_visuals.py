#!/usr/bin/env python3
"""Generates the showcase visuals of asrp.memory (never hand-edit the SVG output; edit this file).

    python3 tools/build_visuals.py

Output (English and Russian twin for every picture)
    guide/assets/banner/hero-banner.{en,ru}.svg           generated illustration, not a screenshot
    guide/assets/diagrams/two-layers.{en,ru}.svg          brain <-> sources, plus the trust order
    guide/assets/diagrams/question-route.{en,ru}.svg      question -> index.md -> MOC -> page -> primary source
    guide/assets/diagrams/learning-loop.{en,ru}.svg       how sources become registries, ledgers and links
    guide/assets/diagrams/eval-before-after.{en,ru}.svg   agent accuracy per question group, before/after
    guide/assets/icons/*.svg                              navigation icons

Every number printed on a picture comes from tools/facts.py (computed from the repository at build
time). Rules (ASRP visual standard): <title>, <desc>, viewBox on every SVG; text is measured and must
fit its container (the build aborts otherwise); a status is a word paired with a shape, never colour
alone; one token set (tools/svgkit.py).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import *  # noqa: E402,F401,F403  (tokens, text(), Canvas, write(), ...)
import facts as factsmod  # noqa: E402

F = factsmod.facts()
AFTER, RAW = factsmod.eval_after()
BEFORE = factsmod.eval_before()
NODE_COLORS = [GOLD, TEAL, VIOLET, GREEN, BLUE, AMBER]
CLUSTERS = factsmod.CLUSTERS


def fmt(s):
    return s.format(**F)


# --- hero banner -----------------------------------------------------------------------------
BANNER = {
    "en": {
        "title": "asrp.memory",
        "kicker": "THE SECOND MEMORY OF ASRP",
        "tag": "PRIVATE BRAIN · NEVER PUBLISHES",
        "sub": ["Curated navigation layer over", "the holding's source repositories"],
        "nodes": ["Education", "Science", "Media", "R&D / Deep Tech", "Consciousness Tech", "Commerce"],
        "chips": ["{entities} entity pages", "{submodules} source submodules", "agent accuracy {eval_before}% → {eval_after}%"],
        "desc": ("Generated illustration, not a screenshot. Six clusters with their entity-page counts ({counts}) around "
                 "one hub; title; three figures computed from the repository: {entities} entity pages, {submodules} "
                 "source submodules, agent accuracy on the golden question set {eval_before}% before and {eval_after}% after."),
    },
    "ru": {
        "title": "asrp.memory",
        "kicker": "ВТОРАЯ ПАМЯТЬ ASRP",
        "tag": "ПРИВАТНЫЙ МОЗГ · НЕ ПУБЛИКУЕТСЯ",
        "sub": ["Курируемый навигационный слой над", "репозиториями-источниками холдинга"],
        "nodes": ["Образование", "Наука", "Медиа", "R&D / Deep Tech", "Технологии сознания", "Коммерция"],
        "chips": ["{entities} entity-страниц", "{submodules} субмодуль", "точность агента {eval_before}% → {eval_after}%"],
        "desc": ("Сгенерированная иллюстрация, не скриншот. Шесть кластеров с числом entity-страниц ({counts}) вокруг "
                 "одного узла; заголовок; три числа, посчитанные по репозиторию: {entities} entity-страниц, "
                 "{submodules} субмодуль источников, точность агента на эталонном наборе вопросов {eval_before}% до "
                 "и {eval_after}% после."),
    },
}


def banner(lang):
    c = BANNER[lang]
    counts = [F["ent_" + k] for k in CLUSTERS]
    desc = c["desc"].replace("{counts}", ", ".join(counts)).format(**F)
    W, H = 1200, 330
    o = [svg_open(W, H, c["title"], desc)]
    cx, cy, rx, ry = 232, 166, 150, 100
    pts = [(cx + rx * math.cos(math.radians(-90 + 60 * i)), cy + ry * math.sin(math.radians(-90 + 60 * i)))
           for i in range(6)]
    ring = " ".join("%s%.1f,%.1f" % ("M" if i == 0 else "L", x, y) for i, (x, y) in enumerate(pts)) + " Z"
    o.append("<path d='%s' fill='none' stroke='%s' stroke-opacity='0.55'/>" % (ring, LINE))
    for i, (x, y) in enumerate(pts):
        o.append("<line x1='%d' y1='%d' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='1.6' stroke-opacity='0.75' "
                 "stroke-dasharray='5 7'><animate attributeName='stroke-dashoffset' from='24' to='0' dur='%.1fs' "
                 "repeatCount='indefinite'/></line>" % (cx, cy, x, y, NODE_COLORS[i], 2.4 + 0.3 * i))
    o.append("<circle cx='%d' cy='%d' r='36' fill='%s' stroke='%s' stroke-width='2' filter='url(#glow)'/>"
             % (cx, cy, PANEL, TEAL))
    o.append(text(cx, cy + 6, "brain", 18, INK, "middle", 800, 1))
    for i, (x, y) in enumerate(pts):
        o.append("<circle cx='%.1f' cy='%.1f' r='9' fill='%s' stroke='%s' stroke-width='2.4'/>"
                 % (x, y, BG0, NODE_COLORS[i]))
        label = "%s · %s" % (c["nodes"][i], counts[i])
        fit(label, FS_SMALL, 2 * min(x, 470 - x) - 8, True)
        ly = y - 18 if i == 0 else y + 27
        o.append(text("%.1f" % x, "%.1f" % ly, label, FS_SMALL, INK, "middle", 600))
    tx = 520
    box = W - tx - 36
    o.append(text(tx, 66, c["kicker"], FS_KICKER, TEAL, "start", 700, 2, box))
    o.append(text(W - 36, 36, c["tag"], FS_SMALL, MUTED, "end", 700, 2, 440))
    o.append(text(tx, 128, c["title"], 54, INK, "start", 800, 0, box))
    for i, line in enumerate(c["sub"]):
        o.append(text(tx, 170 + 28 * i, line, 21, MUTED, "start", 400, 0, box))
    x = tx
    for i, chip in enumerate(c["chips"]):
        chip = chip.format(**F)
        w = text_width(chip, FS_KICKER, True) + 28
        if x + w > W - 30:
            raise SystemExit("chips overflow the banner: %r" % chip)
        col = [GOLD, TEAL, GREEN][i]
        o.append("<rect x='%.1f' y='246' width='%.1f' height='38' rx='19' fill='%s' fill-opacity='0.08' stroke='%s'/>"
                 % (x, w, col, col))
        o.append(text("%.1f" % (x + w / 2), 271, chip, FS_KICKER, INK, "middle", 700))
        x += w + 12
    o.append(text(24, H - 14, {"en": "node label = entity pages that carry that cluster", "ru": "подпись узла = entity-страниц с этим кластером"}[lang],
                  FS_SMALL, MUTED, "start", 400, 0, 460))
    o.append("</svg>\n")
    return "\n".join(o)


# --- two layers ------------------------------------------------------------------------------
LAYERS = {
    "en": {
        "title": "Two layers: the brain and the materials",
        "desc": ("Left panel: the brain, this repository: index.md and llms.txt, {clusters} cluster maps with {entities} "
                 "entity pages and {dossiers} dossiers, {registries} registries in materials/, ADRs and policy. Right panel: "
                 "materials, sources/: {submodules} git submodules in {groups} groups, {sub_none} registered with update = "
                 "none and {sub_checkout} cloned. Arrows: pointers go from brain to materials, primary documents confirm "
                 "facts back. Bottom: trust order from primary document down to snapshots."),
        "sub": "Brain is edited continuously; materials are cold storage",
        "tag": "ARCHITECTURE",
        "brain": "BRAIN · THIS REPOSITORY",
        "mat": "MATERIALS · sources/",
        "bcards": [
            ("index.md · llms.txt", "generated entry points: question type → fact home → source"),
            ("maps/ · {clusters} cluster MOCs · {entities} entity pages", "plus {dossiers} dossiers: {studies} studies, {patents} patents, {courses} courses"),
            ("materials/ · {registries} registries", "facts keyed by external ID; {reg_generated} of them generated by scripts"),
            ("decisions/ · {adrs} ADRs · log.md", "memory-policy.md says what may never be written"),
        ],
        "mcards": [
            ("{submodules} submodules · {groups} groups", "listed in .gitmodules, grouped by topic, not by sensitivity"),
            ("{sub_none} × update = none", "registered but not cloned by default; an agent fetches one source on demand"),
            ("{sub_checkout} × update = checkout", "ecosystem-map: the public, fully cloned seed source"),
            ("one passport each", "metadata.yaml plus a passport line in README.md"),
        ],
        "a1": ["pointers:", "path + pinned SHA"],
        "a2": ["primary documents", "confirm the facts"],
        "trust": "TRUST ORDER · HIGHEST FIRST",
        "tr": [("1 · Primary document", "sources/ or a live registry"), ("2 · Registry", "materials/"),
               ("3 · Cluster MOC", "maps/clusters/"), ("4 · Entity page", "maps/entities/"),
               ("5 · Snapshots", "investigations/ and docs/: not canon")],
        "foot": ["When two layers disagree, the one further left wins", "and the conflict is named in the answer."],
    },
    "ru": {
        "title": "Два слоя: мозг и материалы",
        "desc": ("Левая панель: мозг, этот репозиторий: index.md и llms.txt, {clusters} карт кластеров с {entities} "
                 "entity-страницами и {dossiers} досье, {registries} реестров в materials/, ADR и политика. Правая панель: "
                 "материалы, sources/: {submodules} git-субмодуль в {groups} группах, {sub_none} подключены с update = "
                 "none и {sub_checkout} клонируется. Стрелки: указатели идут от мозга к материалам, первичные документы "
                 "подтверждают факты в обратную сторону. Внизу: порядок доверия от первичного документа до снимков."),
        "sub": "Мозг редактируется постоянно; материалы — холодное хранилище",
        "tag": "АРХИТЕКТУРА",
        "brain": "МОЗГ · ЭТОТ РЕПОЗИТОРИЙ",
        "mat": "МАТЕРИАЛЫ · sources/",
        "bcards": [
            ("index.md · llms.txt", "генерируемые входы: тип вопроса → дом факта → источник"),
            ("maps/ · {clusters} MOC кластеров · {entities} entity-страниц", "плюс {dossiers} досье: {studies} исследований, {patents} патентов, {courses} курсов"),
            ("materials/ · {registries} реестров", "факты по внешним ID; {reg_generated} из них генерируют скрипты"),
            ("decisions/ · {adrs} ADR · log.md", "memory-policy.md: что нельзя писать никогда"),
        ],
        "mcards": [
            ("{submodules} субмодуль · {groups} групп", "в .gitmodules, по темам, а не по чувствительности"),
            ("{sub_none} × update = none", "зарегистрированы, но не клонируются; агент берёт нужный источник по запросу"),
            ("{sub_checkout} × update = checkout", "ecosystem-map: публичный, полностью клонированный seed-источник"),
            ("у каждого паспорт", "metadata.yaml и паспортная строка в README.md"),
        ],
        "a1": ["указатели:", "путь + SHA"],
        "a2": ["источники", "подтверждают", "факты"],
        "trust": "ПОРЯДОК ДОВЕРИЯ · СТАРШИЙ ПЕРВЫМ",
        "tr": [("1 · Первичный документ", "sources/ или живой реестр"), ("2 · Реестр", "materials/"),
               ("3 · MOC кластера", "maps/clusters/"), ("4 · Entity-страница", "maps/entities/"),
               ("5 · Снимки", "investigations/ и docs/: не канон")],
        "foot": ["При расхождении слоёв прав тот, что левее;", "расхождение называется в ответе."],
    },
}


def layers(lang):
    c = LAYERS[lang]
    W, H = 1200, 752
    cv = Canvas(W, H, c["title"], fmt(c["desc"]), c["title"], c["sub"], c["tag"])
    px, pw, py, ph = 24, 500, 96, 432
    cv.panel(px, py, pw, ph, c["brain"], TEAL)
    cv.panel(W - 24 - pw, py, pw, ph, c["mat"], VIOLET)
    for i, (t, b) in enumerate(c["bcards"]):
        cv.box(px + 16, py + 44 + i * 96, pw - 32, fmt(t), [fmt(b)], stroke=TEAL, h=88)
    for i, (t, b) in enumerate(c["mcards"]):
        cv.box(W - 24 - pw + 16, py + 44 + i * 96, pw - 32, fmt(t), [fmt(b)], stroke=VIOLET, h=88)
    xa, xb = px + pw + 6, W - 24 - pw - 6
    cv.arrow([(xa, 210), (xb, 210)], TEAL, label=c["a1"], label_at=((xa + xb) / 2, 168), label_box=150)
    cv.arrow([(xb, 380), (xa, 380)], VIOLET, label=c["a2"], label_at=((xa + xb) / 2, 416), label_box=150)
    cv.label(24, 566, c["trust"], FS_KICKER, TEAL, weight=700)
    n = len(c["tr"])
    gap = 26
    bw = (W - 48 - gap * (n - 1)) / n
    for i, (t, b) in enumerate(c["tr"]):
        x = 24 + i * (bw + gap)
        cv.box(x, 580, bw, t, [b], stroke=[GREEN, TEAL, BLUE, VIOLET, AMBER][i], h=112)
        if i < n - 1:
            cv.arrow([(x + bw + 3, 636), (x + bw + gap - 3, 636)], MUTED)
    for i, ln in enumerate(c["foot"]):
        cv.label(24, H - 34 + 20 * i, ln, FS_SMALL, MUTED, box=W - 48)
    return "\n".join(cv.o + ["</svg>\n"])


# --- question route --------------------------------------------------------------------------
ROUTE = {
    "en": {
        "title": "How a question finds its fact",
        "desc": ("Flow from left to right: a question from an agent or a person goes to index.md, whose first table routes "
                 "question type to fact home to source; then a cluster map ({clusters} in maps/clusters/); then one of three "
                 "pages: entity page ({entities} in maps/entities/), registry ({registries} in materials/) or dossier "
                 "({dossiers} in maps/studies, patents, courses); the answer is confirmed in a primary document in sources/ "
                 "({submodules} submodules). Dashed arrows: index.md can send straight to a registry or a dossier."),
        "sub": "Open index.md first; do not grep the tree blind",
        "tag": "NAVIGATION",
        "boxes": [
            ("1 · Question", ["from an agent or a person"]),
            ("2 · index.md", ["first table: question type → fact home → source"]),
            ("3 · Cluster MOC", ["maps/clusters/", "{clusters} maps, one per cluster"]),
            ("5 · Primary document", ["sources/", "{submodules} submodules, may be empty until initialised"]),
        ],
        "mid": [("Entity page", "maps/entities/ · {entities}"), ("Registry", "materials/ · {registries}"),
                ("Dossier", "maps/studies, patents, courses · {dossiers}")],
        "midtitle": "4 · Home of the fact",
        "legend": ["solid: the default route", "dashed: shortcut from index.md"],
        "foot": "Registry beats entity page; primary document beats registry.",
        "init": "git submodule update --init --checkout --depth 1 sources/<x>",
    },
    "ru": {
        "title": "Как вопрос находит факт",
        "desc": ("Поток слева направо: вопрос агента или человека идёт в index.md, чья первая таблица маршрутизирует тип "
                 "вопроса в дом факта и источник; затем карта кластера ({clusters} в maps/clusters/); затем одна из трёх "
                 "страниц: entity-страница ({entities} в maps/entities/), реестр ({registries} в materials/) или досье "
                 "({dossiers} в maps/studies, patents, courses); ответ подтверждается первичным документом в sources/ "
                 "({submodules} субмодуль). Пунктир: index.md может отправить сразу в реестр или досье."),
        "sub": "Сначала index.md; не грепать дерево вслепую",
        "tag": "НАВИГАЦИЯ",
        "boxes": [
            ("1 · Вопрос", ["от агента или человека"]),
            ("2 · index.md", ["первая таблица: тип вопроса → дом факта → источник"]),
            ("3 · MOC кластера", ["maps/clusters/", "{clusters} карт, по одной на кластер"]),
            ("5 · Первичный документ", ["sources/", "{submodules} субмодуль, папка может быть пуста до инициализации"]),
        ],
        "mid": [("Entity-страница", "maps/entities/ · {entities}"), ("Реестр", "materials/ · {registries}"),
                ("Досье", "maps/studies, patents, courses · {dossiers}")],
        "midtitle": "4 · Дом факта",
        "legend": ["сплошная: маршрут по умолчанию", "пунктир: короткий путь из index.md"],
        "foot": "Реестр главнее entity-страницы; первичный документ главнее реестра.",
        "init": "git submodule update --init --checkout --depth 1 sources/<x>",
    },
}


def route(lang):
    c = ROUTE[lang]
    W, H = 1200, 640
    cv = Canvas(W, H, c["title"], fmt(c["desc"]), c["title"], c["sub"], c["tag"])
    bw, gap, y0, bh = 200, 38, 120, 150
    xs = [24 + i * (bw + gap) for i in range(5)]
    ys = y0
    cols = [BLUE, GREEN, GOLD, None, VIOLET]
    order = [0, 1, 2, None, 3]
    for slot, idx in enumerate(order):
        if idx is None:
            continue
        t, body = c["boxes"][idx]
        cv.box(xs[slot], ys, bw, t, [fmt(b) for b in body], stroke=cols[slot], h=bh)
    mx = xs[3]
    cv.panel(mx - 8, 100, bw + 16, 306, c["midtitle"], TEAL)
    for i, (t, b) in enumerate(c["mid"]):
        cv.box(mx + 4, 138 + i * 90, bw - 8, t, [fmt(b)], stroke=TEAL, h=80, title_size=14, pad=10)
    # arrows between the main boxes
    ym = y0 + bh / 2
    for a, b in ((0, 1), (1, 2)):
        cv.arrow([(xs[a] + bw + 3, ym), (xs[b] - 3, ym)], TEAL)
    cv.arrow([(xs[2] + bw + 3, ym), (mx - 11, ym)], TEAL)
    cv.arrow([(mx + bw + 11, ym), (xs[4] - 3, ym)], TEAL)
    # shortcut: index.md -> registry / dossier (dashed, elbow below)
    yb = 440
    cv.arrow([(xs[1] + bw / 2, y0 + bh + 3), (xs[1] + bw / 2, yb), (mx + bw / 2, yb), (mx + bw / 2, 410)], AMBER, dashed=True)
    # legend and footer
    lx, ly = 24, H - 62
    cv.legend(lx, ly, [("solid", TEAL, c["legend"][0]), ("dashed", AMBER, c["legend"][1])])
    cv.label(24, H - 36, c["foot"], FS_SMALL, INK, weight=600, box=W - 48)
    cv.label(24, H - 12, c["init"], FS_SMALL, MUTED, box=W - 48)
    return "\n".join(cv.o + ["</svg>\n"])


# --- learning loop ---------------------------------------------------------------------------
LOOP = {
    "en": {
        "title": "How the memory learns from its sources",
        "desc": ("Four lanes from sources/ to the brain. Lane 1: aliases.md goes through link-harvest.py into evidence-map.md. "
                 "Lane 2: {harvest_files} harvest records of reading agents go through apply-harvest.py into relations-ledger.md "
                 "with {relations} relations, {candidates} entity candidates and {conflicts} conflicts. Lane 3: article text goes "
                 "through gen-material-links.py into maps/articles with {articles_total} articles and {links_total} "
                 "quote-verified links. Lane 4: the GitHub API goes through gen-repositories.py into repositories.md with "
                 "{repos} repositories, {repos_linked} linked to entities. All four feed entity pages, dossiers and maps."),
        "sub": "Every generated file names its generator; none is edited by hand",
        "tag": "LEARNING",
        "src": ("sources/", ["primary documents in {submodules} submodules"]),
        "dst": ("Brain", ["entity pages ({entities})", "dossiers ({dossiers})", "cluster maps ({clusters})"]),
        "head": ["INPUT", "SCRIPT", "GENERATED FILE"],
        "lanes": [
            ("aliases.md", "names of entities, curated", "link-harvest.py", "scans sources for mentions", "evidence-map.md", "entity → source documents"),
            ("materials/harvest/", "{harvest_files} records from reading agents", "apply-harvest.py", "checks every record", "relations-ledger.md",
             "{relations} relations · {candidates} candidates · {conflicts} conflicts"),
            ("article texts", "school and media, {articles_total} articles", "gen-material-links.py", "keeps only quote-verified links", "maps/articles/",
             "{links_total} links · {school_series}+{media_series} series"),
            ("GitHub API", "snapshot of the organisation", "gen-repositories.py", "joins to .gitmodules", "repositories.md", "{repos} repos · {repos_linked} linked to entities"),
        ],
        "foot": ["A relation is what a document claims, not a verified fact:", "the ledger is draft by design."],
    },
    "ru": {
        "title": "Как память учится на своих источниках",
        "desc": ("Четыре дорожки от sources/ к мозгу. Дорожка 1: aliases.md через link-harvest.py в evidence-map.md. "
                 "Дорожка 2: {harvest_files} записей читающих агентов через apply-harvest.py в relations-ledger.md: "
                 "{relations} связей, {candidates} кандидатов в сущности и {conflicts} расхождений. Дорожка 3: тексты статей "
                 "через gen-material-links.py в maps/articles: {articles_total} статей и {links_total} связей, проверенных "
                 "цитатой. Дорожка 4: GitHub API через gen-repositories.py в repositories.md: {repos} репозиториев, "
                 "{repos_linked} привязаны к сущностям. Все четыре питают entity-страницы, досье и карты."),
        "sub": "Каждый генерируемый файл называет генератор; руками не правятся",
        "tag": "ОБУЧЕНИЕ",
        "src": ("sources/", ["первичные документы в {submodules} субмодуле"]),
        "dst": ("Мозг", ["entity-страницы ({entities})", "досье ({dossiers})", "карты кластеров ({clusters})"]),
        "head": ["ВХОД", "СКРИПТ", "ГЕНЕРИРУЕМЫЙ ФАЙЛ"],
        "lanes": [
            ("aliases.md", "имена сущностей, курируются", "link-harvest.py", "ищет упоминания в источниках", "evidence-map.md", "сущность → документы-источники"),
            ("materials/harvest/", "{harvest_files} записей читающих агентов", "apply-harvest.py", "проверяет каждую запись", "relations-ledger.md",
             "{relations} связей · {candidates} кандидатов · {conflicts} расхождений"),
            ("тексты статей", "школа и СМИ, {articles_total} статей", "gen-material-links.py", "оставляет связи с цитатой", "maps/articles/",
             "{links_total} связей · серий {school_series}+{media_series}"),
            ("GitHub API", "снимок организации", "gen-repositories.py", "сопоставляет с .gitmodules", "repositories.md", "{repos} репо · {repos_linked} привязаны к сущностям"),
        ],
        "foot": ["Связь — это заявление документа, а не проверенный факт:", "реестр draft по замыслу."],
    },
}


def loop(lang):
    c = LOOP[lang]
    W, H = 1200, 700
    cv = Canvas(W, H, c["title"], fmt(c["desc"]), c["title"], c["sub"], c["tag"])
    cw, gap = 226, 22
    x_src, wsrc = 24, 128
    xs = [x_src + wsrc + gap + i * (cw + gap) for i in range(3)]
    x_dst = xs[2] + cw + gap
    wdst = W - 24 - x_dst
    lane_h, y0, step = 112, 132, 126
    for i, h in enumerate(c["head"]):
        cv.label(xs[i], 112, h, FS_KICKER, TEAL, weight=700)
    nlanes = len(c["lanes"])
    total = lane_h + (nlanes - 1) * step
    t, body = c["src"]
    cv.box(x_src, y0, wsrc, t, [fmt(b) for b in body], stroke=VIOLET, h=total, pad=12, center=True)
    t, body = c["dst"]
    cv.box(x_dst, y0, wdst, t, [fmt(b) for b in body], stroke=GREEN, h=total, pad=12, center=True)
    for i, (a_t, a_b, s_t, s_b, g_t, g_b) in enumerate(c["lanes"]):
        y = y0 + i * step
        cv.box(xs[0], y, cw, a_t, [fmt(a_b)], stroke=LINE, h=lane_h, pad=12)
        cv.box(xs[1], y, cw, s_t, [fmt(s_b)], stroke=BLUE, h=lane_h, pad=12)
        cv.box(xs[2], y, cw, g_t, [fmt(g_b)], stroke=TEAL, h=lane_h, pad=12)
        ym = y + lane_h / 2
        cv.arrow([(x_src + wsrc + 2, ym), (xs[0] - 3, ym)], MUTED)
        cv.arrow([(xs[0] + cw + 2, ym), (xs[1] - 3, ym)], TEAL)
        cv.arrow([(xs[1] + cw + 2, ym), (xs[2] - 3, ym)], TEAL)
        cv.arrow([(xs[2] + cw + 2, ym), (x_dst - 3, ym)], GREEN)
    for i, ln in enumerate(c["foot"]):
        cv.label(24, H - 34 + 20 * i, ln, FS_SMALL, MUTED, box=W - 48)
    return "\n".join(cv.o + ["</svg>\n"])


# --- eval before / after ---------------------------------------------------------------------
EVAL = {
    "en": {
        "title": "Agent accuracy on the golden set: before and after",
        "desc": ("Grouped bars, share of correct answers by a clean Haiku agent, {eval_reps} runs per question, {eval_questions} "
                 "questions. Facts ({eval_questions_facts}): {eval_facts_before}% before, {eval_facts_after}% after. Overview and "
                 "projects ({eval_questions_overview}): {eval_overview_before}% before, {eval_overview_after}% after. Depth "
                 "({eval_questions_depth}): {eval_depth_before}% before, {eval_depth_after}% after. All {eval_questions}: "
                 "{eval_before_1}% before, {eval_after_1}% after. False claims {eval_false_before}% before, {eval_false_after}% "
                 "after; tool calls per question {eval_calls_before} before, {eval_calls_after} after."),
        "sub": "Correct answers, clean Haiku agent, {eval_reps} runs per question",
        "tag": "QUALITY",
        "groups": [("Facts", "eval_questions_facts"), ("Overview and projects", "eval_questions_overview"),
                   ("Depth: studies, patents, code", "eval_questions_depth"), ("All questions", "eval_questions")],
        "n": "{n} questions",
        "before": "before", "after": "after",
        "cols": ["FALSE CLAIMS", "CALLS / QUESTION"],
        "foot": ["Before: previous run, .eval/results/final-haiku.json (52 questions).", "After: .eval/results/after-meaning.json (70 questions)."],
    },
    "ru": {
        "title": "Точность агента на эталонном наборе: было и стало",
        "desc": ("Сгруппированные столбцы, доля верных ответов чистого агента Haiku, {eval_reps} прогона на вопрос, "
                 "{eval_questions} вопроса. Факты ({eval_questions_facts}): {eval_facts_before}% было, {eval_facts_after}% стало. "
                 "Обзор и проекты ({eval_questions_overview}): {eval_overview_before}% было, {eval_overview_after}% стало. "
                 "Глубина ({eval_questions_depth}): {eval_depth_before}% было, {eval_depth_after}% стало. Все {eval_questions}: "
                 "{eval_before_1}% было, {eval_after_1}% стало. Ложные утверждения {eval_false_before}% было, "
                 "{eval_false_after}% стало; вызовов инструментов на вопрос {eval_calls_before} было, {eval_calls_after} стало."),
        "sub": "Верные ответы, чистый агент Haiku, {eval_reps} прогона на вопрос",
        "tag": "КАЧЕСТВО",
        "groups": [("Факты", "eval_questions_facts"), ("Обзор и проекты", "eval_questions_overview"),
                   ("Глубина: код, патенты", "eval_questions_depth"), ("Все вопросы", "eval_questions")],
        "n": "{n} вопросов",
        "before": "было", "after": "стало",
        "cols": ["ЛОЖНЫЕ УТВ.", "ВЫЗОВОВ / ВОПРОС"],
        "foot": ["Было: предыдущий прогон, .eval/results/final-haiku.json (52 вопроса).", "Стало: .eval/results/after-meaning.json (70 вопросов)."],
    },
}


def evalpic(lang):
    c = EVAL[lang]
    W, H = 1200, 640
    cv = Canvas(W, H, c["title"], fmt(c["desc"]), c["title"], fmt(c["sub"]), c["tag"])
    xl, xbar, wbar = 24, 270, 460
    xc1, xc2 = 790, 985
    cv.label(xc1, 112, c["cols"][0], FS_KICKER, TEAL, weight=700, box=192)
    cv.label(xc2, 112, c["cols"][1], FS_KICKER, TEAL, weight=700, box=190)
    keys = ["facts", "overview", "depth", "all"]
    y = 134
    gh = 96
    # axis
    for pc in (0, 50, 100):
        x = xbar + wbar * pc / 100
        cv.o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-opacity='0.6'/>" % (x, y - 6, x, y + 4 * gh - 12, LINE))
        cv.label(x, y + 4 * gh + 6, "%d%%" % pc, FS_SMALL, MUTED, "middle")
    for i, k in enumerate(keys):
        gy = y + i * gh
        name, nkey = c["groups"][i]
        cv.label(xl, gy + 34, name, FS_BODY, INK, weight=700, box=xbar - xl - 12)
        cv.label(xl, gy + 56, c["n"].format(n=F[nkey]), FS_SMALL, MUTED)
        b, a = BEFORE[k], AFTER[k]
        for j, (lab, val, col, d) in enumerate(((c["before"], b["correct"], MUTED, b), (c["after"], a["correct"], GREEN, a))):
            by = gy + 12 + j * 34
            w = wbar * val / 100
            cv.o.append("<rect x='%d' y='%d' width='%.1f' height='26' rx='5' fill='%s' fill-opacity='%s'/>" % (xbar, by, w, col, 0.55 if j == 0 else 0.9))
            cv.label(xbar + 8, by + 18, lab, FS_SMALL, BG0 if j else INK, weight=800)
            cv.label(xbar + w + 8, by + 18, "%.1f%%" % val, FS_SMALL, INK, weight=700)
        cv.label(xc1, gy + 34, "%.1f%% → %.1f%%" % (b["false"], a["false"]), FS_BODY, INK, weight=700, box=190)
        cv.label(xc2, gy + 34, "%.2f → %.2f" % (b["calls"], a["calls"]), FS_BODY, INK, weight=700, box=190)
    cv.o.append("<rect x='%d' y='%d' width='16' height='16' rx='3' fill='%s' fill-opacity='0.55'/>" % (xl, H - 82, MUTED))
    cv.label(xl + 24, H - 69, c["before"], FS_SMALL, MUTED)
    cv.o.append("<rect x='%d' y='%d' width='16' height='16' rx='3' fill='%s' fill-opacity='0.9'/>" % (xl + 110, H - 82, GREEN))
    cv.label(xl + 134, H - 69, c["after"], FS_SMALL, MUTED)
    for i, ln in enumerate(c["foot"]):
        cv.label(24, H - 34 + 20 * i, ln, FS_SMALL, MUTED, box=W - 48)
    return "\n".join(cv.o + ["</svg>\n"])


# --- icons -----------------------------------------------------------------------------------
def icon(col, body, title):
    return ("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 64 64\" width=\"64\" height=\"64\" role=\"img\">\n"
            "<title>%s</title>\n<desc>Navigation icon: %s.</desc>\n<rect x=\"2\" y=\"2\" width=\"60\" height=\"60\" rx=\"12\" fill=\"#101826\" "
            "stroke=\"%s\" stroke-width=\"3\"/>\n<g fill='none' stroke='%s' stroke-width='2.6' stroke-linecap='round' "
            "stroke-linejoin='round'>%s</g>\n</svg>\n" % (title, title, col, col, body))


ICONS = {
    # copied from the ASRP_ecosystem_marketing sample
    "ecosystem": (TEAL, "<circle cx='32' cy='32' r='6'/><circle cx='32' cy='14' r='4'/><circle cx='48' cy='41' r='4'/>"
                        "<circle cx='16' cy='41' r='4'/><path d='M32 26V18M37 35l8 4M27 35l-8 4'/>", "ecosystem"),
    "quality": (AMBER, "<rect x='16' y='14' width='32' height='38' rx='4'/><path d='M25 14v-3h14v3M23 28l4 4 7-8M23 42h18M38 28h4'/>",
                "quality and eval"),
    "governance": (GOLD, "<path d='M32 14v36M22 50h20M16 22h32M16 22l-6 14h12zM48 22l-6 14h12z'/>", "governance"),
    "archive": (MUTED, "<rect x='12' y='14' width='40' height='11' rx='3'/><path d='M16 25v25h32V25M26 34h12'/>", "archive"),
    # drawn for this repository in the same style
    "architecture": (TEAL, "<rect x='14' y='14' width='36' height='14' rx='3'/><rect x='14' y='36' width='36' height='14' rx='3'/>"
                           "<path d='M32 28v8M28 33l4 4 4-4'/>", "architecture, two layers"),
    "navigation": (BLUE, "<circle cx='32' cy='32' r='18'/><path d='M40 24l-5 13-13 5 5-13z'/>", "navigation"),
    "sources": (VIOLET, "<ellipse cx='32' cy='19' rx='15' ry='6'/><path d='M17 19v26c0 3 7 6 15 6s15-3 15-6V19M17 32c0 3 7 6 15 6s15-3 15-6'/>",
                "sources"),
    "learning": (GREEN, "<path d='M46 24a15 15 0 0 0-26-4M18 40a15 15 0 0 0 26 4'/><path d='M46 14v10H36M18 50V40h10'/>", "learning loop"),
    "security": (AMBER, "<rect x='17' y='29' width='30' height='21' rx='4'/><path d='M23 29v-6a9 9 0 0 1 18 0v6M32 38v6'/>", "security"),
    "structure": (TEAL, "<path d='M20 14v36M20 22h10M20 34h10M20 46h10'/><rect x='30' y='17' width='20' height='10' rx='2'/>"
                        "<rect x='30' y='29' width='20' height='10' rx='2'/><rect x='30' y='41' width='20' height='10' rx='2'/>", "structure"),
    "maintenance": (BLUE, "<path d='M44 14a10 10 0 0 0-12 13L16 43a4 4 0 0 0 5 5l16-16a10 10 0 0 0 13-12l-7 6-5-1-1-5z'/>", "maintenance"),
}


def main():
    for lang in ("en", "ru"):
        write("guide/assets/banner/hero-banner.%s.svg" % lang, banner(lang))
        write("guide/assets/diagrams/two-layers.%s.svg" % lang, layers(lang))
        write("guide/assets/diagrams/question-route.%s.svg" % lang, route(lang))
        write("guide/assets/diagrams/learning-loop.%s.svg" % lang, loop(lang))
        write("guide/assets/diagrams/eval-before-after.%s.svg" % lang, evalpic(lang))
    for name, (col, body, title) in ICONS.items():
        write("guide/assets/icons/%s.svg" % name, icon(col, body, title))


if __name__ == "__main__":
    main()
