---
title: "Thread — UAP: graph-only edges to institutions and the rest of the ecosystem"
title_ru: "Нить — UAP: рёбра только из графа (институции и связи с экосистемой)"
type: moc
lang: ru
source: "sources/research-hub/studies/uap-reverse-engineering/analysis/ecp_validation_report.md"
related: ["[[uap-reverse-engineering]]", "[[uap-proof-of-concept-berlin-2026]]", "[[doe-los-alamos]]", "[[stanford-nolan]]", "[[garry-nolan]]", "[[hyperbolic-field-platform]]", "[[fbhfs-patent]]"]
cluster: rnd
status: draft
updated: 2026-11-19
---
# Нить: UAP — рёбра, которые держатся только на графе

> Смысловой слой (draft, не канон). История — [UAP reverse engineering](../stories/uap-reverse-engineering.md); досье — [studies/uap-reverse-engineering](../studies/uap-reverse-engineering.md). Отметки ✅/🟡/❌ — как в [README нитей](README.md).

## Зачем эта линия
UAP-хаб — самый эффектный для внешней аудитории и самый скользкий: в графе экосистемы он соединён с государственными институциями и с гиперболическим полем. Нить отделяет, что есть в репозиториях (один малый эксперимент, компиляции), от рёбер, существующих только в графе-визуализации.

## Узлы
[[uap-reverse-engineering]] · [[uap-proof-of-concept-berlin-2026]] · аутрич [[doe-los-alamos]], [[stanford-nolan]], [[garry-nolan]] · соседи по графу: [[hyperbolic-field-platform]], [[fbhfs-patent]]. Курс и статьи СМИ: [курс](../courses/uap-reverse-engineering.md), [статьи медиа](../articles/media.md).

## Что доказано / заявлено
1. Собственный эксперимент (один): ✅ сессия ECP — 7 точных / 2 частичных / 1 промах из 10 параметров; случайный baseline не приведён, перципиентов 3, ослепление нарушено у 2 из 3; отчёт сам отрицает независимую конвергенцию (`sources/research-hub/studies/uap-reverse-engineering/analysis/ecp_validation_report.md:87-89`, `:162`).
2. AI-контроль: ✅ визуальный классификатор не отличает окаменелость от небиологического двойника; происхождение не подтверждает и не исключает (`…/reports/ai_reports/AI-2026-04-09-control-test.md:141`, `:157`).
3. Остальные 10 треков: ✅ компиляции внешнего материала (Лазар, Чернобров, Дубна/элемент 115, OSINT, архивы); цепочка Лазар → 115 → JINR/LLNL → Amentum — карта гипотез, не институциональный конвейер (`…/README.md:329`). Заявка Черноброва в РФ прекращена, не выдана (`…/chernobrov-archive/README.md:209`).
4. Рёбра UAP → DoE/LANL/Stanford/NCI/Boeing/VA: 🟡 только граф `uap_kumu.json`; писем, откликов, контактов в репо нет (claims-ledger C22, `materials/claims-ledger.md:64`; [история](../stories/uap-reverse-engineering.md)). «DoE/LANL — первый федеральный читатель репо», «NSWC IHD feedback» — unbacked.
5. UAP → гиперболическое поле / FBHFS: 🟡 только граф-узлы `pat-fbhfs`/`th-hyperbolic` (скрипт сборки не в клоне) ([платформа](../stories/hyperbolic-platform.md)). Размеры графа в README (275/447/64) и в JSON (499/896/83) расходятся.
6. UAP → курс: 🟡 курс косвенно, явной ссылки на study нет (`maps/courses/uap-reverse-engineering.md:23`). UAP → статья СМИ: ✅ «Dubna against or together with Area S4…» ([media](../articles/media.md)).
7. UAP → патент/публикация: ❌ собственных нет. Entity UAP в памяти помечена draft; Берлин-2026 (proof-of-concept) — событие в графе, не подтверждено исследованием.
8. Артефакт UAP-FRAG-001: ❌ функция «маяка», «биометалл», «переменная радиоактивность» — справки, SEM/XRF/гамма-отчётов нет (`ecp_validation_report.md:58`).

## Как честно говорить снаружи
«Хаб — подборка компиляций с одним малым собственным экспериментом (сессия ECP с нарушенным ослеплением и AI-контроль, не позволяющий судить о происхождении артефакта). Это инструмент порождения гипотез, не доказательство аномального происхождения. С государственными институциями подтверждённых контактов нет». Не писать: «сотрудничаем с DoE/LANL/Stanford/Boeing», «реверс-инжиниринг подтверждён», «связь с гиперболическим полем доказана».

## Открытые вопросы
- Какие реальные контакты с DoE/LANL, NSWC IHD, Stanford есть вне репо (пока unverifiable-offline).
- Кто и как проверил «референс» артефакта; chance-baseline для 7/10.
- Решение владельца: оставлять ли UAP в публичных материалах кампании вообще (репутационный риск для остального).
