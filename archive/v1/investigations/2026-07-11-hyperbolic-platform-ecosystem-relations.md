---
title: "Ecosystem Relations Mapping — Hyperbolic Field Platform (2026-07-11)"
title_ru: "Карта экосистемных связей — Hyperbolic Field Platform (2026-07-11)"
type: moc
lang: ru
status: verified
related: ["[[fbhfs-patent]]", "[[hyperbolic-agricultural]]", "[[daat-crystal]]", "[[inspira-x]]", "[[asrp-drift]]", "[[rnd]]"]
updated: 2026-07-11
---

# Ecosystem Relations Mapping — Hyperbolic Field Platform, 2026-07-11

Investigation-слой (Trust Order: work-log/investigations, НЕ канон). Шестой и последний хаб в серии
map→adversarial-verify — см. [[2026-07-11-ecosystem-relations-mapping]] для метода и первых пяти.
Целевое место назначения (по решению владельца): `analysis/ecosystem-relations.md` в самом приватном
репо `Hyperbolic_Field_Platform_Study` — этот файл лишь рабочий снимок в памяти.

Hyperbolic Field Platform — flat theory-umbrella (не registry, не per-study raw data): 4 секции —
`analysis/theory-foundations.md` (H-field, T₊/T₀/T₋, temporal-desync, channel-19-21) ·
`analysis/MASTER_platform-synthesis.md` (кросс-study синтез, core-артефакт) ·
`analysis/fbhfs-patent.md` (KZ 2025/1095.1) · `analysis/family-roadmap.md` (5 active + 2 planned sub-studies).

---

## Связи (все выжили верификацию, с уточнениями)

### 🔴 Структурная, прямая — главная находка держится под второй пересверкой

**R1 · FBHFS (KZ 2025/1095.1) exam-status CONFLICT vs `hyperbolic-agricultural`**
- Локация: `analysis/fbhfs-patent.md:19,63`, `README.md:237`, `metadata.yaml:39-40` (все три файла platform
  внутренне согласны: `exam_status: "TO VERIFY"`) vs `hyperbolic-agricultural/README.md:33` (quick-nav
  таблица): **«Substantive Exam / Экспертиза по существу»**.
- **Подтверждено дважды подряд** (map, затем adversarial-verify с повышенной строгостью): тот же номер
  патента, не путаница двух разных патентов. Ни одна сторона не сверялась с каноническим Kazpatent-
  источником (репо патентов — на личном аккаунте `denisbanchenko`, не примонтированы как submodule).
- Investigate-later: разрешить напрямую по Kazpatent, когда `Kazpatent_Fractal_Biomedical_System_Patent` станет доступен/зеркалирован.

### 🟠 Понижено верификацией (точность, не суть)

**R2 · Inspira-X — упомянут не «ровно один раз», а 6 раз (та же формулировка)**
- Локация: `README.md:240`, `analysis/fbhfs-patent.md:55`, `metadata.yaml:45`, `SPEC.md:229` (комментарии),
  2× `graph/` (только node-определения), `intake/hyperbolic-platform-data-pack.md:14`.
- **Правка:** первый проход написал «упомянут ровно однажды» — недосчёт; реально это повторяющееся
  **одно и то же** упоминание (family-context patent entry, «not owned or described by this repo»),
  повторённое в разных сериализациях, не шесть разных содержательных упоминаний.
- Суть не меняется: **одностороннее**, platform НИГДЕ не признаёт «DAAT Crystal bundle»-концепцию
  Inspira-X (crystal + Inspira-X + neurointerface, `inspira-x/README.md:226-228`).

**R5 · «DAAT Crystal» как shared node — было: неразрешённая неоднозначность → на деле уже разрешено памятью**
- Локация: platform-хаб обсуждает DAAT Crystal только как «premium cognitive device» + валидируется
  `Hyperbolic_Field_DAAT_Crystal_Study`; НИГДЕ не упоминает bundle-framing Inspira-X или «AI interpretation
  layer»-framing drift.
- **Важная правка верификатора:** называть это «неразрешённой неоднозначностью» — переоценка. Это НЕ
  naming-коллизия (в отличие от подтверждённого прецедента «Banchenko-Market» в 4-м хабе) — три хаба дают
  **взаимодополняющие**, не противоречащие ракурсы на один реальный продукт. **`maps/entities/daat-crystal.md`
  уже чисто резолвит это одним узлом** с явными исходящими рёбрами: `--[bundle component (respiratory
  biosensor)]--> [[inspira-x]]` и `--[AI interpretation layer]--> [[asrp-drift]]`, плюс входящее
  `[[hyperbolic-daat-crystal]] --[validates]-->`, различающее продукт (`daat-crystal.md`, cluster
  consciousness) от study (`hyperbolic-daat-crystal.md`, cluster rnd). Оба entity-файла согласованы
  и взаимно ссылаются корректно.
- Реальный (более узкий) гэп: сами **study-репо** не ссылаются друг на друга — только память это уже свела.

### Подтверждено без правок

**R3 · ASRP.drift «feeds FBHFS»** — CONFIRMED. `asrp-drift/README.md:64-65` («drift is the organizing layer
that FEEDS five subsystems… Fractal HFS (FBHFS)…»), `:293` (drift сам признаёт: «repo URL not in intake»).
В дереве platform — «drift» встречается только как обычное английское слово (config/documentation drift,
не ASRP.drift) плюс одно инцидентальное упоминание в `intake/fable-brief.md` (sibling-репо для референса,
не для копирования — и это `intake/`, не опубликованный `analysis/`). Односторонняя, неподтверждённая связь.

**R4 · Giza pyramids interview (Pavlov, ASRP.media)** — CONFIRMED тематическая-смежная, без прямой связи.
Pavlov упоминается 10+ раз в дереве platform как внешний теоретический авторитет (H-field/Finsler geometry).
Интервью про пирамиды-как-линзы тематически близко к «hyperbolic lenses» в `theory-foundations.md:17`, но
**ноль текстовых пересечений** в любую сторону; интервью не касается рака/онкологии/FBHFS/патентов вообще.

**R6 · Точность `rnd.md`** — CONFIRMED. `maps/clusters/rnd.md:29-34,121` дословно воспроизводит обе
статус-строки («TO VERIFY» / «экспертиза по существу») и корректно флагует конфликт. Карта памяти держится
под второй, более строгой пересверкой.

### Отказы — 1 подтверждён чисто, 1 с неточной формулировкой (правка, не отмена)

**R7a · Dubna/element-115 интервью** — REJECTION CONFIRMED чисто. Grep по `hyperbolic|fbhfs|pyramid|pavlov|
h-field|giza` в содержании интервью — ноль хитов.

**R7b · Пресса — «ноль хитов»** — **неточная формулировка первого прохода, исправлено.** `hyperbolic|fbhfs|
giza|pyramid` действительно дают ноль хитов по всем 200 файлам `sources/press/press-mentions/`. Но
добавление `cancer|oncolog` в тот же grep находит **4 файла** (статьи про сон/питание/долголетие, где
«рак»/«онкология» упомянуты как обычная медицинская лексика, не по теме hyperbolic-platform). Вывод
(нет релевантного прессового покрытия для этого хаба) не меняется — но заявление «ноль хитов» было
буквально неверным для части ключевых слов, спутанных в одну проверку с hyperbolic/FBHFS/Giza/pyramid.

---

## Итог
Выжило: **1 структурная-прямая** (R1, дважды подтверждённый конфликт патента) · **2 понижены по точности,
не по сути** (R2 — недосчёт повторений, R5 — «неоднозначность» оказалась уже разрешённой памятью) ·
**3 подтверждены без правок** (R3, R4, R6) · **1 отказ подтверждён чисто, 1 отказ переформулирован** (R7a/R7b).
**0 фабрикаций ID или цитат.** Оба дефекта этого прохода — precision-ошибки (недосчёт, неточное «ноль хитов»),
не выдумка. Главный практический вывод: конфликт статуса FBHFS-патента реален и держится под двумя
независимыми проходами — приоритетный кандидат на разрешение через прямую сверку с Kazpatent.

## Сквозной вывод по всем 6 хабам
С этим файлом завершена вся серия map→adversarial-verify (GFS, GMS, Inspira-X, Banchenko Dream Research,
ASRP.drift, Hyperbolic Field Platform — см. [[2026-07-11-ecosystem-relations-mapping]] для первых пяти).
Ни на одном из 6 хабов адверсариальный проход не был формальностью: пойман 1 сфабрикованный ID, 1 реальная
naming-коллизия, 1 graph-архитектурный дефект, множественные precision-переоценки, и подтверждена (дважды)
одна patent-status коллизия, всё ещё требующая внешней сверки.
