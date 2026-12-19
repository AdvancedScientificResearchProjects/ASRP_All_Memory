---
title: "Content corners 2026-12-09: items awaiting the owner"
title_ru: "Контент-уголки 2026-12-09: что ждёт решения владельца"
type: proposal
lang: ru
status: draft
updated: 2026-12-09
---

# Контент-уголки (школа, СМИ, пресса, карта экосистемы), 9 декабря 2026: что ждёт вашего «да»

Импорт верхнего слоя четырёх уголков стандарта 1.2 (`tools/import_corners.py --content`, ветка
`feat/import-content-corners`) взял в память фактами только нейтральные утверждения хабов, прошедшие смысловую
проверку вторым агентом (все `stated`, `external: no`). Ниже — то, что в факты не пошло, и всё, что собрано для
владельца за этот прогон. Только пути и id, без персональных данных. Пути `run/...` — рабочая папка прогона
`_wt/kc/run/` (вне репозиториев); пути `sources/...` — субмодули памяти (уголки пока на неслитых ветках
`feat/knowledge-corner`, поэтому строки разрешатся после обновления пинов).

## 1. Исправить сразу (явные ошибки)

| № | Что | Где | Предложение |
|---|---|---|---|
| 1.1 | Страница подписки asrp.science показывает ISSN другого журнала (по порталу ISSN — Nature) и шаблонный текст (lorem ipsum, «The #1 Science Journal worldwide», «51 issues», подписка с 1997). | `run/live/code-vs-live.yaml:65` (4b) | Снять страницу или заменить ISSN/текст; ISSN у ASRP Science нет. |
| 1.2 | Три разных названия журнала на одном сайте: «ASRP — Frontiers of Knowing», «ASRP Journal of Ontology & Complex Systems», «ASRP science — International weekly journal of science»; в Crossref — «ASRP Science». | `run/live/code-vs-live.yaml:58` (4a), `run/live/summary.md:22` | Выбрать одно название. |
| 1.3 | Архив выпусков asrp.science — заглушка с нумерацией томов и страниц, похожей на Nature (том 188, одинаковые выпуски под разными годами). | `run/live/code-vs-live.yaml:72` (4c) | Убрать заглушку. |
| 1.4 | Домен API GFS, указанный в коде и на asrp.tech, — регистрация истекла (парковка регистратора); `gfs.asrp.tech` и `api.gfs.asrp.tech` не резолвятся. | `run/live/code-vs-live.yaml:2` (1a), `:9` (1b), `:16` (1c) | Убрать адрес с asrp.tech или вернуть домен. |
| 1.5 | Плазма крови (каналы 19/21): EN и RU страницы исследования на asrp.tech противоположны; **исследованию соответствует EN**, RU приписывает каналу 19 значения контроля, а каналу 21 — числа канала 19 и лизис. | `run/live/asrp.tech-claims-verify.yaml:204`, `:214`, итог `:232` | Привести RU к EN. Обе версии всё равно сильнее тезиса исследования (см. 2.1). |
| 1.6 | На странице GMS описание ASRP.dance дословно повторяет описание GFS (внутреннее противоречие, подтверждено). | `run/live/asrp.tech-claims-verify.yaml:322` | Написать своё описание. |
| 1.7 | Мёртвая ссылка на собственную страницу ASRP: статья ASRP.media `you-have-match` ведёт на `asrp.tech/projects/gfs` — HTTP 404 (есть копия в веб-архиве). | `run/resolved/b4-sources-2.yaml:6868` (источник `gfs-study`) | Обновить ссылку в статье. Остальные «недоступные» ссылки на собственные публикации — стена входа (403/400), не мёртвые. |

## 2. Решить (формулировка сильнее исследования)

Подтверждённые проверяющим (≠ автор) противоречия сайта asrp.tech с каталогом исследований — 7 из 22 заявленных
(`run/live/asrp.tech-claims-verify.yaml:1-25`, вердикт `contradicts`):

| № | Формулировка сайта | Где | Что говорит каталог |
|---|---|---|---|
| 2.1 | Плазма EN: «46–58 % … reproducible signal rather than chance» | `asrp.tech-claims-verify.yaml:27` | Вывод «воспроизводимый сигнал» исследование само отвергает (числа есть, вывод нет). |
| 2.2 | Плазма RU: то же | `:43` | То же. |
| 2.3 | asrp.science EN: «The world's first peer-reviewed scientific journal» | `:123` | Журнал самоиздан, не рецензируется (START.md: правило правды). |
| 2.4 | asrp.science EN: «international peer-reviewed scientific journal» | `:131` | То же: самоиздан, не рецензируется. |
| 2.5 | asrp.science RU: «Первый в мире рецензируемый научный журнал» | `:147` | То же: самоиздан, не рецензируется. |
| 2.6 | ASRP.exchange: «world's first platform that makes it possible to exchange … states of consciousness» | `:163` | Биржа — концепция, не работающий рынок. |
| 2.7 | /services: «ASRP.science — Peer-reviewed scientific journal» | `:187` | Самоиздан. |

Ещё к решению:
- 2.8 **«Treating cancer»** (HFS на /services: «Methodology for treating cancer and other pathologies») — за этим
  нет ни одного исследования: в каталоге о раке ни слова (вердикт `site_stronger`, `:179`). Предложение: снять.
- 2.9 Остальные 12 записей `site_stronger` (preregistered, «accurate» GFS, ASRP.art «carrier of state»,
  ASRP.fashion «scientifically shown», «double-blind peer review process» и др.) — сайт сильнее вывода, но не
  опровергнут; список в `asrp.tech-claims-verify.yaml:35-200`.
- 2.10 Утверждения хабов школы и СМИ «сильнее исследования» уже в памяти фактами (`stated`, `external: no`):
  `arcanum12th-documents.kc-time-as-medicine-stronger-than-studies` and `…kc-crystal-eeg-two-works-overstated` (both dropped from the school registry at e9b5329, no longer facts),
  `media-documents.kc-algorithm-articles-stronger-than-study`, `…kc-sync-brain-rhythms-stronger-than-pilot`,
  `…kc-grivtsova-method-retold-without-limits`, `asrp-press.kc-dream-ai-model-accuracy-claimed`. Решить: править ли сами статьи.

## 3. Чувствительное (только пути и id)

### 3.1 Утверждения хабов, прошедшие проверку, но не взятые в факты (коммерция, деньги, ИС, юридическое, люди)

| Уголок | id | Где | Почему здесь |
|---|---|---|---|
| школа | `c-commercial-frame` | `sources/knowledge/arcanum12th-documents/knowledge/claims.yaml:2200` | коммерция: платные предложения, цены курсов и услуг |
| СМИ | `c-same-answer-under-two-speakers` | `sources/knowledge/media-documents/knowledge/claims.yaml:650` | люди: чьи слова — один и тот же ответ под двумя говорящими |
| СМИ | `c-states-of-consciousness-recordable-and-tradable` | `…/media-documents/knowledge/claims.yaml:789` | коммерция: состояния сознания как товар с ценой |
| СМИ | `c-asrp-art-framing-escalates-over-time` | `…/media-documents/knowledge/claims.yaml:848` | коммерция: оценка произведений по измеренному эффекту |
| СМИ | `c-banchenko-market-name-two-meanings` | `…/media-documents/knowledge/claims.yaml:934` | деньги: рынок товаров и финансирование через NFT |
| СМИ | `c-patent-mentions-unverified` | `…/media-documents/knowledge/claims.yaml:1119` | патенты: формулировки о заявках в интервью |
| пресса | `c-lucid-dream-market-exists` | `sources/press/knowledge/claims.yaml:771` | деньги: рыночная статья и рынок |
| пресса | `c-bfs-copyright-record-shared` | `sources/press/knowledge/claims.yaml:956` | ИС: запись об авторском праве |
| пресса | `c-asrp-research-retold-by-asrp-voices` | `sources/press/knowledge/claims.yaml:1340` | люди: роли и подписи названных лиц |
| пресса | `c-banchenko-titles-vary` | `sources/press/knowledge/claims.yaml:1383` | люди: как издания титулуют названное лицо |
| пресса | `c-banchenko-credited-as-author-of-interviews` | `sources/press/knowledge/claims.yaml:1550` | люди: авторство материалов |
| пресса | `c-ras-joint-experiment-announced-only` | `sources/press/knowledge/claims.yaml:1668` | юридическое: объявленное соглашение с институтом |
| пресса | `c-dream-sync-retold-stronger` | `sources/press/knowledge/claims.yaml:1019` | люди: пересказчики названы по ролям (CTO, руководитель) |
| пресса | `c-sync-caveats-only-outside-asrp` | `sources/press/knowledge/claims.yaml:1249` | люди: говорящие названы по ролям |
| пресса | `c-asrp-name-expanded-differently` | `sources/press/knowledge/claims.yaml:1512` | люди: подписи и роль названного лица |
| пресса | `c-insomnia-explainer-reused` | `sources/press/knowledge/claims.yaml:215` | люди: материал с подписью названного лица |
| пресса | `c-nft-role-drifts` | `sources/press/knowledge/claims.yaml:1716` | деньги: NFT и финансирование исследований |
| пресса | `c-cautious-investing-advice` | `sources/press/knowledge/claims.yaml:1758` | деньги: советы об инвестициях |

Что решить: какие из них можно взять фактами (`stated`, `external: no`); список маршрутизации — `ROUTE` в
`tools/import_corners.py`, повторный импорт идемпотентен.

### 3.2 Оставлено владельцу после зачистки приватности (`run/privacy-sweep.md:103-109`)
- Записи о заявках на патенты и товарные знаки (заявка — не выданный патент); источник СМИ
  `kz-patent-application-327274` (`sources/knowledge/media-documents/knowledge/sources.yaml:4773`) перечисляет
  заявителей так, как напечатано, — оставлять ли имена.
- Цены продуктов и просьбы о пожертвованиях в опубликованных статьях.
- Школа `f-adreno-black-magicians-harvest-claim`; СМИ `f-dark-hyperbolic-currency`, `f-dark-parallel-infrastructure`,
  `f-siamon-incubator-prize`.
- Публичные спикеры, собеседники и соавторы, названные в опубликованных материалах; исторические лица.
- Пресса `d-halatan-haqiqatan-min-bahth-ghyr-najih-an-estithmarat`: нефинансовые выводы оставлены, денежные и
  юридические удалены.

### 3.3 Патенты на asrp.tech (подтверждённые внутренние противоречия сайта)
- FBHFS: «Protected under Kazakhstan patent» рядом с «Substantive examination in progress» — это заявка
  (`run/live/asrp.tech-claims-verify.yaml:288`).
- /patents: «7 TOTAL PATENTS» при перечне 6 KZ-заявок и 1 авторского права (`:306`).

### 3.4 Цены курсов расходятся между сайтом, кодом и статьями
- Сайт школы: цена на странице курса и в каталоге (`run/live/summary.md:19`; `run/live/code-vs-live.yaml:51`, 3c).
- Код клиента: другая, зашитая в код сумма (`code-vs-live.yaml:51`, ссылка на файл клиента в заметке).
- Статьи школы: цены курсов и услуг (в том числе в тройских унциях золота) — утверждение хаба `c-commercial-frame` (3.1).
- Решить: какая цена верна и откуда сайт её берёт; суммы в память не записаны.

## 4. Вопросы
- СМИ (`sources/knowledge/media-documents/knowledge/hub.md:235`): кому принадлежит ответ в двух интервью
  (`c-same-answer-under-two-speakers`, см. 3.1); кто автор какого метода (`c-grivtsova-method-attribution-drifts`,
  `c-algorithm-content-drifts-across-documents`); совпадает ли автор цитируемых отчётов с собеседником интервью
  (`c-hyperbolic-fields-from-one-author`).
- Пресса (`sources/press/knowledge/hub.md:239`): опознать `banchenko-lucid-dream-market-review` и проставить
  `asrp_ref`; `pr-preprint` без `asrp_ref`; две записи OSF для исследования синхронизации (`tp-osf-study`,
  `pr-preprint`) — проверить даты; одинаковый текст о бессоннице записан как own-text/proven и study-text/stated
  (`c-insomnia-explainer-reused`); даты архива расходятся с живыми страницами для пяти материалов.
- asrp.media: на сайте 2 материала, которых нет в репозитории; школа: 3 технические статьи есть в репозитории, но не
  в публичном списке, и тестовая запись на сайте (`run/live/summary.md:5-17`) — внести или снять?
- Школа: значок «Expert Certificates» без документа сертификата за ним (`run/live/code-vs-live.yaml:44`, 3b).
- Учения школы наружу (ADR-0008, открытый вопрос 1): можно ли говорить «школа учит X» с `external: caveat`, или
  все утверждения контент-хабов остаются `external: no`? До ответа — `no`.
  **Закрыт владельцем 2026-12-19 (ADR-0008, вопрос 1):** да, с пометкой «учение школы» (`proven · E0`,
  `external: caveat`). Факты этого импорта пока `external: no`; перевод — отдельным шагом.
- Карта экосистемы: записи документов ждут проверяющего (`verification: pending`), поэтому связи с исследованиями
  из неё в память не взяты; запускать ли проход проверки.

## Что не записано в память по удержаниям (`run/hierarchy/memory-holds.md`)
Ничего из списков A, B, C. В частности: статья о кристаллах и «Время как лекарство» не противопоставлены ни фактом,
ни связью (B); прогнозная точность GFS упомянута только в рамке «по снам» (A).

## Addendum 2026-12-11 — external references cited by asrp.tech (registry check)

Checked through public registry APIs only (Crossref, DataCite, OSF, GitHub); 14 references; detail outside the repo in the run folder (`run/live/asrp.tech-links.yaml`). Not checked: patent and copyright numbers, partners, accreditations.

- Decide: two references shown as publications (own DOI prefix, items 002 and 003) are registered as type "dataset" by the publisher itself, with no issue date — not journal articles.
- Decide: a "preregistered" label for the DAAT crystal study points to a registry page that does not open (404); for the yeast study the registration is not public (401); one "protocol registered" link is an ordinary project page, not a registration.
- Confirmed: the blood-plasma study has a registration record dated 2026-01-28 (project page created 2026-01-25); three older DOIs are journal articles with matching journal and date.
- Fix: one page gives two different dates for the same filing ("registered on" vs "filed").
- Note: a journal-list label printed next to one article is not present in its registry record.

## Addendum 2026-12-19 — 28 утверждений школы, не прошедших смысловую проверку (пин 43e4686)

Реестр школы `sources/knowledge/arcanum12th-documents/knowledge/claims.yaml`: 48 утверждений, 20 `pass`, 28 `fail`
(все `record_status: open`, проверяющий `agent:sonnet:run-arcanum12th-documents-0702`, 2026-12-09). Импорт их не берёт
(факт `arcanum12th-documents.k-claims` так и говорит); 19 прошедших — факты, 1 (`c-commercial-frame`) — в 3.1.
Причина каждого `fail` — в `verification.notes` самой записи, с узкой формулировкой, которая выдержала бы проверку.
Ни одно не упало из-за сдвига строки или цитаты после правок школы, метки «учение» или неопознанного источника;
строки 19 импортированных утверждений сверены с пином — все указывают на свою запись.
- Обобщение шире участников (корпусное «нигде / все / каждый» при 2–4 документах): `c-tarot-precise-without-accuracy`,
  `c-magic-exist-repeats-chosen-two`, `c-closed-elite-markets`, `c-artifacts-necessary-not-measured`,
  `c-closed-citation-network`, `c-evidence-offered-is-own-media`, `c-production-experience-unnamed`,
  `c-telephony-series-one-model`, `c-research-register-hedges`, `c-architecture-not-model`.
- Часть формулировки не несёт ни один участник или участник ей противоречит: `c-caste-doctrine-recurs`,
  `c-system-channels-fifteenth-drift`, `c-pineal-organ-of-magic`, `c-adrenochrome-article-reused`,
  `c-breath-ph-opens-access`, `c-ans-control-stronger-than-sources`, `c-soviet-biocommunication-shared-sources`,
  `c-magic-is-science-definitions-drift`, `c-irreproducibility-shield-persists`, `c-ancient-civilisations-ahead`,
  `c-wikipedia-scaffold`, `c-real-papers-used-by-analogy`, `c-ufo-series-reads-sources-stronger`,
  `c-arecibo-reply-thread`, `c-personal-accounts-without-witness`, `c-asrp-named-only-from-2025`,
  `c-asrp-products-running-vs-planned`.
- Сужено после проверки (зачистка приватной связи 2026-12-19), нужна повторная проверка: `c-daat-crystal-sold-before-study`.

Исправлять — в уголке школы (память в уголки не пишет, ADR-0006 D1): переписать по узкой формулировке из заметки и
отдать на повторную проверку другим агентом; после `pass` они войдут при следующем импорте.
