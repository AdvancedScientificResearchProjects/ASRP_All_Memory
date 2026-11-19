---
title: "Wave-1 harvest — website + courses/partnerships + DOI-verify (verified)"
title_ru: "Wave-1 harvest — сайт + курсы/партнёрства + DOI-verify (верифицировано)"
type: moc
lang: ru
status: verified
related: ["[[2026-07-14-research-backlog]]", "[[identifiers]]", "[[2026-07-14-doi-resolution]]"]
updated: 2026-07-14
---

# Wave-1 harvest — website + courses/partnerships + DOI-verify

GLM-4.7 (T2 website, T3 courses/partnerships) + Sonnet (T17/T18 DOI). Нагрузочное перепроверено мной.
T1 (contracts, GLM-5) — отдельно (см. свой снимок). **НЕ канон.**

## T2 · website-content (публичный сайт, live source) — verified
Проверено вручную: patents/content.en.md (7 патентов ✅), chronology только RU (EN нет ✅), ORCID Banchenko `0000-0002-1286-2981` team:49 ✅.

- **team:** 7 членов, 4 founders (Ovseannicova/Kapustin/Savelyev/Banchenko). Внешние ID (для identifiers):
  ORCID Kapustin `0009-0004-6680-7349`, Gromyko `0009-0004-1664-5927`, Banchenko `0000-0002-1286-2981`;
  WoS Kapustin `LIF-5802-2024`, Banchenko `HNP-7477-2023`; + ResearchGate/LinkedIn/GScholar/CiênciaVitae.
- **patents (публично заявлено 7):** Body Food TXu002116250 · Inspira-X KZ 2025/0914.1 · ASRP.drift KZ 413554 ·
  FBHFS 2025/1095.1 · ASRP.art 2025/0592.1 + PCT 412362 · GFS 2025/1096.1 · Biophotonic 2025/1097.1.
- **researches:** 9 программ (GitHub org AdvancedScientificResearchProjects). **projects:** 18. **patrons:** 6
  уровней, 24 именованных патрона с суммами ($100K–$100) + 7 исторических. **transparency:** 4 KZ + 4 US док.

### 🔴 Cross-surface contradiction (verified) — сайт↔кабинет по патентам
Публичный сайт + канон согласованы между собой, но **расходятся с аутентифицированным кабинетом**
([[cabinet-status-2026-07-14]] в patents-hub):
| Патент | Сайт/канон | Кабинет (ground-truth) |
|---|---|---|
| ASRP.art | KZ 2025/0592.1 + PCT 412362 | **2026/000010** |
| ASRP.drift | KZ 413554 | **2026/0347.1** |
| Inspira-X | KZ 2025/0914.1 | **отсутствует** |
| Body Food System | TXu002116250 (copyright) | **отсутствует** (KZ-заявка) |
| FBHFS/GFS/Biophotonic | 1095.1/1096.1/1097.1 | ✅ совпадают |
→ ASRP **публично показывает патент-номера, не совпадающие с собственным кабинетом**. Кандидат в
claims-ledger (M4) + правка identifiers.md на кабинетные номера. Возможные причины: рефайл/ренумерация,
стале-сайт, иной аккаунт для Inspira-X/BodyFood (открытый вопрос владельцу).
- **EN/RU дефекты сайта:** chronology — только RU (EN нет); researches RU-описания частью на EN (i18n-баг);
  patents RU «ПНИР.ДРИФТ» для ASRP.drift; GFS RU «Предвидения (Прогнозирования)».

## T3 · courses-hub + partnerships-hub — verified (структура; субмодули `update=none`, контент не вычекучен)
- **courses-hub:** 15 приватных course-репо (ai-agents, artifacts, body-building, breathing-practices,
  communication-protocols, embedded-systems, extrasensory ⚠️~284MB, finsler-geometry, lucid-dreams,
  microelectronics, robotics, rtos-embedded-os, security-ssh-debugging, tarot, uap-reverse-engineering).
  **Слой:** course-репо (исходники/контент) ≠ education-backup DB (метрики/студенты). Каталог сайта
  `arcanum12th/catalog/` (15) совпадает с courses-hub.
- **partnerships-hub:** **WireBee** (voice-AI) — реальное партнёрство с документами, НО не на публичной
  странице (`status/caveat`). **Osnova GmbH** (agent-software) — 2 проекта (attractor + cogit-stack),
  2026-03→ongoing, публичное. Оба субмодуля пусты (`update=none`) → для deep-harvest нужен checkout.
- **Caveat:** T3 харвестил из README/index (субмодули не вычекучены) — глубокий контент курсов/партнёрств
  требует `git submodule update --checkout`. Follow-up-задача.

## T17/T18 · DOI-verify (Sonnet, перепроверено мной через Crossref) — verified
- **T17 ✅ MATCH:** `10.1142/S2424942425500045` = «Three-Dimensional Time: A Mathematical Framework for
  Fundamental Physics», Gunther Kletetschka, *Reports in Advances of Physical Sciences* (World Scientific,
  2025). → **снять флаг «TO VERIFY»** в rnd.md:142 + science.md:34; entity three-dimensional-time: добавить author/journal.
- **T18 ✅ high-confidence:** `10.3390/bios13060595` = «Evaluating Hyperbolic Dispersion Materials for
  Cancer Detection», Zafar & Iatsunskyi, *Biosensors* (MDPI, 2023). Near-verbatim title-match. → кандидат
  DOI для hyperbolic-dispersion-cancer (rnd.md:145/165); подтвердить против текста entity перед канонизацией.

## Канон-кандидаты (в очередь)
- 🔴 identifiers.md: патент-номера art/drift → кабинетные (2026/000010, 2026/0347.1); отметить Inspira-X/
  BodyFood как «в публичном/канонном списке, но не в кабинете — сверить аккаунт».
- rnd.md/science.md: снять «TO VERIFY» с 3DT DOI; проставить hyperbolic-dispersion-cancer DOI (после сверки).
- identifiers.md: добавить team-ID (ORCID Kapustin/Gromyko, WoS-коды) если нет.
- claims-ledger (M4): сайт↔кабинет патент-расхождение как первая divergent-запись.
