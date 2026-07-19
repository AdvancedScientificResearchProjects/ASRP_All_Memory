---
title: "Fable work-plan for asrp.memory (2026-07-19)"
title_ru: "План работ asrp.memory от Fable (2026-07-19)"
type: moc
lang: ru
status: verified
related: ["[[2026-07-19-readiness-audit]]", "[[ADR-0002-canonical-writable-layer]]", "[[ADR-0003-research-method]]", "[[2026-07-15-pii-author-dossier]]"]
updated: 2026-07-19
---

# Fable — план работ по asrp.memory (2026-07-19)

Process snapshot (map→adversarial-verify, ADR-0003), **NE канон**. Запрошен владельцем напрямую:
"Fable может сформировать план работ по asrp.memory?" — сформирован агентом `claude-fable-5` на
основе [[2026-07-19-readiness-audit]], с самостоятельной перепроверкой repo-состояния (lint,
ADR-0002, identifiers.md, investigations/README) перед выдачей плана — дрейфа с аудита не нашёл.

Приведено **дословно**, ниже — вывод агента без правок:

---

## 1. Немедленно (agent-executable, без владельца)

1. **Стейл-бухгалтерия investigations/README.md** — Arcanum Landing Engine уже канонизирован в
   `maps/clusters/education.md` (commit 06fd039), но в README стоит `📋 report`. Обновить
   статус-ярлык + строку в `log.md`. *(small)*
2. **title_ru × 34** — заполнить русские label для project/publication-сущностей (lint секция d).
   Источник богаче seed: `sources/ecosystem-map/graph/asrp_kumu.json` (`labelRu` 144/147) —
   ADR-0002 разрешает читать kumu как живой источник без миграции генерации. Перевод остатка
   тривиален (asrp-shop, gfs и т.п.). *(medium)*
3. **19 битых wikilinks** — не «чинить» выдумыванием, а конвертировать в явные `(future: …)`-пометки
   или минимальные стабы-заглушки со `status: draft`, чтобы lint был чистым и будущие фазы видны.
   *(small–medium)*
4. **Санитарный прогон** после 1–3: `scripts/lint.py` → `gen-index.py` → коммит. *(small)*

## 2. Один заход владельца → агент исполняет (батч из 4 решений)

Собрать в один approval-документ (`investigations/2026-07-19-owner-batch.md` или просто сообщением):

- **A. PII-ruling ×4** (Chirkova, G. Ovseannicova, Raud, Gonta) — dossier 07-15 рекомендует PUBLIC,
  подпись так и не поставлена → после «да» агент создаёт 4 entity-страницы + wikilinks в MOC.
- **B. BFS-ingest wording** — verified-факты (5-модульная архитектура, конкуренты
  QuickResto/PosterPOS/iiko/mcstatus.ru/treegene.kz/XBODYBUILD) из
  `investigations/2026-07-16-bfs-document-analysis.md` → `maps/clusters/commerce.md` через skill
  `ingest`. Нужен только nod на формулировку.
- **C. Zelle-email** в `arcanum12th-documents/.../content.ru.md` — redact vs keep (донат-реквизит,
  возможно намеренно публичный). После решения — правка агентом.
- **D. Un-defer Ф3** — да/нет/позже (см. §4: рекомендация «позже», но решение фиксируется сейчас,
  чтобы не висело).

## 3. Только владелец (делегировать нельзя)

- **Inspira-X + Body Food патент-материалы** (`materials/identifiers.md:151` — `⏳ pending-materials`)
  — документы в чужом патент-кабинете, физически недоступны агенту.
- **Git-history scrub** `asrp.corporate-records` (коммиты 6d59047, 2a2b665) и `arcanum12th-documents`
  (предки 677ac2e) — filter-repo/BFG + force-push: деструктивная переистория чужих реп, требует
  owner-рук и координации клонов.
- **asrp.press copyright-политика** — решение о fair-use/excerpt-подходе к полнотексту чужих новостей
  = юридический judgment call; агент лишь исполнит после.
- **grivtsova-реконфирм** (research-hub, CC-BY-4.0) — подтверждение чужого согласия, не проверяемо
  изнутри.
- **GitHub visibility flips** — необратимое публичное действие.

## 4. Навигация для людей и AI — рекомендация: НЕ ждать Ф3

Ф3 (kumu-миграция генерации) заблокирована тройно: owner-approval + upstream-PR в ecosystem-map
(так и не открыт) + CI-правка. Ждать её — значит не улучшать навигацию месяцами. **Реальный
near-term выигрыш без Ф3:**

- **«Приют для сирот»:** 26 orphans — все cross-cutting (person/legal-entity/outreach). Создать
  2–3 тонких type-MOC (`maps/people.md`, `maps/legal.md`, `maps/outreach.md`) со ссылками из
  index.md — закрывает orphan-класс lint целиком и даёт людям/агентам путь к команде и юрлицам,
  который сейчас существует только через index. *(medium, agent-executable — можно добавить в §1)*
- **Обогащение related:** точечно дочитать `asrp_kumu.json` (read-only, ADR-0002-совместимо) и
  долить недостающие рёбра в `related:` существующих entity-страниц — 80% пользы Ф3 без миграции
  генератора. *(medium)*
- Ф3 оставить как решение D в батче §2; если «да» — сначала открыть upstream-PR в ecosystem-map
  (это отдельная сессия, вне этого репо).

## 5. Секвенирование

- **Параллельные дорожки (по желанию владельца):** Дорожка I = §1 + §4 (внутри asrp.memory,
  стартует сегодня); Дорожка II = Phase-1 сиблинги (scrub-подготовка, copyright-policy драфт для
  press — агент готовит материалы решений, владелец исполняет §3).
- **Блокировки:** §2A→entity-страницы; §2B→commerce-ingest; §3 scrub→любой visibility flip
  (жёсткий блокер); Ф3→upstream-PR→CI.
- **Не блокирует ничего:** §1 целиком, orphan-MOC, related-обогащение — можно выполнять сразу и в
  любом порядке; батч §2 отдать владельцу одним сообщением уже сегодня.

**Первый конкретный шаг:** выполнить §1.1–1.4 + orphan-MOC, параллельно отправить владельцу батч
из 4 решений (§2).

---

## Метод (для повторного использования)

Схема воспроизводима под будущие такие ресёрчи (владелец планирует делать их регулярно): один
`Agent`-вызов с `model: "fable"`, контекст — предыдущий аудит/память сессии инлайном в промпте,
задача — самостоятельно перепроверить состояние репо (Bash/Read/Grep) перед выдачей плана, а не
слепо доверять входным данным. См. также [[ADR-0003-research-method]] и прецедент
[[2026-07-10-fable-review]] (первое применение Fable как independent second-opinion в этом репо).
