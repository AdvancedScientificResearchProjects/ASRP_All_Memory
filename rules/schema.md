---
title: "Memory v2 schema — neurons, facts, synapses"
title_ru: "Схема памяти v2 — нейроны, факты, синапсы"
type: moc
lang: en
status: draft
updated: 2026-12-07
related: ["[[ADR-0005-memory-v2-brain]]", "[[ADR-0006-knowledge-corners]]"]
---

# Memory v2.1 schema (ADR-0005 D1–D2; phase 2 — finalised after the coverage inventory)

Machine-checked by `tools/check.py --schema`. YAML everywhere; EN canon; RU only in `*_ru` / `say_ru` fields.
In CI (GITHUB_ACTIONS=true) `check.py --schema` also runs the unit tests (`python3 -m unittest discover -s tests`, ~5 min in CI; failure = error; nothing is installed), `tools/page_drift.py` against the PR base (warning only) and `tools/conflicts_index.py --check` (error if it ran and failed); page_drift prints "skipped: no PR base (GITHUB_BASE_REF unset)" on push events, and page_drift and conflicts_index print "skipped: no base history (shallow checkout)" when history cannot be fetched; history tests skip with a printed reason on a shallow checkout. Unknown flags after `--schema` are an error. Locally these are off; `--with-tests` adds the tests. Details: docstring of `tools/check.py`.

## 1. Neurons — `brain/entities.yaml`
One list, one row per thing you can think about. `id` is stable, kebab-case, never reused.

```yaml
- id: fbhfs                       # stable key; old v1 slug if there was one
  name: Fractal Biomedical Hyperbolic Field System
  name_ru: Фрактальная биомедицинская система гиперболических полей
  aliases: [FBHFS, ФБСГП]
  kind: patent-application        # closed list below
  direction: hyperbolic-field     # id of a `direction` neuron (or null)
  status: active                  # active | planned | dormant | closed | refuted | unknown
  ids: {kz_patent: "2025/1095.1"} # closed key list = v1 AGENTS.md ids
  since: 2025                     # first documented year (YYYY or YYYY-MM-DD), null if unknown
  home: pages/projects/fbhfs.md         # story page, only if one exists
```

**`kind` (closed):** `company` · `legal-entity` · `direction` · `idea` · `concept` · `method` · `project` ·
`product` · `study` · `work` (article, course, book, talk, video, whitepaper) · `patent-application` · `ip-record`
(copyright, trademark, licence) · `person` · `organization` (institution, partner, funder, publisher) ·
`grant-application` · `event` · `era` · `channel` (site, social, media outlet) · `flow`.
· `finding` (one checkable statement owned by a knowledge corner; `id` = its global ID
`<corner>:<local-id>`, `home` = the corner's `knowledge/findings.yaml`; memory never edits it — ADR-0006 D1, D3,
[knowledge standard](knowledge-standard.md) §11). A source stays kind `work`.

`v1_extra` (and `v1`): paths of the neuron in the retired v1 map (`maps/…`, old `pages/…`); a record of origin. Most do
not exist in this tree (there is no `maps/`); an old `pages/…` path may coincide with a current page — do not rely on them.

Retired ids: a neuron folded into another keeps its id in the parent's `folded` list and in `rules/id-aliases.yaml`
(`id`, `folded_into`, `name`, `kind`); the id is never reused (ADR-0010 D3; `tools/check.py` verifies).

## 2. Facts — `brain/facts/<entity-id>.yaml`
Everything checkable about one neuron. A fact has exactly one home (ADR-0002).

```yaml
entity: fbhfs
facts:
  - id: fbhfs.applicants                 # <entity>.<short-key>, unique
    claim: "Applicants are individuals; the KZ LLP is only correspondence address and fee payer."
    status: proven                       # proven (document shows it) | stated (someone says so) |
                                         # open (unclear/contested) | refuted (documents contradict)
    source: sources/<submodule>/<file>.md:41
    also: [ext/<repo>/README.md:57]
    as_of: 2026-06-06                    # date or period described by the record
    checked: 2026-11-19                  # last check against the source
    external: caveat                     # ok | caveat | no   — may it be said outside
    say_en: "Patent applications are filed by the inventors as individuals."
    say_ru: "Заявки поданы изобретателями как физическими лицами."
    supersedes: null                     # id@date of the replaced version (history kept)
    origin: document review             # where the fact came from
    value: 2                             # optional (ADR-0012): headline number of the claim
    unit: applications                   # optional (ADR-0012): unit of value (USD, count, families, …)
```
Optional provenance fields ([ADR-0015](../decisions/ADR-0015-evidence-provenance.md), accepted) appear together on selected public facts.
`derived_from` is a non-empty list of distinct fact IDs or terminal references (`series:`, `doc:`, `doi:`).
`independent_sources` is the number of distinct study series reachable through those references, including negative results.
A document alone adds zero series. Absence means unassessed. External replication requires separate review.
`tools/gen_views.py` checks the graph against `brain/evidence.yaml` and generates the bilingual map and brief.

Rules: `proven` is stored as a synonym of *documented* and is never shown to a reader as a status (`tools/fact_support.py`; export: `status_label`, `source_support`); it requires `source` with path:line of a primary document; `stated` names who states it;
`refuted` keeps the false wording in `claim` and the correction in `say_*`. In machine exports, `memory.json` `claim` and JSON-LD `text` carry the verdict and the correction for refuted facts, and a restriction for `external: no`. The original wording remains in YAML.
Students' data, biodata, counterparty
personal data — never (rules/memory-policy.md).

### ADR-0010 P1–P3

- A fact file may declare `schema_version: "2.1"`. Files without a declaration or explicitly at 2.0 retain
  legacy compatibility. Every public `stated` fact, including in legacy files, requires
  `provenance: {author, publisher, archive}` with documented, non-empty labels. Use a public role label where
  appropriate and keep closed references and personal data out of the public file.
  Use `unknown` where the cited record does not establish an attribution. A repository URL
  identifies the archive only. The export field `meta.provenance_coverage` separates missing, unknown and reported values. A reported label alone does not verify attribution. A DOI resolver is not a publisher. Neither field implies authorship.
- `last_verified_at` is an ISO calendar date. During compatibility, `checked` is also accepted; when both
  are present they must agree. `next_review_at` and `review_status` are generated against the export
  snapshot date (override with `tools/build_public.py --review-as-of YYYY-MM-DD`).
- `review_policy` may specify `status` (180 days), `publication` (365 days), or `historical` (no date).
  Defaults are historical for event/era neurons, status for status, stage, phase, milestone, progress and readiness keys or explicit current stage wording on projects and applications,
  and publication for a work with a DOI. Records with no applicable policy, missing verification or
  verification after the snapshot are `unverifiable`. On the deadline a fact is `due`, after it
  `overdue`, and otherwise `current` when verifiable.
- The canonical IRI is `https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory#f-<fact-id>`
  and the compact ID is `asrp:fact/<fact-id>`. Fact cards provide `#f-<fact-id>` alongside the original
  card anchors. For a rename set `supersedes` to the retired fact ID and add
  `{kind: fact, id: <retired-fact-id>, superseded_by: <live-fact-id>}` in `rules/id-aliases.yaml`.
  Keep alias targets current. The export resolves public aliases through `fact_aliases` in JSON and
  `sameAs` in JSON-LD, and provides the retired ID anchor on the current fact card. Keep `id@as_of`
  in `supersedes` for a version of the same fact.
- A dated reference records the intended predecessor. Several edits can share the same
  `id@as_of`, and a correction can move `as_of` to an earlier date. The date describes the
  subject of the record. Use Git history for the order of edits. To cite exact wording,
  include the commit SHA and the fact ID. Check the predecessor in that revision before
  attributing a previous status. A missing snapshot leaves the previous wording unknown.

## 3. Strong synapses — `brain/links/strong.yaml` (canon, curated)
```yaml
- {from: fbhfs, type: built_on, to: hyperbolic-field-theory, source: "path:line", status: proven}
```
Optional `evidence` (list of `path:line`) holds further pointers behind the same link; it is exported with the link in `docs/data/memory.json`. Optional `note` qualifies the link.
**`type` (closed, 30):**

| type | meaning | typical from → to |
|---|---|---|
| `part_of` | belongs to | project → direction, study → project |
| `built_on` | depends on idea/result | project → idea, idea → idea |
| `grew_out_of` | historically emerged from | project → earlier project/era |
| `applies` | applies a method/concept | study → method |
| `tests` | is an experiment of | study → idea |
| `produces` | output | project → work/product |
| `describes` | text about | work → project/idea |
| `cites` | cites | work → work |
| `published_in` | venue | work → organization/channel |
| `authored_by` | author | work → person |
| `role` | person's role (role in `note`) | person → company/project |
| `member_of` | belongs to organisation | person → organization |
| `protects` | IP covers | patent-application → project/idea |
| `filed_by` | applicant/claimant | patent-application/ip-record → person/legal-entity |
| `holds` | holds asset/right/licence | legal-entity → ip-record |
| `operates` | runs | legal-entity → product/channel |
| `funded_by` | money came from | project/company → organization/person |
| `applied_to` | application to funder | grant-application → organization |
| `promotes` | channel/work advertises | channel/work → product/project |
| `teaches` | course teaches | work → concept/method |
| `flows_to` | knowledge/people/money move | direction → direction (flow id in `via`) |
| `supersedes` | replaces | anything → older same-kind |
| `same_as` | identity across names | entity → entity (merge candidate) |
| `contradicts` | documents disagree | fact/work → fact/work |
| `during` | happened in era | event/project → era |
| `supports` | evidence for | finding/work → finding/idea/study (ADR-0006 D3) |
| `undermines` | evidence against | finding/work → finding/idea/study |
| `qualifies` | narrows the conditions of | finding → finding/idea |
| `hypothesis_source` | gave the idea for — **not evidence** | finding/study → study/idea |
| `replicates` | independent repetition of the result | study/finding → finding |

`contradicts` stays for two documents that disagree with each other; `undermines` is directed evidence
against a claim. Labels used by imported study graphs map to this list through
[`rules/link-label-map.yaml`](link-label-map.yaml) (generated by `tools/build_label_map.py`; a label no rule
matches becomes weak `semantic`, never strong).

## 4. Weak synapses — `brain/links/weak.yaml` (hypotheses, never facts)
```yaml
- from: daat-2020
  to: hyperbolic-daat-crystal
  kind: lineage            # lineage | shared-person | shared-term | shared-date | co-mention | semantic | usage
  weight: 0.42             # 0..1, changed only by tools/learn.py
  confidence: medium       # low | medium | high — how sure the finder is
  why: "Same name and crystal concept in 2020 school materials and the 2026 study protocol."
  evidence: ["sources/...:12", "ext/...:30"]
  found_by: sleep:sonnet   # script:<name> | sleep:<model> | usage
  found_at: 2026-11-20
```

## 5. Usage — `brain/usage/log.jsonl`
One JSON line per finished agent task: `{"ts", "task", "nodes": [...ids], "files": [...], "helpful": [...ids]}`.
`tools/learn.py` turns co-usefulness into weights on weak synapses (decay half-life 60 days); proposes
weak → strong when a weak link was helpful ≥ 3 times (acceptance by verifier, owner for sensitive kinds).

## 6. Story pages — `pages/company.md`, `pages/directions/`, `pages/ideas/`, `pages/projects/`, `pages/flows/`, `pages/people/`
One page = one neuron that has a story (why it exists, what it is built on, where it leads). EN. Frontmatter:
```yaml
---
id: hyperbolic-field          # = brain/entities.yaml id (page path is that neuron's `home`)
kind: direction               # company | direction | idea | project | flow | person | era
title: "Hyperbolic field"
status: draft                 # draft | verified
updated: 2026-11-20
---
```
Rules: pages explain and connect; **every number, date, status or ID in a page cites a fact id** in the form
`[f:fbhfs-patent.applicants]` (check.py verifies the id exists and flags numbers without a nearby fact ref).
Every page has a `## Built on` and `## Leads to` section (strong links, plus weak ones marked "(hypothesis)").
Flows also have `## Evidence status`: `file` (a document shows the flow) / `self-report` / `claim only`.
No placeholders, no TODO. Unknown → say "not documented" and add an open fact.

Reference pages — `pages/glossary.md`, `pages/chronology.md`, `pages/definitions.md` (+ `definitions.ru.md`): front matter
`type: reference`, no neuron id. They cite only facts with `external: ok | caveat` (check.py enforces), every row or
sentence carries its `[f:<id>]`, `[[id]]` must be a neuron. They are not counted as story pages.
Research-context pages — `pages/context/<topic>.md` + `<topic>.ru.md`, `type: reference`: what ASRP states (public facts only),
what published research reports (peer-reviewed articles with a DOI only, scope as narrow as the source), comparable
independent work, comparison, limits. Neutral wording; no advice; no verdict words.

## 7. Speech rules — `rules/speech.yaml`
`{id, pattern, unless, say, source}`; `tools/check.py FILE` flags sentences that break them (sites, articles,
decks before publishing). New rule = new row + source.

## 8. Sensitive writes — `owner/proposals/`
New facts about patents, money, legal status, people, or anything set `external: ok` for the first time, are
written with `external: no` and listed in `owner/proposals/<topic>.md` (fact id + one line why) until the owner says yes.

## 9. Visibility (schema 2.1, ADR-0009)
`visibility: public | internal | closed` — may this be **shown** (`external` is whether it may be **said**).
- Neuron: field of its row in `brain/entities.yaml`. Facts: top-level `visibility:` of `brain/facts/<id>.yaml` (default
  for all its facts) and/or per fact; a fact is never laxer than its file. Page: frontmatter. Link: derived = the
  stricter of its two ends.
- Placement: the public tree holds only `public`. `internal` and `closed` live in `private/` (submodule
  `ASRP_All_Memory_Sensitive`, `update = none`) with the same layout (`private/brain/…`, `private/pages/…`,
  `private/owner/…`, `private/rules/deny-terms.yaml`). Tools merge both trees when `private/` is checked out;
  public `views/`, `graph/`, `llms.txt` are built from the public tree only.
- A public page or fact points to a non-public fact only as `[f:private]` (no id, text or number; ADR-0008 A14 form).
- Defaults for new writes (ADR-0009 D6): public source + non-sensitive topic + no text leak + not a `person` → `public`;
  otherwise `internal`; money, contracts, company identifiers, grants, private persons → `closed`, written in `private/` only.
- A public record never names a closed source (ADR-0009 D9): a path or link outside `rules/public-sources.yaml` /
  `rules/public-repos.yaml` is written `closed ASRP materials`; the exact one is in `private/brain/closed-sources.yaml`
  (`tools/mask_closed_sources.py`). V7 reads record files as written, and also pages, views, docs, graph, decisions and README; there
  only prose may name the folders `sources/` and `private/`. If the claim itself reveals closed material, the fact moves to `private/`.
- Facts other repos cite (ADR-0012): each public fact has a stable page anchor
  `docs/facts/<neuron>.md#<fact-id>` and the same record in `docs/data/memory.json` (fields in its `meta.fact_fields`).
  The id never changes; a new version names the old one in `supersedes`.
- A public amount needs `amount_public: true` on its fact; on a page, the line carries `<!-- vis:ok <fact-id> -->`.
- Check: `python3 tools/check_visibility.py` (V1 field = public in the public tree · V2 page refs public · V3 link and
  usage ends public · V4 leak patterns: identifiers, IBAN, cards, phones, e-mails except `info@asrp.tech`, contract
  numbers, amounts · V5 HMAC deny-list of closed terms, key `MEMORY_DENY_KEY` (no key: V5 skipped, owner decision 2026-12-21) · V7 no closed source path or link in a public fact, neuron or link) · `--selftest`. Blocking once
  `rules/visibility.yaml: enforce: true`.

## 10. Модель фактов v-next (ADR-0014, accepted)

Профиль обмена `asrp.memory/v-next-1`. Действующая схема § 2 сохраняется.
Конвертер за один вызов обрабатывает один публичный документ с явным `visibility: public`; перенос всего корпуса описан в разделе «Перенос корпуса» ниже.
Видимость записи наследуется от документа или явно равна `public`. Проверка видимости
не заменяет отбор входа. Значение `external` сохраняется независимо.

### Логическая модель

Обозначения кратности — `1` обязательно, `?` не более одного, `*` упорядоченный список.
Ссылка на редакцию имеет вид пары `(id, revision)`.

| Объект | Ключ и связи | Ограничение |
|---|---|---|
| Утверждение | `id` → `metadata.entity` (1) | В документе идентификатор уникален. Текст и статус относятся к редакции |
| Версия | `(id, revision)` → `assertion` (1), `qualifiers` (1), `provenance` (1) | Документ содержит одну редакцию каждого представленного утверждения. Старые версии хранятся отдельно |
| Источник | `sources[source_id]` → локатор (1) | Равенство строк. Общее происхождение разных локаторов не выводится |
| Свидетельство | редакция × слот × позиция → `{source_id, relation, level}` | Слот `source` (?) или `also` (*). В проекции `cited`, `LEVEL_U`, `support: unknown`, `availability: unknown`, `inferred: null`. Повторные вхождения сохраняются |
| Измерение | редакция → `measurement.{value?, unit?}` | Пустой объект означает отсутствие полей. Единица и способ получения числа не выводятся |
| Повторение | `repetitions[*]` → `{target, outcome, source_id}` | Предлагаемое расширение. Цель — другая редакция, исход — `replicated / not_replicated / inconclusive`. Отдельный источник обязателен |
| Ранг | редакция → `rank` (?) | `null` означает отсутствие назначения. Возможные назначения — `normal / preferred / deprecated`. Статус и ранг независимы |
| Спор | `disputes[*]` → `{target, state, source_id}` | Предлагаемое расширение. Цель — другая редакция, состояние — `open / resolved`, основание обязательно |

Расширения описывают будущую разметку. В обратимом профиле `rank: null`,
`repetitions: []`, `disputes: []` обязательны. Пустые списки означают отсутствие
перенесённой разметки. Ни `open`, ни `refuted` сами по себе не создают спор.
Уровень свидетельства относится к оценке основания. Статус v2 переносится дословно.

### Представление и обратное преобразование

Корень YAML содержит `format, metadata, statements, sources, order, checksum`.
В `metadata` переходят все поля документа, кроме `facts`. Список `statements`
повторяет порядок `facts`. На обоих уровнях `order` перечисляет исходные ключи.

| v2 | Место в элементе statements |
|---|---|
| `id` | `id` |
| `claim, status, external, visibility, say_en, say_ru` | `assertion`, с теми же ключами |
| `as_of, checked` | `qualifiers`, отдельно дата применимости и дата сверки |
| `origin, supersedes, derived_from, independent_sources` | `provenance`, без разрешения ссылок и пересчёта |
| `source, also` | `evidence`, локаторы заменяются ссылками на `sources` |
| `value, unit` | `measurement` |
| Прочие поля | `extensions`, включая одноимённые с новыми полями графа |

Вход требует непустых строк `entity, id, claim`, допустимых `status, external` (§ 2)
и списка `facts`. Поле `source` содержит непустую строку или `null`. При статусе
`proven` строка обязательна. В `also` допустимы `null` или список непустых строк. Отсутствие ключа, `null`,
пустой список и ноль различаются. Строку `"no"` следует заключать в кавычки
из-за неявного логического типа PyYAML. Дубли ключей, нестроковые ключи, YAML-алиасы,
слияния, несколько документов, бинарные и неконечные значения отклоняются.

Функция H — SHA-256 от UTF-8 компактного JSON с сортировкой ключей, без ASCII-экранирования.
Вложенные словари и списки обходятся рекурсивно. Скаляры представлены парами
`[имя типа Python, значение]`, значения date и datetime — в форме `isoformat()`.
Эталон — `typed` и `digest` в `tools/migrate_vnext.py`. Ключ источника —
`s-` + H(локатор), `revision` = H([entity, исходный факт]), `checksum` = H(корень
без checksum). Изменение только порядка ключей факта не меняет редакцию.
Контрольная сумма служит для сверки данных, авторство она не удостоверяет.

`reverse` проверяет сумму, разрешает ссылки, собирает поля без пересечений,
восстанавливает порядок и сверяет повторную проекцию с входным графом.
Любая непредставимая связь или потеря данных останавливает преобразование.
Гарантия — равенство данных после разбора YAML. Оформление исходника отдельно
измеряется через `byte_equal`. `check` выдаёт только метрики. `forward` и
`reverse` выдают документы в stdout. Вход только через stdin, обхода каталогов нет.

`downgrade` (`tools/migrate_vnext.py`) нужна, чтобы выдавать v2 из копии после переключения,
когда в рёбрах уже есть вердикты. Она работает как `reverse`, но игнорирует ровно `support`,
`availability`, `inferred` рёбер и `rank` утверждения. Значения этих полей проверяются по
перечислениям. Контрольная сумма проверяется по входу, повторная проекция сверяется с графом,
где эти поля сброшены к значениям проекции. Любая другая потеря или правка останавливает
преобразование. На копиях без вердиктов результат равен `reverse`. Сам `reverse` не меняется
и по-прежнему отклоняет ненулевые вердикты. В CLI `downgrade` не выведена.

### Соответствия для обмена

| Модель | Проекция | Граница |
|---|---|---|
| [schema.org Claim](https://schema.org/Claim) и [QuantitativeValue](https://schema.org/QuantitativeValue) | Редакция → `Claim`, идентификатор → `identifier`, величина → `QuantitativeValue.value / unitText` | Сырой `claim` не служит готовым публичным `text`. Нужна отдельная проверка разрешённой формулировки |
| [Wikidata / Wikibase RDF](https://www.mediawiki.org/wiki/Wikibase/Indexing/RDF_Dump_Format#Full_statements) | Редакция → `wikibase:Statement`, назначенный ранг → `wikibase:rank`, даты → квалификаторы `pq:`, ссылки → `prov:wasDerivedFrom` и `pr:` | Полное высказывание сохраняет контекст. Без согласованных свойств не назначать P-идентификаторы и ранг |
| [PROV-O](https://www.w3.org/TR/prov-o/#wasRevisionOf) | Редакция и источник → `prov:Entity`, подтверждённая переработка → `prov:wasRevisionOf`, установленная зависимость → `prov:wasDerivedFrom` | Строка `supersedes` требует разрешения. Цитирование не доказывает зависимость и первичность |

Это соответствия понятий. Конвертер создаёт локальный YAML и не выполняет экспорт RDF.

### Перенос корпуса (решение владельца)

Владелец решил перенести весь корпус фактов на эту схему поэтапно: копия → проверка
туда-обратно на всём корпусе → перенос → параллельная выдача старого формата →
проверка потребителей → переключение. Составные тезисы на этих шагах не разбиваются в копии; разбиение — отдельные файлы `brain/vnext-theses` (см. «Тезисы»):
`support` связей остаётся `unknown`.

- `brain/vnext/<entity>.yaml` — сгенерированная копия каждого публичного документа
  `brain/facts/` (`tools/vnext_corpus.py`, вызывается и из `tools/build_public.py`). Не править.
  Исключения перечислены в `rules/vnext-exclusions.yaml` с причинами. До переключения
  каноничен v2; копию никто не читает. После переключения (`canonical: vnext`) копия несёт вердикты связей из журнала. `check.py --schema` и `build_public.py --check`
  сверяют свежесть копии и равенство `downgrade(копия)` (при `canonical: v2` — `reverse(копия)`) и `emit(копия)` исходному типизированному дереву.
- Все замаскированные связи (`closed ASRP materials`) имеют один `source_id`, равный
  `s-` + H(`closed ASRP materials`). Это заглушка, а не идентичность источника,
  поэтому вердикт нельзя привязывать только к `source_id`. Ключ связи —
  утверждение, слот (`source` или `also`) и позиция.
- Поля `provenance` и `support` в `extensions` — прежние поля v2 (происхождение факта,
  оценка утверждения целиком). Они не отображаются на вердикты связей
  `evidence.*.support`.

### Параллельная выдача v2 и флаг переключения (vnext-switch)

Шаг 4 переноса. `python3 tools/vnext_corpus.py --emit [--out DIR]` собирает v2-дерево каждого публичного
документа только из `brain/vnext` (`migrate_vnext.downgrade`: вердикты рёбер и ранг игнорируются;
исключённые документы копируются как есть). Без `--out` выдача идёт во временный каталог и сравнивается
с `brain/facts`; с `--out DIR` пишется `DIR/brain/facts/*.yaml`. `brain/facts` команда не перезаписывает никогда
(`DIR` внутри `brain/facts` или выше него, а также внутри `brain/` отклоняется).

`check.py --schema` и `build_public.py --check` (через `vnext_corpus.check`) сверяют типизированное равенство
`emit(копия)` и `brain/facts`: одна ошибка на расходящийся документ.

Выдача сохраняет данные, но не форму файла: YAML-комментарии и маркеры сгенерированных блоков
(`# --- … generated below, do not edit ---`) теряются, байтово совпадает только часть файлов. Потребители,
читающие эти байты, расходятся: тесты `test_import_markers` и `import_corners.py --content` (на выдаче он
отказывает: маркера нет, а сгенерированные записи уже в файле). Поэтому результат `--emit` нельзя класть вместо
`brain/facts`. Вариант A оставляет `brain/facts` рукописным, и это его причина. Для варианта B это условие:
сначала сохранить комментарии и маркеры в копии либо перевести `import_corners.py` на копию, строка `import_corners`
в `python3 tools/vnext_harness.py --hub SLUG=PATH` должна стать «identical».

`rules/vnext-switch.yaml`: единственный ключ `canonical`, значения `v2` или `vnext`; иное значение, лишний ключ
или отсутствие файла дают ошибку проверки. Пока `canonical: v2`, поведение остальных инструментов не меняется.
Значение `vnext` включает отдельный PR переключения (шаг 6). Тогда копия и журнал рёбер каноничны для вердиктов и
полей, которых нет в v2; поля v2 по-прежнему правятся в `brain/facts` и обязаны совпадать с `emit(копия)`.

### Вердикты по рёбрам (vnext-support)

Вердикт «тезис — источник» хранится отдельно от копии: `brain/vnext-support/<entity>.yaml`,
по файлу на `brain/vnext/<entity>.yaml`. Проверяет `tools/vnext_support.py` (вызывается из
`check.py --schema`). Копию файл не меняет. Так было до переключения. После `canonical: vnext` каталог
`brain/vnext-support/` удалён, а любой файл в нём — ошибка `check.py --schema` с командой
`python3 tools/vnext_switch.py --import-sidecar FILE` (см. «Состояние после переключения»).

```yaml
format: asrp.memory/vnext-support-1   # или -2 (см. «Тезисы»)
entity: <entity>          # = имя файла = metadata.entity копии
rows:
- statement: <id утверждения в копии>
  slot: source|also
  position: 0             # 0 для source, индекс в also
  revision: <строка>      # revision утверждения в копии
  source_id: <строка>     # source_id связи (statement, slot, position)
  support: supports|partial|not_supported|unknown|not_applicable
  availability: available|unavailable|pointer_off|unknown
  inferred: true|false|null
  judged_by: <агент>:<метка>     # ^[a-z0-9][a-z0-9._-]*:[a-z0-9][a-z0-9._+-]*$ (+ для составных судей)
  judged_at: YYYY-MM-DD          # существующая дата, не в будущем
  thesis: null                   # в -1 только null; в -2 null или "<id утверждения>#t<n>"
  note: <строка до 500 символов, необязательно>
```

Ошибки: точные наборы ключей на обоих уровнях (лишний или недостающий ключ; `note` необязателен);
строка `format`; `entity` не равен имени файла или нет `brain/vnext/<entity>.yaml`; ключ
(`statement`, `slot`, `position`) не соответствует связи копии или повторяется; `source_id` не
равен `source_id` связи; значение вне перечислений; `judged_by`, `judged_at`, `thesis`, `note`;
запрещённая комбинация (ниже). Формат `-2` отличается только полем `thesis` (см. «Тезисы»). Предупреждения: `revision` не равна `revision` утверждения в копии
(перепроверить); строки не в порядке копии (утверждения, затем `source` перед `also`, затем позиция);
замаскированная связь (`closed ASRP materials`) не с `availability` `pointer_off` или `unknown`;
`pointer_off` на связи с обычным локатором `путь:строка`; `not_applicable` при `available` без `note`
«registry record, not the text».

| availability | допустимый support |
|---|---|
| `available` | любой из пяти |
| `pointer_off`, `unavailable`, `unknown` | только `unknown` или `not_applicable` |

Если `note` начинается с `pointer off`, он обязан соответствовать `^pointer off: line \d+(-\d+)?`
(ошибка иначе). Доказательство рядом с указанной строкой пишется как `available` + обычный `support`
+ `note: "pointer off: line N"`. `pointer_off` оставлен для замаскированного источника и для указателя
не на файл (нет локатора `путь:строка`). `pointer_off` + `not_applicable` (совсем другая статья) и
`unavailable` + `unknown` допустимы.

- Запись реестра вместо текста (например метаданные публикации для тезиса о содержании), если
  сам реестр не содержит атомов тезиса: `support: not_applicable`, `availability: available`,
  `note: "registry record, not the text"`. Если проверяется сам реестр, вердикт обычный.
- Тезис-правило редакции (`text_en` начинается с `RULE:`, например «цитировать X для Y»):
  `support: not_applicable`, `availability: available`, `note: "editorial rule"`. Без
  предупреждения только для такого тезиса; у прочих строк `editorial rule` не заменяет
  `registry record, not the text`.
- Все замаскированные связи имеют один `source_id`-заглушку (см. «Перенос корпуса»), поэтому
  `source_id` не идентифицирует связь: ключ — тройка `statement`, `slot`, `position`.
- Вердикты не попадают в `evidence.*.support` копии до переключения. При переключении
  `support`, `availability` и `inferred` переносятся в поля связи, `relation` и `level` не
  меняются. `judged_by` и `judged_at` становятся событиями `reviewed` (§ 11: `by`, дата),
  `note` переходит в событие. Строки с устаревшей `revision` переносятся. Сиротами на перепроверку становятся только
  строки, у которых изменился текст `claim` или локатор (см. «Журнал рёбер (vnext-edge-events)»).
  Файл-приложение после этого перестаёт быть источником: при переключении (P8) все строки перенесены инструментом
  (`vnext_switch.py --write`), каталог `brain/vnext-support/` удалён.
- «Замаскированная связь → `pointer_off`» и «`pointer_off` только для замаскированного
  источника или указателя не на файл» — предупреждения, а не запреты.
- Набор `availability` у приложения уже, чем в § 11 (там у каждой оси есть и `not_applicable`):
  это намеренно, `not_applicable` здесь выражается в `support`.
- Маркер `pointer off` ставится в начале `note`. `check.py --schema` печатает не больше 15
  предупреждений, полный список даёт `python3 tools/vnext_support.py`.

### Тезисы (vnext-theses)

Составной факт можно разбить на тезисы: `brain/vnext-theses/<entity>.yaml`, по файлу на
`brain/vnext/<entity>.yaml`. Проверяет `tools/vnext_theses.py` (из `check.py --schema`). Копию файл не меняет.

```yaml
format: asrp.memory/vnext-theses-1
entity: <entity>             # = имя файла, brain/vnext/<entity>.yaml существует
statements:
- statement: <id факта>      # есть в копии; уникален в файле; порядок копии
  revision: <строка>         # revision утверждения в копии
  theses:                    # список, не менее 2 элементов
  - id: "<id факта>#t<n>"    # n >= 1, префикс = statement, уникален, по возрастанию
    text_en: <непустая строка, до 1000 символов>
```

Ошибки: точные наборы ключей на всех уровнях; `format`, `entity`, отсутствие копии; `statement` нет в
копии или повторяется; один тезис (это не разбиение) или пустой список; `id` не вида `<statement>#t<n>`,
повтор, нарушение возрастания; `text_en` пустой, не строка или длиннее 1000 символов. Предупреждения:
дубль `text_en` внутри утверждения; `text_en` равен всему claim;
`revision` не равна `revision` утверждения в копии (перепроверить разбиение); утверждения не в порядке
копии. Пропуски в номерах допустимы: номер тезиса не используется повторно.

- Разбиение проверяют люди или агенты на покрытие: тезисы вместе выражают ровно утверждение факта,
  без добавленного содержания и без потерь. Валидатор этого не проверяет.
- Факты v2 этот этап не меняет.
- Изменение `text_en` = новый id, старый id удаляется (строки support, ссылающиеся на удалённый id,
  дают ошибку). Номера не используются повторно. Для будущего журнала: событие несёт `thesis` и
  `thesis_sha` = H(`text_en`); несовпадение делает событие сиротой.
- При переключении тезисы переходят в копию (утверждение), вердикты по тезисам становятся событиями
  журнала рёбер с `thesis` и исходной `revision`. При неизменном тексте claim разбиение и вердикты
  применяются, при изменённом становятся сиротами на перепроверку. На § 11 не влияют.

Вердикты по тезисам: формат `asrp.memory/vnext-support-2` (формат `-1` остаётся допустимым, в нём
`thesis` только `null`). В `-2` строка может иметь `thesis: "<id факта>#t<n>"`: тезис обязан быть в
`brain/vnext-theses/<entity>.yaml` для этого утверждения, префикс равен `statement` (иначе ошибка).
Ключ строки: `statement`, `slot`, `position`, `thesis`, уникален. Для одной связи
(`statement`, `slot`, `position`) допустима либо ровно одна строка с `thesis: null`, либо только строки
с непустыми `thesis`; смесь это ошибка. Связь может покрывать не все тезисы утверждения: не каждый
источник подтверждает каждый тезис, предупреждения нет. Предупреждение: `revision` утверждения в файле
тезисов не равна `revision` копии.

### Журнал рёбер (vnext-edge-events)

После переключения вердикты по рёбрам хранит `brain/vnext-edge-events.jsonl` (ADR-0014, шаги 3–6).
Это отдельный журнал: `brain/evidence-events.jsonl` не меняется, `tools/evolution.py` новый файл
не читает. Отсутствующий или пустой файл допустим, только пока в `CHECKPOINTS` нет вех. Проверяет `tools/vnext_events.py`
(вызывается из `check.py --schema`): формат, вехи, только добавление. У новой строки закреплённая строка файла должна
существовать и называть `source_id` связи (в `brain/vnext-support/` — утверждение, первая строка записи). В CI недостающий
коммит загружается из origin; в локальном клоне без него — «не проверено».

Формат — по правилам § 11: одна строка JSON на событие, `id` уникален, новые строки только в конце,
`recorded` не убывает, `date` не позже `recorded`, даты не в будущем. Сейчас допустим один тип
`reviewed`; у него те же оси, что в § 11 (`support`, `availability`, `inferred`) и тот же допуск
значений, что у приложений выше (`availability` не `available` допускает только `support` `unknown`
или `not_applicable`).

| Ключ | Значение |
|---|---|
| `id` | уникальный идентификатор строки |
| `claim` | id утверждения в копии (он же ключ § 11) |
| `event` | `reviewed` |
| `slot`, `position` | слот связи (`source` или `also`) и позиция на момент вердикта (история). Для `source` позиция 0 |
| `occurrence` | порядковый номер (с 1) вхождения этого `source_id` в слоте. По нему находят связь при replay |
| `occurrences` | сколько раз этот `source_id` встречается в слоте на момент вердикта (для `source` равно 1). Замаскированные связи делят один `source_id`, поэтому изменение числа вхождений делает событие сиротой |
| `source_id` | `source_id` связи (ключ локатора) |
| `revision` | revision утверждения, на которой вынесен вердикт. Только история, в replay не участвует |
| `claim_sha` | H(`assertion.claim`) той редакции (§ 10, функция H) |
| `support`, `availability`, `inferred` | вердикт, как в приложении |
| `by`, `date` | `judged_by` дословно (`agent:label`) и `judged_at` |
| `recorded` | когда о вердикте узнала память |
| `source`, `link` | `путь:строка` и закреплённая ссылка `blob/<sha>/путь#L<строка>` (тот же путь и строка). Путь только под `brain/vnext-support/` или `brain/vnext/`. У перенесённых строк это строка приложения на SHA слияния. У новых событий после переключения — строка оценённой связи в `brain/vnext/<entity>.yaml` на базовом SHA |
| `note` | необязательно, до 500 символов, правило `pointer off` как у приложений |
| `thesis` | `null` (вердикт по связи целиком) или `"<claim>#t<n>"` (тезис из `brain/vnext-theses`, префикс равен `claim`). Ключ есть всегда |
| `thesis_sha` | H(`text_en`) тезиса на момент вердикта. Обязателен, если `thesis` не `null`; иначе `null`. Ключ есть всегда |

Replay (`vnext_events.replay`) считает состояние по ключу связи `(утверждение, слот, позиция)`.
Событие применяется к текущей связи, если совпали: id утверждения (с учётом `rules/id-aliases.yaml`,
записи `kind: fact`), слот, `source_id`, число вхождений `occurrences` и номер вхождения `occurrence` (перестановка `also` вердикт
не сбрасывает), `claim_sha` (текст утверждения не менялся). Для события с `thesis` ещё: тезис есть в
`brain/vnext-theses` для этого утверждения (префикс `<claim>#t` заменяется на id утверждения после
алиасов) и `thesis_sha` равен H(`text_en`) сейчас. Ключ состояния: (утверждение, слот, позиция, тезис или
`null`). Среди применимых берётся последнее по
(`recorded`, порядку строк). Связь без применимого события остаётся `unknown`/`null`.
Вердикт сбрасывается только изменением текста `claim` или локатора связи. `checked`, `external`,
`say_*`, `status` и сама `revision` вердикт не сбрасывают.

Режим связи (целиком или по тезисам) задаёт последнее применимое событие (по `recorded`, затем порядку
строк). События другого вида до него — история: не сироты и не ошибки. В состоянии остаются только события
с последней смены режима. Так связь, оценённую целиком, можно позже разбить на тезисы и обратно (журнал
append-only). Связь может покрывать не все тезисы.

Событие, которое не применилось ни к одной связи (утверждение удалено, текст `claim` изменён, локатор
изменён или убран, число вхождений `source_id` в слоте другое, тезис удалён (причина «thesis removed») или
его `text_en` изменён («thesis text changed»)), — сирота: оно остаётся в журнале как история и попадает в список на перепроверку
(`python3 tools/vnext_events.py --orphans`). Тихо терять вердикт нельзя. Новая оценка — новое событие.

Журнал append-only. Обычные вердикты не требуют правки кода: `check.py --schema` проверяет, что журнал на
merge-base с `origin/main` (`git merge-base HEAD origin/main`, как история в `page_drift`/`conflicts_index`) является
байтовым префиксом журнала PR (`vnext_events.check_base`). В CI (`GITHUB_ACTIONS`) без правки workflow: одна выборка
`git fetch --depth=1 origin <первый родитель merge-ref>` (pull request; чекаут — merge-ref, рабочий журнал уже содержит строки main)
или SHA `before` из `$GITHUB_EVENT_PATH` (push; нулевой SHA пропускается) и тест префикса с `FETCH_HEAD`; неудачная
выборка в CI и непригодный `before` — ошибка («rerun the job»), нулевой `before` пропускается. Для pull request берётся первый родитель merge-ref (`git cat-file -p HEAD`), а не движущийся конец `main`. Локально сети нет: берётся merge-base с локальным `origin/main`, в сообщении
показан его SHA и подсказка `git fetch origin` (устаревшая ссылка пропустит правку более новой строки). Нет истории
git или `origin/main` — проверка пропускается с предупреждением. Список CHECKPOINTS в `tools/vnext_events.py` (пары «длина в байтах, SHA-256») остаётся
только для вех: каждый записанный префикс обязан сохранять хеш, байты после
последней пары допустимы. Веха одна: журнал на момент переключения (P8).

Тезисы по-прежнему читаются из `brain/vnext-theses` (`thesis_sha` = H(`text_en`)), в том числе после переключения (P8).

Вердикты рёбер пока не влияют на уровни, ранг и страницы `views/evolution*`.

#### Удаление утечки из журнала (процедура B)

Журнал публичный и только дописывается, поэтому утечка в нём постоянна. Профилактика: `check_visibility.py`
сканирует все поля журнала (V4, V7) до слияния. В CI V7 идёт без карты закрытых источников модуля private, поэтому
полная проверка V7 выполняется локально с модулем. Если утечка всё же попала в `main`, применяется процедура B
(принята оркестратором как стандартная):

1. В строке события заменяется только `note` на `[redacted]`. `id`, вердикт и прочие поля не меняются, порядок
   строк тоже. Вердикты в replay и копия не меняются (в состоянии replay меняется только текст заметки). Откат
   `--to-sidecars` тоже не меняется, кроме восстановленной заметки: она будет `[redacted]`.
   B покрывает только `note`. Утечка в другом поле (`by`, `id`, `claim`, `thesis`, `source`, `link`) — вне B:
   остановиться и получить решение владельца. Id факта есть также в `brain/facts`, `brain/vnext` и тезисах; его
   меняют переименованием через `rules/id-aliases.yaml` (при необходимости плюс C). Для `by` нужен расширенный B
   или C.
2. Строка вносится в `rules/vnext-redactions.yaml`: `id` события, SHA-256 прежней строки, класс утечки
   (например `email`, `amount`, `closed-path`) без самого текста, дата, PR.
3. Все вехи CHECKPOINTS в `tools/vnext_events.py`, префикс которых содержит эту строку, пересчитываются (длина и
   SHA-256): длина строки меняется.
4. Исключение получает только `vnext_events.check_base`. Отличие от базы допустимо, если строка указана в
   `rules/vnext-redactions.yaml`, SHA-256 строки базы равен указанному, и новая строка отличается от неё только
   `note` → `[redacted]`. Любая другая правка старой строки — ошибка. Пересчитанные вехи проходят без исключений.
5. Короткое ревью data_protection, CI и слияние, как у любого PR.

Процедура B чистит `main` и сайт, но не историю git: прежний blob остаётся в истории, форках и кэшах GitHub.
Удаление из истории (процедура C: переписывание истории `git filter-repo`, force-push `main`, очистка кэшей
GitHub) выполняется только по прямому «да» владельца. Оно ломает закреплённые SHA (`link` в журнале,
`conflicts_index`, ссылки evolution) и требует их пересчёта. Событие-затирка (новое событие поверх старого) — не
удаление: оно меняет вердикт, текст остаётся.

Поддержка пунктов 2 и 4 в коде (`rules/vnext-redactions.yaml` и исключение в проверках) делается при первом
случае отдельным PR. При переключении утечек не найдено (V4/V7 с модулем private, ревью #221).

### Конвертер (vnext_switch)

`python3 tools/vnext_switch.py` переводит строки приложений `brain/vnext-support/*.yaml` в события журнала выше
и обратно (шаги 3–6, подготовка к переключению). `--dry-run` (по умолчанию) ничего не пишет: считает события,
проверяет их `vnext_events.validate`, прогоняет `replay` по текущей копии и печатает числа (строк, событий,
применимых, сирот по причинам, неудачных поисков в истории, отложенных тезисных строк). `--write [ПУТЬ]` пишет JSONL;
без `ПУТИ` пишет журнал `brain/vnext-edge-events.jsonl` (переключение, шаг P8) и отказывает, если журнал уже содержит события
(append-only); любые другие пути внутри `brain/` отклоняются. `--import-sidecar ФАЙЛ` — только при `canonical: vnext`: дописывает
в журнал события позднего приложения (см. «Состояние после переключения»). `--to-sidecars ЖУРНАЛ --out КАТАЛОГ`
выгружает события обратно в строки приложений (откат).

Соответствие строка → событие: `by` = `judged_by`, `date` = `judged_at`, `recorded` = параметр `--recorded`, `source`/`link` —
строка приложения (`--link-sha` — закрепляемый SHA), `thesis` = `thesis` строки (`null` для `-1`). `occurrence` = число рёбер слота с тем же `source_id`
на позициях до `position` включительно, `occurrences` = их общее число в слоте, `claim_sha` = H(`claim`); всё это берётся
из утверждения копии **на `revision` строки**: сначала текущая копия, затем история git `brain/vnext/<e>.yaml`, затем
`brain/facts/<e>.yaml` через `migrate_vnext.forward`. Для слота `source` это (1, 1). Строка, чью редакцию найти не удалось
или чьё ребро в той редакции другое, попадает в отчёт и события не получает (значения не выдумываются). Строка с `thesis`
(формат `vnext-support-2`) даёт событие с `thesis` и `thesis_sha` = H(`text_en`); `text_en` берётся из `brain/vnext-theses/<e>.yaml` **на коммите строки**: коммит, в котором задано текущее содержимое
строки (`git blame -M` строк с полями вердикта, без `note`, самый новый коммит в топологическом порядке `rev-list`, поэтому коммиты одной секунды упорядочены; один blame на файл; правка одной `note` вердикт не переоформляет). Запись тезиса на этом коммите принимается,
если её `revision` равна `revision` строки или если утверждение копии на `revision` записи имеет тот же `claim_sha`, что на `revision`
строки (расхождение `revision` — только предупреждение валидатора). Неудачи (события нет, значение не выдумывается):
«row not committed (no blame commit)», «thesis not in theses file at verdict commit», «split made for a different claim text»,
«thesis text changed after the verdict (re-judge)» — текущий файл тезисов содержит для id другой `text_en` (или id удалён); такой
вердикт нужно вынести заново (новый коммит строки). Правка `text_en` под тем же id ДО вердикта допускается (так исправлены разбиения до
первого вердикта по тезисам; историю не переписываем): берётся текст на коммите вердикта. В отчёте: строки по ветке `claim_sha`,
строки, где текст исправлен до вердикта, и неудачи по причинам. `id` события включает номер тезиса, поэтому несколько тезисных строк одной связи различимы. Проверка «туда и обратно»:
`--to-sidecars` от результата dry-run даёт исходные строки (без неудачных); файл сущности с тезисными строками пишется в формате `-2`,
без них в `-1`: файл `-2`, где есть только строки с `thesis: null`, вернётся как `-1` (те же данные, не те же байты).

Условия записи (`--write`): обязательны явные `--recorded` и `--link-sha`; запись отклоняется, если есть неудачные поиски
или отложенные строки (событий должно быть ровно столько, сколько строк). `--link-sha` проверяется: это коммит, предок
`origin/main`, и каждый файл `brain/vnext-support/*.yaml`, `brain/vnext/*.yaml` и `brain/vnext-theses/*.yaml` в рабочем дереве равен `git show <sha>:путь` (набор файлов тот же),
иначе ссылки `link` указали бы не на ту строку. Решение: одна дата `recorded` и один SHA на весь перенос (SHA последнего
коммита main с приложениями перед переключением), а не дата и SHA слияния каждой строки; строка в этом SHA — закреплённая запись вердикта.
Приложения при откате пишутся с `width=120`, как у генератора, поэтому выгрузка совпадает с исходными файлами.

Откат: `--to-sidecars ЖУРНАЛ --out КАТАЛОГ` пишет файлы вне `brain/` (внутрь `brain/` отклоняется). Затем файлы копируют вручную
в `brain/vnext-support/` в ветке отката (`cp КАТАЛОГ/*.yaml brain/vnext-support/`), возвращают `rules/vnext-switch.yaml: canonical: v2`
и проверяют `check.py --schema`.

### Состояние после переключения

Переключение (P8) делает одна генерируемая правка, повторяемая на более свежем `main` теми же командами: `vnext_switch.py --write
--recorded ДАТА --link-sha SHA` создаёт журнал из всех строк приложений (событий ровно столько, сколько строк, неудачных поисков 0;
сироты — как в dry-run на том же `main`), в `rules/vnext-switch.yaml` стоит `canonical: vnext`, `vnext_corpus.py` материализует копию
(`support`, `availability`, `inferred` связей из replay журнала), `brain/vnext-support/` удалён. В `CHECKPOINTS` записана пара вехи
(длина и SHA-256 журнала этого переноса). `brain/facts`, `views/`, `docs/data` не меняются: `emit(копия)` и `downgrade(копия)` равны `brain/facts`.

Источник вердиктов по связям — журнал. Новый вердикт: `python3 tools/vnext_judge.py ...` (дописывает событие и пересоздаёт копию).
Копия, `rank` и поля v2 вердиктов не заменяют: поля v2 по-прежнему правят в `brain/facts`, копия пересоздаётся
(`vnext_corpus.py`, `build_public.py`). Файл-приложение больше не создают: любой файл в `brain/vnext-support/` — ошибка
`check.py --schema` («verdict sidecars are retired ... `python3 tools/vnext_switch.py --import-sidecar FILE`»). PR, подготовленный до
переключения, переносит приложение командой `vnext_switch.py --import-sidecar ФАЙЛ [--link-sha SHA] [--recorded ДАТА]` и удаляет файл.
Команда: файл должен совпадать с `brain/vnext-support/<entity>.yaml` на `--link-sha` (по умолчанию `HEAD`; ссылка события закрепляет этот
коммит), строки конвертируются теми же правилами (тезис берётся на этом коммите). Любая неудачная строка, ошибка приложения или ошибка
журнала отказывает во всём импорте, ничего не пишется. Строка, равная событию журнала (тот же ключ связи и тезис, те же `support`, `availability`, `inferred`, `by`, `date`, `note`), пропускается как дубликат (приложение целиком содержит строки, уже перенесённые при переключении). Любая другая строка принимается, только если у её связи (`claim`, слот, позиция) в журнале нет ни одного события (любого тезиса и любой даты); иначе импорт отказывает целиком, ничего не пишется, строки перечислены с подсказкой «edge already judged: use tools/vnext_judge.py». Печатаются счётчики: new, duplicate skipped, conflict. `--write` и `--import-sidecar` отказывают в неполной (shallow) копии репозитория. Занятый `id` события получает числовой суффикс. Иначе события дописываются
в конец журнала (append-only) и копия пересоздаётся. Откат: `--to-sidecars ЖУРНАЛ --out КАТАЛОГ`
выгружает файлы, байтово равные удалённым приложениям (проверено на переключении); события, добавленные после P8, выгружаются тем же вызовом.
`check_visibility.py` сканирует журнал, `brain/vnext-theses` и копию `brain/vnext/` (те же правила формы значений: идентификаторы и перечисления
пропускаются только при своей форме; суммы разрешены у утверждений с `amount_public: true`, как в `brain/facts`; запрет закрытых деревьев
проверяется по локаторам `sources`).

### Судья (vnext_judge) и материализация вердиктов

Подготовка к переключению (шаг 6). Всё за флагом `rules/vnext-switch.yaml`: при `canonical: v2` поведение
`vnext_corpus` и копия побайтово прежние, журнал не читается.

`vnext_corpus.materialize(forward_doc, replay_state)` возвращает копию графа, где у связей `support`, `availability`,
`inferred` взяты из состояния replay журнала (§ «Журнал рёбер»); связь без применимого события остаётся
`unknown`/`null`. `checksum` пересчитан по заполненному графу (правило `forward`), `revision` не меняется (H считается
по факту v2, вердикты в неё не входят). Вердикты по тезисам (`thesis` не `null`) в копию не попадают: у копии пока нет
представления тезисов (они лежат в `brain/vnext-theses`), такие события остаются только в журнале.
Копию строит replay только по событиям на связь целиком, поэтому более поздний вердикт по тезису не сбрасывает
в копии последний вердикт на связь целиком (в `vnext_events.replay` последнее событие задаёт режим связи, но копия
этого не использует). Это действует, пока тезисов нет в копии.

При `canonical: vnext` ожидаемая копия — `materialize(forward(brain/facts), replay(журнал))`. `vnext_corpus.py` (запись)
строит её из журнала и не стирает вердикты; `--check` сравнивает с ней закоммиченную копию (расхождение — «stale copy»,
в том числе когда в журнале есть вердикт, а в копии его нет) и вместо обычной проверки `reverse` (она неприменима к копии
с вердиктами: `checksum` покрывает вердикты) требует `downgrade(копия)` ≡ `brain/facts`. Проверка `emit(копия)` ≡ `brain/facts`
остаётся главной и не меняется. Журнал с ошибками формата блокирует запись и даёт ошибку проверки; в этом случае сообщается только она
(без «stale copy» по каждому документу).

`python3 tools/vnext_judge.py --entity E --statement ID --slot source|also --position N [--thesis ID#tN] --support S
--availability A --inferred true|false|null --by agent:label [--note TEXT] [--dry-run]` дописывает одно событие `reviewed`
в `brain/vnext-edge-events.jsonl`. Из текущей копии берёт `source_id`, `occurrence`, `occurrences`, `claim_sha`, `revision`
(и `thesis_sha` = H(`text_en`) для тезиса из `brain/vnext-theses`); `date` = `recorded` = сегодня; `source`/`link` —
строка оценённой связи в `brain/vnext/<entity>.yaml` на `HEAD`. Дерево может быть не чистым только по работе самой
сессии: журнал отличается от `HEAD` лишь добавленными событиями, а копия — лишь полями вердиктов связей (`support`, `availability`, `inferred`) и `checksum` (`rank` и прочее равны `HEAD`) (строки связей не
сдвигаются); поэтому несколько вердиктов можно добавить до одного коммита. Иное изменение журнала или копии — отказ. `id` = `vj.<утверждение>.<слот><позиция>.<дата>`
с суффиксом при повторе. Событие проверяется вместе с журналом (`vnext_events.validate`) до записи; потом копия
пересоздаётся (правка `CHECKPOINTS` не нужна). Пока `canonical: v2`, судья отказывает: вердикты пишут в `brain/vnext-support/`. После переключения судья — единственный путь, кроме `--import-sidecar`.

## 11. История доказательств

Каноническая история — `brain/evidence-events.jsonl`. Одна строка на событие.
Ключ `id` уникален. `claim` связывает события утверждения, `revision` идентифицирует
редакцию. Начальный импорт использует SHA источника. Ссылка `link` ведёт на
закреплённую запись с исходными локаторами. `source` содержит файл и строку,
`by` — роль, зафиксировавшую событие. `date` — дата события, `recorded` — когда
о нём узнала память. Для исходного среза documented датирован по as_of,
reviewed по checked. Это не даты публикации. Новые строки только в конце,
по неубыванию recorded. Для новой редакции добавить revised с target на старую.

| События | Вычисление |
|---|---|
| claimed, documented | Заявление E0 и документ E1. Переименование proven → documented в конвертере допускается как синоним с сохранением исходного написания. Событие из статуса не создаётся |
| data_published, preregistered | Для E2 обязательны поддержка и проверяемый анализ. Для E3 нужны подтверждение регистрации до данных, публикация данных и совпавший пересчёт. Проект OSF недостаточен |
| reproduced_by_memory, reproduction_failed | E2r и E2f характеризуют пересчёт. Расхождение сохраняется независимо от рецензирования |
| peer_reviewed, independent_replication, replication_failed | Рецензия отмечается отдельно. Только независимый повтор без нерешённого отрицательного результата даёт E4 |
| reviewed, disputed, refuted | Связь с источником получает support (supports, partial, not_supported), availability (available, unavailable, pointer_off), inferred отдельно. Неполная или смешанная опора не даёт preferred. Спор и опровержение явные |
| corrected, retracted, withdrawn, superseded | Первые два адресуют событие target, его опора исключается. Отменённая коррекция сама больше ничего не исключает: её target снова действует. Отзыв тезиса и замена редакции не стирают прошлое |
| rated, predicted, resolved | Сила доказательства и гипотезы (ADR-0019). У каждого типа свой предмет, см. ниже. Не меняют support, E-уровень, допуск и ранг |

Каждая ось допускает unknown и not_applicable. Для рода `kinds` — список из
fact, measurement, plan, hypothesis, opinion, marketing, prediction, definition.
Несколько значений дают mixed. Период valid_from…until и historical определяют
current, future, expired, historical. Замена даёт superseded. Свежесть определяется
по review_due на дату среза (fresh, due, overdue, never_checked). Без срока
после проверки — unknown, у исторической записи — not_applicable.

**Два времени (ADR-0019).** `replay(events, at, disclosure, about)`: `at` — что было известно на дату
(по `recorded`), `about` — что было верно на дату (по `valid_from`, `until`). Без `about` берётся `at`.
`about` влияет только на `life`; ранг и свежесть считаются на `at`. `recorded` — время записи события, а не факта: время записи факта хранит git.
Событие `revised` повторяет `valid_from`, `until` и `historical`, если период ещё верен. Иначе период снова
unknown, и `check.py --schema` предупреждает. Утверждение ASRP датируют события claimed и withdrawn, а не период.

**Время записи факта** вычисляет из git `tools/fact_versions.py`: строка на каждую смену `claim`, `say_*`, `status`,
`value` или `source`, от первого публичного выпуска, только для фактов, публичных сейчас, без текстов. Время — первое
слияние в `main` или `release/*` с этой редакцией, UTC. Результат в репозиторий не кладут: его прикладывают к выпуску.
`python3 tools/evolution.py --fact ID --at X --about Y` показывает, что память говорила о факте на день X и что говорит
сейчас: формулировка из git, период из журнала. Нет записи на день X — «no public record on that day», а не «неверно».
Прежнюю формулировку команда не повторяет, если факт с тех пор хоть раз был `external: no` или не был публичным.
Локальные ветки `release/*` не учитываются: только `origin/release/*` и теги `memory-*`.

**Предметы новых событий (ADR-0019).** Другие типы событий у этих предметов запрещены. Кроме обязательных
и своих полей допустимы только `external`, `kinds` и `target` (у revised, corrected, superseded). Дата события не раньше
предыдущих; отменённое событие и сама отмена не считаются.

| `claim` | События | `revision` | Свои поля |
|---|---|---|---|
| `strength.<серия>.<исход>` | rated, revised, corrected | SHA-256 определения исхода | `strength`: high, moderate, low, very_low, not_rated, not_applicable. `raters`: не меньше двух разных `{by, strength}`. При расхождении действует нижняя оценка; not_rated и not_applicable — только при согласии всех |
| `hypothesis.<карточка>.<n>` | predicted, resolved, superseded, corrected | SHA-256 предсказания вместе с критерием | predicted: `prediction_sha` — SHA-256 одного текста предсказания. resolved: `outcome` — came_true, failed, undetermined |

История начинается с rated или predicted. Новое определение исхода — сначала revised, затем rated.
Изменённое предсказание — новая гипотеза, прежняя получает superseded, пока исход не определён.
corrected отменяет только rated или resolved; после отмены исход можно записать заново.

Допуск определяется до ранга. Нужны открытая карточка и разрешение ok или caveat
как в истории, так и в текущей записи. no, embargo, legal_review и неопределённость
блокируют выдачу. Для preferred нужны явный выбор редактора на проверенной связи,
supports, доступный источник, current, fresh и отсутствие нерешённых возражений.
Устаревшие, отозванные и опровергнутые значения получают deprecated, остальные normal.
Состояние не записывается в журнал.

Документальные события проектов имеют отдельный ключ `claim` с префиксом
`project.`, тип `documented`, допуск `caveat`, список публичных карточек `projects`
и метку `milestone`. Один документальный факт может относиться к нескольким карточкам.
Дата берётся из указанной строки документа с точностью до дня. Ссылка закрепляет
SHA публичного снимка и номер строки, отражённые в `revision` и `source`.
Для `preregistration-plan` указанная дата означает срок из заявленного плана,
а для `osf-interpretation-corrected` — дату исправления трактовки записи OSF.
Оба события имеют тип `documented`. Для плана разрешены закреплённые строки
страницы семейства исследований в публичном Research Hub.
Страницы проектов показывают хронологию и ссылки на доступную историю утверждений.
Событие проекта не изменяет состояние связанного исследовательского утверждения.

Для проверки сравнить с предыдущим журналом через `python3 tools/evolution.py --base OLD.jsonl`.
Добавить пару (длина файла в байтах, SHA-256) к CHECKPOINTS, сохранив предыдущие пары.
Генератор проверяет каждую принятую часть. Для реконструкции использовать
`python3 tools/evolution.py --at YYYY-MM-DD --about YYYY-MM-DD`. CLI без текущего допуска не назначает ранг.

## 12. Выпуски и список изменений (ADR-0019 D5, D7)

Единственный список выпусков — `changelog.yaml`; номер `ГГГГ.ММ.N`. `CITATION.cff` берёт из последней записи версию и дату.

**`brain/changes/<версия>.yaml`** — список изменений публичных фактов относительно прошлого выпуска. Черновик пишет
`python3 tools/release_diff.py OLD NEW --version V`, повторный запуск сохраняет работу редактора, пока обе формулировки те же (сдвиг строки источника не в счёт).

| Класс | Кто ставит | Причина |
|---|---|---|
| refuted | скрипт: статус стал refuted | нужна |
| value_fixed, weakened, strengthened | скрипт по `value` и статусу или редактор | нужна |
| clarified | редактор: тот же смысл | по желанию |
| added, retired | скрипт; у retired — только преемник из `rules/id-aliases.yaml` | нет |

- `class: null` — класс ставит редактор (`by: editor`). Пока он пуст, версию нельзя внести в `changelog.yaml`.
- `external: no` сейчас или в прошлом выпуске: старой формулировки нет. `external: no` сейчас: нет и причины, новая — с пометкой.
- Если на одном языке показываемый текст не изменился, старой формулировки на нём нет: зачёркнутое предупреждение читается как снятое.
- `withheld: true` ставит редактор, обычно по решению роли медицинской безопасности: старая формулировка скрыта, класс и причина
  остаются; `views/corrections.md` в своих записях говорит, что она не повторяется, `evolution.py --fact` её не показывает.
  Пометка сохраняется и при новой формулировке, пока редактор её не уберёт; `--redact` заменяет её на `redacted`. Ставить до
  проверки чтением: добавленная позже меняет список, и нужна новая проверка или `--redact ID`.
- Чужая работа: блок `others` со словом retracted, not_confirmed, disputed (`sides`) или not_verified, источником и датой;
  старая формулировка не повторяется, в выдаче класс `about_others` без статуса, вместо «опровергнуто» — слово из `others`.
  При `external: no` в `others` только слово.
- Если факт позже закрыт (`external: no`) или ушёл с публичной карты, `check.py --schema` требует очистить и прежние списки:
  `python3 tools/release_diff.py --redact`. Если формулировку убрали из-за приватности, а факт остался открытым или заменён
  другим идентификатором, инструмент этого не видит: `--redact ID` вручную. Очищенная запись несёт `redacted: true`, без старой
  формулировки и причин. При обновлении черновика и в следующих списках факт остаётся очищенным. Для факта, которого нет ни в
одном списке, команду запускают после составления следующего списка.
- Ушедшие с публичной карты факты в файл не пишутся: команда печатает их для владельца.
- `scope: corrections` — срочное исправление от прошлого выпуска. `--verify V` сверяет список с git и деревом; для
  `corrections` любой другой изменённый факт — ошибка.
- Событие `corrected` журнала (§ 11) для value_fixed не используют.

Из списка строятся `docs/data/changes/<версия>.json`, лента `docs/data/feed.json` и `views/corrections.md` (EN, RU).

**`brain/eval/<версия>.yaml`** — результат проверки чтением: `version`, `candidate` (коммит), `question_set` (SHA-256),
`models` (readers, grader, second_grader), `counts` (только целые числа), `verdict` (passed, failed), `roles`. При failed
выпуск возможен только со `scope: corrections` и `exception: {approved_by: owner, reason, scope: corrections}`.
Фраза «проверка чтением не пройдена» строится из результата, поэтому PR с исключением меняет ещё три генерируемых файла:
`docs/data/feed.json`, `views/corrections.md`, `views/ru/corrections.md`. Больше ничего.

`tools/release_gate.py` (из `check.py --schema`): у каждой версии, кроме 2026.12, есть результат. В PR в `release/<версия>`
результата этой версии может ещё не быть; PR с результатом добавляет только этот файл, а `candidate` равен базовому
коммиту PR. Результат не правят: его удаляют одним PR и добавляют новый другим. Если результат есть, любая другая правка —
ошибка. В `release/*` CI сверяет список с git (`--verify`), в `main` — что кандидат существует и содержит тот же список
(допустима только очистка через `--redact`).
До отправки: `--into release/V --base КОММИТ`. Прямую отправку в ветку CI не видит, поэтому перед публикацией обязательно
`--head КОММИТ --version V`: публикуемый коммит (он должен быть извлечён, без правок)
— это кандидат плюс верный результат.

## 13. Реестр гипотез (ADR-0019 D4)

`brain/hypotheses.yaml`: ключ `<карточка>.<n>`, у каждой карточки повестки не меньше одной записи. Текст предсказания остаётся
в `tools/research_agenda.json`, исход — событие `resolved` (§ 11), а не поле.

| Поле | Содержание |
|---|---|
| `about` | world — утверждение о природе или системе; record — проверка документа или таблицы |
| `posed` | after_data или before_data. Для before_data нужен блок `registration`: `url` внешнего сервиса (не GitHub), `date` раньше `data_collection_start` |
| `criterion` | came_true, failed, undetermined, каждый `{en, ru}`; вместе покрывают любой результат |
| `resolves_when` | условие `{en, ru}`, никогда не дата |
| `prediction_sha` | H([предсказание EN, предсказание RU]) карточки |
| `studies`, `publications` | id фактов, серии, адреса графа; DOI |
| `health` | true — исход одобряет владелец |

- Событие `predicted` закрепляет запись: `revision` = H([prediction_sha, about, posed, criterion, resolves_when, registration, health]). Обе суммы печатает
  `python3 tools/hypotheses.py --sha КАРТОЧКА.N`. Правка после этого — ошибка: нужна новая запись с номером n+1, а прежняя
  получает `superseded`.
- Исход ставит роль, которая не писала гипотезу и не проводила исследование. Он не меняет статус фактов и силу доказательства.
  `by` события resolved не совпадает с `by` события predicted; при `health` нужно `approved_by: owner`.
- Доля сбывшихся считается только для `about: world` вместе с `posed: before_data`, всегда со всеми числами, в том числе заменённых; процент — с десяти
  исходов, undetermined остаётся в знаменателе. Страница — `views/hypotheses.md` (EN, RU).

## 14. Сила доказательства (ADR-0019 D2)

`features:` в `brain/evidence.yaml`, ключ `<серия>/<исход>`: форма и списки — стандарт знаний § 16.1, `claims` — id публичных
фактов об эффекте. Список `series:` не меняется. Оценка — событие `rated` (§ 11), не поле.

- Шкала: high, moderate, low, very_low, not_rated, not_applicable. Название: «оценка силы ASRP, по образцу GRADE».
- Старт high для рандомизированного исследования с контролем, иначе low. В `rated` у каждого из `raters` есть `steps`: список
  `{domain, change, reason, source}`. Вниз на 1–2 шага: risk_of_bias, inconsistency, indirectness, imprecision,
  publication_bias. Вверх: large_effect, dose_response, opposing_confounding, и только если ничего не понижено.
  Старт плюс шаги с учётом потолка должны дать `strength`. Для not_rated и not_applicable `steps` пуст.
- Потолки проверяет `python3 tools/strength.py`: без независимого повтора (E4 по журналу на одном из `claims`: отозванный,
  неудачный или не подтверждённый источником повтор не считается) — не выше moderate; авторы проверяют свою систему без контроля (в том числе not_reported) или со сломанным
  ослеплением — very_low.
- Оценка не меняет `status`, `external`, E-уровень и ранг. Факт входит только в один исход.
- Новое определение исхода: в одной партии `revised` и новая `rated`, иначе ошибка.
- `revision` для `rated` = H(`outcome`), печатает `python3 tools/strength.py --sha СЕРИЯ/ИСХОД`. Темы здоровья — ещё и роль
  медицинской безопасности.
