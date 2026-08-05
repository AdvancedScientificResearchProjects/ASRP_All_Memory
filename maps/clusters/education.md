---
title: "Cluster — Education"
title_ru: "Кластер — Образование"
type: moc
lang: en
cluster: education
status: verified
updated: 2026-07-19
---

# 🎓 Education

Образовательная платформа Arcanum12th, Telegram-бот, курсы школы 12thArcanum, сертификация.
Курсы также — источник сырых биоданных для GMS/GFS (⚠️ PII студентов — см. `memory-policy.md`).

> **Роль карты.** Навигация + провенанс. Учебный контент курсов живёт в `sources/courses-hub`
> (вложенные сабмодули, `update=none` — не тянуты), сайт — в `sources/website-content/arcanum12th`.
> Синтез harvest 2026-07-11 (из website-content + knowledge, т.к. курс-сабмодули пусты).

## Ключевые сущности
- [[arcanum12th-education]] — платформа (Nuxt/Vue, `arcanum12th.education`, © ASRP LLC, Astana);
  методология по About: генетический анализ, микробиом, биометрия, нейроинтерфейсы, biofeedback —
  первоисточник подтверждает роль «источника сырых биоданных». ⚠️ Реальный каталог = **14 карточек
  курсов**; маркетинговые «250 000 студентов / 1 800 курсов / 1.2M» — `unverified-marketing-claim`,
  НЕ ингестить как факт. ⚠️ Часть метрик/feedbacks платформы = **seeded** (не органические) →
  [[claims-ledger]] C3 (`sensitivity:internal`). (prov: website-content/arcanum12th/pages/{about,landing})
  - **Arcanum Landing Engine** — full-stack AI-система генерации лендингов курсов (agent FastAPI+OpenAI
    planner→composer→validator→repair → API → author-web editor → website renderer). Process-snapshot +
    кейс-стади источник: [investigations/2026-07-16-arcanum-landing-engine](../../investigations/2026-07-16-arcanum-landing-engine.md).
    Подтверждает «14 карточек курсов» и предшествование Osnova-ребилду (~месяц). NOT canon (snapshot).
- [[arcanum12th-bot]] — **Arcanum12thBot** (Telegram): на сайте позиционируется как доставка курсов +
  инструменты платформы. ⚠️ Роль «дневник снов + биосенсоры → GFS/GMS» идёт из seed памяти, на
  публичном сайте НЕ подтверждена (есть отдельный uncrawled-роут `/en/dream-diary`) — TO VERIFY.

## Каталог курсов (`sources/courses-hub/courses/` — 15 репо, все `update=none`, не тянуты)
Метрики уроков/студентов — с сайта (crawl 2026-07-09); уровни выведены из названий; глубокие
силлабусы не вычекнуты. С реальной активностью (уроки/студенты):
- Tarot — 25 уроков / 96 студентов · esoteric
- Lucid Dreams (Oneirology, «First Transcendental Gates») — 33 / 65 · consciousness/dreaming
- Breathing Practices — 1 / 127 · somatic
- Artifacts as High-Tech Devices (Amulets/Talismans) — 1 / 15 · magic
- Extrasensory / Neuroengineering — 1 / 5 · psychophysiological (⚠️ репо ~284 MB)
- Fundamentals of Microelectronics & Digital Logic — 1 / 0
- Нулевая витрина (0/0): Security-SSH-Debugging · RTOS/Embedded OS · Embedded Systems · Communication
  Protocols/Telemetry · Robotics · Bodybuilding for Women · AI Agents · Финслерова геометрия (RU-only).
- ⚠️ UAP Reverse Engineering — 15-й репо, **карточки на публичном сайте НЕТ** (TO VERIFY).
- taro (future entity) — справочник таро (репо `TARO`; US Copyright TXu002122428). Внешняя платформа: Udemy
  `denis-banchenko` (2 курса) — см. [[channels]].

## Кросс-связи (школа как input-узел экосистемы — подтверждено первоисточником)
- About/методология (генетика, микробиом, EEG/биометрия, нейроинтерфейсы) → [[gfs]], [[gms]].
- Карточки Lucid Dreams + Extrasensory прямо ссылаются на **«Human Body Nutrition System / Body Food
  System»** (на базе генетики+микробиома+биометрии) — буквальное совпадение с концептом GFS → [[gfs]].
- Фрагменты knowledge-hub («The Art of Dreaming / Lucid Dreaming»: what-are-dreams, cocoon,
  eleven-or-twelve-dimensions…) → курс Lucid Dreams + [[pub-lucid-dreaming-induction]], [[pub-dream-synchronisation]] (consciousness).

## Агентные команды курсов (tooling-class)
- [[uap-course-agent-team]] — 14-агентная opencode-команда для `uap-reverse-engineering-course`
  (флагманского капстона ASRP). Создана CEO Денисом Банченко 2026-08-04. Live-агенты:
  `courses/uap-reverse-engineering-course/.opencode/agent/`; каталог: `agents/README.md`;
  план: `docs/uap-course-build/CURRICULUM-MASTER-PLAN.md`; open-data crawler: `tools/ingest/`.
  Наследует паттерн `prp-happiness-formula-course` и `Oncology_Treatment_Practical_Research`.

> Тулинг `asrp-courses` / `course-kit` — код, вне памяти (см. §4.2 `docs/06`).

## TO VERIFY (harvest 2026-07-11)
- Все 15 курс-сабмодулей пусты (не тянуты) — силлабусы/захват биоданных не проверяемы.
- `arcanum12th-bot` dream-diary/биосенсор-роль — не подтверждена на публичном сайте.
- tiktok/youtube @arcanum12th — не найдены ни в одном из 3 источников (хэндл/URL/статус неизвестны).
- Маркетинговые цифры студентов/курсов — не ингестить (`unverified-marketing-claim`).

## Автодополнено линтом (сироты, привязанные к кластеру)
- [[tiktok-arcanum12th]]
- [[youtube-arcanum12th]]
