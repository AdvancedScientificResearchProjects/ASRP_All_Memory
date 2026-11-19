---
title: "Story — ASRP.art (Axionetic): specification and audit, not a working platform"
title_ru: "История — ASRP.art (Axionetic): спецификация и аудит, не работающая платформа"
type: moc
lang: ru
source: "sources/research-hub/studies/axionetic-art/README.md"
related: ["[[asrp-art]]", "[[axionetic-patent]]", "[[drift-patent]]", "[[kapusta-money]]"]
status: draft
updated: 2026-11-19
---
# ASRP.art: история и смысл

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/guide/FIGURES.md)

> Смысловой слой (draft, не канон). Досье: [studies/axionetic-art](../studies/axionetic-art.md). `S/` = `sources/research-hub/studies/axionetic-art/` (строки сверены с текущим `main`; цитаты README — по прежней редакции `S/archive/README_2026-11-19_pre-showcase.md`).

## Зачем
Предложенная реестрово-исследовательская платформа: регистрировать произведения и проверять гипотезу, вызывает ли произведение у независимых зрителей воспроизводимый отклик, связанный с измеримыми признаками состояния автора (`S/archive/README_2026-11-19_pre-showcase.md:25`). Репо — спецификация и аудит; оно само называет гипотезу непроверенной и считает нулевой/смешанный исход допустимым результатом (`S/archive/README_2026-11-19_pre-showcase.md:25`, `:34`). Место в ASRP: «искусство и сознание» — сюда ведут ожидания патентной семьи и интеграции с Kapusta.

## Что доказано
- Независимый скептический обзор: данных ASRP, этики, пререгистрации, репликации нет (`S/reports/audits/SCIENTIFIC_SKEPTIC_REVIEW.md:22`).
- Есть ограниченное синтетическое демо реестра (код, не продакшен) (`S/archive/README_2026-11-19_pre-showcase.md:41`, `S/src/asrp_art_app/service.py:1`); примеры паспортов — плейсхолдеры (`S/docs/product/PASSPORT_EXAMPLES.md:7`).
- Цепочка патентов — по документу репо, выписки Kazpatent нет (OQ-041/042): KZ 327274 считается отозванной 2025-03-14; по KZ 380648 формальная экспертиза пройдена 2025-09-17, ускоренная отклонена 2025-09-24; PCT/KZ2026/000010 считается отозванной 2026-05-12 (`S/docs/patents/ASRP_ART_PATENT_FAMILY.md:13`–`15`).
- Заявители в реестре репо — физлица (`S/data/registries/PATENT_REGISTRY.csv:2`); ТОО — только плательщик пошлин (досье § Поправки).
- Рыночные цифры (Art Basel & UBS) — внешние факты, не результаты ASRP (`S/archive/README_2026-11-19_pre-showcase.md:177`); «21 ссылка сверена по Crossref» — самоотчёт реестра репо, Crossref здесь не перепроверялся (`S/data/registries/PROJECT_STATUS.csv:8`).

## Что заявлено, но не доказано
- Отклики зрителей связаны с состоянием автора — гипотеза (`S/docs/science/CLAIMS_EVIDENCE_MATRIX.md:14`); охват патентом системы «uncertain» (`S/docs/executive/EXECUTIVE_SUMMARY.md:20`).
- EXP-001 — черновик дизайна: не пререгистрация, без этики, метрика EEG намеренно не задана (`S/docs/experimental-design/ASRPART-EXP-001.md:7`, `:11`).
- Certified Expert Evaluator — только дизайн (`S/docs/product/CERTIFIED_EXPERT_EVALUATOR.md:7`); биофотонный канал — без прототипа (`S/docs/integrations/BIOPHOTONIC_NEUROINTERFACE.md:9`); интеграция KAPUSTA — контракт, не работает (`S/docs/integrations/KAPUSTA_INTEGRATION.md:14`); экономика — сценарии (`S/docs/business/ECONOMIC_MODEL.md:7`).
- «Оценка по нейроданным» (SPR) исключена из MVP; слова SPR в репо нет (`S/docs/executive/EXECUTIVE_SUMMARY.md:19`; claims-ledger C17).
- Видео презентации — иллюстрация концепта, не запись работающей системы (`S/assets/video/README.md:7`, только origin/main `a9c37f2`).

## Откуда и куда
- Патентная семья → платформа: ✅ документы заявок в репо и в кабинете ([досье](../patents/axionetic.md)); ❌ «PCT активна» не подтверждается — считается отозванной (по документу репо). Заявители — физлица (решение владельца 2026-11-19, `log.md`); юридические шаги по `2026/000010` владелец отложил.
- drift → ASRP.art («питает»): 🟡 только со стороны drift (`sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:125`); в этом репо drift как поток данных не показан ([drift](asrp-drift.md)).
- ASRP.art → Neiry/Rebis/Saatchi: ❌ партнёрств нет; Neiry — строка устаревшей спецификации и задача Todo, Saatchi — план листинг-интеграции (`S/TECHNICAL_SPECIFICATION.md:191`, `:224`).
- Платформа → статья в СМИ: ✅ статья «ASRP.art: Awakening art…» есть в `maps/articles/media.md:44` (запись «ASRP.art: Awakening art…»).
- Платформа → курс/исследование людей: ❌ исследование людей заблокировано (этика, заморозка протокола) (`S/archive/README_2026-11-19_pre-showcase.md:81`).

## Как честно говорить снаружи
ASRP.art — спецификация и аудит проекта регистрации произведений искусства с исследовательской гипотезой, которая пока не проверена. Патентная семья — заявки (часть отозвана), не выданные патенты; заявители — физические лица. Работающей платформы и партнёрств с аукционными домами или нейрокомпаниями нет.

## Слабые места и открытые вопросы
- PCT/2026/000010 vs кабинетный номер KZ 380648 — нужна выписка Kazpatent/WIPO; основание приоритета KZ 380648 → KZ 327274 (OQ-041/042).
- Репо внутренне непоследователен по номерам (`ECOSYSTEM_DEPENDENCIES.csv`: «KZ 2025/1097.1 core patent») (досье § Поправки). Не путать: FBHFS = KZ 2025/1095.1, 2025/1097.1 = Biophotonic — см. `materials/identifiers.md` (строки 56 и 60).
- Права на метод RU 2848137 (OQ-017); «54 из 55 юнит-тестов проходят, один падает» — по досье, прогон здесь не воспроизводился (в репо самоотчёт: «55 tests, OK», `S/reports/CTO_ASRP_ART_INTEGRATION_STATUS.md:38`).
- Любое «Phase III идёт» — память vs репо расходятся; брать README.

## Материалы
[studies/axionetic-art](../studies/axionetic-art.md) · [patents/axionetic](../patents/axionetic.md) · [[asrp-art]] · `S/docs/science/CLAIMS_EVIDENCE_MATRIX.md` · `S/docs/patents/ASRP_ART_PATENT_FAMILY.md` · `materials/identifiers.md`
