---
title: "Story — QTDSA: oscillator-array time-deviation sensor, concept stage"
title_ru: "История — QTDSA: массив осцилляторов для измерения отклонения времени, стадия концепции"
type: moc
lang: ru
source: "sources/research-hub/studies/qtdsa/README.md"
related: ["[[qtdsa]]", "[[hyperbolic-field-platform]]", "[[asrp-too-pnir-kazakhstan]]"]
status: draft
updated: 2026-11-19
---
# QTDSA: история и смысл

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA/blob/main/guide/EVIDENCE.md) (в репо есть только `guide/EVIDENCE.md`; OPEN и FIGURES пока нет)

> Смысловой слой (draft, не канон). Досье: [studies/qtdsa](../studies/qtdsa.md). `S/` = `sources/research-hub/studies/qtdsa/`.

## Зачем
QTDSA — концепция многоканальной системы, которая оценивает отклонение времени косвенно, по нестабильности фазы и частоты массива разнородных осцилляторов (кварц, TCXO, OCXO, MCU) с компенсацией задержек (`S/archive/README_2026-11-19_pre-showcase.md:56`–`60`). Принцип: «это не часы — это детектор нестабильности» (`S/archive/README_2026-11-19_pre-showcase.md:68`). Какую научную гипотезу система должна проверять, README не говорит (досье § Открытые вопросы).

## Что доказано
- На прежнем пине `0b2bdfd` в репо один файл `README.md` (`git ls-files`); кода, данных, железа, прошивки нет (`S/archive/README_2026-11-19_pre-showcase.md:230`). Номера строк README относятся к прежней редакции (409 строк), сохранённой в `S/archive/README_2026-11-19_pre-showcase.md`; текущий README (после showcase-реструктуризации) — 175 строк.
- Сам документ признаёт: оборудование не построено, прошивка не написана, данные не собраны (`S/archive/README_2026-11-19_pre-showcase.md:63`).
- Патентной заявки на QTDSA нет; README прямо открещивается от патентной базы (`S/archive/README_2026-11-19_pre-showcase.md:333`).
- История git: «4 коммита, 2026-04-18 и 2026-07-18» — по досье, в shallow-клоне не перепроверено; заголовок раньше не содержал «Grade» (досье § Поправки).

## Что заявлено, но не доказано
- Все числа — **целевые параметры ТЗ**, не измерения: 8 каналов минимум, 16–64 цели, разрешение 10–50 пс (`S/archive/README_2026-11-19_pre-showcase.md:126`, `:134`).
- Формула компенсации задержек T_corrected = T_measured − T_cable − T_hw − T_comm — в спецификации, не проверена (`S/archive/README_2026-11-19_pre-showcase.md:148`).
- Дорожная карта из 4 фаз — **план**, ни одна не начата (`S/archive/README_2026-11-19_pre-showcase.md:223`).
- «Quantum-Grade» в названии не определено (`S/archive/README_2026-11-19_pre-showcase.md:1`).

## Откуда и куда
- QTDSA → гиперболическое поле / FBHFS: ❌ README противопоставляет QTDSA исследованиям Hyperbolic Field и отрицает привязку к патентным заявкам ASRP (`S/archive/README_2026-11-19_pre-showcase.md:334`–`335`). Прежняя формулировка памяти «биохрональная сенсорная линия» (claims-ledger C24) опровергнута.
- QTDSA → смежные репо (agri, plasma, yeast, ASRP.art, UAP): 🟡 перечень «Related Research Repositories», не зависимость (`S/archive/README_2026-11-19_pre-showcase.md:356`–`361`).
- QTDSA → продукт, курс, публикация, патент: ❌ нет ни одного звена.
- PLFM RADAR в README подан как репо экосистемы, память относит его к внешним форкам — не добавляю как исследование ASRP (досье § Поправки).

## Как честно говорить снаружи
QTDSA — проектная спецификация прибора на стадии концепции; оборудование не построено, измерений нет. Это не часть патентных заявок ASRP и не заявленный результат.

## Слабые места и открытые вопросы
- Кто автор ТЗ и ответственный; бюджет, сроки, элементная база не названы.
- Как будет проверяться разрешение ≤ 10–50 пс и целевая девиация Аллана.
- Колонка ID патентов в README устарела относительно реестра (досье § Поправки); канон — `materials/identifiers.md`.

## Материалы
[studies/qtdsa](../studies/qtdsa.md) · `S/README.md` · [[qtdsa]] · claims-ledger C24 (`materials/claims-ledger.md`) · `materials/harvest/deep/qtdsa.json` (не канон)
