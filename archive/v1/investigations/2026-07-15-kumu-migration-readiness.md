---
title: "Ф3 kumu-migration — readiness diagnostic (R1)"
title_ru: "Ф3 kumu-миграция — диагностика готовности (R1)"
type: moc
lang: ru
status: verified
related: ["[[ADR-0002-canonical-writable-layer]]", "[[2026-07-13-kumu-migration-assessment]]", "[[identifiers]]", "[[2026-07-14-research-backlog]]"]
updated: 2026-07-15
---

# Ф3 kumu-migration — диагностика готовности (R1, GLM-5 → verified)

> ⏭️ **Continued in** [2026-07-15-f3-prep](./2026-07-15-f3-prep.md).

Read-only диагностика для решения владельца по ADR-0002 **Phase-1** (миграция `gen-entities.py` на прямое
чтение `asrp_kumu.json`). Дополняет [[2026-07-13-kumu-migration-assessment]] точной локализацией 4 багов +
количественной оценкой выигрыша. Все нагрузочные факты воспроизведены мной (grep/sed на диске).

## 1. DIFF слоёв: что теряется seed/entities vs kumu (verified grep -c)
kumu.json = первоисточник (147 elements / 256 connections); seed = расплющенная производная (0 drift, строгое
подмножество); entities генерятся из seed. Поля kumu, теряемые в entity-frontmatter:

| Поле kumu | Кол-во | В entity FM? | Что даст миграция |
|---|---|---|---|
| `descriptionRu` | **147** | ❌ | билингвальные тела |
| `labelRu` | **144** | ❌ | **title_ru для 34** (сейчас 0/147, lint(d)) |
| `status` | 52 | ❌ (хардкод `verified` gen-entities:279) | реальный статус |
| `url` | 29 | ⚠️ lossy regex (:240) | structured |
| `role`/`location`/`jurisdiction`/`filed`/`registry`/`granted` | 21/12/2/4/3/1 | ❌/regex | structured meta |
| `moneyEdge`/`amountUsd` | 44/6 | ❌ | edge-enrichment |

**Проверено на диске:** `descriptionRu`=147 в kumu; `title_ru`=**0**/147 в entities; lint(d)=34 gap (project 26 + publication 8). Миграция закрывает 34 title_ru + status/url/meta **бесплатно**.

## 2. Локализация 4 upstream-багов (verified file:line в build_blueprint.py)
Все живут в **upstream** `sources/ecosystem-map/graph/build_blueprint.py` (отдельный репо, marketing-team) —
gen-entities только релеит description, чинить их у себя не может:

| Баг | file:line (verified) | Природа |
|---|---|---|
| **a** saccharomyces | `build_blueprint.py:168` «Stat. group-2 superiority · April 2026 cohort» | group-2 = провальный/пролитый сэмпл; реальный headline = CH17 |
| **b** OSF-DOI как статья | `build_blueprint.py:304` «Article … DOI 10.17605/OSF.IO/P9KHU» | OSF-project-DOI выдан за Crossref; канон = 10.33140/JIBF.03.01.03 |
| **c** сфабрикованный RG | `build_blueprint.py:318` «researchgate.net/publication/370913525» | 0 вхождений в sources/; канон = DOI 10.15761/JBN.1000134 |
| **d** patent-count «8» | `build_blueprint.py:66` «8 patents, 6 Kazpatent + PCT 412362» | двойной счёт (PCT уже в ASRP.art, biophotonic уже в 6); канон = 7 KZ + 1 PCT |

## 3. Готовность + порядок (рекомендация)
- **Ф3 чинит бесплатно:** title_ru×34, status×52, url×29, structured meta; KZ-patent regex уже защищён (gen-entities:236).
- ⚠️ **Сначала upstream-fix, потом Ф3.** Без правки build_blueprint.py 4 бага **реимпортируются в БОЛЕЕ богатой форме** (с descriptionRu+status+url). Порядок: (1) upstream build_blueprint.py правит 4 строки → (2) Ф3-миграция gen-entities на kumu.
- ⚠️ **Баг (c) утечёт через `url`:** fabricated-RG попадёт в `registry_url` при миграции, если gen-entities не skip/flag (словарь `rg` есть в схеме, но `ID_PATTERNS` его не парсит — неконсистентность закрыть при Ф3).

## 4. Блокеры (нужны решения/действия владельца)
1. **CI `submodules: false`** во всех 4 workflow (regen/lint/bump/freshness) → drift-check (ADR-0002:67) не прочитает kumu.json. Нужен selective-init для ecosystem-map в CI.
2. **Upstream-доступ:** 4 бага в чужом репо (marketing-ecosystem) — нужен PR туда ДО миграции.
3. **ADR-0002 Phase-1 = предложение, ждёт owner-аппрува.**
4. **regen-protection:** 3 ручные правки в identifiers caveat (e) уже защищены (gen-entities:346 переписывает body целиком).

## Вывод
Ф3 технически готова и даёт крупный выигрыш (весь entity-слой оживает: 34 title_ru + status + meta). Но
**критический путь = upstream-fix 4 багов ПЕРЕД миграцией** + CI selective-init. Без этого миграция
регрессирует канон. Это НЕ blocked-на-ресёрче — blocked на 2 действиях (upstream PR + CI change) + owner-аппрув.
