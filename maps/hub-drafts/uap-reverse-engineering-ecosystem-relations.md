---
title: "UAP Reverse Engineering — Ecosystem Relations (hub-draft)"
title_ru: "UAP Reverse Engineering — Экосистемные связи (черновик хаба)"
type: moc
lang: en
status: draft
related: ["[[uap-reverse-engineering]]", "[[fbhfs-patent]]", "[[garry-nolan]]", "[[cortical-labs]]", "[[ecp-2026-04-04-session]]", "[[jinr-dubna]]", "[[bob-lazar]]", "[[vadim-chernobrov]]", "[[temporal-desynchronization]]"]
updated: 2026-11-19
---

# ⭐ Ecosystem Relations / Экосистемные связи — UAP Reverse Engineering (hub-draft)

> 📝 **Черновик relation-синтеза; целевой путь в study-репо — ещё не создан.** Не канон: факты сверять по `materials/` и первоисточникам в `sources/`. Список черновиков и статус — [README](README.md).

> **Status:** Канонический черновик в `maps/hub-drafts/`. Готов к переносу в
> `sources/research-hub/studies/uap-reverse-engineering/analysis/ecosystem-relations.md` после
> решения владельца. Материал из `investigations/2026-07-13-uap-agricultural-ecosystem-relations.md` §1,
> расширен по шаблону 6 существующих хаб-файлов.

**EN:** Hub-level synthesis — how this hub (1518 files, 11 tracks) relates to the rest of the ASRP
ecosystem: the FBHFS patent family, the Nolan/Stanford outreach, Cortical Labs engagement, theory
anchors (temporal-desync, 3D-time), the press/media layer. Each relation was mapped, then
adversarially re-verified against its cited source (quote-checked, not trusted). Nothing here
overrides canon facts in the track files.

**RU:** Синтез уровня хаба — как этот хаб (1518 файлов, 11 треков) связан с остальной экосистемой
ASRP: семейством FBHFS-патента, outreach к Nolan/Stanford, engagement с Cortical Labs, theory-anchors
(temporal-desync, 3D-time), прессой/медиа. Каждая связь картирована, затем адверсариально перепроверена
против цитируемого источника. Ничто здесь не отменяет canon-факты в файлах треков.

---

## 1. 🔴 FBHFS (KZ 2025/1095.1) as "scientific base" — DECLARED in graph, UNDEVELOPED in analytical corpus / ОБЪЯВЛЕНО в графе, НЕ РАЗВИТО в аналитическом корпусе

**EN:** The graph layer (`graph/build_blueprint.py:187-190`) declares FBHFS the *"scientific base
for DAAT Crystal + ASRP.fashion + plasma study · cited as the anchor patent under which UAP-adjacent
oncology framing connects"* and wires it `C("pat-fbhfs", "pj-uap", "scientific base")` (`:360`).
The README:572 lists the patent only as a portfolio row (name shortened to "Fractal Biomedical
System", dropping "Hyperbolic Field"). **The claim exists only in graph metadata** — grep
`FBHFS|fbhfs|1095` across `analysis/`, `reports/`, `experiments/`, `docs/` returns zero load-bearing
hits. The relationship is *declared, undeveloped*.

**RU:** Graph-слой (`build_blueprint.py:187-190`) объявляет FBHFS *«научной базой для DAAT Crystal +
ASRP.fashion + plasma study · якорным патентом, под которым связана UAP-смежная онкологическая рамка»*
и связывает `C("pat-fbhfs", "pj-uap", "scientific base")`. README:572 упоминает патент только как
строку в портфеле (имя сокращено до «Fractal Biomedical System»). **Claim существует только в
graph-метаданных** — grep по `analysis/`/`reports/`/`experiments/`/`docs/` даёт 0 нагрузочных хитов.
Связь *объявлена, не развита*.

- **Depth / Глубина:** declared (graph), undeveloped (corpus) / объявлена (graph), не развита (corpus)
- **What it establishes / Что устанавливает:** graph-layer intent to frame FBHFS as UAP's scientific anchor.
- **What it does NOT establish / Чего НЕ устанавливает:** substantive textual argument in any analysis .md; README itself uses only a portfolio-row reference.
- **Verification note / Заметка верификации:** re-checked `analysis/`, `reports/`, `experiments/`, `docs/` with grep — 0 backing hits. The cross-archive-synthesis.md (`:81`) explicitly self-limits to *"navigational, not evidentiary"* and does not reference FBHFS. Confirmed declared-vs-developed gap.
- **Investigate-later / Копнуть глубже:** either develop the FBHFS→UAP argument in an analysis .md, or downgrade the graph-edge description to "portfolio adjacency" rather than "scientific base."

## 2. 🟠 Garry Nolan / Stanford — "core hypothesis communicated via Dalton" (graph-only) / graph-only

**EN:** The graph (`build_blueprint.py:215,263,455`) casts Nolan as the external recipient of ASRP's
core hypothesis: *"admin handoff via Dyan Dalton (Feb 2026) · ECP/temporal-desync framing communicated
as core UAP-adjacent oncology hypothesis"*. Nolan also appears in primary Lazar-corpus material
(`bob-lazar-archive/analysis/per-interview/2018-2026_per_interview.md:271`) as a third-party
bismuth/magnesium-sample holder. **But the Dalton handoff has no backing in the analytical .md corpus** —
grep `Nolan|Dalton` across `analysis/`/`reports/`/`experiments/`/`docs/` = 0 hits. The relationship
is a graph-metadata assertion of outreach-intent, not a documented handoff inside this hub.

**RU:** Graph (`build_blueprint.py:215,263,455`) делает Nolan'а внешним получателем ASRP-гипотезы:
*«admin handoff через Dyan Dalton (Feb 2026) · ECP/temporal-desync framing коммуницирован как core
UAP-adjacent oncology hypothesis»*. Nolan также фигурирует в Lazar-корпусе (`:271`) как сторонний
держатель bismuth/magnesium-сэмплов. **Но Dalton-handoff не имеет бэкинга в аналитическом корпусе** —
grep `Nolan|Dalton` по `analysis/`/`reports/`/`experiments/`/`docs/` = 0 хитов. Связь — graph-metadata
утверждение outreach-intent, не документированный handoff внутри хаба.

- **Depth / Глубина:** declared (graph), undeveloped (corpus) / объявлена (graph), не развита (corpus)
- **What it establishes / Что устанавливает:** intent to communicate the temporal-desync hypothesis to Nolan.
- **What it does NOT establish / Чего НЕ устанавливает:** documented handoff or Nolan's response inside this hub.
- **Verification note:** grep confirmed 0 analytical-corpus hits. The Lazar-corpus mention is incidental (third-party sample holder, not ASRP-hypothesis recipient).
- **Investigate-later:** corroborate the Dalton handoff with a primary artifact, or mark as outreach-intent-only.

## 3. 🟠 Cortical Labs "active negotiations (2026-Q2)" — graph-only, plasma-side not UAP-FRAG-001 / graph-only, со стороны plasma, не UAP-FRAG-001

**EN:** Graph (`build_blueprint.py:227,273,453`): Cortical Labs declared an institution with *"active
negotiations (2026-Q2) · entry-point for Track-1 sibling-research validation"*, wired
`C("or-cortical", "pj-plasma", "engaged-with")`. **The edge connects to the plasma-study sibling,
not to UAP-FRAG-001 directly.** Zero hits in any UAP analysis .md. Bilateral-verify (investigation
2026-07-13 §D) confirmed: blood-plasma hub (554 files) has zero "Cortical Labs" hits — so the
engagement is declared in UAP-graph only, unbacked on either side.

**RU:** Graph (`build_blueprint.py:227,273,453`): Cortical Labs объявлен institution с *«active
negotiations (2026-Q2) · entry-point для Track-1 sibling-research validation»*, связь
`C("or-cortical", "pj-plasma", "engaged-with")`. **Ребро ведёт к plasma-study sibling, не к
UAP-FRAG-001 напрямую.** 0 хитов в UAP analysis .md. Bilateral-verify подтвердил: blood-plasma хаб
(554 файла) имеет 0 «Cortical Labs» хитов — engagement объявлен только в UAP-graph, без бэкинга с
обеих сторон.

- **Depth / Глубина:** declared (graph), undeveloped (corpus + bilateral) / объявлена, не развита
- **Investigate-later:** corroborate with Cortical Labs side, or mark as outreach-intent-only. This is the load-bearing revenue-stream claim in `maps/clusters/commerce.md` (income stream #8) — needs backing before canonical promotion.

## 4. ✅ Element-115 / Moscovium — central cross-archive bridge (substantive in corpus) / центральный кросс-архивный мост

**EN:** The strongest internal narrative bridge. `analysis/cross-archive-synthesis.md:15-17` explicitly
splits Lazar's *"stable-115 fuel"* claim (Track 2, 58 files in bob-lazar-archive, failed-validation)
from real JINR+LLNL Moscovium synthesis 2003 → IUPAC naming 2016 (Track 4, 29 files in
dubna-element-115-analysis). The bridge propagates across chernobrov (45), gershtein (32),
war-gov (36), corporate-economic (14). The hub self-consciously treats Lazar as failed-validation,
Dubna as positive-control — the cleanest "navigational, not evidentiary" discipline in the ecosystem.

**RU:** Сильнейший внутренний нарративный мост. `cross-archive-synthesis.md:15-17` явно разделяет
Lazar'овский *«stable-115 fuel»* (Track 2, проваленный) от реального синтеза JINR+LLNL Moscovium
2003 → IUPAC 2016 (Track 4). Мост распространяется на chernobrov (45), gershtein (32), war-gov (36),
corporate-economic (14). Хаб самоконтролируемо трактует Lazar как failed-validation, Dubna как
positive-control — чистейшая «navigational, not evidentiary»-дисциплина в экосистеме.

- **Depth / Глубина:** structural, multi-track, self-disciplined / структурная, много-трековая, самодисциплинированная
- **Verification note:** confirmed clean — the Lazar-vs-Dubna split is the hub's own explicit framing, not an external inference. Reference model for other cross-archive narratives.
- **Investigate-later:** none — this is the exemplar.

## 5. ✅ ECP-2026-04-04 session = Track 1 (substantive, honestly self-flagged) / substantive, честно самофлагован

**EN:** ECP is the artifact investigation (Track 1). `analysis/ecp_validation_report.md:20`,
`analysis/cross_comparison.md:2`, three named percipient reports under `reports/percipient_reports/
ECP-2026-04-04-{001-vladislav,002-ekaterina,003-tatyana}.md`, `experiments/protocol_ecp.md`,
graph-node `ev-ecp`. **The hub honestly flags compromised blinding** at 2 of 3 percipients as
"textbook error mode #3" (`osint-intelligence-analysis/analysis/uap-application.md:98`) — matching
canonical `maps/entities/ecp-2026-04-04-session.md`.

**RU:** ECP — исследование артефакта (Track 1). Три именованных percipient-репорта, protocol_ecp.md,
graph-узел `ev-ecp`. **Хаб честно флагует compromised blinding** у 2 из 3 перципиентов как
«textbook error mode #3» — совпадает с каноническим `ecp-2026-04-04-session.md`.

- **Depth / Глубина:** structural, self-honest / структурная, самочестная
- **Verification note:** confirmed — the compromised-blinding flag is in the hub's own OSINT methodology file, not an external critique.

## 6. Temporal-desynchronization / T₊/T₀/T₋ / 3D-time / H-field — graph-only theory anchors / graph-only theory-anchors

**EN:** Graph (`build_blueprint.py:193-201,279-283`) declares temporal-desync, 3D-time (DOI
10.1142/S2424942425500045), and hyperbolic-field as theory-anchors wired to the UAP project
(`th-temporal → pj-uap` "framing for"). **No analysis .md develops or applies them.** H-field: 0
substantive hits (one false-positive substring "ETH-field" in PURSUE transcript). Note: the "three-
dimensional time" hits in chernobrov-archive are Chernobrov's own Bartini-6D framework, not ASRP's.

**RU:** Graph объявляет temporal-desync, 3D-time (DOI 10.1142/S2424942425500045), hyperbolic-field
как theory-anchors, привязанные к UAP. **Ни один analysis .md их не развивает.** H-field: 0 хитов
(один false-positive «ETH-field» в PURSUE). «Three-dimensional time» в chernobrov — собственный
Bartini-6D framework Chernobrov'а, не ASRP.

- **Depth / Глубина:** declared (graph), undeveloped (corpus)
- **Investigate-later:** if the theory-anchors are load-bearing for UAP, develop them in analysis; otherwise mark as ambient-context-only.

## 7. Considered and rejected / Рассмотрено и отклонено

- **Pavlov (theoretical physicist, Finsler/H-field):** 0 hits. All 50 "Pavlov" matches are (a)
  physiologist Ivan Pavlov as a biological-slowdown datum in Chernobrov, (b) Pavlovo-Posad place,
  (c) expedition member A. Pavlov, (d) patronymics. Pavlov-theorist is local to hyperbolic-platform
  study, does not extend to UAP.
- **Inspira-X:** 0 hits. Every "inspira" match is the generic word "inspiration."
- **ASRP.drift, Kapusta, GMS:** passing — 1 portfolio row each in README:574/388; "GMS" in war-gov
  transcript = 1996 case-code, not ASRP-entity.

## 8. Summary — what to carry forward / Итог

**Survivors:** 1 structural-substantive (Element-115 bridge, §4) · 1 structural-self-honest (ECP, §5) ·
3 declared-undeveloped graph claims (FBHFS, Nolan-handoff, Cortical-negotiations, §1-3) · 1 graph-only
theory-anchor cluster (§6).

**Pattern:** UAP graph-layer (`build_blueprint.py`, `uap_kumu.json`) systematically overshoots the
analytical corpus. Three load-bearing ecosystem edges (FBHFS=base, Nolan=core-hypothesis-recipient,
Cortical=active-negotiations) are declared in graph metadata with zero backing in `analysis/` .md
files. This is the same graph-vs-corpus gap bilateral-verify confirmed for blood-plasma (Cortical/Nolan/
ECP = 0 hits in 554 files). The hub's own `cross-archive-synthesis.md:81` explicitly self-limits to
*"navigational, not evidentiary"* — that discipline should extend to the ecosystem-edges too.

**Owner-action items (open):**
- Cortical Labs Q2 2026 engagement is the load-bearing revenue-stream claim in `commerce.md` income
  stream #8 + blood-plasma revenue route — needs primary-source backing before canonical promotion.
- Nolan/Dalton handoff needs corroboration or downgrade to outreach-intent.

**EN:** All findings are preliminary and subject to validation.
**RU:** Все выводы являются предварительными и подлежат валидации.
