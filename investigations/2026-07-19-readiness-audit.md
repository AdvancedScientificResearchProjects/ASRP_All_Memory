---
title: "Readiness audit — canon health, backlog status, Phase-1 sibling repos (2026-07-19)"
title_ru: "Аудит готовности — здоровье канона, статус backlog, Phase-1 сиблинги (2026-07-19)"
type: moc
lang: ru
status: verified
related: ["[[identifiers]]", "[[ADR-0002-canonical-writable-layer]]", "[[ADR-0003-research-method]]", "[[2026-07-15-pii-author-dossier]]", "[[2026-07-16-bfs-document-analysis]]", "[[2026-07-16-arcanum-landing-engine]]", "[[2026-07-10-fable-review]]", "[[README]]"]
updated: 2026-07-19
---

# Readiness audit — 2026-07-19

Process snapshot (map→adversarial-verify, ADR-0003), **NE канон**. Прогнан через `Workflow`
(3 параллельных Sonnet-аудитора + 1 Fable-синтез) в ответ на запрос владельца: "привести
asrp.memory в порядок" + параллельно продвигать Phase-1 (стандартизация сиблинг-репо перед
возможным паблик-шагом; сам `asrp.memory` в паблик не идёт никогда — решение зафиксировано,
решение из сессии 2026-07-17, вне этого файла).

## Метод

Три read-only агента-аудитора запущены параллельно, каждый — своя доменная проверка текущего
состояния (не памяти сессий — фактического repo/gh state); затем один Fable-агент (`claude-fable-5`)
дал independent adversarial second-opinion поверх всех трёх, по прецеденту
[[2026-07-10-fable-review]]. Схема воспроизводима — см. [[ADR-0003-research-method]] инвариант 1
(verifier ≠ harvester).

## 1. Canon health (agent: canon-health, Sonnet 5)

**Вывод: канон УЛУЧШИЛСЯ с 2026-07-15, не деградировал.**

- `lint.py`: битые wikilinks 27→**19** (все — стабы будущих фаз вне 147-entity seed-графа: курсы,
  glossary-концепты, press/study-стабы), сироты 31→**26** (все — cross-cutting person/legal-entity/
  outreach без единого кластера, ожидаемый класс).
- Без изменений: 2 патента без внешнего ID (`banchenko-technology-patent`, `gms-patent`), 34 сущности
  без `title_ru`.
- `verify-freshness.py`: 27 авто-проверяемых ID, 0 новых мёртвых (только известный `osf.io/trbq5` +
  1 Companies House ID, неавтоматизируемый по природе).
- `coverage-manifest.py`: 22/22 субмодуля checked out, 2313 файлов; `courses-hub`/`partnerships-hub`
  намеренно тёмные (lazy-load дизайн, не дефект).

## 2. Backlog status (agent: backlog-status, Sonnet 5)

Проверены 5 известных open-пунктов против текущего состояния файлов (не памяти):

| Пункт | Статус | Файл |
|---|---|---|
| Inspira-X + Body Food патент-материалы | 🔴 всё ещё open — owner должен предоставить | `materials/identifiers.md:44,50,149` |
| Ф3 kumu-migration | 🔴 всё ещё deferred, нет следов upstream-PR | `decisions/ADR-0002-canonical-writable-layer.md:63` |
| PII-ruling ×4 имени | 🔴 рекомендация дана, но НЕ подтверждена владельцем | `2026-07-15-pii-author-dossier.md` |
| BFS→commerce.md ingest | 🔴 верифицированные факты так и не занесены в канон | `maps/clusters/commerce.md` |
| Arcanum Landing Engine README-статус | 🟡 stale — канонизация УЖЕ произошла в `education.md:27-30`, README не обновлён | `investigations/README.md:21` |

## 3. Phase-1 sibling repos (agent: phase1-repos, Sonnet 5, gh CLI read-only)

5 репо (`asrp.press`, `asrp.media-documents`, `arcanum12th-documents`, `asrp.corporate-records`,
`asrp.research-hub`) — все PR смержены, все репо всё ещё PRIVATE.

- 🔴 **Git-history scrub НЕ выполнен** на 2 из 3 флагованных: `asrp.corporate-records` (home-cities
  "Playa del Carmen"/"Chisinau" достижимы в коммитах `6d59047`, `2a2b665`) и `arcanum12th-documents`
  (data/raw CMS-экспорт достижим в предках `677ac2e`). Жёсткий блокер для паблика — filter-repo/BFG
  не запускался.
- 🟢 `asrp.research-hub` grivtsova-отчёт — переклассифицирован, НЕ блокер (CC-BY-4.0, consenting
  co-author, восстановлен намеренно коммитом `38ecbf9`). Owner-awareness only.
- 🔴 Zelle donation email всё ещё живой в `arcanum12th-documents/.../content.ru.md` — не тронут.
- 🔴 `asrp.press` copyright-риск (полнотекст чужих новостей) — 0 issues заведено, политика не решена.
- 🟢 `asrp.research-hub` 7-public/7-private маркировка — верна, сверено с живым GitHub visibility.

## 4. Fable second-opinion synthesis (агент: fable-synthesis, `claude-fable-5`)

Независимая проверка (перезапуск `lint.py`, re-grep `commerce.md`, re-check PII-dossier/identifiers.md)
подтвердила все три аудита без противоречий; 2 мелкие поправки (Zelle-email локация файла устарела
из-за flatten-коммита; BFS-пункт помечен `owner_only:false` в исходнике, но решение о канонизации
фактически требует owner — разложено на «решение» vs «правка»).

**Итоговый пунч-лист (полный текст в журнале workflow):**

- **Могу сам сейчас:** починить stale README-статус Arcanum; подготовить BFS→commerce.md canon-patch
  через skill `ingest` (нужен только owner sign-off на формулировку); добить `title_ru`×34; залогировать
  этот second-opinion (этот файл).
- **Владелец должен решить/сделать:** git-history rewrites ×2 репо (деструктивно, необратимо);
  Zelle-email redact-vs-keep; `asrp.press` copyright-политика; PII-ruling sign-off ×4 имени;
  Inspira-X/Body Food материалы; Ф3 un-defer; grivtsova-реконфирм; visibility flips (только после
  history-scrub).

Порядок публикации сиблинг-репо не менялся: Drift→Banchenko→GFS→Hyperbolic→Inspira-X→GMS.

## Ingest-статус

Не канонизировано автоматически — это process-снимок. Agent-executable пункты выше ждут исполнения
(см. [[2026-07-19-fable-workplan]] за секвенированием); owner-only пункты не изменились по существу
с прошлых сессий, просто переподтверждены живьём.
