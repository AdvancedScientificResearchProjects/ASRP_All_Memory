---
title: "person·external candidates — interview corpus consolidation (P1)"
title_ru: "Кандидаты person·external — консолидация интервью-корпуса (P1)"
type: moc
lang: ru
status: verified
related: ["[[media]]", "[[identifiers]]", "[[2026-07-14-research-backlog]]"]
updated: 2026-07-14
---

# person·external кандидаты — консолидация (P1, GLM-5 → verified)

Дом для консолидированного списка внешних интервью-субъектов ASRP.media. **Entity-страницы для них
НЕ создаём** — слой `maps/entities/*` генерируется из графа (kumu, Ф3 не выполнена); руками затрутся.
Этот снимок = подготовка: когда Ф3-миграция откроет entity-создание (или граф пополнится), отсюда
заводятся `ilya-blokhin`, `tatyana-blokhina`, `dmitry-pavlov` и т.д. раздельно.

Провенанс: GLM-5 P1-harvest media-кластера + press-корпуса, verified мной (file:line). PII: все —
публичные интервьюируемые/учёные (публичный библиограф. факт); частных лиц/контактов не извлекали.

## Чистый список (13 external-кандидатов)
| # | Имя (канон EN) | Роль/аффилиация | Провенанс (file:line) |
|---|---|---|---|
| 1 | **Stephen LaBerge** | US-физиолог; MILD/WILD; ref-DOI ✅ | media.md:75; `what-motivates…/article.en.md:19`; identifiers §внешние-референс-DOI |
| 2 | **Michael Schredl** | профессор; применения LD/кошмары | media.md:75; `this-is-a-real-experience…/README.md:1` |
| 3 | **Daniel Erlacher** | Prof.Dr.; Германия→Швейцария; LD+VR+спорт | media.md:75; `training-athletes…/content.en.md:7` |
| 4 | **Mikhail Raduga** | частный исследователь; «фаза»/ООО | media.md:76; `connect-the-world…/README.md:1` |
| 5 | **Vladimir B. Dorokhov** | д.б.н.; зав. лаб. нейробиологии сна ИВНД РАН | media.md:76; `study-of-clear-dreams…/article.en.md:5` |
| 6 | **Ilya S. Blokhin** | «Sleep Cube»/Dreaming-Cell/Dream-Network (ОДНО лицо), соавтор Dorokhov | media.md:76-77; `this-is-augmented-reality…/content.en.md:43`; `economy-of-dreams/article.en.md:111` |
| 7 | **Tatyana Blokhina** | спец. лаб. сна ИВНД РАН (лаб. Dorokhov) — ОТДЕЛЬНОЕ лицо | `how-to-learn-lucid-dreaming/article.en.md:15`; `study-of-clear-dreams/README.md:8` |
| 8 | **Alexandra Bernadotte** | founder NeuroSputnik + Rebis; нейроинтерфейсы | media.md:71,76; `you-have-match/content.en.md:35`; partnerships-registry #3/#9 |
| 9 | **Ivan Saveliev** | биофизика нейронов → ДНК+сны (RG «Savelyev») | media.md:77; `path-of-knowledge…/README.md:3` |
| 10 | **Dmitry Pavlov** | физик; Finsler/Berwald-Moor hyperbolic-field | media.md:59 |
| 11 | **Samuel Gorelik** | профессор; физиология сна матмоделями | `media-documents/documents/README.md:10` |
| 12 | **Chang Cao** | co-founder Theta Network Conf + BlockJam 2025 | `innovating-at-blockjam-2025-…chang-cao/content.en.md:3` |
| 13 | **Siamon Piazolo** | co-founder/организатор Theta EuroCon + BlockJam 2025 | `…siamon-piazolo/content.en.md:3` |
| 14 | **Yulia Khimyak** | международный психолог/гипнолог; интервью с Банченко «Касты» (ч. IX-X) | `secret-spell-known-to-all-ussr-citizens…/content.en.md:49,51` (R2 harvest 2026-07-15) |

## ⚠️ Дизамбигуация Blokhin (ключевое — гипотеза бэклога опровергнута)
Бэклог (T20) предполагал «Sleep-Cube ≠ Dream-Network co-author» — **неверно**. Sleep Cube +
Dreaming-Cell Concept + Dream-Network Concept = **одно лицо: Ilya S. Blokhin** (соавтор Dorokhov,
«Blokhin I.S., Dorokhov V.B.»). Реальный ВТОРОЙ Блохин — **Tatyana Blokhina** (женщина, ИВНД РАН),
которую media.md ранее полностью опускала (добавлена 2026-07-14). Будущие entity — раздельно.

## Транслитерации для канон-slug (при будущем entity-создании)
Saveliev vs RG «Savelyev» · Bernadotte vs URL «bernadott» · Piazolo «Сиамон»(meta) vs «Саймон»(ru).
Зафиксировать каноничное EN на entity + аннотировать вариант (D6).

## Статус ingest
Список + дизамбигуация → media.md:75-77 (расширен, ссылается сюда) + glossary Blokhin-квалификация.
Entity-создание — ⏳ ждёт Ф3 kumu-migration (маршрут «не создавать руками» — handoff §8).
