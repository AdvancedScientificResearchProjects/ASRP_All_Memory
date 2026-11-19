---
title: "Модель связей — как материалы линкуются"
type: moc
lang: ru
status: draft
updated: 2026-11-19
---

# Модель связей — как материалы линкуются

> ⚠️ **Исторический проектный бриф (НЕ канон).** Актуальный протокол — [`AGENTS.md`](../AGENTS.md), вход — [`index.md`](../index.md).

> Часть брифа ASRP Second Memory. Индекс: [README.md](README.md).

---

## 2c. МОДЕЛЬ СВЯЗЕЙ — как материалы линкуются между собой

### Механизм линковки (5 уровней)
1. **Entity-страницы как хабы связей** (`maps/entities/<slug>.md`) — по одной на проект/человека/патент/
   публикацию/партнёра. Всё, что касается сущности, сходится на её странице. **Генерируются из
   `asrp_kumu.json`** (147 сущностей / 256 типизированных рёбер — граф УЖЕ является машиночитаемым
   хранилищем связей; не рисовать связи заново, а импортировать).
   → **ГОТОВЫЙ SEED УЖЕ ИЗВЛЕЧЁН:** `ECOSYSTEM_GRAPH_SEED.md` (в этом же репо, рядом с брифом) — все 147
   сущностей по типам + все 256 связей в формате `from --[тип]--> to`. Это буквальный исходник для
   генерации `maps/entities/*` и `related:`-линков. Sonnet: читать его, не парсить JSON заново.
2. **Wikilinks `[[slug]]`** в теле курируемых заметок — граф для Obsidian/агента.
3. **Frontmatter-связи:** `related: ["[[…]]"]`, `source:` (провенанс), `translation_of:` (EN↔RU),
   `part_of:` (кластер).
4. **Внешние ID как стабильные foreign keys:** DOI, RG-ID, номера патентов, mention-UUID, BIN/Sunbiz —
   сводный реестр `materials/identifiers.md` (seed = П1). Ссылка по ID переживает переименования файлов.
5. **Указатели в субмодули:** стаб/entity-страница → `sources/<path>` + init-статус + размер.

**Правила:** каждая заметка → ≥1 MOC (нет сирот); связи типизированы словами графа (co-author,
scientific base for, covers, validates, feeds data to…); битые wikilinks ловит линт (§7.9).

### Карта УЖЕ НАБЛЮДАЕМЫХ связей (собрано за сессию — seed для entity-страниц)

**Хаб «Hyperbolic Field / FBHFS» (самый связанный узел экосистемы):**
патент KZ 2025/1095.1 (`denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent`) → научная база для
продуктов **DAAT Crystal** и **ASRP.fashion** (типизировано в графе) → 5 study-репо
(`BloodPlasma` ← воспроизведено Ovseannicova, «sole analyst»; `Agricultural`; `Saccharomyces`;
`DAAT_Crystal`; `Emitter_Programs`) → деки `04_Hyperbolic_Field_Platform`, `05_Blood_Plasma`,
`06_Saccharomyces` в `presentations` → hardware: `HiperbolicGenerator` (.3mf эмиттеры) + `QTDSA`
(биохрональная линия) → пресса: samaraonline24 «Пирамиды Гизы» → аутрич: **Cortical Labs**
(вход через BloodPlasma-репо) и **Stanford/Nolan** (гипотеза темпоральной десинхронизации) →
внешняя теория: 3D-time framework (World Scientific DOI в whitepaper README).

**Хаб «GFS/GMS»:** US Copyright TXu002114560 (**2018** — GFS запротоколирован за 7 лет до всего) →
патенты GFS (KZ 2025/1096.1, репо) + GMS → публикация №3 (DOI 10.33140/JIBF.03.01.03 + 3 версии) →
код `gfs-*` (вне памяти, но линкуется) → событие Theta EuroCon Berlin 09.2025 → Habr 947040 +
Medium-близнец Капустина → данные: `arcanum12thbot` «feeds dreams + biosensor» (ребро графа) →
расчёты: Kapusta.money → методы: Banchenko-Technology Set (публикации №5, №7).

**Хаб «Lucid dreaming»:** публикации №6 (Blokhin Cell + Kapustin AI Model), №7, №8 →
`lucid-dreams-course` → интервью в `asrp.media-documents` (Dorokhov, Karkotis, Raduga, Schredl…) →
зеркала на Medium @lorddenisbanchenko → mentions №1/2/5 (экономика снов, биоритмы, рынок ОС) →
ru-Wikipedia «Алгоритм Банченко» → бот-интерпретация снов → Udemy-курс → tproger-статьи Капустина.

**Хаб «Inspira-X»:** патент KZ 2025/0914.1 (репо) → публикация №1 (10.66082/asrp-2026-001, self-published)
→ `breathing-practices-course` → ребро графа «bundle component (respiratory biosensor)» → DAAT-стек.

**Хаб «UAP»:** `UAP_Reverse_Engineering_Study` → `uap-reverse-engineering-course` → дек `07_UAP` →
аутрич NSWC IHD (Cardillo) → форк `JOR_PYMC_V3_1` (вне памяти, но исторический контекст) →
статья про элемент-115 на asrp.media → Nexus 2013 (региональный контекст, НЕ упоминание).

**Хаб «Таро/эзотерика»:** `tarot-course` → приложение `TARO` → книги на Litres →
US Copyright TXu002122428 (2018) → `artifacts-course` → фрагменты в `arcanum12th-documents`.

**Люди (мульти-роли — критично для entity-страниц):**
- **Bilovodenko** — ТРОЙНАЯ роль: CRO + со-автор публикаций + патрон ($10K на /patrons);
- **Grivtsova** — партнёр (центр «Стратегия» на /collaborations) + со-автор + именной метод (публикация №4);
- **Ovseannicova** — CBE + первый автор Inspira-X + воспроизводитель BloodPlasma + личный TikTok;
- **Kapustin** — CTO + именной метод (Dream Match AI Model) + автор tproger/Habr/Medium + личный GitHub
  с копиями arcanum12th; **Banchenko** — центр всего: публикации, патенты (личный GitHub!), книги,
  АиФ-авторство, Udemy, ORCID 0000-0002-1286-2981.

**Партнёрства ↔ материалы:** OSNOVA (`osnova-contract-docs` ↔ /collaborations) · Grivtsova/Strategy
(договор? ↔ публикация №4 ↔ /collaborations) · Neiry (EEG ↔ возможно `capsule` SDK — проверить) ·
Woolf (репо `woolf` ↔ /collaborations) · Wirebee (`wirebee-memory`+`contract-docs`, но НЕ на публичной
странице — расхождение, отразить в реестре).

**Кросс-слойное правило трёх поверхностей (§5.3):** одна научная работа живёт в трёх местах
(study-репо ↔ RG/DOI ↔ статья журнала/дек) — реестр research-хаба сшивает их за счёт DOI-ключа;
той же логикой: один продукт = патент ↔ исследование ↔ курс ↔ дек ↔ страница сайта ↔ соцканал.

---
