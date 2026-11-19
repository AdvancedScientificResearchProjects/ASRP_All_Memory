---
title: "Thread — 'sibling lists' are not dependencies (QTDSA and 'Related Research Repositories')"
title_ru: "Нить — «списки соседей» не зависимости (QTDSA и «Related Research Repositories»)"
type: moc
lang: ru
source: "sources/research-hub/studies/qtdsa/README.md"
related: ["[[qtdsa]]", "[[hyperbolic-field-platform]]", "[[asrp-art]]", "[[asrp-drift]]", "[[uap-reverse-engineering]]", "[[gms]]"]
status: draft
updated: 2026-11-19
---
# Нить: «списки соседей» ≠ зависимости

> Смысловой слой (draft, не канон). Истории: [QTDSA](../stories/qtdsa.md) · [drift](../stories/asrp-drift.md) · [GMS](../stories/gms.md) · [платформа](../stories/hyperbolic-platform.md). Отметки ✅/🟡/❌ — как в [README нитей](README.md).

## Зачем эта линия
В репозиториях ASRP много разделов «Related repositories», графов и перечней экосистемы. Агент, видя стрелку или соседство в списке, легко записывает «A зависит от B» или «A питает B». Эта нить — правило чтения: соседство в списке — не зависимость, пока нет потока данных, кода или документа на обеих сторонах.

## Узлы
Эталонный случай — [[qtdsa]]; те же паттерны: [[asrp-drift]] («питает» пять подсистем), [[gms]] (GFS ⊂ GMS), [[uap-reverse-engineering]] (граф-узлы), [[asrp-art]] (`ECOSYSTEM_DEPENDENCIES.csv`), [[hyperbolic-field-platform]] (карта семейства).

## Что доказано / заявлено
1. QTDSA → семейство гиперболического поля: ❌ README противопоставляет QTDSA исследованиям Hyperbolic Field и отрицает привязку к патентным заявкам ASRP (`sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:334-335`); прежняя формулировка памяти «биохрональная сенсорная линия» опровергнута (claims-ledger C24, `materials/claims-ledger.md:66`).
2. QTDSA → смежные репо (agri, plasma, yeast, ASRP.art, UAP): 🟡 это перечень «Related Research Repositories», не зависимость (`…/README.md:356-361`).
3. QTDSA сам: ✅ один README (ТЗ); оборудование не построено, прошивка не написана, данные не собраны (`…/archive/README_2026-11-19_pre-showcase.md:63`, `:230`); числа (8 каналов, 10–50 пс) — целевые параметры, не измерения (`:126`, `:134`); патентной заявки нет (`:333`); номера строк — по прежнему README, `archive/README_2026-11-19_pre-showcase.md` ([QTDSA](../stories/qtdsa.md)).
4. drift «питает» Inspira-X, FBHFS, Biophotonic, GFS, ASRP.art: 🟡 само репо называет это односторонним утверждением (`sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:196`); обратной стороны нет ([нить стека](inspira-drift-daat-stack.md)).
5. GFS ⊂ GMS: 🟡 только whitepaper; общий номер заявки не подтверждён ([GMS](../stories/gms.md)).
6. ASRP.art ← drift: 🟡 только со стороны drift; в ASRP.art-репо drift не показан как поток (`sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:125`).
7. UAP ↔ гиперболика: 🟡 граф-узлы ([нить UAP](uap-graph-only-edges.md)).
8. PLFM RADAR назван в README QTDSA репозиторием экосистемы, память относит его к внешним форкам — не исследование ASRP ([QTDSA](../stories/qtdsa.md)).
9. Реестровые связи: `materials/relations-ledger.md` хранит «документ говорит A→B» с `path:line`; это не подтверждённый факт (draft) — перед тем как сказать «A зависит от B», нужны ✅ с обеих сторон.

## Как честно говорить снаружи
Описывать проекты по отдельности и называть связь только там, где есть ✅: «задумано как единая экосистема; интеграции между большинством проектов пока на уровне архитектуры и общих авторов». Не писать: «единая платформа из N работающих модулей», «X питает Y», «стек».

## Открытые вопросы
- Кто автор ТЗ QTDSA и ответственный; бюджет и сроки не названы.
- Как проверять каждое ребро графа: нужен ли отдельный реестр «ребро → доказательство на обеих сторонах» (сейчас — `materials/relations-ledger.md` и эти нити).
