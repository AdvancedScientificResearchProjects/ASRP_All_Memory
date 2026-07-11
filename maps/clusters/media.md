---
title: "Cluster — Media"
title_ru: "Кластер — Медиа"
type: moc
lang: en
cluster: media
status: verified
updated: 2026-07-11
---

# 📰 Media

Официальное СМИ asrp.media (лицензия KZ20VPY00087939), портфолио-сайт asrp.tech, внешняя пресса,
соц-каналы, книги.

> **Роль карты.** Навигация + провенанс. Канон внешней прессы живёт в `sources/press`, медиа-контент
> — в `sources/website-content/media` и `sources/knowledge/media-documents`; здесь дайджест + ссылки,
> не re-house. Внешняя пресса = third-party → всё `external-unverified` с атрибуцией издания.
> Синтез harvest 2026-07-11.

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
Публикации/интервью, связанные с сущностями других кластеров (кросс-ссылки):
- «Hyperbolic Fields and the Pyramids of Giza» → hyperbolic-field studies ([[hyperbolic-blood-plasma]] / science)
- «Dubna · Area S-4 · Element-115 · superheavy factory» → [[jinr-dubna]], [[uap-reverse-engineering]] (rnd)
- «The Banchenko Algorithm (стимуляция осознанных снов)» + «Banchenko Market (blockchain/NFT/science)» → [[denis-banchenko]] (+ патент/метод TO VERIFY)
- Интервью-корпус (внешние исследователи): Stephen LaBerge · Michael Schredl · Daniel Erlacher ·
  Mikhail Raduga · V. B. Dorokhov (РАН) — кандидаты в `person·external` (science). BlockJam 2025 — событие (media/commerce).

## Каналы и внешняя поверхность
- ⭐ [[channels]] — канонический реестр соц-каналов (дедуп + приоритет архивации + roadmap). ⚠️ Футер
  asrp.media перечисляет только НАЗВАНИЯ каналов (Facebook/LinkedIn/Twitter/Medium/YouTube/Telegram/
  TikTok/VK/Instagram) без хэндлов/URL — конкретные хэндлы не подтверждены источником (TO VERIFY).
- [[asrp-books]] — изданные книги Банченко (Litres/Knigogid/LitPortal; таро/эзотерика).
- Планируемые репо: `asrp.av-archive` (7 подкастов .wav, 22 YouTube-мастера, интервью-видео).

> ⚠️ Ноль независимого EN-покрытия; ноль критического покрытия (кроме скептических голосов в АиФ 2021).
> Мёртвые домены (контент только как страницы asrp.tech): asrp.art, asrp.shop, asrp.market, asrp.exchange.

## TO VERIFY (harvest 2026-07-11)
- **saatchi / vidrush / dohoo** — не найдены ни в одном из 3 прочитанных источников (вероятно другой
  кластер/сабмодуль); не аннотировал, не выдумывал.
- **Соц-хэндлы** (x-asrptech/facebook-asrp-tech/telegram-asrptech/youtube-asrpmedia) — по источнику только
  названия, реальные URL не подтверждены; футер говорит «Twitter», не «X».
- **5 не найденных упоминаний** (только self-hosted): insomnia(AR) · alimentation-genetic-code · how-to-learn-lucid-dreaming · return-btc-nft · brainwave-synchronization-shared-dreaming.
- postnews.ru — атрибуция «probable», не сверена диффом текста.

## Автодополнено линтом (сироты, привязанные к кластеру)
- [[dohoo]]
- [[facebook-asrp-tech]]
- [[instagram-asrp-media]]
- [[linkedin-asrp-llc]]
- [[linkedin-asrp-second-company]]
- [[medium-planned]]
- [[pinterest-boards-planned]]
- [[pinterest-hourly-automation]]
- [[telegram-asrptech]]
- [[telegram-electronics-md]]
- [[tiktok-asrp-media]]
- [[tiktok-asrp-tech]]
- [[tiktok-ovseannikova]]
- [[vidrush]]
- [[vk-planned]]
- [[x-asrptech]]
- [[youtube-asrpmedia]]
- [[youtube-asrptech]]
