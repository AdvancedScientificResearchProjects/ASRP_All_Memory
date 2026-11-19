---
title: "Identifiers Registry"
title_ru: "Реестр идентификаторов"
type: moc
lang: en
source: "sources/legal/corporate/README.md"
status: verified
updated: 2026-11-19
---

# materials/identifiers.md — сводный реестр внешних ID

- **Что здесь:** все внешние идентификаторы холдинга — юрлица, лицензии, ORCID, US Copyright, Kazpatent/PCT, DOI публикаций — и caveat-флаги к ним.
- **Ключ:** внешний ID (Sunbiz / BIN / Companies House · рег. номер US Copyright · номер заявки Kazpatent / PCT · DOI · ORCID · ROR).
- **Первичный источник:** `sources/legal/corporate/README.md` (юрлица, копирайты, лицензии, ROR) · `sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md` (статусы заявок) · `sources/research-hub/README.md` (DOI публикаций).
- **Связанные реестры:** [chronology.md](chronology.md) (даты) · [claims-ledger.md](claims-ledger.md) (заявления ≠ факты) · [glossary.md](glossary.md) (термины) · [aliases.md](aliases.md) (написания имён) · [partnerships-registry.md](partnerships-registry.md) · [channels.md](channels.md).

Стабильные foreign keys памяти. Ссылка по ID переживает переименования файлов. Seed = П1 `docs/10-appendices.md`.
Ключуй entity-страницы и реестры по этим ID, не по внутренним README (они сами ошибаются).

## Юридические лица
| Entity | ID | Юрисдикция | Примечание |
|---|---|---|---|
| ASRP LLC [[asrp-llc-florida]] | Sunbiz **L17000209665** · FEI/EIN **82-3065295** | Florida, USA | filed 2017-10-10; **reinstated 2025-06-10** (после админ-растворения, ACTIVE); операц./коммерческая; держит **1 из 4** US Copyright (VAu001586295; остальные 3 — на Banchenko лично, caveat b); **authorized members (Sunbiz) — ровно 3:** Banchenko (Playa del Carmen MX), Kapustin (Berlin), Ovseannicova (Chișinău) — «co-founder»/«officer» у других людей в графе = титул, НЕ реестровое членство; агент сменён 06.2025; **Principal/Mailing/Registered-Agent address (LIVE-verify 2026-07-23, changed 2026-02-28):** 7901 4th St N Ste 300, St. Petersburg, FL 33702, USA (⚠️ registered-agent address «Registered Agents Inc», не операционный офис) |
| ASRP ТОО ПНИР [[asrp-too-pnir-kazakhstan]] | BIN *****REMOVED***** | Kazakhstan (Baikonur) | рег. 2024-01-27; ДЕРЖИТ весь патентный портфель: **7 KZ-заявок + 1 PCT** (⚠️ ранее значилось «8 патентов» — двойной счёт: biophotonic уже в 6 Kazpatent, ASRP.art = Axionetic с PCT; canon-fix 2026-07-13) |
| ASRP UK entity (ADVANCED SCIENTIFIC RESEARCH PROJECTS LTD) [[asrp-uk-entity]] | Companies House **11022831** | United Kingdom | ⚠️ **DISSOLVED 2019-03-26** (incorporated 2017-10-19); reinstatement опровергнут — НЕ действующее юрлицо, см. caveat (a) |

## Реестровые/лицензионные
- **ROR:** `03v7hjb52` (профиль организации)
- **Медиа-лицензия KZ:** `KZ20VPY00087939` (выдана 2024-02-21)
- **Trademark (логотип ASRP):** KZ №**94456** (RGP «Национальный институт интеллектуальной собственности»/NIIP, Минюст РК, 30.09.2024) — товарный знак ЛОГОТИПА, НЕ продукта (verify media-documents/asrpart 2026-07-14)
- **Crossref DOI-префикс:** `10.66082` (registrant: Advanced Scientific Research Projects LLC — ASRP как собственный издатель)
- **Грант-заявка:** NCI SBIR `75N91025R00005` [[nci-sbir-fy26]] (см. `chronology.md`, отменена 10.2025)
- **ORCID (Banchenko [[denis-banchenko]]):** `0000-0002-1286-2981`
- **ORCID (Kapustin [[mykhailo-kapustin]], CTO):** `0009-0004-6680-7349` (name-on-record «Mykhailo Kapustin» ✅ verify pub.orcid.org 2026-07-14; публичной аффилиации нет)
- **ORCID (Gromyko [[aleksandr-gromyko]]):** `0009-0004-1664-5927` (name-on-record «Aleksandr Gromyko» ✅ verify 2026-07-14; ⚠️ контакт-email на записи `gromyko.s.n@…` инициалы S.N. — sanity-check против нужного лица; аффилиации нет)

## US Copyright (4 регистрации — LIVE-верифицировано 2026-07-14 через `api.publicrecords.copyright.gov/.../pdf?copyright_number=`, сертификат-PDF; ранее SPA не рендерился)
| Рег. номер | Произведение | Дата | Claimant |
|---|---|---|---|
| **TXu002114560** | Global **Foresight** System (GFS) [[gfs]] — ⚠️ офиц. title «Foresight», не «Forecasting» | 2018-08-27 | Banchenko (Baikonur) ⚠️(b) |
| **TXu002116250** | Body Food System (BFS) [[body-food-system]] | 2018-09-08 | Banchenko ⚠️(b) |
| **TXu002122428** | «The short divination tarot **couse** for beginners» (офиц. опечатка «couse») | 2018-10-23 | Banchenko ⚠️(b) |
| **VAu001586295** | картина «Bearer of Souls» (work-for-hire; проект [[asrp-art]]) | рег. 2026-01-04, decision 2026-05-05 | **ASRP LLC** — адрес **Кишинёв, Молдова** ⚠️(g) |

## Kazpatent / PCT (номера ниже — из 7 репо `denisbanchenko` ⚠️(b); **статус LIVE-верифицирован 2026-07-14** через аутентифицированный кабинет `newcab.kazpatent.kz`, см. `sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md` ⚠️(h))
| Патент | Продукт | Репо |
|---|---|---|
| KZ **2025/1095.1** [[fbhfs-patent]] | FBHFS (база DAAT Crystal + fashion + plasma) · **кабинет: Экспертиза по существу** ✅ | `Kazpatent_Fractal_Biomedical_System_Patent` |
| KZ **2025/0914.1** (№ 399693) [[inspira-x-patent]] | Inspira-X respiratory analysis · ⚠️ **НЕ в кабинете** (иной аккаунт?) | `Kazpatent_Inspira-X_Respiratory_Analysis_Patent` |
| KZ **2025/1096.1** [[gfs-patent]] | GFS (Global Forecasting System) · **кабинет: Экспертиза по существу** ✅ · предшественник: KZ 329742 (`2024/1018.1`), отозван 2025-04-01 — см. [claims-ledger.md](claims-ledger.md) C13 | `Kazpatent_Global_Forecasting_System_Patent` |
| KZ **2025/1097.1** [[biophotonic-patent]] | Biophotonic Neurodiagnostic System · **кабинет: Экспертиза по существу** ✅ | `Kazpatent_Biophotonic_Neurodiagnostic_System_Patent` |
| KZ **2025/0592.1** + **PCT 412362** [[axionetic-patent]] | Axionetic Sensing Reactions Platform in Art · ⚠️ **кабинет: заявка = 2026/000010** (Регистрация) — номер разошёлся ⚠️(h) | `Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent` |
| (priority-claim №327274 от 18.11.2024) | = эволюция в KZ 2025/0592.1 (см. harvest media-documents 2026-07-13) | — |
| KZ **413554** [[drift-patent]] | ASRP.drift (deep resonant sync) · ⚠️ **кабинет: заявка = 2026/0347.1** (Формальная экспертиза) — номер разошёлся ⚠️(h) | `Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent` |
| KZ-заявка (Body Food) [[body-food-patent]] | связан с US Copyright TXu002116250 · ⚠️ **НЕ в кабинете** (иной аккаунт?) | `Kazpatent_Body_Food_System_Patent` |

## DOI публикаций (верифицировано через Crossref/Wayback; ключ реестра — DOI, НЕ RG-ID)
| # | Работа | DOI | RG ID |
|---|---|---|---|
| 1 | Inspira-X clinical validation [[pub-inspira-x-validation]] | `10.66082/asrp-2026-001` (self-published) | 404163473 |
| 2 | BCI / Neural Interfaces review [[pub-bci-neural-review]] | — (technical report) | 396126506 |
| 3 | GMS/GFS whitepaper [[pub-gms-gfs-whitepaper]] | `10.33140/JIBF.03.01.03` (Opast) · OSF `10.31219/osf.io/yq5wt` | 388438082 |
| 4 | Grivtsova stress diagnostics [[pub-grivtsova-stress]] | `10.58372/2835-6276.1206` (AJMCRR, live ✅) · ⚠️ OSF `10.31219/osf.io/trbq5` **МЁРТВ (404 на doi.org+DataCite, verify 2026-07-14)** → живая OSF-регистрация `10.17605/OSF.IO/JGUBD` | 394039715 |
| 5 | Forecasting (Banchenko-Technology) [[pub-forecasting-banchenko-technology]] | `10.33425/2690-8077.1119` (Japan J. of Research) | 381995064 |
| 6 | Dream-synchronisation [[pub-dream-synchronisation]] | `10.33140/IIMJ.02.01.06` (Opast, Intl Internal Medicine J, Crossref ✅ 2024) · OSF `10.31219/osf.io/mgpxn` | 378492219 |
| 7 | Banchenko-Market (funding) [[pub-banchenko-market]] | `10.55186/2413046X_2023_8_8_414` (Moscow Econ. J., ВАК) | 378492156 |
| 8 | Lucid dreaming induction (Banchenko Algorithm) [[pub-lucid-dreaming-induction]] | `10.15761/JBN.1000134` (журнал «Brain and Nerves», OAText, vol. 8, 2023-03-24) | ⚠️ `370913525` — **спорный**: 2026-07-11 флагован как сфабрикованный (тогда 0 вхождений в sources/), но присутствует в `sources/research-hub/reports/banchenko-lucid-dreaming-induction/metadata.yaml`; live-проверка RG невозможна (403) → owner-decision |
| 9 | Reincarnation as object of interdisciplinary research (entity-страницы нет — caveat d) | `10.66082/asrp-2026-002` (self-published) | — |
| 10 | Banchenko Business Model (NFT-funding вариант) (entity-страницы нет — caveat d) | OSF `10.31219/osf.io/3k7tn` | — |

**Коррекция (Conflict Rule):** внутренние README заявляли DOI `10.17605/OSF.IO/P9KHU` как DOI статьи
GMS/GFS — это OSF-project-DOI, НЕ Crossref-статья; реальный журнальный DOI — `10.33140/JIBF.03.01.03`.

**OSF pre-registration (НЕ публикация):** `osf.io/Jgt3h` = `10.17605/OSF.IO/JGT3H` — предрегистрация
исследований [[hyperbolic-plants]]/[[hyperbolic-fish-caviar]] (заявл. 2026-04-22). ✅ **факт регистрации
ПОДТВЕРЖДЁН** (резолвится 200, direct-verify 2026-07-14 — снят прежний TO-VERIFY rnd.md).

## Внешние референс-DOI (классики, цитируемые в reference-DB ASRP — НЕ работы ASRP)
Из axionetic-art `SCIENTIFIC_REFERENCES_DATABASE` (см. `investigations/2026-07-14-wave2-arcanum-axionetic.md`).
DOI подтверждены independent-curl Crossref 2026-07-14 (тайтл/автор/год совпали; ключ — DOI).
| Работа | DOI | verify |
|---|---|---|
| LaBerge, «Lucid dreaming: Evidence and methodology», Behav. Brain Sci. 23(6), 2000 | `10.1017/S0140525X00574020` | ✅ Crossref 2026-07-14 |
| Voss et al., «Lucid Dreaming: a State of Consciousness…», Sleep 32(9), 2009 | `10.1093/sleep/32.9.1191` | ✅ Crossref 2026-07-14 |
| Hameroff & Penrose, «Consciousness in the universe» (Orch OR review), Phys. Life Rev. 11(1), 2014 | `10.1016/j.plrev.2013.08.002` | ✅ Crossref 2026-07-14 (⚠️ не путать с decoy 2013.11.013 «Reply» / 2016 book-chapter) |
| Tononi, «Consciousness as Integrated Information: a Provisional Manifesto», Biol. Bull., 2008 | `10.2307/25470707` | ✅ Crossref 2026-07-14 |

⚠️ **Kaplan 2024 — НЕ найден** (5-й в очереди). Единственный 2024-Kaplan рядом с темой — про social play у птиц
(`10.1016/j.neubiorev.2024.105621`), контексту сознания/снов НЕ соответствует. Нужна точная цитата (инициалы+тайтл)
из reference-DB до присвоения DOI. НЕ выдуман.

---

## ⚠️ CAVEAT-ФЛАГИ (требуют проверки/решения владельца)

**(a) UK-юрлицо `11022831` — ✅ РАЗРЕШЕНО 2026-07-14.** Прямой запрос к Companies House
(`find-and-update.company-information.service.gov.uk/company/11022831`, HTTP 200) подтвердил
**DISSOLVED 2019-03-26**, без признаков восстановления. Прежнее «reinstatement в процессе» —
опровергнуто. Каноничный статус: **DISSOLVED**.

**(b) Governance-риск: IP под личными аккаунтами (единая точка отказа).**
- 3 из 4 US Copyright (TXu002114560, TXu002116250, TXu002122428) оформлены на **Banchenko лично**,
  НЕ на ASRP LLC. Только VAu001586295 на ASRP LLC.
- Все 7 Kazpatent-репо (полная документация патентного портфеля) — под личным аккаунтом
  **`denisbanchenko`**, вне организации. Это единственный источник документации до гранта →
  сохранность критична вдвойне.
- Рекомендация (§4b `docs/06-inventory.md`): перенести/зеркалировать в org; закрепить канонический источник
  по каждому пересечению. Решение — за владельцем. Статус: `status/caveat`.

**(c) 2 «патента» без номера — GMS + Banchenko-Technology (canon-fix 2026-07-13).**
`maps/entities/gms-patent.md` ([[gms-patent]]) и `banchenko-technology-patent.md` ([[banchenko-technology-patent]]) имеют `type: patent`, но **без
ids** и отсутствуют в 7-repo kazpatent-таблице. Вероятно — либо реальные заявки на ранней стадии
(номер ещё не присвоен), либо неправильная типизация (`project`/`tooling-class`). Не выдумывать
номер. Статус: investigate-later, требует подтверждения у владельца.

**(d) 2 публикации реестра без entity-page (canon-fix 2026-07-13).**
#9 «Reincarnation» (DOI `10.66082/asrp-2026-002`, self-published) и #10 «Banchenko Business Model
(NFT-funding)» (OSF `10.31219/osf.io/3k7tn`) присутствуют в этом реестре + `chronology.md` (раздел 2026)
ссылается на #9, но **не имеют соответствующих `maps/entities/pub-*.md`**. Создание entity
признано целесообразным, но отложено (требует hand-curation заголовков/авторов — в `sources/`
упоминаются только в `sources/research-hub/README.md`).

**(e) Regen-protection — 3 hand-edits, не отражённые в upstream (kumu/seed).**
Следующие научные правки сделаны вручную в entity-файлах, но **НЕ** в `ECOSYSTEM_GRAPH_SEED.md` →
`sources/ecosystem-map/graph/build_blueprint.py` (upstream source-of-truth). При любой регенерации
из seed/kumu они будут **перезаписаны**, если upstream не починен. Зафиксировано здесь как
regen-safety layer:
- `hyperbolic-saccharomyces`: «stat. group-2 superiority» → **«CH17 +83% cell count superiority
  (cycles 2–3, preliminary)»** (group-2 был провальным spilled-сэмплом, bilateral-verify 2026-07-13).
  ⚠️ seed ИСПРАВЛЕН, но kumu/build_blueprint.py — нет.
- `pub-gms-gfs-whitepaper`: deprecated `10.17605/OSF.IO/P9KHU` → **`10.33140/JIBF.03.01.03`**
  (Conflict Rule выше). ⚠️ entity исправлен, но seed:81 и kumu `status`-field — нет.
- `pub-lucid-dreaming-induction`: RG `370913525` был флагован как сфабрикованный (0 вхождений в
  sources/ на 2026-07-11). ⚠️ **2026-11-19: статус понижен до «спорный»** — номер присутствует в
  research-hub metadata (см. строку #8 выше); ключ работы в любом случае = DOI `10.15761/JBN.1000134`.
  entity и seed синхронизированы 2026-11-19; kumu — нет.

**(g) Молдова (Кишинёв) — локация участника, НЕ подтверждённое юрлицо.** Два независимых источника
привязывают ASRP к Кишинёву: (1) US Copyright VAu001586295 — claimant ASRP LLC с адресом **Кишинёв,
Молдова** (LIVE-verify 2026-07-14); (2) geo-таблица авторов whitepaper — **Ovseannicova (Co-Founder & CBE)
→ «Kishenev, Moldova»** (`sources/ecosystem-map/whitepaper/README.md:73`, direct-verify 2026-07-14).
⚠️ **Оба источника — про ЧЕЛОВЕКА/claimant-адрес, не про зарегистрированное молдавское entity**: молдавского
реестрового ID (аналог Sunbiz/BIN) НЕ найдено. Т.е. это 4-я точка *присутствия людей*, а не 4-я юрисдикция
регистрации. Канон знал FL/KZ/UK. Решение владельца: заводить ли address-аннотацию к ASRP LLC (уже есть в
строке ASRP LLC: «Ovseannicova (Chișinău)») vs отдельный `legal-entity`. Рекомендация по evidence: **адрес,
не юрисдикция** — пока не найден молд. реестровый ID. Статус: owner-decision (leaning «address»).
(prov: `investigations/2026-07-14-moneyflow-geography.md` §T16, `investigations/2026-07-14-doi-resolution.md`)

**(h) Kazpatent: канон-номера ≠ кабинет (LIVE 2026-07-14).** Аутентифицированный кабинет
`newcab.kazpatent.kz` (org-tool + ЭЦП) дал ground-truth статусы 5 заявок. Сверка с таблицей выше:
3 совпали (FBHFS 1095.1 / GFS 1096.1 / Biophotonic 1097.1 — все «Экспертиза по существу»); у 2 номера
разошлись — **Axionetic-art 2025/0592.1 → кабинет 2026/000010**, **ASRP.drift KZ 413554 → кабинет
2026/0347.1** (титулы совпадают, номера нет). ✅ **OWNER-RULING 2026-07-14: это ПЕРЕНУМЕРАЦИЯ существующих
заявок (кабинет присвоил новые номера), НЕ новые патенты** — divergent-аннотация выше и есть канонический
учёт; отдельные patent-entity под 2026/* НЕ заводить. Owner-decision закрыт. 2 отсутствуют в кабинете (**Inspira-X 0914.1**, **Body Food**)
— ✅ **OWNER-RULING 2026-07-15: находятся в ДРУГИХ патентных местах/аккаунтах** (существуют, не пробел);
материалы владелец предоставит позже → статус `⏳ pending-materials` (не «gap», а иная локация; детали/номера — по материалам). Публичный сайт показывает СТАРЫЕ номера
(0592.1/413554) — divergence сайт↔кабинет для claims-ledger. Снимок:
`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md`. Публичный реестр «не найдено» = publication lag (заявки ноя 2025).

**(f) Kumu-migration (ADR-0002 Phase-1) — НЕ выполнять до prerequisites.** Investigation
2026-07-13 установило: kumu богаче (descriptionRu 147/147, labelRu 144, status 52, structured
registry/filed/jurisdiction), НО несёт **те же upstream-ошибки** в более богатой форме
(saccharomyces group-2, OSF-DOI, патент-count «8»). Миграция gen-entities.py на чтение kumu.json
**без предварительного исправления build_blueprint.py** ревертирует все 3 научные правки (e).
Последовательность: (1) port правок в этот реестр ✅ (этот пункт), (2) исправить upstream
build_blueprint.py, (3) разблокировать CI submodule-access для ecosystem-map, (4) затем миграция.
