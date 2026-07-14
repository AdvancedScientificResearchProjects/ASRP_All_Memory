---
title: "Banchenko biography — press harvest (verified snapshot)"
title_ru: "Биография Банченко — harvest прессы (верифицированный снимок)"
type: moc
lang: ru
status: verified
related: ["[[denis-banchenko]]", "[[2026-07-13-handoff]]", "[[ADR-0002-canonical-writable-layer]]"]
updated: 2026-07-14
---

# Banchenko biography — press harvest (verified snapshot)

**Что это.** Верифицированный снимок биографии основателя ASRP из прессы. Закрывает 🟠 gap 5
из `2026-07-13-handoff.md` («пресса упоминает SMP Robotics / Lavochkin / Energia, канон нет»).
**НЕ канон** — процессный снимок. Решение владельца (2026-07-14): канонизацию **отложить**,
зафиксировать здесь; выбор writable-дома (chronology / seed-description / bio-registry) — позже.

**Метод.** map→adversarial-verify. MAP-фаза: GLM-5.2 субагент (`glm-task`, z.ai), read-only скан
`sources/press/press-mentions/` (29 записей, RU-оригинал + EN/ES/DE-переводы). VERIFY-фаза: ручная
сверка нагрузочных цитат против первоисточника (file:line ниже помечены ✅ = проверено вручную).

## 1. Verified biography (только выжившее верификацию)

Провенанс-шорткаты: **WL** = `who-will-lead-the-neural-revolution-dmitry-panshinco-talks-about-space-and-mental-movement/`
(АиФ-Самара, профиль 2021) · **ECO** = `economy-of-dreams-how-do-our-dreams-affect-the-global-markets/`
(АиФ-Самара, 2024). Оба несут редакционный блок «Досье» → большинство карьерных фактов = **REPORTED**
(не прямая речь Банченко), кроме МАИ (**SELF-STATED**).

| Факт | Тип | corrob. | Цитата (проверено ✅) |
|---|---|---|---|
| Родился в 1980 | REPORTED | 2 | WL `article.ru.md:88` «Родился в 1980 году» ✅ · ECO `article.ru.md:121` ✅ |
| Место рождения — Казахская ССР | REPORTED | 1 | ECO `article.ru.md:121` «в 1980 году в Казахской ССР» ✅ |
| Патроним Юрьевич (тот самый «Y.») | REPORTED | 1 | ALNWM `article.ru.md:9` «Денис Юрьевич» (не проверял вручную) |
| Образование: МАИ, спец. «Летательные аппараты» | SELF-STATED | 1 | WL `article.ru.md:30` «Когда я учился в МАИ… специальности „Летательные аппараты“» ✅ |
| Образование: Таразский гос. университет | REPORTED | 1 | WL `article.ru.md:88` ✅ (single-source) |
| Инженер группы, НПО им. С.А. Лавочкина (дальний космос) | REPORTED | 3 | WL `article.ru.md:88` ✅ · ECO `article.ru.md:121` «(дальний космос)» ✅ · MOON README/meta |
| Испытатель, Байконур, РКК «Энергия» (пилотируемая космонавтика) | REPORTED | 3 | WL `article.ru.md:88` ✅ · ECO `article.ru.md:121` «(пилотируемая космонавтика)» ✅ · MOON |
| Руководил «Перспективные НИР» (СПб) — предшественник ASRP | REPORTED | 2 | WL `article.ru.md:88` ✅ · ECO `article.ru.md:121` ✅ |
| Глава Европейского представительства SMP Robotics Systems Corp | REPORTED | 1 (dual) | WL `article.ru.md:6` ✅ + `:88` ✅ |
| Профессиональный инвестор | REPORTED | 2 | ECO `article.ru.md:121` ✅ · MUST `article.ru.md:97` |
| Учёный-энтузиаст, 25+ лет изучает осознанные сновидения | REPORTED+SELF | 1 | ECO `article.ru.md:3` ✅ · WL `article.ru.md:33` (self) |
| Самофинансировал исследование ОС в России | REPORTED | 1 | SCD `article.ru.md:7` (не проверял вручную) |
| «Методика мнемонической синхронизации сновидений Банченко» | SELF-STATED | 1 | ECO `article.ru.md:109` (не проверял вручную) |

## 2. Три named-org claim'а из handoff — ✅ ВСЕ ПОДТВЕРЖДЕНЫ

Утверждение handoff **верифицировано, не фабрикация**. Все три сидят в блоке «Досье» профиля WL
(продублировано в ECO для Lavochkin/Energia):

- **SMP Robotics** ✅ — WL `article.ru.md:6` «главой Европейского представительства… SMP Robotiсs Systems Corp Денисом Банченко».
- **Lavochkin (НПО им. С.А. Лавочкина)** ✅ — WL `:88` + ECO `:121` «инженером группы в НПО им. С.А. Лавочкина (дальний космос)».
- **Energia (РКК «Энергия»)** ✅ — WL `:88` + ECO `:121` «испытателем на космодроме Байконур РКК «Энергия» (пилотируемая космонавтика)».

**Caveat:** все три — REPORTED (редакционное «Досье»), не прямая речь Банченко.

## 3. Высокоценная побочная находка — org-name lineage ASRP

Пресса устанавливает: **ASRP = «Перспективные Научно-Исследовательские Разработки» / Advanced
Scientific Research Projects**, с компанией-предшественником в Санкт-Петербурге.
ECO `article.ru.md:3` ✅ «международной независимой научно-исследовательской группы „Перспективные
Научно-Исследовательские Разработки" (Advanced Scientific Resеаrch Projects)». Канон это не фиксирует —
кандидат на обогащение (identifiers / legal-entity lineage), при канонизации.

## 4. Caveats и ловушки (флаги GLM, подтверждены)

- **REPORTED vs SELF-STATED:** карьерная история — редакционное «Досье» (REPORTED); лично подтверждён
  только МАИ. Трактовать соответствующе при канонизации.
- **Single-source факты:** Таразский ун-т, место рождения (Казахская ССР), патроним, «психокинетик»,
  самофинансирование, именованный метод — по 1 источнику.
- **Misattribution guard (важно):** ECO называет **Mykhailo Kapustin** «наш технический директор»
  (`:109`), + Kapustin — автор ряда статей (`4-future-technologies/article.ru.md:13` и др.). Также
  упомянуты Ilya Blokhin, Patrizio Tressoldi — **коллеги, не Банченко**. Не смешивать в биографию.
- **Slug-аномалия:** папка WL содержит `…-dmitry-panshinco-…`, но статья однозначно о Банченко.
  «Dmitry Panshinco» необъяснён (алиас/артефакт слага). Не канонизировать без прояснения.
- **Возможный внешний ID:** `linkedin.com/in/denisbanchenko` в photo-credits WL — GLM НЕ извлёк как
  bio-факт (оставлен куратору). Профессиональный профиль, не PII.

## 5. PII-граница

Соблюдена: домашний адрес / личный телефон / email / семья — не встречены/не извлечены.
Публичная профессиональная биография публичной фигуры (Founder & CEO) — в рамках policy.

## 6. Мета GLM-прогона

Субагент `b1aodqb8g` (GLM-5.2). Дисциплина отчёта высокая: labels REPORTED/SELF-STATED,
corroboration counts, честные single-source флаги, misattribution guard. **Sandbox заблокировал
запись на диск** (Write-tool + Bash-redirection) — GLM отдал полный отчёт inline в result-JSON,
данные не потеряны. Канон субагентом не тронут, git не запускался.

## 7. Placement (отложено — решение владельца 2026-07-14)

Канонизацию отложить. `maps/entities/denis-banchenko.md` — автогенерируется из
`ECOSYSTEM_GRAPH_SEED.md` (ручные правки затираются, см. ADR-0002), поэтому bio НЕ писать туда напрямую.
Открытые варианты дома при будущей канонизации:
(A) карьерный таймлайн → `materials/chronology.md` + короткая bio-строка → seed `description`
(переживает regen); (B) новый `materials/`-реестр биографий; (C) остаётся только этот снимок.
