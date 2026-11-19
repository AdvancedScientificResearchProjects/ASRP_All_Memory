---
title: "Hub-Drafts — canonical ecosystem-relations черновики"
title_ru: "Hub-Drafts — канонические черновики ecosystem-relations"
type: moc
lang: ru
status: draft
updated: 2026-11-19
---

# maps/hub-drafts/ — канонические черновики ecosystem-relations

> 📝 **Черновики relation-синтеза; целевые пути в study-репо — ещё не созданы.** Не канон: факты сверять по
> `materials/` и первоисточникам в `sources/`. Вход сюда: [index.md](../../index.md) → [maps/home.md](../home.md) →
> этот файл; также из MOC [[rnd]] и [[science]] (§ Связанные реестры и обзоры).

**Единое оформление черновиков (2026-11-19).** Каждый файл: frontmatter (`type: moc`, `status: draft`) → H1 →
баннер «черновик relation-синтеза; целевой путь в study-репо — ещё не создан» → `> **Status:**` → EN/RU-интро →
numbered relations → Survivors / Headline / Owner-action items. Там, где черновик описывает уже закрытый вопрос
как открытый, под пассажем стоит однострочный указатель `> ✅ **Resolved …**` (сам пассаж не переписывается —
это снимок на 2026-07-13).

**Закрытые после написания черновиков вопросы:**
- FBHFS KZ 2025/1095.1 exam-status («🔴 Priority 1» в agricultural / blood-plasma / saccharomyces) — ✅ resolved
  2026-07-14: «Экспертиза по существу», см. `materials/identifiers.md` caveat (h). Указатели проставлены в трёх черновиках.

**Назначение.** Здесь живут готовые к переносу в study-хабы `analysis/ecosystem-relations.md`
черновики, **сгенерированные канонической памятью** по тому же шаблону, что и 6 уже существующих
хаб-файлов (hyperbolic-platform, asrp-drift, inspira-x, gms, banchenko-dream-research,
global-forecasting-system — см. audit в `investigations/`).

**Граница (решение владельца 2026-07-13).** Эти файлы — **только в памяти**, не в хаб-репо.
Заливка в каждый study-hub = коммит в submodule-репозиторий (отдельный repo, отдельные правила),
требует явного решения владельца. 6 существующих хаб-файлов на момент аудита **untracked** в
своих submodule'ях — та же модель (working-tree-черновики).

**Метод.** map→adversarial-verify (см. `investigations/2026-07-13-uap-agricultural-ecosystem-relations.md`
+ `2026-07-13-press-knowledge-drift-bilateral.md` §D bilateral). Каждая нагрузочная цитата
перепроверена вручную против первоисточника. Шаблон идентичен хаб-файлам: билингвальный EN/RU,
numbered relations с полями Depth / What establishes / What NOT establishes / Verification note /
Investigate-later.

## Черновики (готовы к переносу)

Целевой файл `sources/research-hub/studies/<hub>/analysis/ecosystem-relations.md` ни для одного из четырёх пока не существует.

- [uap-reverse-engineering](uap-reverse-engineering-ecosystem-relations.md) — 1518 файлов, 11 треков.
  Источник-investigation: `2026-07-13-uap-agricultural-ecosystem-relations.md` §1.
- [hyperbolic-agricultural](hyperbolic-agricultural-ecosystem-relations.md) — 146 файлов, RCT v8.3.
  Источник: там же §2.
- [hyperbolic-blood-plasma](hyperbolic-blood-plasma-ecosystem-relations.md) — 554 файла.
  Источник: `2026-07-13-press-knowledge-drift-bilateral.md` §D bilateral-verify.
- [hyperbolic-saccharomyces](hyperbolic-saccharomyces-ecosystem-relations.md) — 2051 файл.
  Источник: там же §D + canon-fix (CH17, group-2-fix).

## Хабы БЕЗ черновика (пока)

- hyperbolic-daat-crystal (30 файлов, bilateral-подтверждён Inspira-X bundle — материал есть,
  черновик на следующую волну)
- hyperbolic-emitter-programs (44 файла, reclassified как аудио-терапия — низкий ROI для ecosystem-relations)
- axionetic-art (12 файлов, NEW edge ↔ UAP — материал есть, на следующую волну)
- qtdsa (1 файл, пустой stub — unverifiable)

## Процесс переноса в хаб (когда владелец разрешит)

1. Скопировать `maps/hub-drafts/<hub>-ecosystem-relations.md` → `sources/research-hub/studies/<hub>/analysis/ecosystem-relations.md`.
2. Проверить wikilinks/пути: в хабе относительные ссылки (`../<sibling>`), не `[[...]]`-синтаксис из памяти.
3. Согласовать с существующим STYLE_GUIDE/SPEC.md хаба (precedent: «hub-level synthesis, not a track»).
4. Закоммитить в submodule-репо (отдельное решение о visibility/publicness).
5. После заливки — обновить этот README + удалить черновик из `hub-drafts/` (или пометить «ported»).
