---
title: "Social Channels Registry"
title_ru: "Реестр соц-каналов"
type: moc
lang: en
source: "sources/ecosystem-map/README.md"
status: verified
updated: 2026-11-19
---

# materials/channels.md — ⭐ КАНОНИЧЕСКИЙ реестр соц-каналов

- **Что здесь:** все соц-каналы и хэндлы холдинга по платформам, их охват и правила дедупликации/архивации.
- **Ключ:** хэндл на платформе (`@handle` / URL страницы); один бренд под разными хэндлами = одна сущность.
- **Первичный источник:** `sources/ecosystem-map/README.md` (раздел «Distribution Channels»; репо `ASRP_ecosystem_marketing`).
- **Связанные реестры:** [identifiers.md](identifiers.md) (ResearchGate/ORCID/ID) · [aliases.md](aliases.md) (написания) · [glossary.md](glossary.md) · [chronology.md](chronology.md) · [partnerships-registry.md](partnerships-registry.md) · [claims-ledger.md](claims-ledger.md).

Решено ревью-проходом: **канон реестра каналов — здесь**, не в `asrp.press` и не в отдельном репо.
Ground truth — «Distribution Channels» в `sources/ecosystem-map/README.md` (репо `ASRP_ecosystem_marketing`).
Кластерная карта каналов — [[media]].

## Правило дедупликации (идентичность = концепт, не хэндл)
Один и тот же бренд под разными хэндлами на разных платформах — **одна сущность**:
`@asrp.tech`(TikTok) = `@ASRPtech`(YouTube/TG/X). Уникальны: GitHub · сайты · Medium @kapustinomm ·
Udemy. Telegram/Instagram/Facebook/X — в основном ре-анонсы сайтов → хранить канон, не копии.

## Правило приоритета архивации
Ценность контента НЕ равномерна. Архивировать **первоисточники**, НЕ авто-деривативы:
- ⭐ **YouTube long-form** (22 видео с 2018) — лекции/коллабы (Enigma), нигде больше не живут.
- ⭐ **LinkedIn-посты** — B2B long-form, кейсы аутрича (Cortical Labs/NSWC/Stanford) → `outreach-log/`.
- ⭐ **Medium @kapustinomm** — уникальные инженерные write-ups (GFS @ Theta, Docling, voice AI).
- Всё прочее — авто-фан-аут (Vidrush [[vidrush]] / DOHOO [[dohoo]]: 1 ассет → ≈11 единиц на ≈10 платформах) = деривативы.
- YouTube: хранить метаданные (титул/дата/URL/описание), сами видео — по ссылке, не байтами.

## Реестр платформ
| Платформа | Хэндлы | Охват (внутр.) | Уникальный контент? |
|---|---|---|---|
| TikTok | `@asrp.tech` [[tiktok-asrp-tech]] (главный), `@asrp.media` [[tiktok-asrp-media]], `@asrp.science` [[tiktok-asrp-science]], `@asrp.art` [[tiktok-asrp-art]], `@arcanum12th` [[tiktok-arcanum12th]], `@ovseannikova` [[tiktok-ovseannikova]] | 6 014 подп. / 51.4K лайков (главный) | нет (в осн. деривативы) |
| YouTube | `@ASRPtech` [[youtube-asrptech]] (главный, с 01.2018), `@ASRPart` [[youtube-asrpart]], `@ASRPmedia` [[youtube-asrpmedia]], `@ASRPfashion` [[youtube-asrpfashion]], `@Arcanum12th` [[youtube-arcanum12th]] | 447 подп. · 22 видео · 27K просм. | ⭐ ДА |
| Telegram | `@ASRPtech` [[telegram-asrptech]] (анонсы), `@electronics_MD` [[telegram-electronics-md]] (технический) | @asrptech 29 · @asrpmedia 112 (с 04.2023) | анонсы + инженерные апдейты |
| LinkedIn | company `ADVANCED SCIENTIFIC RESEARCH PROJECTS LLC` [[linkedin-asrp-llc]] (+2-я company page [[linkedin-asrp-second-company]]) + проектные группы (ASRP.art [[linkedin-group-asrp-art]], ASRP.science [[linkedin-group-asrp-science]]) | 50-65 подп. · 8 сотрудников · St. Petersburg FL | ⭐ ДА |
| Facebook | `facebook.com/asrp.tech` [[facebook-asrp-tech]] («ASRP. AI technologies») | активен | кросс-пост |
| X (Twitter) | `@ASRPtech` [[x-asrptech]] | активен | анонсы |
| Instagram | `@asrp.media` [[instagram-asrp-media]] | активен (login-gated) | кросс-пост |
| Medium | `@kapustinomm` (активен до 06.2026) · `@lorddenisbanchenko` (спит с 05.2023, зеркала интервью) | 13 / 27 фолловеров | ⭐ ДА (@kapustinomm) / нет (@lorddenisbanchenko — канон = asrp.media) |
| Udemy | `udemy.com/user/denis-banchenko` | 180 студентов · 2 курса · 4.7 (35 отзывов) | внешняя платформа курсов |
| ResearchGate | Lab profile [[researchgate-lab]] + профили Banchenko/Kapustin/Grivtsova | см. `identifiers.md` | академ. |

## Planned-каналы (roadmap — ещё не запущены)
- Каналы: `asrp.drift`, `asrp.exchange`, `asrp.fashion`, `kapusta.money`, `body_food_system`, `inspira-x`.
- Платформы: Pinterest (per-project boards [[pinterest-boards-planned]], SEO hourly-automation [[pinterest-hourly-automation]]),
  VK (Clips/Video/Notes, RU-аудитория) [[vk-planned]], Medium per-project [[medium-planned]]. Статус: `status/planned`.

## Боты
- `arcanum12thbot` [[arcanum12th-bot]] — OpenAI-интерпретация снов (⚠️ источник PII студентов — см. `memory-policy.md`).
- `@ASRPROMOS`.
