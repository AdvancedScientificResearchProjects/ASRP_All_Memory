---
title: "Wave-2 harvest — arcanum-deep + axionetic-refs (verified, low-yield)"
title_ru: "Wave-2 — arcanum-deep + axionetic-refs (верифицировано, low-yield)"
type: moc
lang: ru
status: verified
related: ["[[2026-07-14-research-backlog]]", "[[identifiers]]"]
updated: 2026-07-14
---

# Wave-2 — arcanum-deep (T7) + axionetic-refs (T23)

Оба GLM-4.7. Confirming/low-yield результаты (ценны как негативные: подтверждают покрытие, без сюрпризов).

## T7 · arcanum12th-documents (1341 файлов) — ложная тревога недо-harvest'а
- **1341 файл = ~45–65 документов** (EN/RU) + **936 image-metadata.yaml** (рефы, не бинарники) + 2 JSON-дампа + topic-MOC.
  ⚠️ **Verify-правка:** GLM заявил «65 документов», но реальный `content.en.md` count = **45** (GLM сам же
  насчитал «45 README»). Реально ~45–65. Главное: **НЕ 1341** — пул был покрыт адекватно (как media 166-vs-29).
  Подтверждает **M5a** (coverage = content-files, не raw). Handoff «65/65» — по сути верен.
- Темы: AI/Software 19, Magic/Artifacts 15, Memoir 15, ASRP Research 4. Внешние ID: 7 DOI, 15+ ISBN, 0 patents, 0 ORCID.
- PII: студенческих PII не обнаружено (dream-diary — только в Castaneda-контексте).

## T23 · axionetic-art SCIENTIFIC_REFERENCES_DATABASE — ID block
- **12 записей:** 5 с ID, 7 без. 2 DOI — **оба уже в identifiers.md** ✅ (verified): Banchenko-Market
  `10.55186/2413046X_2023_8_8_414`, Banchenko-Algorithm `10.15761/JBN.1000134`.
- **7 без ID** — кандидаты на DOI-lookup (feeds T11): внешние классики **LaBerge 2000, Voss 2009,
  Penrose & Hameroff 2014, Tononi 2008, Kaplan 2024** (у всех есть реальные DOI — легко добить через Crossref);
  ASRP-own «DOI: Pending» — GMS & GFS 2025, Neurointerface Review 2026.
- Классификация: 5 ASRP-own vs 7 external.

## Канон-кандидаты (мелкие)
- identifiers.md: добить DOI для 5 внешних классиков (LaBerge/Voss/Penrose-Hameroff/Tononi/Kaplan) — дешёвый Crossref-lookup.
- Отметить GMS/GFS/Neurointerface-Review как «DOI pending» (ASRP-own, ещё не зарегистрированы).
- Coverage-manifest (M5a): arcanum = ~45–65 docs (не 1341); media = 29; — считать content-files.
