---
name: ingest
description: Cheap-ingest write-path for asrp.memory canon (M1). Use when a VERIFIED finding needs to enter canon — turn it into a batch-approvable canon-ready patch (finding-record → correct materials/ registry + log.md line), enforcing ADR-0002 "one writable home per fact". Trigger on "заингести/ingest this finding", "add fact X to canon", "apply verified finding", or after adversarial-verify when canonizing. NOT for narrative (maps/clusters), NOT for entity pages (generated), NOT for PII.
---

# ingest — дешёвый write-path в канон asrp.memory (M1)

Реализует ADR-0002 Phase 2 «дешёвый ingest». Дизайн-обоснование:
`investigations/2026-07-14-m1-cheap-ingest-design.md`. Принцип: **агент готовит canon-ready patch,
владелец аппрувит пачкой** — не пишет прозу. Skill автоматизирует МЕХАНИКУ (найти дом, IN_CANON?,
собрать diff, log-строку); НИКОГДА — классификацию истины и решение коллизий (это owner-judgment).

## Предусловия
1. Находка **уже adversarial-verified** (verifier ≠ harvester; нагрузочное воспроизведено лично). Skill НЕ верифицирует.
2. Не PII студентов/контрагентов, не секреты (АБСОЛЮТНАЯ граница — `memory-policy.md` / `AGENTS.md`).

## Шаг 1 — собрать finding-record (закрытые enum)
Для каждой находки:

| Поле | Словарь / формат |
|---|---|
| `id_type` | doi·rg·patent·kz_patent·pct·us_copyright·uuid·bin·registry_url·orcid·ror·claim |
| `id_value` | нормализованный (`2026/000010`, `10.66082/…`, `0009-0004-…`) |
| `entity_label` | RU+EN если уместно |
| `provenance` | **file:line + цитата <15 слов** — БЕЗ этого находка отбрасывается |
| `verify_state` | seeded·verified·corroborated·stale·dead·unverifiable-offline |
| `verify_method` | auto-api·cache·interactive-only·manual |
| `last_verified` | YYYY-MM-DD \| null |
| `sensitivity` | public·internal (internal требует M3-политику + owner) |

## Шаг 2 — определить дом (детерминированно)
**2а. Класс истины:**
- `verified/corroborated` И согласован с внешним реестром → **факт** → см. 2б.
- `seeded/unbacked/divergent/dead` (self-claim ASRP, не проверяем/расходится) → **`claims-ledger.md`**.
- нарратив/связка → **НЕ ingest сюда** → `maps/clusters/*` (это другой процесс).

**2б. Subtype факта по id_type:**
| id_type / характер | Реестр |
|---|---|
| doi·kz_patent·pct·us_copyright·bin·orcid·ror·registry_url | `materials/identifiers.md` (канон-дом внешних ID) |
| датированное событие | `materials/chronology.md` |
| термин/концепт | `materials/glossary.md` |
| медиа-канал | `materials/channels.md` |
| партнёрство/клиент | `materials/partnerships-registry.md` |

## Шаг 3 — IN_CANON? pre-check (ОБЯЗАТЕЛЬНО, до генерации патча)
```
grep -n "<id_value>" materials/*.md          # уже где-то есть?
python3 scripts/lint.py | sed -n '/(f) ADVISORY/,/====/p'   # кросс-реестровые fact-key
```
- `no` (нет нигде) → `action=insert-row`.
- `yes` (уже как primary-key в целевом реестре) → `action=skip-dup`, НЕ дублировать.
- `partial` (есть в caveat/другом типе истины) → **`action=block-ambiguous`**: НЕ вставлять,
  вынести owner-question (NEW vs divergent/renumber?). Пример: `2026/000010` был в identifiers-caveat
  + claims-ledger → оказался ПЕРЕНУМЕРАЦИЕЙ, не новым (owner-ruling 2026-07-14). Дубль-дом = болезнь ADR-0002.

## Шаг 4 — сгенерировать canon-ready patch (владелец сканит за секунды)
```
═══ PATCH <batch-id> · N findings · <date> ═══
ACTION SUMMARY:  | # | id_value | home | IN_CANON? | action | risk |
FINDING i — <id>: provenance <file:line+цитата> · verify_state · verify_method · sensitivity
  PROPOSED (literal row, ровно как вставится, + anchor «## <секция>»):
    | <col1> | <col2> | <col3> |
  [или ⛔ block-ambiguous + OWNER QUESTION]
LOG LINE (на apply): - **<date> (N) — INGEST: [ingest] <кратко>.** <prov>. verify_state=… sensitivity=…
═══
```
Anchor — семантический (заголовок секции), НЕ номер строки (номера плывут).

## Шаг 5 — ритуал применения (после owner-approve)
1. Владелец аппрувит ACTION SUMMARY (4 колонки: IN_CANON?/home/verify_state/risk).
2. Вставить literal-строку(и) в целевой реестр под anchor.
3. Дописать log.md-строку (сверху, append-only).
4. `python3 scripts/lint.py` — 0 новых ошибок; секция (f) — 0 ⚠️ review.
5. Обновить `investigations/README` ingest-статус (циркуляционный инвариант).

## Границы — где skill НЕ авто-применяет (owner-judgment)
IN_CANON?=partial/collision · размытая граница claim/факт · PII/секреты (АБСОЛЮТ) ·
sensitivity=internal без M3 · entity-страницы (derived, генерируются) · promote claim→факт (нужен third-party) ·
verify_method=interactive-only · дивергенция сайт↔кабинет (liability). При любом из них: `block-ambiguous` + вопрос владельцу.

## Свежесть (M2 handoff)
`last_verified` ставит ingest при записи. `scripts/verify-freshness.py` (M2) — read-only, только репортит
dead/stale; на смерть → человек пишет update-patch (тот же формат, verify_state:dead) через этот же ритуал.
