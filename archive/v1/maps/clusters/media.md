---
title: "Cluster — Media"
title_ru: "Кластер — Медиа"
type: moc
lang: en
cluster: media
status: verified
updated: 2026-11-19
---

# 📰 Media

Официальное СМИ asrp.media (лицензия KZ20VPY00087939), портфолио-сайт asrp.tech, внешняя пресса,
соц-каналы, книги.

## Источники кластера (sources/)
Субмодули с первичными документами кластера (описания — из `index.md` § Источники). Папка может быть пуста → `git submodule update --init --checkout --depth 1 sources/<x>`. 🔒 = PII, не цитировать · ⬜ = стаб без контента.
- `sources/press` — упоминания в прессе: 29 записей (`press-mentions/`, index.json). Здесь: канон внешней прессы.
- `sources/website-content/media` — извлечённый контент сайта asrp.media. Здесь: страницы asrp.media.
- `sources/knowledge/media-documents` — редакционные материалы ASRP.media (EN/RU, по темам). Здесь: интервью-корпус и product-docs.
- `sources/website-content/tech` — извлечённый контент asrp.tech: team, patents, collaborations, chronology, projects. Здесь: сайт-портфолио asrp.tech.
- `sources/ecosystem-map` — граф экосистемы (kumu), whitepaper, MONEY_FLOW, маркетинговая карта — исходник seed. Здесь: маркетинговая карта и перечень каналов (`README.md`).
- `sources/knowledge/brand` — бренд-система: логотипы, токены, brand-system.md.
- `sources/knowledge/presentations` — деки ASRP (master / research / investor), исходники и планы.
- `sources/knowledge/books` — ⬜ стаб: только README-спецификация книг.
- `sources/knowledge/av-archive` — ⬜ стаб: только README-спецификация аудио/видео-архива.

> **Роль карты.** Навигация + провенанс. Канон внешней прессы живёт в `sources/press`, медиа-контент
> — в `sources/website-content/media` и `sources/knowledge/media-documents`; здесь дайджест + ссылки,
> не re-house. Внешняя пресса = third-party → всё `external-unverified` с атрибуцией издания.
> Синтез harvest 2026-07-11 + расширение 2026-07-13 (media-documents).

> 🔴 **Harvest 2026-07-13 — ключевой тезис:** внешняя пресса (29 записей) и собственное медиа ASRP
> (29 документов) **делят deep-tech coverage по слоям**: пресса = одноосный Banchенко/LD-нарратив
> (ZERO GFS/GMS/hyperbolic/UAP/патентов), media-documents = теоретический deep-tech (Pavlov
> hyperbolic-interview, JINR Dubna Element-115, GFS/GMS naming, ASRP.art/exchange, EG&G-triad).
> НО experimental/material R&D (DAAT Crystal, Inspira-X, FBHFS-acronym, Cortical/Nolan, патенты)
> **невидим в обоих публичных корпусах** — только в приватных study-хабах. См.
> [[2026-07-13-media-documents-relations]] + [[2026-07-13-press-knowledge-drift-bilateral]] §A.

## Ключевые сущности
- [[asrp-media]] — независимое билингвальное (EN/RU) научпоп-медиа `asrp.media`; тематика: осознанные
  сны, параллельные миры, высшие/внеземные цивилизации, путешествия во времени; внутренняя валюта
  «Kapusta» для поддержки/подписок; ASRP LLC, медиа-лицензия РК **KZ20VPY00087939** (21.02.2024).
  ⚠️ Реально мигрировано **29 редакционных документов (EN/RU) по 9 темам**; маркетинговое «100+ статей
  на 13 языках» на сайте НЕ подтверждено (`unverified-marketing`). (prov: website-content/media/pages)
- [[asrp-tech]] — сайт-портфолио проектов и патентов; источник chronology/collaborations/patrons/team.

## Внешняя пресса (`sources/press/press-mentions` — 29 записей, 2021–2024, все `external-unverified`)
Русскоязычные оригиналы, восстановленные из дампа asrp.media (EN/ES/DE — LLM-переводы). Статус:
18 живых оригиналов с полным текстом · 6 metadata-only (добавлены 2026-07-10) · **5 не найдены во
внешнем вебе** (копия только на asrp.media → архив срочен). Полный реестр — в `sources/press`.

Издания: samara.aif.ru · tproger.ru · 1prime.ru/РИА · mospravda.ru · digital-report.ru · argumenti.ru ·
qje.su (зеркало phasetoday.com) · get-investor.ru · severpost.ru · kp.ru · rzd-partner.ru · postnews.ru (?).

Notable (издание · дата · тема · [external-unverified]):
- samara.aif.ru · 2024-06-10 · «Экономика сновидений: как сны влияют на мировые рынки» — флагманский нарратив GFS
- samara.aif.ru · 2021-08-10 · «Кто возглавит нейрореволюцию? Денис Банченко о космосе и психокинетике» → [[denis-banchenko]]
- digital-report.ru · 2022-01-25 · «Что побуждает богатых финансировать исследования осознанного сна?»
- tproger.ru · 2023-06-16 · «Как ИИ помогает изучать осознанные сновидения» (одна из 5+ статей потока)
- phasetoday.com/qje.su · 2023-09-22 · «Товары и услуги на рынке осознанных снов»

⚠️ Слуг-неточность: `who-will-lead-the-neural-revolution-dmitry-panshinco…` — в слуге «Panshinco», в теме
Банченко (свести перед привязкой). ⚠️ nexusmagazine.com «UFO over Kazakhstan» (2013, Stonehill) — контекст
региона, НЕ упоминание ASRP.

## База знаний медиа (`sources/knowledge/media-documents`) — интервью-корпус как связанный материал
29 документов (18 интервью, 9 статей, 2 research) по 9 топикам. **Содержит канонические source-документы
для zero-press deep-tech entities** (harvest 2026-07-13, см. [[2026-07-13-media-documents-relations]]):
- **«Hyperbolic Fields and the Pyramids of Giza»** → полный interview с **Dmitry Pavlov** (физик,
  Finsler/Berwald-Moor metrics, hyperbolic-field theory = теоретическая база FBHFS, акроним не используется).
  ⚠️ `:139` — экстраординарный claim без citation: *«new matter appears with a new set of atoms... energy
  can be obtained in unlimited quantities»*. → hyperbolic-field theory (rnd).
- **«Dubna · Area S-4 · Element-115»** → [[jinr-dubna]] interview, Moscovium synthesis, Bob Lazar.
  ⚠️ `:99-109` — self-commissioned «psycholinguistic examination» как «indirect evidence» reverse-engineering
  (ASRP-framing device, не evidence). → [[uap-reverse-engineering]] (rnd).
- **«From the Dark Side of the Force»** (Banchenko hub-document, самый плотный deep-tech doc) →
  связывает hyperbolic fields, UAP (David Grusch + Galileo Project + EG&G/AECOM/Amentum triad),
  gravitoelectromagnetism, ASRP.art как interstellar-financial-bridge. ⚠️ `:139-181` — races/Third-Reich
  topic (политически чувствительный, отсутствует в каноническом `denis-banchenko.md`).
- **ASRP.product-docs:** `asrpart` (ASRP.art, GMS/GFS whitepaper title, £1M NFT canvases, ASRP.exchange,
  trademark №94456 = **логотип ASRP**, KZ NIIP 30.09.2024 → [[identifiers]]) · `you-have-match` (GFS+GMS named, Alexandra Bernadotte/NeuroSputnik) ·
  `blockchain-nfts-and-science` (Banchenko Market, DOI 10.55186/2413046X_2023_8_8_414).
- **canon-fix (M1):** ASRP.art patent №327274 (18.11.2024) — **НЕ 9-й патент**, а priority-claim-предшественник
  KZ 2025/0592.1 (рег. № 2024/0998.1 → 2025/0592.1). См. [[axionetic-patent]].
- Интервью-корпус (внешние исследователи): Stephen LaBerge · Michael Schredl · Daniel Erlacher ·
  Mikhail Raduga · V. B. Dorokhov (РАН) · **Alexandra Bernadotte** (NeuroSputnik/Rebis) · **Ilya S. Blokhin**
  (Sleep Cube / Dreaming-Cell / Dream-Network — ОДНО лицо, соавтор Dorokhov) · **Ivan Saveliev** (DNA) ·
  **Tatyana Blokhina** (ИВНД РАН — ОТДЕЛЬНОЕ лицо от Ильи) · **Dmitry Pavlov** (физик, Finsler/Berwald-Moor) ·
  **Samuel Gorelik** · **Chang Cao** + **Siamon Piazolo** (Theta/BlockJam 2025) — кандидаты в `person·external`
  (полный список + дизамбигуация → [[2026-07-14-person-candidates]]). BlockJam 2025 — событие.

## Каналы и внешняя поверхность
- ⭐ [[channels]] — канонический реестр соц-каналов (дедуп + приоритет архивации + roadmap). Футер asrp.media
  даёт только НАЗВАНИЯ платформ, но **конкретные хэндлы/URL уже в [[channels]]** (подтверждены website-content
  2026-07-14); VK — в roadmap (planned). Прежний «TO VERIFY handles» снят. Остаётся web-подтверждение живости хэндлов.
- asrp-books (future entity) — изданные книги Банченко (Litres/Knigogid/LitPortal; таро/эзотерика).
- Планируемые репо: `asrp.av-archive` (7 подкастов .wav, 22 YouTube-мастера, интервью-видео).
- Каналы кластера (entity-страницы; описание = строка «Что»):
  - [[facebook-asrp-tech]] — facebook · ASRP. AI technologies
  - [[instagram-asrp-media]] — instagram · media content (login-gated)
  - [[linkedin-asrp-llc]] — linkedin · company page · 50+ followers
  - [[linkedin-asrp-second-company]] — linkedin · second company page
  - [[medium-planned]] — Per-project long-form text publications
  - [[pinterest-boards-planned]] — Per-project Pinterest boards · SEO automation engine via Pinterest hourly cron
  - [[telegram-asrptech]] — telegram · main announcements channel
  - [[telegram-electronics-md]] — telegram · engineering updates
  - [[tiktok-asrp-media]] — tiktok · 325 followers · 2499 likes
  - [[tiktok-asrp-tech]] — tiktok · 6014 followers · 51.4K likes
  - [[tiktok-ovseannikova]] — tiktok · personal (V. Ovseannicova)
  - [[vk-planned]] — RU-speaking audience for all projects
  - [[x-asrptech]] — x · news & announcements
  - [[youtube-asrpmedia]] — youtube · 18 subs
  - [[youtube-asrptech]] — youtube · 447 subs · 22 videos · 27K views (since Jan 2018)
- Контент-конвейер (tooling-class):
  - [[dohoo]] — Cross-platform auto-posting with Video-to-Text + ChatGPT per-platform adaptation
  - [[pinterest-hourly-automation]] — Hourly cron · 3 boards parallel · ≈15-day ramp-up to first US traffic
  - [[vidrush]] — Text-prompt → full documentary video; reference example for ASRP content factory's AI production layer

> ⚠️ Ноль независимого EN-покрытия; ноль критического покрытия (кроме скептических голосов в АиФ 2021).
> Мёртвые домены (контент только как страницы asrp.tech): asrp.art, asrp.shop, asrp.market, asrp.exchange.

## Сущности из харвеста источников (2026-11, draft)

Добавлены из кандидатов реестра связей; не из граф-seed, владельцем не утверждены.

- [[traktor-camp-6]] — Traktor CAMP 6, Молдова, 5–7 июня 2026 (страница событий asrp.tech)
- [[gitex-ai-central-asia-2026]] — GITEX AI Central Asia & Caucasus, Алматы, 4–5 мая 2026
- [[uap-proof-of-concept-berlin-2026]] — сессия UAP Proof of Concept, Берлин, 21 мая 2026
- [[asrpart-exp-001]] — черновик дизайна эксперимента ASRP.art (не пререгистрация)

## Связанные реестры и обзоры
- [maps/overview.md](../overview.md) — обзор: чем занимается ASRP, как работает экосистема, 18 проектов сайта.
- [channels](../../materials/channels.md) — ⭐ канонический реестр соц-каналов.
- [identifiers](../../materials/identifiers.md) — медиа-лицензия, товарный знак, внешние ID.
- [claims-ledger](../../materials/claims-ledger.md) — заявления ASRP (заявление ≠ факт) · [chronology](../../materials/chronology.md) — даты.
- Связи и упоминания в источниках: [relations-ledger](../../materials/relations-ledger.md) (A→B с path:line) · [evidence-map](../../materials/evidence-map.md) (сущность → документы) · [aliases](../../materials/aliases.md) (написания в текстах).

## Открытые вопросы / TO VERIFY
_Сводка: harvest 2026-07-11._
- **saatchi / vidrush / dohoo** — не найдены ни в одном из 3 прочитанных источников (вероятно другой
  кластер/сабмодуль); не аннотировал, не выдумывал.
- **Соц-хэндлы** (x-asrptech/facebook-asrp-tech/telegram-asrptech/youtube-asrpmedia) — по источнику только
  названия; ✅ URL внесены в `materials/channels.md` (TO VERIFY снят выше); футер говорит «Twitter», не «X».
- **5 не найденных упоминаний** (только self-hosted): insomnia(AR) · alimentation-genetic-code · how-to-learn-lucid-dreaming · return-btc-nft · brainwave-synchronization-shared-dreaming.
- postnews.ru — атрибуция «probable», не сверена диффом текста.
