---
title: "Presentations + doc-dump harvest (verified snapshot)"
title_ru: "Harvest презентаций + doc-dump (верифицированный снимок)"
type: moc
lang: ru
status: verified
related: ["[[2026-07-14-education-backup-harvest]]", "[[denis-banchenko]]", "[[commerce]]", "[[identifiers]]"]
updated: 2026-07-14
---

# Presentations + doc-dump harvest

> 🪦 **Источник снят:** субмодуль `sources/legal/data-dumps/documents` удалён из `.gitmodules` (2026-11). Ссылки на него ниже — исторические, путь больше не резолвится.

**Что это.** Два параллельных Sonnet-harvest'а (fallback после GLM usage-cap): (S3) deck-workspace
`sources/knowledge/presentations/`, (S4) ранний бэкап `sources/legal/data-dumps/documents/` (2026-01-12).
Нагрузочные claim'ы перепроверены мной вручную (file:line/jq). **НЕ канон.**

## A. Presentations (S3) — pitch-нарратив ASRP

**Постура: намеренно anti-hype, evidence-first.** 17 деков × EN/RU (+ .ndjson slide-text twins).
Бренд-система банит «proves/cures/breakthrough» без источника, штампует непроверенное «Needs
Verification». **Asks НЕ денежные** — лаб-репликация, protocol review, IP-audit, пилоты. Revenue-строки
явно помечены «hypotheses». **Проверено ✅:** grep по outputs/ на `$`/valuation/equity/pre-money = 0 хитов.

**Numeric science claims (проверено ✅):** Blood Plasma — 7 patients, 101 images, `p = 0.027`;
Saccharomyces — `CH17 +83%`, CH21 −21%, 11 OSF-гипотез.

**NEW external IDs (проверено ✅, в `identifiers.md` отсутствуют — кандидаты):**
- DOI `10.17605/OSF.IO/GWA9E` + OSF `osf.io/8q42f` — Blood Plasma study (science).
- OSF `osf.io/vxkum` — Saccharomyces study (science).
- **KZ BIN ***REMOVED***** — ТОО «Перспективные Научно-Исследовательские Разработки» (legal-entity).

**Cross-cluster кандидаты:** UAP-FRAG-001; GitHub org `AdvancedScientificResearchProjects` (+repos
Hyperbolic_Field_BloodPlasma/Saccharomyces, UAP_Reverse_Engineering); tooling (Cellpose3, YeastSAM,
PyImageJ); DAAT Crystal / GFS / GMS / ASRP.art (directions без деков).

**Факт-контраст (без editorializing):** investor-деки строго каведированы, а education-платформа
несёт seeded student-counts + 17 fake-feedbacks. Две поверхности — две постуры.

## B. Doc-dump 2026-01-12 (S4)

**Негативная находка (важно):** AI-боты `agents/journalist-bot.md` + `teacher-bot.md` = **generic
off-the-shelf persona-шаблоны** с явной anti-fabrication этикой (journalist-bot.md:55 ✅ «i won't:
create false information, fabricate quotes»). НЕ ASRP-specific контент-мельницы; ноль имён ASRP-outlet'ов/
людей; ноль логов использования. Деплой-таргеты poe.com/OpenAI/HuggingFace. → Подозрение на
press-fabrication-бота **не подтверждается**.

**Temporal diff (проверено ✅ jq) — когда появилась seeding-машинерия:**
| Метрика | Jan 2026-01-12 (arcanum) | March 2026-03-09 |
|---|---|---|
| courses | 22 | 23 |
| realStudentsCount | 0 (все) | 0 (все) |
| initStudentsCount | seeded, 5 курсов, sum=308, max=127 | seeded, 5 курсов |
| `*_fake_feedbacks` | **НЕТ таблиц** ✅ | **17 строк** |
→ fake-feedback-машинерия добавлена **между Jan и March 2026**. (real=0 и seeded-init присутствуют в обоих.)

**Патент (проверено ✅, verbatim):** `documents/asrp.media/files/ASRP.art…md:123` — «Система оценки
произведений искусства через нейрофизиологический анализ…», первичная заявка **№327274** (вх.
№2024-61674 от 18.11.2024, штрихкод №3350493, рег. 2024/0998.1) → текущая **№380648** (вх. №2025-36962
от 20.06.2025, штрихкод №3575061, рег. 2025/0592.1). Изобретатели: Банченко Д.Ю., Овсянникова В.А.,
Капустин М.М. Матчит handoff-заметку про №327274; кандидат на полную patent-lineage запись.
Также: проект **HyperCortex** («направленной нейропластичностью»), бар코/рег №335049, №357506.

**Doc-corpus (102 .md):** asrp.media (32) — интервью с реальными исследователями (Schredl, LaBerge,
Raduga, Gorelik/ITMO) + blockchain/NFT-тема; arcanum (70) — двойственность: легит embedded/AI-track
(RTOS/ДРАКОН, I²C, Vertex AI) ⊕ эзотерика («магия-как-технология», Овсянникова-Банченко crystal-hypothesis).

**Real external DOIs (сторонние цитаты, не ASRP):** Raduga `10.11588/ijodr.2021.2.78599`; chakra-статья
цитирует Samuel/Benson/McCraty (реальные refs).

**🆕 Commerce на asrp.media:** категории `asrp-art, nft, tea-drinks, furniture-and-textiles-for-sleep,
devices-for-sleep-and-dreams, products-for-relaxation` — sleep-commerce маркетплейс.

## C. ⚠️ PII-флаги для владельца
- `backups/asrp.media/authors_*.json` содержит `phone`/`firstName`/`lastName` (PII — НЕ извлекались).
- Possibly-private author: «Gonta Vladimir Alekseevich» (ФИО+отчество, пустая регалия). + прежние 6 из
  education-backup. Требуется решение: публичные авторы или частные лица.

## D. Мульти-источник: ASRP = Перспективные НИР
Теперь **4 независимых источника**: пресса ([[2026-07-14-banchenko-biography]]), authors-регалии
education-backup, presentations source-map (BIN ***REMOVED***), doc-dump. Lineage очень прочный.

## E. Мета
GLM-версии этих двух задач упали на 429 (z.ai 5h usage-cap, reset 21:14) → выполнены Sonnet-агентами.
Оба отчёта PII-clean, дисциплинированы. Канон не тронут.
