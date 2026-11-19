---
title: "Thread — dream-to-forecast chain (Banchenko method → Arcanum12th bot → GFS)"
title_ru: "Нить — цепочка «сон → прогноз» (метод Банченко → бот → GFS)"
type: moc
lang: ru
source: "sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/QA_REVIEW.md"
related: ["[[banchenko-algorithm]]", "[[pub-dream-synchronisation]]", "[[pub-lucid-dreaming-induction]]", "[[arcanum12th-bot]]", "[[arcanum12th-education]]", "[[gfs]]", "[[gfs-patent]]", "[[pub-forecasting-banchenko-technology]]", "[[kapusta-money]]", "[[gms]]"]
status: draft
updated: 2026-11-19
---
# Нить: «сон → прогноз» (Банченко → бот → GFS)

> Смысловой слой (draft, не канон). Эта нить собирает цепочку из историй [сновидения](../stories/banchenko-dream-research.md) и [GFS](../stories/global-forecasting-system.md). При расхождении прав реестр `materials/`, выше — первичный документ `sources/`. Отметки: ✅ показано в коде/данных/документе · 🟡 только заявлено · ❌ опровергнуто или нет в источнике.

## Зачем эта линия
Это самый старый и самый «продающий» сюжет ASRP: метод работы со снами даёт данные, данные кормят ИИ-сопоставление, сопоставление — прогнозы событий (B2G/B2B), а точность прогноза должна стать «кредитом» Kapusta. Агенту, готовящему внешний текст (краудфандинг, питч), важно видеть, какие звенья существуют, а какие — только слайд.

## Узлы
- Метод: [[banchenko-algorithm]] (осознанные сны) и [[pub-dream-synchronisation]] (групповая синхронизация) — [история](../stories/banchenko-dream-research.md).
- Сбор данных: [[arcanum12th-bot]] (дневник снов) и школа [[arcanum12th-education]].
- Прогноз: [[gfs]] — [история](../stories/global-forecasting-system.md); заявка [[gfs-patent]]; статья [[pub-forecasting-banchenko-technology]].
- Надстройки (замысел): [[gms]] ([история](../stories/gms.md)), [[kapusta-money]].

## Что доказано / заявлено
1. Метод → статьи: 🟡 три статьи в сторонних изданиях (JBN/OAText, Moscow Econ. J., Opast), рецензирование не проверялось; DOI — по самоотчёту (Crossref даёт 2022 для JBN) — `materials/identifiers.md:81-83`, [lineage](../publication-lineage.md). Пилоты на 7–18 человек, без контрольной группы, по самоотчёту ([история сновидений](../stories/banchenko-dream-research.md), «Что доказано»).
2. Статья о синхронизации → «алгоритм Капустина» (ИИ-сопоставление): 🟡 заявлено; код не опубликован, проверить нельзя (`sources/research-hub/studies/banchenko-dream-research/dream-synchronization/analysis/MASTER_dream-synchronization.md:44`).
3. Метод → бот: 🟡 бот называют носителем «ранней методологии» (`…/lucid-dreaming-induction/analysis/MASTER_banchenko-algorithm.md:90`); статьи бота не упоминают, дневники вели в Telegram ([история](../stories/banchenko-dream-research.md), «Что заявлено»).
4. Бот → GFS: ✅ в старом Telegraf-боте текст сна уходит в платный необязательный `/analyze`; ❌ биосенсоров и носимых устройств в коде четырёх репозиториев бота нет, в grammY-версии `forecast: false` (`maps/entities/arcanum12th-bot.md`, раздел «Код ботов»; `src/handlers/dreams.ts:16` в репозитории бота).
5. Сны + биосенсоры → GFS: ❌ вход движка — только свободный текст (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/QA_REVIEW.md:42`; claims-ledger C10).
6. GFS → работающий API: ❌ публичный путь отдаёт 410 Gone с 2026-08-06 (`…/analysis/call-graph.md:74-76`); владелец 2026-11-19: API сейчас не работает (`log.md:54`, C9).
7. Статья 2024 → «корреляция сон/рынок продемонстрирована»: ❌ регрессионные таблицы значимого предиктора не показывают; R²=0.111 при N=10 (`…/design/SOURCE-NOTE-banchenko-technology-2024.md:122`; [история GFS](../stories/global-forecasting-system.md)).
8. Статья 2024 → заявка KZ 2025/1096.1: 🟡 по lineage ([publication-lineage](../publication-lineage.md)); текст формулы связь не подтверждает (не проверялось). Предшественник 2024/1018.1 отозван 2025-04-01 — `materials/identifiers.md:58-59`. Заявители — три физлица ([[gfs-patent]], C13); заявка не выдана.
9. GFS → Kapusta (точность → кредит): ❌ не реализовано; в коде Kapusta — один целочисленный баланс за публикацию сна (C11; `QA_REVIEW.md:53`).
10. GFS → хакатон Theta: ❌ победа не подтверждена (C12).

## Как честно говорить снаружи
«Мы развиваем метод работы со снами (малые пилоты, статьи в сторонних изданиях) и экспериментальный сервис анализа текстов снов; на систему прогнозов подана патентная заявка в Казахстане — она не выдана, заявители физические лица. Публичный API прогнозов сейчас не работает; биосенсорный вход, рейтинг точности и токен Kapusta пока не реализованы». Не писать: «работающая система прогнозов», «анализ ЭЭГ/КГР», «патент GFS», «победа на Theta», «ТОО держит патент».

## Открытые вопросы
- Сколько прогнозов реально выдано и какова точность — агрегата нет ([история GFS](../stories/global-forecasting-system.md), «Слабые места»).
- Что именно защищает формула KZ 2025/1096.1 и когда ответ ведомства; уступка на ТОО не планируется (решение владельца, `log.md:47`).
- Где лежит код «алгоритма Капустина» и жив ли он вне статьи — см. нить [Kapusta и QRL](kapusta-qrl.md).
- Этика и согласие участников пилотов в репозиториях не упомянуты.
