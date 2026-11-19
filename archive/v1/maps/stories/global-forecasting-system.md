---
title: "Story — Global Forecasting System (GFS): dream-based forecasting, product plane down"
title_ru: "История — Global Forecasting System (GFS): прогнозы по снам, продуктовая плоскость выключена"
type: moc
lang: ru
source: "sources/research-hub/studies/global-forecasting-system/README.md"
related: ["[[gfs]]", "[[gfs-patent]]", "[[pub-forecasting-banchenko-technology]]", "[[pub-gms-gfs-whitepaper]]", "[[kapusta-money]]", "[[arcanum12th-bot]]"]
status: draft
updated: 2026-11-19
---
# GFS: история и смысл

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/guide/FIGURES.md)

> Смысловой слой (draft, не канон). Досье: [studies/global-forecasting-system](../studies/global-forecasting-system.md). `S/` = `sources/research-hub/studies/global-forecasting-system/`.

## Зачем
GFS по собственному описанию превращает сны и биосенсорные данные в прогнозы социальных, геополитических и экономических событий (B2G/B2B) и позиционируется как конкурент BlackRock Aladdin (`S/archive/README_2026-11-19_pre-showcase.md:62`). В ASRP это «коммерческое лицо» линии сновидений: к нему сходятся метод Банченко, ИИ-модель Капустина, патентная заявка и идея кредита Kapusta за точность. Репо (Трек 4) — сплошная сверка того, что из этого действительно есть в коде.

## Что доказано
- Живая проверка 2026-08-11: OpenAPI продуктового домена — 24 пути / 33 операции, маршрута, запускающего анализ, нет (`S/ecosystem-reconciliation/analysis/call-graph.md:74`); публичный путь отдаёт 410 Gone с 2026-08-06 (security-fix), замена не построена (`…:76`). Владелец 2026-11-19: API сейчас не работает (`log.md`).
- Вход движка — только свободный текст; путей загрузки биосенсоров/EEG/GSR/генетики в коде нет (`S/ecosystem-reconciliation/analysis/QA_REVIEW.md:42`).
- gfs-mcp реализует ровно 71 инструмент — единственная заголовочная цифра, сошедшаяся точно (`…/QA_REVIEW.md:48`).
- Кода GMS-whitepaper (Mental Object, QRL, слой прав) в организации нет (`…/QA_REVIEW.md:92`); «Kapusta» в коде — один целочисленный столбец баланса (`…/QA_REVIEW.md:53`).
- Заявка KZ 2025/1096.1 — три физлица-заявителя, ТОО лишь адрес для корреспонденции (`S/methodology-papers/catalog/identifiers.md:32`); оба DOI статей сверены 2026-07-10 (`…:15`).
- Регрессионные таблицы статьи 2024 не показывают значимого предиктора (`S/ecosystem-reconciliation/design/SOURCE-NOTE-banchenko-technology-2024.md:122`); сама статья даёт R²=0.111 при N=10 (досье § Поправки).
- Devpost-страница, приведённая как доказательство победы Theta EuroCon, победы не показывает (`…/QA_REVIEW.md:68`; claims-ledger C12).

## Что заявлено, но не доказано
- «Версионируемый рабочий продукт с живым API» — опровергнуто для продуктовой плоскости (`S/product-and-build/analysis/MASTER_product.md:13`; C9).
- Сны + биосенсоры питают прогнозы — биосенсорного пути в коде нет (`S/archive/README_2026-11-19_pre-showcase.md:62`; C10).
- Контур «точность прогноза → кредит» (механизм патента) — описан, нигде не реализован (`S/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:54`; C11).
- Интервалы «сон → событие» у чисел Фибоначчи; «корреляция сон/рынок продемонстрирована» — собственный source-note говорит, что таблицы этого не подтверждают (`S/methodology-papers/analysis/paper-jjr-forecasting.md:35`; `…/SOURCE-NOTE…:134`).
- Задержки API (15–25 с) — со страницы продукта, не измерение (`S/product-and-build/analysis/MASTER_product.md:42`); v2.0 — план (`…/version-history.md:41`).
- Держатель патента «ASRP LLP» — в RU-половине README и страницах треков осталось, хотя заявители — физлица (досье § Поправки; C13).

## Откуда и куда
- Dream sync + Kapustin Markers → GFS: 🟡 заявлено; код Markers не опубликован; GFS-репо называет его концептуальным ([сновидения](banchenko-dream-research.md)).
- Статья 2024 (`10.33425/2690-8077.1119`, впервые называет GFS) → заявка KZ 2025/1096.1: 🟡 по lineage (текст формулы связь не подтверждает) ([publication-lineage](../publication-lineage.md)); предшественник — отозванная 2024/1018.1 ([досье заявки](../patents/gfs.md)).
- GFS → продукт с API: ❌ продуктовая плоскость выключена (см. выше); 🟡 сайт с тарифами остаётся.
- drift → GFS: 🟡 п. 4 формулы заявки drift и README drift; ❌ в GFS-репо потока данных от drift нет ([drift](asrp-drift.md)).
- Arcanum12th-бот → GFS: ❌ в код GFS уходит только текст сна; биосенсорного кода нет (log.md, запись «глубокое чтение»).
- GFS → GMS / Kapusta: 🟡 whitepaper 2025 называет GFS подпроектом GMS ([GMS](gms.md)); ❌ кода кошелька нет (C14).
- GFS → хакатон Theta: ❌ победа не подтверждена (C12).
- US Copyright TXu002114560 (2018, идея GFS): ✅ реестр; второй номер VAu 001-625-508 — по реестру Copyright Office не подтверждён, не вносить как ID (`maps/publication-lineage.md`).

## Как честно говорить снаружи
GFS — исследовательская система прогнозов по текстам снов, на которую подана патентная заявка в Казахстане (не выдана, статус экспертизы не подтверждён кабинетом; заявители — физические лица). Публичный API прогнозов сейчас не работает; биосенсорный вход и контур «точность → кредит» не реализованы в коде. Статистическая сила опубликованных работ ограничена (малая выборка, значимых предикторов в таблицах нет).

## Слабые места и открытые вопросы
- Сколько прогнозов реально выдано и какова точность — агрегата нет.
- Что защищает формула KZ 2025/1096.1 (репо ссылается на data-pack). Уступка прав на ТОО не стоит в планах: решение владельца 2026-11-19 — пока всё остаётся на физлицах (`log.md`).
- Выборка Paper 2: 158 против 136; пять несовместимых схем счёта pass (`S/ecosystem-reconciliation/README.md:209`).
- Дата повторной подачи: 2025-11-07 (кабинет) vs 2025-11-08 (патент-репо) — приведены обе (досье § Поправки).
- Решения владельца по существующим системам стоят в очереди — 8 развилок (`S/ecosystem-reconciliation/NEXT.md:22`).

## Материалы
[studies/global-forecasting-system](../studies/global-forecasting-system.md) · [patents/gfs](../patents/gfs.md) · [[gfs]] · `S/ecosystem-reconciliation/analysis/QA_REVIEW.md` · `materials/claims-ledger.md` C9–C14 · `materials/harvest/deep/global-forecasting-system.json`
