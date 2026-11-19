---
title: "DOI/research anomaly resolution — web verification (verified snapshot)"
title_ru: "Разрешение DOI-аномалий — веб-верификация (верифицированный снимок)"
type: moc
lang: ru
status: verified
related: ["[[2026-07-14-education-backup-harvest]]", "[[identifiers]]", "[[ADR-0002-canonical-writable-layer]]"]
updated: 2026-07-14
---

# DOI/research anomaly resolution — web verification

**Что это.** Веб-верификация научных DOI, вскрытых education-backup harvest'ом ([[2026-07-14-education-backup-harvest]]).
MAP+VERIFY выполнил Sonnet-субагент (web: Crossref/DataCite/OSF/doi.org), нагрузочные claim'ы
перепроверены мной вручную через WebFetch. **НЕ канон.**

## 1. Все 7 различных DB-DOI резолвятся (не фабрикация)
5 через Crossref, 2 через DataCite/OSF. Ключевой вывод: аномалии = DB-side порча полей + дублирование
OSF-регистраций, а НЕ выдуманные DOI.

| DOI | Резолв | Издатель/журнал |
|---|---|---|
| 10.15761/JBN.1000134 | Crossref ✅ | OAText — Brain and Nerves (2022) |
| 10.55186/2413046X_2023_8_8_414 | Crossref ✅ | Moscow Economic Journal (2023) |
| 10.58372/2835-6276.1206 | Crossref ✅ | AJMCRR (2024) |
| 10.17605/OSF.IO/JGUBD | DataCite ✅ | OSF Registrations (2024) — та же работа Grivtsova, что #3 |
| 10.33140/IIMJ.02.01.06 | Crossref ✅ | Opast — Intl Internal Medicine J (2024) |
| 10.33425/2690-8077.1119 | Crossref ✅ | SciVision — Japan J of Research (2024) |
| 10.17605/OSF.IO/BKFHX | DataCite ✅ (findable, перепроверено мной) | OSF Registrations (2023) — Dream-Sync |

## 2. OSF-префиксы: НЕ «drift», а две продуктовые линии (исправляет прежнюю трактовку)
`10.31219/osf.io/<guid>` = **препринты**; `10.17605/OSF.IO/<GUID>` = **регистрации**. Один объект =
один guid; разные guid = разные объекты. Доказательство (OSF API `preprints/mgpxn`): `preprint_doi`=
`10.31219/osf.io/mgpxn`, а author-attached `doi`=`10.17605/OSF.IO/BKFHX` — препринт mgpxn и регистрация
bkfhx = разные, но взаимосвязанные OSF-записи одного исследования. → Прежняя гипотеза «миграции
префиксов» (моя + GLM) **неверна**; правка внесена в education-backup snapshot §2.2.

## 3. Аномалии разрешены
- **Запись #8 = data-entry error:** её DOI `BKFHX` принадлежит #7 (Dream-Sync), url `em9sf` — записи #6
  (Forecasting). Работы «Extended Banchenko-Market» не существует ни по одному live DOI/url.
- **Дубли title #3≈#4, #5≈#7 = пары preprint/published** одной работы в двух площадках (не ошибка).
- **Побочно:** OSF содержит дубль-регистрации одних работ под двумя guid (Dream-Sync: bkfhx + j5ps7;
  Banchenko-Market: a26jp + zc23w) — дублирование в самом OSF-корпусе.

## 4. 🔴 Дефект writable-канона (перепроверено мной вручную)
**`10.31219/osf.io/trbq5` в `materials/identifiers.md` — МЁРТВЫЙ DOI.** Я независимо подтвердил 404
и на `doi.org/10.31219/osf.io/trbq5`, и на `api.datacite.org/dois/10.31219/osf.io/trbq5`. Это запись
Grivtsova. Живые эквиваленты: AJMCRR `10.58372/2835-6276.1206` (published) + OSF `10.17605/OSF.IO/JGUBD`
(registration). **Кандидат на исправление identifiers.md** (решение владельца).
Контроль дискриминации: `10.17605/OSF.IO/bkfhx` я проверил тем же методом → **findable** с точным
title'ом — значит метод различает живое/мёртвое, а не выдаёт 404 на всё.

## 5. Легитимность издателей (флаги, НЕ вердикты — держать хеджированно)
Opast (#5) и SciVision (#6) — на community-зеркалах списка Билла (beallslist.net), признаки predatory
(fake-метрики, спам-solicitation). AJMCRR/oatext — ниже уверенность, не подтверждено авторитетно.
**Caveat:** список Билла не поддерживается с 2017 → «в списке» = историческая озабоченность, не текущий
авторитетный вердикт. Moscow Economic Journal (#2) — российский ВАК-OA, иной контекст, не оценивался.

## 6. Кандидаты канонизации
- (A) 🔴 **identifiers.md:** починить мёртвый `trbq5` (Grivtsova) → JGUBD + AJMCRR.
- (B) Добавить недостающие живые ключи: JGUBD, IIMJ `10.33140/IIMJ.02.01.06`, OSF.IO/BKFHX + отметить
  #8 как data-entry error (не заводить как отдельную работу).
- (C) Пометить пары preprint/published явно (31219=preprint / 17605=registration) во избежание
  повторной путаницы «дублей».
