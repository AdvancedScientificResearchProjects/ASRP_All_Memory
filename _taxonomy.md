---
title: "Taxonomy"
title_ru: "Таксономия"
type: moc
lang: en
status: verified
updated: 2026-11-19
---

# _taxonomy.md — закрытый словарь типов + namespaced-теги

Типы переиспользуют онтологию графа экосистемы (`asrp_kumu.json`, 147 сущностей / 256 рёбер,
§4c `docs/06`). Не изобретать новые типы — только эти 16. Колонка `n` = число entity-страниц этого
типа в `maps/entities/` (счёт по frontmatter `type:`): всего **148 страниц = 147 из seed + 1 ручная
(uap-course-agent-team)** — ручная страница [[uap-course-agent-team]] имеет тип `tooling-class`.

## `type` — 16 типов сущностей графа

| type | n | что это |
|---|---|---|
| `project` | 26 | продукт/инициатива (GFS, Inspira-X, DAAT Crystal, study-репо, asrp.media…) |
| `channel` | 24 | соц-канал / площадка публикации (TikTok, YouTube, Telegram, Medium…) |
| `institution` | 21 | внешняя организация (DARPA, Stanford, Cortical Labs, Kazpatent…) |
| `person·external` | 11 | внешнее лицо (Cardillo, Nolan, Chernobrov, Lazar, патроны-соавторы…) |
| `person·team` | 10 | член команды ASRP (Banchenko, Kapustin, Ovseannicova, Grivtsova…) |
| `patent` | 9 | патент/копирайт-заявка (KZ Kazpatent, PCT, US Copyright) |
| `publication` | 8 | научная публикация (DOI/RG) |
| `outreach` | 8 | лог аутрича/контакта (Cortical Labs, NSWC IHD, NCI SBIR…) |
| `funding-source` | 7 | источник финансирования (patrons, investors, crowdfunding, grants…) |
| `theory-anchor` | 5 | научный каркас (3D-time, temporal desync, Channel-19/21, QRL…) |
| `cluster` | 5 | целевой рыночный кластер (cultured-meat, big-pharma, agri…) |
| `event` | 4 | событие (Theta Hackathon Berlin, AstanaHub pitch…) |
| `legal-entity` | 3 | юрлицо (ASRP LLC FL, ASRP ТОО ПНИР KZ, ASRP UK) |
| `tooling-class` | 4 | класс контент-конвейера (Vidrush, DOHOO, Pinterest-automation) |
| `accreditation` | 2 | аккредитация/доступ (DARPA BAA portal, Tesla Business Program) |
| `legal-disclosure` | 1 | раскрытие (UBO control / ASRP Group) |
| **итого** | **148** | 147 из seed + 1 ручная (uap-course-agent-team) |

> Примечание: `docs/01` §1a вводит 6 **экосистемных кластеров** (education/science/media/rnd/
> consciousness/commerce) — это навигационный срез (frontmatter-ключ `cluster:`, файлы `maps/clusters/`),
> НЕ путать с `type: cluster` (рыночные target-кластеры из графа). Навигационные MOC используют `type: moc`.

## Namespaced-теги (только английский)

- `topic/…` — предметная область: `topic/lucid-dreaming`, `topic/hyperbolic-field`, `topic/uap`,
  `topic/neurointerface`, `topic/forecasting`, `topic/tarot`, `topic/biomed`, `topic/oncology`.
- `org/…` — организационная привязка: `org/asrp-llc`, `org/asrp-too-pnir`, `org/kazpatent`,
  `org/researchgate`, `org/osf`, `org/crossref`.
- `status/…` — жизненный цикл записи: `status/verified`, `status/draft`,
  `status/external-unverified`, `status/lost`, `status/planned`, `status/caveat`.
