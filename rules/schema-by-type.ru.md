---
title: "Свойства по типам сущностей — заявки, курсы, исследования"
title_ru: "Свойства по типам сущностей — заявки, курсы, исследования"
type: moc
lang: ru
status: draft
updated: 2026-12-21
related: ["[[ADR-0017-properties-by-type]]", "[[schema]]"]
---

# Свойства по типам сущностей

Проверяется `tools/check.py --schema` (`tools/check_properties.py`). Английская версия: [schema-by-type.md](schema-by-type.md).
Данные: `brain/properties.tsv` (строка на извлечённое значение) и `brain/completeness.tsv` (счётчики только по опубликованным строкам).
Решение: [ADR-0017](../decisions/ADR-0017-properties-by-type.md).

## Модель

Модель повторяет EntitySchemas Wikidata: ограничения в стиле ShEx задают форму сущности, типы значений и допустимую кратность.
В таблицах `+` означает одно или несколько значений при выполнении условия применимости; условие вычисляется для каждой сущности отдельно.
Значение, единица, дата и источник строки следуют модели данных Wikidata (значение, квалификаторы, ссылка, явное различие отсутствующего и неизвестного значения).
Имена свойств локальные; статус записи перенесён из факта памяти.
Ссылки: [руководство Wikidata по EntitySchemas](https://www.wikidata.org/wiki/Wikidata:WikiProject_Schemas/Tutorial) ·
[EntitySchema:E97](https://www.wikidata.org/wiki/EntitySchema:E97) ·
[расширение EntitySchema](https://www.mediawiki.org/wiki/Extension:EntitySchema/en) ·
[модель данных Wikidata](https://www.wikidata.org/wiki/Help:Data_model).

| Тип (`schema_type`) | Какие публичные сущности |
|---|---|
| `application` (заявка) | вид `patent-application` или `grant-application` |
| `course` (курс) | сущности из списка «Сущности-курсы» ниже (вид `work`, маркера вида нет) |
| `study` (исследование) | канонический вид `study`; свойства исследования внутри публикации остаются при исходном факте |

Сущности-курсы (проверяет `tools/check_properties.py`; каждая должна быть в `brain/entities.yaml` с видом `work`): `ai-agents`, `artifacts`, `body-building`, `breathing-practices`, `communication-protocols`, `embedded-systems`, `extrasensory`, `finsler-geometry`, `lucid-dreams`, `microelectronics`, `robotics`, `rtos-embedded-os`, `security-ssh-debugging`, `tarot`.

`entity` в `brain/properties.tsv` — владелец факта. Если факт принадлежит другой публичной сущности (например, реестровая сводка называет заявку), `subject_entity` указывает описываемую заявку или исследование; тип берётся по ней.

Публикуются только эти три типа. Свойства других типов (публикация, юрлицо) в этот слой не входят.

### application

| Свойство | Тип значения | Крат. | Смысл | Применимость |
|---|---|---|---|---|
| `application_id` | `id` | `+` | Номер заявки в реестре | каждая сущность типа |
| `filing_date` | `date` | `+` | Дата подачи | каждая сущность типа |
| `application_stage` | `stage` | `+` | Стадия рассмотрения или подачи | каждая сущность типа |
| `priority_date` | `date` | `+` | Дата приоритета | вид `patent-application` |
| `grant_date` | `date` | `+` | Дата предоставления права | патентная заявка с публично указанной стадией выдачи |
| `grant_id` | `id` | `+` | Номер выданного охранного документа | патентная заявка с публично указанной стадией выдачи |

Владение, заявители, роли лиц и суммы в этот слой не входят.

### course

| Свойство | Тип значения | Крат. | Смысл | Применимость |
|---|---|---|---|---|
| `course_stage` | `stage` | `+` | Состояние курса или предложения | каждая сущность типа |
| `module_count` | `count` | `+` | Модули в программе или текущем каталоге | каждая сущность типа |
| `lesson_count` | `count` | `+` | Уроки в программе или текущем каталоге | каждая сущность типа |
| `course_id` | `id` | `+` | Явный идентификатор карточки курса в тексте claim | claim называет ID курса |
| `duration` | `quantity` | `+` | Длительность курса в единице времени | датированное расписание или явная длительность |
| `start_date` | `date` | `+` | Начало датированного потока | в claim указан датированный поток |
| `enrolment_count` | `count` | `+` | Число зачислений по потоку или площадке | публичная запись об учёте зачислений |

Буквальный ноль — значение (`value_state=present`). Исторические значения имеют `role=historical` и дату карточки; текущий счётчик они не заполняют.

### study

| Свойство | Тип значения | Крат. | Смысл | Применимость |
|---|---|---|---|---|
| `study_stage` | `stage` | `+` | Стадия исследования | каждая сущность типа |
| `study_date` | `date` | `+` | Дата или период проведения | публичное указание на проведение, завершение, пилот или выборку |
| `study_id` | `id` | `+` | Идентификатор записи в открытом реестре | ссылка на публичную запись реестра |
| `sample_size` | `count` | `+` | Размер выборки с единицей и когортой | публично описанная выборка |
| `group_count` | `count` | `+` | Количество групп в заявленном дизайне | публично описанное разбиение на группы |

### Общие (квалификаторы), любой из трёх типов

`event_date`, `observation_date`, `revision_date` (дата из claim: событие, наблюдение, редакция) и `version` (метка редакции).
Описывают дату или редакцию из того же claim и отдельно не стоят.

### Исключённые свойства

`price` и `grant_amount` (деньги) не публикуются: решение владельца о публичных деньгах ждёт проверки юристом ([ADR-0017](../decisions/ADR-0017-properties-by-type.md)).
`tools/check_properties.py` отклоняет любую строку с этими свойствами.

## Чтение `brain/properties.tsv`

Колонки: `fact_id entity subject_entity schema_type property value unit scope as_of event_date date_precision source claim_status value_state role group char_start char_end visibility basis`.

- `fact_id` — публичный факт (`external: ok|caveat`) сущности `entity`; `scope` — к чему относится значение внутри claim.
- `char_start`/`char_end` — первая и последняя позиции (с 1) извлечённого фрагмента в текущем `claim` факта.
- `claim_status` — статус факта (`proven`, `stated`, `open`, `refuted`); `as_of` — дата факта; `event_date`/`observation_date` — даты из claim, точность — `date_precision` (`day`, `month`, `year`).
- `value_state`: `present` (буквальный ноль — присутствует), `explicit_missing` (claim сообщает об отсутствии или неизвестности, например «no lessons listed (0)»; `value` пусто), `unspecified`.
- `value` совпадает с текстом фрагмента `claim[char_start..char_end]`, кроме четырёх нормализованных меток: `on sale` -> `offered for sale`, `Programme in development` -> `in development`, `one` -> `1`, `Four` -> `4`.
- `source` — публичный указатель `sources/<путь>:<строка>` или `ext/<репозиторий>/<путь>:<строка>`, как в фактах.
- Допустимы только `visibility=public_citable` и `basis=public_pointer`: строка опирается на публичный указатель, не на один текст claim.

## Чтение `brain/completeness.tsv`

Колонки: `row_type schema_type entity property numerator denominator property_rows`.

- `entity_property`: знаменатель 1 для каждого свойства, применимого ко всем сущностям типа; числитель 1, если есть опубликованная строка с `value_state=present`, статусом `proven` или `stated` и не историческая.
- `type_property` и `type` — суммы по строкам сущностей. `property_rows` — число опубликованных строк свойства или типа.
- Условные свойства (без «каждая сущность типа») не считаются: их применимость не публикуется.
- Все счётчики вычислены только по опубликованным строкам.
