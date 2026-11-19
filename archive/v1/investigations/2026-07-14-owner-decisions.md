---
title: "Open owner-decisions — evidence + recommendation (for ruling)"
title_ru: "Открытые owner-decisions — доказательства + рекомендация (на ruling)"
type: moc
lang: ru
status: draft
related: ["[[identifiers]]", "[[memory-policy]]", "[[2026-07-14-handoff]]", "[[2026-07-14-moneyflow-geography]]"]
updated: 2026-07-14
---

# Открытые owner-decisions — доказательства + рекомендация

> ✅ **RULED (2026-07-14/15):** оба решения приняты владельцем — см. `materials/identifiers.md` caveat (h) и `log.md`. Файл — снимок на дату.

Консолидировано для ruling владельца. Формат: факты (verified) → варианты → рекомендация по evidence.
Закрытые в эту сессию: ✅ patent-renumber (2026/000010+0347.1 = перенумерация) · ✅ Молдова (leans «адрес»).
Ниже — 2 оставшихся, которые требуют ЗНАНИЯ владельца (не разрешимы ресёрчем).

## Decision #1 — Patent-account: Inspira-X 2025/0914.1 + Body Food НЕ в кабинете — ✅ РЕШЕНО 2026-07-15

**OWNER-RULING 2026-07-15:** Inspira-X и Body Food **находятся в ДРУГИХ патентных местах/аккаунтах**
(существуют, не пробел и не отзыв) — гипотеза (А) подтверждена. Материалы владелец предоставит позже.
→ Статус `⏳ pending-materials`: канон помечает «иная локация, детали по материалам»; при получении материалов —
ingest номеров/стадий через skill `ingest`. Разблокирован patent-хвост (больше не «открытый вопрос»).
Правки: identifiers.md caveat (h), rnd.md inspira-x-patent.

**Факты (verified 2026-07-14):**
- Аутентифицированный кабинет `newcab.kazpatent.kz` (ЭЦП владельца) вернул **ровно 5 заявок**:
  1095.1 (FBHFS), 1096.1 (GFS), 1097.1 (Biophotonic), 2026/000010 (art), 2026/0347.1 (drift).
- В каноне числятся ещё 2, которых в этом кабинете **НЕТ**: **Inspira-X `2025/0914.1`** (`identifiers.md`
  Kazpatent-таблица) и **Body Food System** (связан с US Copyright TXu002116250).
- Портфель держит ТОО ПНИР (BIN ***REMOVED***) — все патенты под одним юрлицом (identifiers.md:19).

**Варианты:**
- (А) Заявки поданы под **ИНЫМ ЭЦП-аккаунтом** (другое физлицо-заявитель / другой кабинет) → нужен 2-й `sync`.
- (Б) Заявки отозваны/отклонены/слиты → их больше нет.
- (В) Ещё не занесены в этот кабинет (лаг).

**Что требуется от владельца (ресёрчем не разрешить):** подтвердить, есть ли **второй ЭЦП/аккаунт** заявителя.
Если да — повторный `./.venv/bin/kazpatent sync` под ним (действие владельца, ЭЦП) → я дочитаю non-PII.
**Рекомендация:** пока НЕ трогать канон (обе заявки остаются с пометкой «⚠️ не в кабинете (иной аккаунт?)»,
уже стоит в identifiers.md caveat h). Гипотеза (А) наиболее вероятна (портфель дробится по заявителям).

## Decision #2 — PII-author ruling — ✅ РЕШЕНО 2026-07-15

**OWNER-RULING 2026-07-15: все 6 → PUBLIC.** Досье (`investigations/2026-07-15-pii-author-dossier.md`, verified):
6 уникальных имён (не 7), все = публичные research-контрибьюторы/staff/патроны (Zmiienko, Alexandr Ovseannicov,
Olesia Chirkova, Galina Ovseannicova, Alexander Raud, Gonta V.A.) — НЕ студенты, PII-alarm был ложным.
2 уже канонические entity (zmiienko, ovsyannikov); 4 без entity (Chirkova, G.Ovseannicova, Raud, Gonta) →
approved-PUBLIC, заводятся при Ф3 kumu-migration (entity-слой генерируется, не вручную). PII-хвост закрыт.



**Факты:**
- В education-backup DB + doc-dump встречаются ~7 строк «Фамилия Имя Отчество» (education-backup-harvest,
  presentations-docdump-harvest). Вопрос: публичные авторы (→ можно в канон) или частные лица (→ НИКОГДА)?
- ⚠️ **Важное различие (verified T16):** whitepaper author-table УЖЕ делает 7 имён ПУБЛИЧНЫМИ соавторами
  (Ovseannicova, Kapustin, Bilovodenko, Savelev, Sepehri, Grivtsova, Banchenko —
  `sources/ecosystem-map/whitepaper/README.md:73-79`). Это опубликованные авторы научной работы.
- Имена из education-backup/docdump — вероятно ДРУГИЕ лица (студенты платформы / staff), НЕ соавторы публикаций.

**Рамка решения (memory-policy):** имя+город+аффилиация **опубликованного автора** = публичный библиограф.
факт (OK в канон). Имя студента/сотрудника платформы = PII (НИКОГДА). Отчество усиливает идентифицируемость →
осторожнее.

**Рекомендация (консервативный дефолт):**
- Соавторы из whitepaper (7 имён) → **public**, но их entity-страницы блокированы kumu-миграцией (Ф3),
  не education-backup. Их география/роли уже в canon caveat (g) + whitepaper — доп-ingest не требуется.
- ~7 ФИО из education-backup/docdump → **treat as private (PII) by default**, НЕ вносить в канон, пока
  владелец явно не подтвердит по каждому «публичное лицо». Честный gap > риск PII.

**Что требуется от владельца:** ruling — кто из ~7 education-backup/docdump имён является публичным лицом
(соавтор/публичный представитель), а кто частное (студент/staff). До ruling — дефолт private.

## Статус — ОБА РЕШЕНЫ 2026-07-15
- **#1 ✅ РЕШЕНО** — Inspira-X/Body Food в других патентных местах/аккаунтах (материалы pending → ingest при получении).
- **#2 ✅ РЕШЕНО** — все 6 имён = PUBLIC (публичные контрибьюторы, не студенты); 4 без entity → при Ф3.
Оба owner-decisions закрыты. Остаточные действия — не решения, а исполнение (Inspira-материалы + Ф3, оба отложены).
