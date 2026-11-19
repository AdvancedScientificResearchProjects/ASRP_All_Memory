---
title: "Thread — applicants are individuals vs 'the LLP/TOO holds' wording drift"
title_ru: "Нить — заявители физлица против формулировки «ТОО держит»"
type: moc
lang: ru
source: "materials/identifiers.md"
related: ["[[asrp-too-pnir-kazakhstan]]", "[[asrp-llc-florida]]", "[[asrp-group-ubo]]", "[[gfs-patent]]", "[[fbhfs-patent]]", "[[drift-patent]]", "[[inspira-x-patent]]", "[[axionetic-patent]]", "[[body-food-patent]]"]
status: draft
updated: 2026-11-19
---
# Нить: кто держит патентные заявки (и как это пишут источники)

> Смысловой слой (draft, не канон). Канон — `materials/identifiers.md` § Kazpatent / PCT и claims-ledger C13, C15; решение владельца — `log.md:47`. Отметки ✅/🟡/❌ — как в [README нитей](README.md).

## Зачем эта линия
В десятках мест репозиториев и сайта написано, что патенты «держит ТОО ПНИР» (или «ASRP LLP»). Документы заявок говорят иное. Для краудфандинга и инвестора это критично: неверная фраза о правах — прямой юридический и репутационный риск.

## Узлы
Юрлица: [[asrp-too-pnir-kazakhstan]], [[asrp-llc-florida]], [[asrp-group-ubo]]. Заявки: [[fbhfs-patent]], [[inspira-x-patent]], [[gfs-patent]], [[drift-patent]], [[axionetic-patent]], [[body-food-patent]]. Истории, где расхождение названо: [GFS](../stories/global-forecasting-system.md), [drift](../stories/asrp-drift.md), [Inspira-X](../stories/inspira-x.md), [платформа](../stories/hyperbolic-platform.md), [сновидения](../stories/banchenko-dream-research.md), [GMS](../stories/gms.md), [журнал](../stories/asrp-science-journal.md), [ASRP.art](../stories/axionetic-art.md).

## Что доказано / заявлено
1. Факт: ✅ во всех заявках с документами заявители — физические лица (FBHFS, GFS, Biophotonic, Axionetic — три сооснователя; drift — двое; Inspira-X — физлицо и двусмысленная запись «Банченко / ТОО»); ТОО — адрес для переписки и плательщик пошлин; документа об уступке не найдено; Axionetic — первые заявки на Банченко (`maps/patents/axionetic.md:46-47`) (`materials/identifiers.md:25`; claims-ledger C13, C15; `materials/claims-ledger.md:55`, `:57`).
2. Решение владельца 2026-11-19: ✅ заявители остаются физлицами, уступку на ТОО пока не оформлять; в публичных текстах не писать, что патенты принадлежат компании (`log.md:47`).
3. Выданные патенты: ❌ нет ни одного. KZ 37070 (из README Body Food) — не подавать как выданный патент, чей это документ — не установлено (`materials/identifiers.md:71`; `log.md:47`).
4. Дрейф формулировок (это 🟡 — каждое утверждение «ТОО/LLP держит» — слово репозитория, не документ):
   - GFS: «ASRP LLP» держит патент — RU-половина README и страницы треков ([история GFS](../stories/global-forecasting-system.md), «Что заявлено»).
   - drift: правообладатель «ТОО ПНИР» (`sources/research-hub/studies/asrp-drift/archive/README_2026-11-19_pre-showcase.md:318`).
   - Inspira-X: держатель «ТОО ПНИР», лицензирование через ТОО ([история](../stories/inspira-x.md)).
   - Сновидения: «предполагаемый правообладатель» — ТОО (`sources/research-hub/studies/banchenko-dream-research/archive/README_2026-11-19_pre-showcase.md:341`).
   - GMS: общий правообладатель GMS и GFS — ТОО (`sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:61`).
   - Платформа: «ASRP LLP» (`sources/research-hub/studies/hyperbolic-platform/metadata.yaml:41`); журнал, статья 003: «ASRP LLP» ([история](../stories/asrp-science-journal.md)).
   - Seed/MONEY_FLOW: ТОО «holds the patent portfolio» (`materials/claims-ledger.md:57`, C15).
5. Три разных названия юрлица в текстах — ASRP LLC (Florida, действует), ASRP ТОО ПНИР (Казахстан), «ASRP LLP» — последнее в реестре как действующее юрлицо отсутствует; UK-компания ликвидирована в 2019 ([[asrp-uk-entity]]; `materials/identifiers.md:24-26`).
6. Авторское право (не патенты): ✅ из 4 US Copyright три — на Banchenko лично, одно (VAu001586295, картина) — на ASRP LLC (`materials/identifiers.md:38-44`).
7. Счёт заявок: документы дают 6 национальных + 2 отозванных предшественника + 1 PCT (считается изъятой); счёт «7 KZ + 1 PCT» — по прежнему решению владельца, расходится с документами (`materials/identifiers.md:67`; [overview](../overview.md)). В этой нити — только документальный счёт.
8. Процесс: 🟡 требование о патентном поверенном РК от 2026-05-18, по drift срок ответа 2026-08-18; исход не виден (`materials/identifiers.md:69`).

## Как честно говорить снаружи
«Патентные заявки в Казахстане поданы тремя соучредителями как физическими лицами; компания-ТОО указана как адрес переписки и плательщик пошлин. Патенты не выданы». Не писать: «наши патенты», «патентный портфель компании», «ТОО/LLP владеет патентом», «патент GFS/drift/Inspira-X», «KZ 37070 — патент». Права на использование компанией — вопрос лицензии/уступки, которого в документах нет.

## Открытые вопросы
- Когда и в какой форме владелец захочет оформить уступку/лицензию (сейчас — не блокер).
- Что с Body Food: подавалась ли заявка вообще; чьи номера 36553, 8277, 37070 и др. из README (`materials/identifiers.md:71`).
- Какие репозитории править: README study-репо до сих пор содержат «ТОО/LLP держит» (правка — решение владельца, память исправляет только свои страницы).
