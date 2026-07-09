---
title: "Social Channels Registry"
title_ru: "Реестр соц-каналов"
type: moc
lang: en
source: "ASRP_ecosystem_marketing/README.md (Distribution Channels, 2026-Q2) + веб-ресёрч 2026-07-07"
status: verified
updated: 2026-07-09
---

# materials/channels.md — ⭐ КАНОНИЧЕСКИЙ реестр соц-каналов

Решено ревью-проходом: **канон реестра каналов — здесь**, не в `asrp.press` и не в отдельном репо.
Ground truth — «Distribution Channels» в `ASRP_ecosystem_marketing/README.md`.

## Правило дедупликации (идентичность = концепт, не хэндл)
Один и тот же бренд под разными хэндлами на разных платформах — **одна сущность**:
`@asrp.tech`(TikTok) = `@ASRPtech`(YouTube/TG/X). Уникальны: GitHub · сайты · Medium @kapustinomm ·
Udemy. Telegram/Instagram/Facebook/X — в основном ре-анонсы сайтов → хранить канон, не копии.

## Правило приоритета архивации
Ценность контента НЕ равномерна. Архивировать **первоисточники**, НЕ авто-деривативы:
- ⭐ **YouTube long-form** (22 видео с 2018) — лекции/коллабы (Enigma), нигде больше не живут.
- ⭐ **LinkedIn-посты** — B2B long-form, кейсы аутрича (Cortical Labs/NSWC/Stanford) → `outreach-log/`.
- ⭐ **Medium @kapustinomm** — уникальные инженерные write-ups (GFS @ Theta, Docling, voice AI).
- Всё прочее — авто-фан-аут (Vidrush/DOHOO: 1 ассет → ≈11 единиц на ≈10 платформах) = деривативы.
- YouTube: хранить метаданные (титул/дата/URL/описание), сами видео — по ссылке, не байтами.

## Реестр платформ
| Платформа | Хэндлы | Охват (внутр.) | Уникальный контент? |
|---|---|---|---|
| TikTok | `@asrp.tech` (главный), `@asrp.media`, `@asrp.science`, `@asrp.art`, `@arcanum12th`, `@ovseannikova` | 6 014 подп. / 51.4K лайков (главный) | нет (в осн. деривативы) |
| YouTube | `@ASRPtech` (главный, с 01.2018), `@ASRPart`, `@ASRPmedia`, `@ASRPfashion`, `@Arcanum12th` | 447 подп. · 22 видео · 27K просм. | ⭐ ДА |
| Telegram | `@ASRPtech` (анонсы), `@electronics_MD` (технический) | @asrptech 29 · @asrpmedia 112 (с 04.2023) | анонсы + инженерные апдейты |
| LinkedIn | company `ADVANCED SCIENTIFIC RESEARCH PROJECTS LLC` (+2-я company page) + проектные группы (ASRP.art, ASRP.science) | 50-65 подп. · 8 сотрудников · St. Petersburg FL | ⭐ ДА |
| Facebook | `facebook.com/asrp.tech` («ASRP. AI technologies») | активен | кросс-пост |
| X (Twitter) | `@ASRPtech` | активен | анонсы |
| Instagram | `@asrp.media` | активен (login-gated) | кросс-пост |
| Medium | `@kapustinomm` (активен до 06.2026) · `@lorddenisbanchenko` (спит с 05.2023, зеркала интервью) | 13 / 27 фолловеров | ⭐ ДА (@kapustinomm) / нет (@lorddenisbanchenko — канон = asrp.media) |
| Udemy | `udemy.com/user/denis-banchenko` | 180 студентов · 2 курса · 4.7 (35 отзывов) | внешняя платформа курсов |
| ResearchGate | Lab profile + профили Banchenko/Kapustin/Grivtsova | см. `identifiers.md` | академ. |

## Planned-каналы (roadmap — ещё не запущены)
- Каналы: `asrp.drift`, `asrp.exchange`, `asrp.fashion`, `kapusta.money`, `body_food_system`, `inspira-x`.
- Платформы: Pinterest (per-project boards, SEO hourly-automation), VK (Clips/Video/Notes, RU-аудитория),
  Medium per-project. Статус: `status/planned`.

## Боты
- `arcanum12thbot` — OpenAI-интерпретация снов (⚠️ источник PII студентов — см. `memory-policy.md`).
- `@ASRPROMOS`.
