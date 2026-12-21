---
title: "Properties by entity type — applications, courses, studies"
title_ru: "Свойства по типам сущностей — заявки, курсы, исследования"
type: moc
lang: en
status: draft
updated: 2026-12-21
related: ["[[ADR-0017-properties-by-type]]", "[[schema]]"]
---

# Properties by entity type

Machine-checked by `tools/check.py --schema` (`tools/check_properties.py`). Russian twin: [schema-by-type.ru.md](schema-by-type.ru.md).
Data: `brain/properties.tsv` (one row per extracted value) and `brain/completeness.tsv` (counts derived only from the published rows).
Decision: [ADR-0017](../decisions/ADR-0017-properties-by-type.md).

## Model

The model follows Wikidata EntitySchemas: a ShEx-style schema states the shape of an entity, the value types and the allowed cardinality.
In the tables below `+` means one or more values are expected when the applicability condition holds; the condition is evaluated per entity.
The value, unit, date and source of a row follow the Wikidata data model (value, qualifiers, reference, explicit difference between a missing and an unknown value).
Property names here are local; the status of a record is carried over from the memory fact.
References: [Wikidata EntitySchemas tutorial](https://www.wikidata.org/wiki/Wikidata:WikiProject_Schemas/Tutorial) ·
[EntitySchema:E97](https://www.wikidata.org/wiki/EntitySchema:E97) ·
[EntitySchema extension](https://www.mediawiki.org/wiki/Extension:EntitySchema/en) ·
[Wikidata data model](https://www.wikidata.org/wiki/Help:Data_model).

| Type (`schema_type`) | Which public entities |
|---|---|
| `application` | kind `patent-application` or `grant-application` |
| `course` | the entities listed under "Course entities" below (kind `work`, no kind marker exists) |
| `study` | kind `study`; properties of a study that sits inside a publication stay with the source fact |

Course entities (checked by `tools/check_properties.py`; every one must exist in `brain/entities.yaml` with kind `work`): `ai-agents`, `artifacts`, `body-building`, `breathing-practices`, `communication-protocols`, `embedded-systems`, `extrasensory`, `finsler-geometry`, `lucid-dreams`, `microelectronics`, `robotics`, `rtos-embedded-os`, `security-ssh-debugging`, `tarot`.

`entity` in `brain/properties.tsv` is the owner of the fact. When the fact belongs to another public entity (for example a register summary that names an application), `subject_entity` names the described application or study; the type is taken from the subject.

Only these three types are published. Properties of other types (publication, legal entity) are not part of this layer.

### application

| Property | Value type | Card. | Meaning | Applies |
|---|---|---|---|---|
| `application_id` | `id` | `+` | Application number in the register | every entity of this type |
| `filing_date` | `date` | `+` | Filing date | every entity of this type |
| `application_stage` | `stage` | `+` | Stage of examination or filing | every entity of this type |
| `priority_date` | `date` | `+` | Priority date | kind `patent-application` |
| `grant_date` | `date` | `+` | Date the right was granted | patent application with a publicly stated grant stage |
| `grant_id` | `id` | `+` | Number of the granted document | patent application with a publicly stated grant stage |

Ownership, applicants, roles of persons and amounts are not properties of this layer.

### course

| Property | Value type | Card. | Meaning | Applies |
|---|---|---|---|---|
| `course_stage` | `stage` | `+` | State of the course or offer | every entity of this type |
| `module_count` | `count` | `+` | Modules in the programme or the current catalogue | every entity of this type |
| `lesson_count` | `count` | `+` | Lessons in the programme or the current catalogue | every entity of this type |
| `course_id` | `id` | `+` | Explicit course card identifier in the claim text | the claim names a course ID |
| `duration` | `quantity` | `+` | Course length in a unit of time | dated schedule or stated duration |
| `start_date` | `date` | `+` | Start of a dated cohort | a dated cohort is stated in the claim |
| `enrolment_count` | `count` | `+` | Enrolments for a stated cohort or platform | a public enrolment record |

A literal zero is a value (`value_state=present`). Historical values carry `role=historical` and the date of the card they come from; they do not fill the cell of the current counter.

### study

| Property | Value type | Card. | Meaning | Applies |
|---|---|---|---|---|
| `study_stage` | `stage` | `+` | Stage of the study | every entity of this type |
| `study_date` | `date` | `+` | Date or period of the study | public statement of conduct, completion, pilot or sample |
| `study_id` | `id` | `+` | Identifier of a public registry record | link to a public registry record |
| `sample_size` | `count` | `+` | Sample size with unit and cohort | a publicly described sample |
| `group_count` | `count` | `+` | Number of groups in the stated design | a publicly described split into groups |

### General (qualifier) properties, any of the three types

`event_date`, `observation_date`, `revision_date` (a date stated in the claim: event, observation, revision) and `version` (an edition label).
They describe a date or edition found in the same claim and never stand alone.

### Excluded properties

`price` and `grant_amount` (money) are not published: the owner decision on public money is pending legal review ([ADR-0017](../decisions/ADR-0017-properties-by-type.md)).
`tools/check_properties.py` rejects any row with these properties.

## Reading `brain/properties.tsv`

Columns: `fact_id entity subject_entity schema_type property value unit scope as_of event_date date_precision source claim_status value_state role group char_start char_end visibility basis`.

- `fact_id` is a public fact (`external: ok|caveat`) of `entity`; `scope` says what the value refers to inside the claim.
- `char_start`/`char_end` are the first and last positions (from 1) of the extracted span in the current `claim` of the fact.
- `claim_status` is the status of the fact (`proven`, `stated`, `open`, `refuted`); `as_of` is the fact's date; `event_date`/`observation_date` are dates stated in the claim, with `date_precision` (`day`, `month`, `year`).
- `value_state`: `present` (a literal zero counts as present), `explicit_missing` (the claim says the value is missing or unknown, e.g. "no lessons listed (0)"; `value` is empty), `unspecified`.
- `value` equals the text of the claim span `claim[char_start..char_end]`, except four normalised labels: `on sale` -> `offered for sale`, `Programme in development` -> `in development`, `one` -> `1`, `Four` -> `4`.
- `source` is a public locator `sources/<path>:<line>` or `ext/<repo>/<path>:<line>`, as in facts.
- `visibility=public_citable` and `basis=public_pointer` are the only allowed values: a row is backed by a public pointer, never by the claim text alone.

## Reading `brain/completeness.tsv`

Columns: `row_type schema_type entity property numerator denominator property_rows`.

- `entity_property`: denominator 1 for each property that applies to every entity of the type; numerator 1 when a published row with `value_state=present`, `claim_status` proven or stated and not historical exists.
- `type_property` and `type`: sums of the entity rows. `property_rows` counts published rows of the property or type.
- Conditional properties (those without "every entity of this type") are not counted: their applicability is not published.
- All counts are computed from the published rows only.
