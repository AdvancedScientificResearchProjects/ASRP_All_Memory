---
title: "PII-author dossier — owner-decision #2 (per-name classification)"
title_ru: "PII-досье авторов — owner-decision #2 (классификация по именам)"
type: moc
lang: ru
status: verified
related: ["[[memory-policy]]", "[[2026-07-14-owner-decisions]]", "[[2026-07-14-education-backup-harvest]]", "[[2026-07-14-person-candidates]]"]
updated: 2026-07-15
---

# PII-author dossier — owner-decision #2 (для ruling владельца)

> ✅ **RULED (2026-07-15):** owner-decision #2 принято — см. `log.md`. Файл — снимок на дату.

Досье для owner-decision #2 (флагнутые «possibly-private» ФИО+отчество из education-backup/docdump).
GLM-4.7 harvest (PII-safe: только снимки + docdump-метаданные, НЕ student-DB) → нагрузочное verified мной.

**Итог: 6 уникальных имён (не 7 — Gonta дублировался в двух снимках). ВСЕ 6 = публичные
research-контрибьюторы/staff/патроны, НЕ студенты.** «Possibly-private» оказался false alarm.

| # | Имя | Роль (verified) | Провенанс | Рекомендация | Entity? |
|---|---|---|---|---|---|
| 1 | **Kyryl Zmiienko** | Senior AI Engineer (GFS/blood-plasma) | `research-hub/studies/global-forecasting-system/README.md:154` «Zmiienko Kyryl / Senior AI Engineer» | **PUBLIC** | ✅ есть |
| 2 | **Alexandr Ovseannicov** | Head Hardware Engineer + Principal Philanthropist $100k | blood-plasma README «Head Hardware Engineer»; ecosystem-map patron-list | **PUBLIC** | ✅ есть |
| 3 | **Olesia Chirkova** | OSF-соавтор + Senior Patron $20k + blood-plasma consultant | `hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:16` (contributor); `ecosystem-map/README.md:629` ($20k patron) | **PUBLIC** | – нет |
| 4 | **Galina Ovseannicova** | Senior Laboratory Assistant + OSF-соавтор (saccharomyces) | `hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:16` (contributor) | **PUBLIC** | – нет |
| 5 | **Alexander Raud** | Intel-инженер (разработал Intel SEAPI), публичный LinkedIn | `arcanum12th-documents/…profiling-autopilot…/content.ru.md` + linkedin.com/in/alraud | **PUBLIC** | – нет |
| 6 | **Gonta Vladimir Alekseevich** | соавтор документа TRON (с Kapustin/Ovseannicova/Banchenko) | `data-dumps/documents/…/TRON…md` «Авторы: Gonta V.A., …» | **PUBLIC** | – нет |

## Рамка (memory-policy)
Имя+роль **опубликованного автора/staff/публичного представителя** = публичный библиограф. факт (OK в канон).
Все 6 подтверждены как таковые (OSF-авторство / study-роли / patron-list / публичный LinkedIn) — НЕ студенты
платформы, НЕ частные лица. Отчество усиливает идентифицируемость, но публичность уже установлена их
профессиональной активностью. Прецедент: 2 из 6 (Zmiienko, Ovseannicov) УЖЕ канонические entity-страницы.

## Статус
⏳ **Ждёт owner-confirm.** Рекомендация: все 6 → PUBLIC (evidence-backed). При confirm — 4 без entity
(Chirkova, Galina Ovseannicova, Raud, Gonta) заводятся при Ф3 kumu-migration (entity-слой), НЕ вручную.
Пока default = не bulk-канонизировать (2 существующих entity остаются как есть). Governance-решение — владельца.
