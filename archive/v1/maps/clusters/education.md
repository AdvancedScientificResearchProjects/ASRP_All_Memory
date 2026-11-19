---
title: "Cluster — Education"
title_ru: "Кластер — Образование"
type: moc
lang: en
cluster: education
status: verified
updated: 2026-11-19
---

# 🎓 Education

Образовательная платформа Arcanum12th, Telegram-бот, курсы школы 12thArcanum, сертификация.
Курсы также — источник сырых биоданных для GMS/GFS (⚠️ PII студентов — см. `memory-policy.md`).

## Источники кластера (sources/)
Субмодули с первичными документами кластера (описания — из `index.md` § Источники). Папка может быть пуста → `git submodule update --init --checkout --depth 1 sources/<x>`. 🔒 = PII, не цитировать · ⬜ = стаб без контента.
- `sources/courses-hub` — 15 course-репо школы Arcanum12th (вложенные субмодули `courses/`). Здесь: учебный контент курсов (`courses/`).
- `sources/website-content/arcanum12th` — извлечённый контент сайта arcanum12th (каталог курсов, страницы). Здесь: сайт школы: about, landing, карточки курсов.
- `sources/knowledge/arcanum12th-documents` — статьи/документы Arcanum12th (EN/RU, по темам). Здесь: knowledge-hub («The Art of Dreaming / Lucid Dreaming» и др.).
- `sources/legal/data-dumps/education-backup` — 🔒 дамп БД Arcanum 12 Academy — **PII — не цитировать** (содержит PII студентов). Здесь: не источник для ответов — см. `memory-policy.md`.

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
  инструменты платформы. По study-репо линии сновидений бот — носитель «early methodology» работы об индукции осознанных снов
  (`sources/research-hub/studies/banchenko-dream-research/lucid-dreaming-induction/analysis/MASTER_banchenko-algorithm.md:90`), а карточка курса — промо без
  совпадения протокола; биосенсорный вход описан лишь на уровне реестра, без данных и кода
  (`sources/research-hub/studies/banchenko-dream-research/analysis/data-pipeline-arcanum12th.md:5-6`; [досье](../studies/banchenko-dream-research.md)). ⚠️ Роль «дневник снов + биосенсоры → GFS/GMS» идёт из seed памяти, на
  публичном сайте НЕ подтверждена (есть отдельный uncrawled-роут `/en/dream-diary`) — TO VERIFY.
- Каналы кластера (канон — [[channels]]):
  - [[tiktok-arcanum12th]] — tiktok · new
  - [[youtube-arcanum12th]] — youtube · active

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
- taro (future entity) — справочник таро (репо `TARO`; в courses-hub такого репо нет). US Copyright TXu002122428 к репо не привязан (репо tarot-курса его не упоминает — `maps/courses/tarot.md:43`; номер — `materials/identifiers.md:43`). Внешняя платформа: Udemy
  `denis-banchenko` (2 курса) — см. [[channels]].

## Кросс-связи (школа как input-узел экосистемы — подтверждено первоисточником)
- About/методология (генетика, микробиом, EEG/биометрия, нейроинтерфейсы) → [[gfs]], [[gms]].
- Карточки Lucid Dreams + Extrasensory прямо ссылаются на **«Human Body Nutrition System / Body Food
  System»** (на базе генетики+микробиома+биометрии) — буквальное совпадение с концептом GFS → [[gfs]].
- Фрагменты knowledge-hub («The Art of Dreaming / Lucid Dreaming»: what-are-dreams, cocoon,
  eleven-or-twelve-dimensions…) → курс Lucid Dreams + [[pub-lucid-dreaming-induction]], [[pub-dream-synchronisation]] (consciousness).
- **[заявлено]** лаборатория дрожжевого исследования — «at arcanum12th.education, the April 2026 cohort»: так пишет статья
  `10.66082/asrp-2026-003` (`sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:67`); в самом study-репо дрожжей
  упоминаний школы нет (0 хитов) → [досье](../studies/hyperbolic-saccharomyces.md), `maps/clusters/rnd.md`.
- Досье первичных источников по линии сновидений (три трека, 2026-11-19): [banchenko-dream-research](../studies/banchenko-dream-research.md).

## Агентные команды курсов (tooling-class)
- [[uap-course-agent-team]] — opencode-команда (сейчас 52 агента по `agents/registry.yaml:13`; стартовала с 14, 2026-08-04) для `uap-reverse-engineering-course`
  (флагманского капстона ASRP). Создана CEO Денисом Банченко 2026-08-04. Live-агенты:
  `courses/uap-reverse-engineering-course/.opencode/agent/`; каталог: `agents/README.md`;
  план: `docs/uap-course-build/CURRICULUM-MASTER-PLAN.md`; open-data crawler: `tools/ingest/`.
  Наследует паттерн `prp-happiness-formula-course` и `Oncology_Treatment_Practical_Research`.

> Тулинг `asrp-courses` / `course-kit` — код, вне памяти (см. §4.2 `docs/06`).

## Сущности из харвеста источников (2026-11, draft)

Добавлены из кандидатов харвеста публикаций и study-репозиториев; не из граф-seed, владельцем не утверждены.

- [[woolf-university]] — Публичный партнёр на asrp.tech/collaborations (образование / аккредитация)
- [[banchenko-tarot-copyright]] — US Copyright TXu 2-122-428 (курс/книга по Таро, 2018); реквизиты — `materials/identifiers.md:43`

## Досье курсов по первоисточнику (`maps/courses/`)

Что говорит сам course-репозиторий: автор, структура, что написано и что запланировано, связи с экосистемой, расхождения с этой картой.

- [Осознанные Сновидения: Первые Трансцендентальные Врата Онейрологии и Онейрогерменевтики (репо lucid-dreams)](../courses/lucid-dreams.md)
- [UAP Reverse Engineering: Engineering Course on Observation, Forensics, Propulsion Hypotheses and Technical Reconstruction / Реверс-инжиниринг UAP: инженерный курс по наблюдению, форензике, движительным гипотезам и технической реконструкции](../courses/uap-reverse-engineering.md)
- [Курс по технологии взаимодействия и синергии в системе Таро как области исследования: семиотика, метаанализ и герменевтика в исследовании сознания через архетипы (репо tarot, рабочее имя «Таро: семиотика и герменевтика»)](../courses/tarot.md)
- [Нейроинженерия: Метафизическая активация экстрасенсорного восприятия путем разблокировки малоактивных областей головного мозга (репо extrasensory; EN: Neuroengineering: Metaphysical Activation of Extrasensory Perception)](../courses/extrasensory.md)
- [Финслерова геометрия](../courses/finsler-geometry.md)
- [Дыхательные практики (репо breathing-practices)](../courses/breathing-practices.md)
- [ИИ-агенты — от теории к живым системам](../courses/ai-agents.md)
- [Артефакты как высокотехнологичные устройства: амулеты, талисманы, магические машины - производство и использование (репо artifacts, рабочее имя «Артефакты как устройства»)](../courses/artifacts.md)
- [Body Building / Биомеханика, техника и тренировочный процесс (репо body-building)](../courses/body-building.md)
- [Программирование встроенных систем (Embedded Systems Programming)](../courses/embedded-systems.md)
- [Основы микроэлектроники и цифровой логики (Electronics and Microelectronics / Электроника и микроэлектроника)](../courses/microelectronics.md)
- [Робототехника (системное проектирование роботов)](../courses/robotics.md)
- [RTOS и встраиваемые операционные системы](../courses/rtos-embedded-os.md)
- [Безопасность, SSH и отладка](../courses/security-ssh-debugging.md)
- [Протоколы связи и телеметрия (Communication Protocols & Telemetry)](../courses/communication-protocols.md)

## Связанные реестры и обзоры
- [maps/overview.md](../overview.md) — обзор: чем занимается ASRP, как работает экосистема, 18 проектов сайта.
- [maps/publication-lineage.md](../publication-lineage.md) — линия публикаций: что на чём стоит.
- [claims-ledger](../../materials/claims-ledger.md) — C3 (seeded-метрики платформы) и маркетинговые заявления.
- [channels](../../materials/channels.md) — соц-каналы школы, Udemy.
- [identifiers](../../materials/identifiers.md) — US Copyright (TXu002122428), DOI публикаций по сновидениям.
- [glossary](../../materials/glossary.md) — термины и именные методы · [chronology](../../materials/chronology.md) — даты.
- Связи и упоминания в источниках: [relations-ledger](../../materials/relations-ledger.md) (A→B с path:line) · [evidence-map](../../materials/evidence-map.md) (сущность → документы) · [aliases](../../materials/aliases.md) (написания в текстах).

## Открытые вопросы / TO VERIFY
_Сводка: harvest 2026-07-11._
- Все 15 курс-сабмодулей пусты (не тянуты) — силлабусы/захват биоданных не проверяемы.
- `arcanum12th-bot` dream-diary/биосенсор-роль — не подтверждена на публичном сайте; в study-репо — только на уровне реестра (см. выше; claims-ledger C10).
- tiktok/youtube @arcanum12th — не найдены ни в одном из 3 источников (хэндл/URL/статус неизвестны).
- Маркетинговые цифры студентов/курсов — не ингестить (`unverified-marketing-claim`).
- ⚠️ UAP Reverse Engineering — 15-й репо, **карточки на публичном сайте НЕТ** (TO VERIFY).
