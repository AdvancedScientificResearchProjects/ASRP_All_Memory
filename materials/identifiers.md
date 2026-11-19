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
| ASRP ТОО ПНИР [[asrp-too-pnir-kazakhstan]] | BIN *****REMOVED***** | Kazakhstan (Baikonur) | рег. 2024-01-27. **[факт] по документам заявок ТОО — адрес для переписки и плательщик пошлин, НЕ заявитель:** заявители — физлица (FBHFS / GFS / Biophotonic — три сооснователя: `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/README.md:98`, `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:37`, `github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent/README.md:108`; drift — двое, адрес переписки личный, ТОО не фигурирует: `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/README.md:160`; Inspira-X — физлицо + второй заявитель записан двусмысленно «Банченко / ТОО»: `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/README.md:62`; Axionetic — ТОО = адрес и плательщик пошлины 2025-09-17: `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/legal/correspondence-log.md:219`). Документа об уступке или лицензии в пользу ТОО нет: в сводном письме ~2026-06-06 заявитель сам спрашивает ведомство, допустима ли передача прав заявителей ТОО (`github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/translations/2026-06-06_Outgoing_Multi_ForeignApplicantResponse_EN_RU.md:88`). **[заявлено]** «ТОО держит весь патентный портфель: 7 KZ-заявок + 1 PCT» — формулировка сайта / карты экосистемы и прежнего канона (canon-fix 2026-07-13 убрал двойной счёт «8 патентов»); документами не подтверждена ни по держателю, ни по счёту → [claims-ledger.md](claims-ledger.md) C13, C15; документированный счёт — в § Kazpatent ниже. |
| ASRP UK entity (ADVANCED SCIENTIFIC RESEARCH PROJECTS LTD) [[asrp-uk-entity]] | Companies House **11022831** | United Kingdom | ⚠️ **DISSOLVED 2019-03-26** (incorporated 2017-10-19); reinstatement опровергнут — НЕ действующее юрлицо, см. caveat (a) |

## Реестровые/лицензионные
- **ROR:** `03v7hjb52` (профиль организации)
- **Медиа-лицензия KZ:** `KZ20VPY00087939` (выдана 2024-02-21)
- **Trademark (логотип ASRP):** KZ №**94456** (RGP «Национальный институт интеллектуальной собственности»/NIIP, Минюст РК, 30.09.2024) — товарный знак ЛОГОТИПА, НЕ продукта (verify media-documents/asrpart 2026-07-14)
- **Crossref DOI-префикс:** `10.66082` (registrant: Advanced Scientific Research Projects LLC — ASRP как собственный издатель) · в карточках статей издатель назван «ASRP Science», журнал — «ASRP Journal of Ontology & Complex Systems» (001/002) либо «ASRP.science» (003): `sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:6`, `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/metadata.yaml:6`; ISSN не найден (`sources/research-hub/journal/documents/README.md:261`) → `maps/studies/asrp-science-journal.md`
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

- ⚠️ **Дата TXu002116250 (c — канон сохранён):** README патент-репо Body Food пишет «2024» (`github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:30`), источника не называет; канон — сертификат Copyright Office, **2018-09-08**. Вероятнее ошибается README → `maps/patents/body-food.md`.
- ⚠️ **«VAu 001-625-508» для GFS — НЕ подтверждён (open):** README патент-репо GFS приписывает GFS второй номер авторского права (`github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:99`; повторено в `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:80`). В реестре Copyright Office (4 регистрации выше) такого номера нет; единственный VAu — VAu001586295 (картина). Не вносить как ID до проверки по реестру → `maps/patents/gfs.md`.
- **Название GFS:** в ответе ведомству 2026-04-04 (исх. 33) заявители сами унифицировали название как «Глобальная Система Прогнозирования (GFS) / Global Foresight (Forecasting) System» (`github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/correspondence/outgoing/2026-04-04_Outgoing_KZ412106_ResponseToFormalExamQuery_Iskh33.docx:30`) — «Foresight» и «Forecasting» относятся к одному объекту.

## Kazpatent / PCT (сверено 2026-11-19 с досье `maps/patents/*.md`: тексты заявок в `sources/legal/patents-hub/patents/kazpatent/documents/` + переписка с ведомством в 7 публичных репо `github.com/denisbanchenko/Kazpatent_*` ⚠️(b); снимок аутентифицированного кабинета `newcab.kazpatent.kz` от 2026-07-14 — `sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md` ⚠️(h))

Все строки — **заявки; выданных патентов нет**. Порядок доверия для номеров и дат: письмо ведомства > кабинет > README репо. «вх. №» — входящий (допрегистрационный) номер заявки, **НЕ номер патента**. Переписка известна по переводам/пересказам в репо (оригиналы — PDF, не читались). Статусы: **[факт]** — документ ведомства или кабинет; **[заявлено]** — README заявителей.

| Заявка (рег. № · вх. №) | Объект (как в заявке) | Подача: ведомство vs кабинет | Стадия | Заявители | Репо · досье |
|---|---|---|---|---|---|
| KZ **2025/1095.1** [[fbhfs-patent]] (отдельного вх. № в корпусе нет) | FBHFS — Fractal Biomedical Hyperbolic Field System. ⚠️ Текст заявки не упоминает ни DAAT, ни одежду, ни плазму крови: связь с плазмой и кристаллами заявлена только в README/issue репо (`github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/ISSUE_6_RESEARCH_CONNECTION.md:87`), про fashion в корпусе ничего нет → «база DAAT Crystal + fashion + plasma» = **[заявлено]** | **2025-11-08** по письму ведомства (`github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/translations/2026-05-18_ForeignApplicantNotice_EN_RU.md:68`) · кабинет: 2025-11-07 (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:26`) | **[факт]** положительный результат формальной экспертизы 2026-03-18 (исх. 2026-22270: `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/translations/2026-03-18_PositiveResult_EN_RU.md:15`) → **экспертиза по существу**, кабинет 2026-07-14 ✅ (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:34`) · ⚠️ требование о поверенном 2026-05-18 | физлица — 3 сооснователя (ТОО — адрес переписки) | `Kazpatent_Fractal_Biomedical_System_Patent` · [досье](../maps/patents/fbhfs.md) |
| KZ **2025/0914.1** [[inspira-x-patent]] · вх. («внутренний») № 399693 — **не номер патента** (`github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/README.md:45`) | «ИНСПИРА-Х (INSPIRA-X)» — нейросетевой программный инструмент респираторного анализа | **2025-09-20** (`github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/README.md:47`) · в снимке кабинета заявки нет (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:60`) | **[факт]** положительный результат формальной экспертизы **2025-12-11** (штрихкод 3773669: `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/translations/2025-12-11_PositiveFormalResult_EN_RU.md:15`); экспертиза по существу оплачена 2025-12-17 (`github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/README.md:165`), её начало документом не подтверждено · см. caveat (h) | физлица: адресат положительного результата — Овсянникова; второй заявитель записан двусмысленно «Банченко / ТОО» (`github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/README.md:62`); ТОО — адрес переписки | `Kazpatent_Inspira-X_Respiratory_Analysis_Patent` · [досье](../maps/patents/inspira-x.md) |
| KZ **2025/1096.1** [[gfs-patent]] · вх. № KZ 412106 | GFS — «Глобальная Система Прогнозирования (GFS) / Global Foresight (Forecasting) System» | **2025-11-08** по переписке (`github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/correspondence/outgoing/2026-04-04_Outgoing_KZ412106_ResponseToFormalExamQuery_Iskh33.docx:17`) · кабинет: 2025-11-07 (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:27`) | **[факт]** кабинет 2026-07-14: **экспертиза по существу** ✅ (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:35`); уведомления о положительном результате формальной экспертизы в репо нет · ⚠️ требование о поверенном 2026-05-18 | физлица — 3 сооснователя (ТОО — адрес переписки) → C13 | `Kazpatent_Global_Forecasting_System_Patent` · [досье](../maps/patents/gfs.md) |
| ↳ предшественник KZ `2024/1018.1` · вх. № KZ 329742 | первая заявка на GFS | 2024-11-27 (`github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:76`) | ⛔ **отозвана 2025-04-01** — пропущен срок ответа на запрос формальной экспертизы от 2024-12-30 (`github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:77`). Приоритет от неё заявлен в README, документом ведомства не подтверждён | — | там же · [claims-ledger.md](claims-ledger.md) C13 |
| KZ **2025/1097.1** [[biophotonic-patent]] (отдельного вх. № в корпусе нет) | офиц. «Биофотонная оптическая нейродиагностическая система» (`sources/legal/patents-hub/patents/kazpatent/documents/2025_1097.1/FormulaEEGoptichV1.docx:2`); в каноне ранее — «Biophotonic Neurodiagnostic System» без «оптическая» | **2025-11-08** — README и кабинет совпадают (`github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent/README.md:13`, `sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:28`) | **[факт]** кабинет 2026-07-14: **экспертиза по существу** ✅ (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:36`). ⚠️ Хронология переписки в репо ненадёжна: штрихкоды в README/переводах заимствованы у FBHFS — авторитетен только кабинет · ⚠️ требование о поверенном 2026-05-18 | физлица — 3 сооснователя (ТОО — адрес переписки) | `Kazpatent_Biophotonic_Neurodiagnostic_System_Patent` · [досье](../maps/patents/biophotonic.md) |
| KZ **2025/0592.1** [[axionetic-patent]] · вх. № 380648 — национальная заявка | «Платформа ноогенетического измерения реакций на искусство» (ASRP.art; «ASRP.art» в названии ведомство отклонило 2025-07-16 как торговое наименование) | **2025-06-20** (`github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:56`) · под этим номером в снимке кабинета заявки нет | **[факт]** положительный результат формальной экспертизы 2025-09-17 (№ 2025-67049: `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/legal/correspondence-log.md:190`); в ускоренной экспертизе отказано 2025-09-24; **[заявлено]** экспертиза по существу (`github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:55`). Номер использовался заявителем в письме ~2026-06-06 | изобретатели — 3 сооснователя; первые заявки поданы от имени Банченко; ТОО — адрес переписки и плательщик пошлины | `Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent` · [досье](../maps/patents/axionetic.md) |
| ↳ **PCT/KZ2026/000010** · вх. «PCT 412362» (в кабинете — «2026/000010») — международная заявка | то же изобретение (в PCT вложено описание национальной заявки — тексты побайтно равны) | **2026-03-07** (`github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/translations/2026-05-12_PCT_WithdrawalNotice_EN_RU.md:58`) · кабинет показывает 08.11.2025 — не совпадает ни с одной подачей (ближайшее событие — оплата пошлины 2025-11-09) | ⛔ **[факт] считается изъятой с 2026-05-12** — уведомление УВ-1, исх. 2026-37767, ст. 14(3) PCT: не представлены документы об уплате пошлин (`github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/translations/2026-05-12_PCT_WithdrawalNotice_EN_RU.md:60`). Кабинет 2026-07-14 всё ещё показывал «Регистрация» (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:37`) · см. caveat (h) | адресат уведомления — Овсянникова | там же |
| ↳ предшественник KZ `2024/0998.1` · вх. № 327274 | первая заявка семейства Axionetic (в прежнем каноне — «priority-claim №327274 от 18.11.2024 = эволюция в KZ 2025/0592.1») | 2024-11-18 (`github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:40`) | ⛔ **отозвана 2025-03-14** (исх. 2025-18717) — нет ответа на запрос от 2024-12-13 в трёхмесячный срок (`github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/legal/correspondence-log.md:47`); восстановление было возможно до 2026-03-13. Дата приоритета в README дана тремя способами (24.11.2024 / 17.11.2024 / подача 18.11.2024); признание приоритета документом не подтверждено; study-репо GMS считает связь 327274 ↔ 0592.1 неустановленной (`sources/research-hub/studies/gms/analysis/ecosystem-relations.md:143`) | — | там же |
| KZ **2026/0347.1** [[drift-patent]] · вх. № KZ 413554 (вх. 2026-20523) | краткое название в заявке — «ПНИРдрифт»; слов «ASRP.drift» в заявке нет (`sources/legal/patents-hub/patents/kazpatent/documents/2026_0347.1/FormulaSynchroV1.docx:4`) | **2026-03-24** по запросу ведомства (`github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/translations/2026-05-18_ForeignApplicantQuery_EN_RU.md:42`) · кабинет: 12.11.2025 (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:30`) — это дата оплаты пошлины за подачу (`github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/README.md:337`), не дата подачи | **[факт]** кабинет 2026-07-14: формальная экспертиза (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:38`) · ⚠️ **запрос 2026-05-18, срок ответа 2026-08-18 — исход неизвестен** (см. строку риска ниже) | физлица — двое (Банченко, Капустин); Овсянникова — только изобретатель; адрес переписки личный, ТОО не фигурирует | `Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent` · [досье](../maps/patents/drift.md) |
| — (номера заявки нет) [[body-food-patent]] | Body Food System | — | ⚠️ **документами не подтверждено, что заявка в Kazpatent вообще подавалась:** в репо только US Copyright TXu002116250 (`github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:29`), папок переписки/квитанций нет; в кабинете нет (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:60`); в сводном письме ~2026-06-06 среди шести заявок Body Food нет · по решению владельца (caveat h) — «в другом патентном месте/аккаунте», материалы pending | нет данных (изобретатели в README — «[TBD]») | `Kazpatent_Body_Food_System_Patent` · [досье](../maps/patents/body-food.md) |

**Документированный счёт (2026-11-19):** **6 национальных заявок Kazpatent с номером** (2025/1095.1, 2025/0914.1, 2025/1096.1, 2025/1097.1, 2025/0592.1, 2026/0347.1) + **2 отозванных предшественника** (2024/0998.1 — Axionetic, 2024/1018.1 — GFS) + **1 PCT-заявка, считающаяся изъятой** (PCT/KZ2026/000010). Заявка Body Food в Kazpatent документами не подтверждена. Прежняя формула «7 KZ + 1 PCT» сохраняется только как счёт **по решению владельца** (caveat h); выданных патентов — 0.

**⚠️ ПРОЦЕССУАЛЬНЫЙ РИСК (открыт; срок истёк):** 2026-05-18 ведомство потребовало назначить **патентного поверенного РК**, поскольку среди заявителей — иностранные физлица: уведомления по 2025/1095.1 (штрихкод 3976429: `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/translations/2026-05-18_ForeignApplicantNotice_EN_RU.md:87`), 2025/1096.1 (3976490), 2025/1097.1 (3976583) — срок в переводах не указан; **запрос по 2026/0347.1 (3976212) — срок ответа 2026-08-18, без ответа или ходатайства о продлении заявка считается отозванной (п. 3 ст. 22 Закона РК)** (`github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/translations/2026-05-18_ForeignApplicantQuery_EN_RU.md:118`, `:62`). ~2026-06-06 направлено сводное письмо по шести заявкам (1095.1, 1096.1, 1097.1, 0592.1, 0914.1, 0347.1): вместо назначения поверенного — возражение и вопросы о замене заявителей на ТОО или исключении иностранных заявителей (`github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/translations/2026-06-06_Outgoing_Multi_ForeignApplicantResponse_EN_RU.md:61`, `:88`). Ответа ведомства и сведений о назначении поверенного в корпусе нет. На 2026-11-19 срок по 2026/0347.1 истёк три месяца назад → **действующий статус всех шести заявок нужно проверить в кабинете; до проверки стадии выше = «на дату последнего документа», не «сегодня»**.

**Body Food — номера «казахстанских патентов» из README (open, НЕ ID ASRP):** README репо Body Food перечисляет номера 36553, 8277, 37070, 8502, 37321, 8609 (`github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:158`, `:162`, `:163`); чьи это охранные документы и на что — не установлено, в остальных шести репо и в кабинете их нет. В реестр как идентификаторы не вносятся до проверки по реестру Kazpatent → `maps/patents/body-food.md` § Открытые вопросы.

## DOI публикаций (верифицировано через Crossref/Wayback; ключ реестра — DOI, НЕ RG-ID)
| # | Работа | DOI | RG ID |
|---|---|---|---|
| 1 | «Clinical Validation of the Inspira-X System: A Methodology for Correcting Breathing Patterns via Biofeedback» [[pub-inspira-x-validation]] (название сверено по Crossref: `sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:1`) | `10.66082/asrp-2026-001` (self-published; шапка статьи «Sept. 13, 2025», запись БД журнала 2026-04-11) | 404163473 |
| 2 | BCI / Neural Interfaces review [[pub-bci-neural-review]] | — (technical report) | 396126506 |
| 3 | GMS/GFS whitepaper [[pub-gms-gfs-whitepaper]] | `10.33140/JIBF.03.01.03` (Opast) · OSF `10.31219/osf.io/yq5wt` | 388438082 |
| 4 | Grivtsova stress diagnostics [[pub-grivtsova-stress]] | `10.58372/2835-6276.1206` (AJMCRR, live ✅) · ⚠️ OSF `10.31219/osf.io/trbq5` **МЁРТВ (404 на doi.org+DataCite, verify 2026-07-14)** → живая OSF-регистрация `10.17605/OSF.IO/JGUBD` | 394039715 |
| 5 | Forecasting (Banchenko-Technology) [[pub-forecasting-banchenko-technology]] | `10.33425/2690-8077.1119` (Japan J. of Research) | 381995064 |
| 6 | Dream-synchronisation [[pub-dream-synchronisation]] | `10.33140/IIMJ.02.01.06` (Opast, Intl Internal Medicine J, Crossref ✅ 2024) · OSF `10.31219/osf.io/mgpxn` | 378492219 |
| 7 | Banchenko-Market (funding) [[pub-banchenko-market]] | `10.55186/2413046X_2023_8_8_414` (Moscow Econ. J., ВАК) | 378492156 |
| 8 | Lucid dreaming induction (Banchenko Algorithm) [[pub-lucid-dreaming-induction]] | `10.15761/JBN.1000134` (журнал «Brain and Nerves», OAText, vol. 8, 2023-03-24) | ⚠️ `370913525` — **спорный**: 2026-07-11 флагован как сфабрикованный (тогда 0 вхождений в sources/), но присутствует в `sources/research-hub/reports/banchenko-lucid-dreaming-induction/metadata.yaml`; live-проверка RG невозможна (403) → owner-decision · study-репо категоричен: «removed: fabricated — 0 occurrences in any source» (`sources/research-hub/studies/banchenko-dream-research/metadata.yaml:31`) — два файла одного хаба расходятся, решение за владельцем. ⚠️ Дата: канон «2023-03-24», Crossref по тому же репо даёт год **2022** (`…/banchenko-dream-research/metadata.yaml:33`) — оба значения, не сведены |
| 9 | «Reincarnation as an Object of Interdisciplinary Research and Its Legal, Social, and Political Implications…» [[pub-reincarnation]] — теоретическая статья, 7 авторов, 2026-05-17 | `10.66082/asrp-2026-002` (self-published) | — |
| 10 | Banchenko Business Model (NFT-funding вариант) [[pub-banchenko-business-model]] | OSF `10.31219/osf.io/3k7tn` | — |
| 11 | «Chrono-regulatory effects of the hyperbolic field in blood plasma, yeast and plants (Combined report on three experimental studies)» [[pub-chrono-regulatory]] — **первая публикация по гиперболическому полю**, 4 автора | `10.66082/asrp-2026-003` (self-published; на сайте с 2026-07-19, в Crossref-депозит подана дата 2026-07-18) | — |

**Оговорки к #11 (обязательны при цитировании)** — `maps/studies/asrp-science-journal.md`: (1) собственный префикс ASRP, запись добавлена прямой SQL-вставкой в прод-БД, не через авторскую панель (`sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/metadata.yaml:60`); сведений о рецензировании нет; (2) авторы аффилированы с заявителями KZ 2025/1095.1, излучатель проприетарен — независимое воспроизведение, по словам самих авторов, исключено (`…/chrono-regulatory-hyperbolic-field/content.en.md:137`, `:149`); (3) единственное p = 0.027 (плазма, слепая LLM-оценка, 11/19) **не выдерживает поправки на множественность** — авторы называют результат exploratory (`…/content.en.md:53`); (4) дрожжи CH17 +83% — в 2 из 3 циклов, цикл 1 инвертирует порядок (`…/content.en.md:75`); (5) плановый RCT по растениям не проводился — все 13 ячеек пусты (`…/content.en.md:117`); (6) нет записей об этическом одобрении и информированном согласии доноров (`…/content.en.md:145`). Самооценка авторов: «preliminary cross-system signal, not proof».

**Коррекция (Conflict Rule):** внутренние README заявляли DOI `10.17605/OSF.IO/P9KHU` как DOI статьи
GMS/GFS — это OSF-project-DOI, НЕ Crossref-статья; реальный журнальный DOI — `10.33140/JIBF.03.01.03`.

**OSF pre-registration (НЕ публикация):** `osf.io/Jgt3h` = `10.17605/OSF.IO/JGT3H` — предрегистрация
исследований [[hyperbolic-plants]]/[[hyperbolic-fish-caviar]] (заявл. 2026-04-22). ✅ **факт регистрации
ПОДТВЕРЖДЁН** (резолвится 200, direct-verify 2026-07-14 — снят прежний TO-VERIFY rnd.md).

**OSF плазменной регистрации:** `osf.io/8q42f` (DOI `10.17605/OSF.IO/GWA9E`) — `sources/research-hub/studies/hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:13`; `10.17605/OSF.IO/BKFHX` — OSF-DOI, которым forecasting-статья ошибочно цитирует dream-synchronisation (вместо `10.33140/iimj.02.01.06`), `materials/relations-ledger.md:1321` (ошибка цитирования, не отдельная публикация).

**Прочие OSF-регистрации гиперболической линии (НЕ публикации; из досье, live-проверка в памяти не проводилась):** `osf.io/gwa9e` = `10.17605/OSF.IO/GWA9E` (2026-01-25) — «framework preregistration» (указана в статье #11; в `maps/clusters/rnd.md` привязана к плазме), не протокол конкретного эксперимента (`sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:153`); датирована днём позже первой сессии сбора данных плазмы (2026-01-24) → `maps/studies/hyperbolic-blood-plasma.md` · `osf.io/vxkum` — дрожжи, 2026-04-04/04-07, непубличная (HTTP 401), DOI «TBD» (`sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:12`) → `maps/studies/hyperbolic-saccharomyces.md` · `osf.io/m9h6g` — протокол DAAT Crystal v1.3 (март 2026) → `maps/studies/hyperbolic-daat-crystal.md`.

## Внешние референс-DOI (классики, цитируемые в reference-DB ASRP — НЕ работы ASRP)
Из axionetic-art `SCIENTIFIC_REFERENCES_DATABASE` (см. `investigations/2026-07-14-wave2-arcanum-axionetic.md`).
DOI подтверждены independent-curl Crossref 2026-07-14 (тайтл/автор/год совпали; ключ — DOI).
| Работа | DOI | verify |
|---|---|---|
| LaBerge, «Lucid dreaming: Evidence and methodology», Behav. Brain Sci. 23(6), 2000 | `10.1017/S0140525X00574020` | ✅ Crossref 2026-07-14 |
| Voss et al., «Lucid Dreaming: a State of Consciousness…», Sleep 32(9), 2009 | `10.1093/sleep/32.9.1191` | ✅ Crossref 2026-07-14 |
| Hameroff & Penrose, «Consciousness in the universe» (Orch OR review), Phys. Life Rev. 11(1), 2014 | `10.1016/j.plrev.2013.08.002` | ✅ Crossref 2026-07-14 (⚠️ не путать с decoy 2013.11.013 «Reply» / 2016 book-chapter) |
| Tononi, «Consciousness as Integrated Information: a Provisional Manifesto», Biol. Bull., 2008 | `10.2307/25470707` | ✅ Crossref 2026-07-14 |
| Kletetschka, «Three-Dimensional Time: A Mathematical Framework for Fundamental Physics», Rep. Adv. Phys. Sci., World Scientific, 2025 ([[three-dimensional-time]]) | `10.1142/S2424942425500045` | ✅ Crossref 2026-07-14 (НЕ работа ASRP) |
| Zafar & Iatsunskyi, «Evaluating Hyperbolic Dispersion Materials for Cancer Detection», Biosensors (MDPI) 13(6), 2023 ([[hyperbolic-dispersion-cancer]]) | `10.3390/bios13060595` | ✅ Crossref 2026-07-14 (НЕ работа ASRP) |

✅ **Kaplan 2024 — ЗАКРЫТО 2026-11-19:** это не научная работа, а YouTube-подкаст «Flow» (2024): «Kaplan, A. — What game are we playing?» (reference-DB study-репо axionetic-art, `SCIENTIFIC_REFERENCES_DATABASE.md:206-212` → `maps/studies/axionetic-art.md`). DOI у источника нет и присваиваться не должен; прежняя пометка «НЕ найден» снята.
(Прежний кандидат `10.1016/j.neubiorev.2024.105621` — social play у птиц — к теме не относится.)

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

**(d) Публикации реестра без entity-page — ✅ ЗАКРЫТО 2026-11-19.** #9 «Reincarnation» ([[pub-reincarnation]]) и #10 «Banchenko Business Model» ([[pub-banchenko-business-model]]) получили draft-страницы; препятствие «упоминаются только в `sources/research-hub/README.md`» снято — журнальный субмодуль даёт точные названия, авторов и даты (`sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/README.md:18`). Добавлена #11 ([[pub-chrono-regulatory]]). Страницы — `status: draft`, владельцем не утверждены.

**(e) Regen-protection — 3 hand-edits, не отражённые в upstream (kumu/seed).**
Следующие научные правки сделаны вручную в entity-файлах, но **НЕ** в `ECOSYSTEM_GRAPH_SEED.md` →
`sources/ecosystem-map/graph/build_blueprint.py` (upstream source-of-truth). При любой регенерации
из seed/kumu они будут **перезаписаны**, если upstream не починен. Зафиксировано здесь как
regen-safety layer:
- `hyperbolic-saccharomyces`: «stat. group-2 superiority» → **«CH17 +83% cell count superiority
  (cycles 2–3, preliminary)»** (group-2 был провальным spilled-сэмплом, bilateral-verify 2026-07-13).
  Уточнение 2026-11-19: провален **один образец `2-0-P1`**, а не «группа 2» целиком (`sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:106` → `maps/studies/hyperbolic-saccharomyces.md`).
  ⚠️ seed ИСПРАВЛЕН, но kumu/build_blueprint.py — нет.
- `pub-gms-gfs-whitepaper`: deprecated `10.17605/OSF.IO/P9KHU` → **`10.33140/JIBF.03.01.03`**
  (Conflict Rule выше). ⚠️ entity исправлен, но seed:81 и kumu `status`-field — нет.
- `pub-lucid-dreaming-induction`: RG `370913525` был флагован как сфабрикованный (0 вхождений в
  sources/ на 2026-07-11). ⚠️ **2026-11-19: статус понижен до «спорный»** — номер присутствует в
  research-hub metadata (см. строку #8 выше); ключ работы в любом случае = DOI `10.15761/JBN.1000134`.
  entity и seed синхронизированы 2026-11-19; kumu — нет.
- **2026-11-19 — сверка с досье:** строки «Что» 30 entity-страниц и те же формулировки узлов в `ECOSYSTEM_GRAPH_SEED.md` приведены к
  первичным источникам; 3 патентных узла переименованы (`inspira-x-patent` — убран «(No. 399693)»; `axionetic-patent` — PCT помечена
  deemed withdrawn; `drift-patent` — рег. № 2026/0347.1 вместо вх. № 413554). ⚠️ В kumu / `build_blueprint.py` этих правок нет —
  регенерация из kumu их перезапишет. Рёбра seed («--[validates]-->», «--[owns]-->», «IP licensed via») НЕ менялись и остаются
  формулировками графа — их статус см. claims-ledger C15, C16, C18. H1-заголовки трёх переименованных страниц обновятся при
  регенерации entity из seed.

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
> ⚠️ **2026-11-19 — документы расходятся с ruling; требуется пересмотр владельцем** (ruling выше НЕ изменён; ниже — только документированные факты из досье `maps/patents/*.md`):
> 1. **Ruling 2026-07-14 «2026/000010 — перенумерация 2025/0592.1».** Документы: 2026/000010 — номер **отдельной международной заявки PCT/KZ2026/000010 от 2026-03-07** (`github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/translations/2026-05-12_PCT_WithdrawalNotice_EN_RU.md:58`), которая **считается изъятой с 2026-05-12** (УВ-1, исх. 2026-37767, ст. 14(3) PCT — не представлены документы об уплате пошлин; `:60`). Национальная заявка 2025/0592.1 (вх. № 380648, подана 2025-06-20) сохраняет свой номер и использовалась заявителем в письме ~2026-06-06 (`github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/translations/2026-06-06_Outgoing_Multi_ForeignApplicantResponse_EN_RU.md:61`). «412362» — входящий номер PCT-заявки, не номер PCT. Кабинет 2026-07-14 показывал 2026/000010 в стадии «Регистрация» через два месяца после уведомления об изъятии (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:37`); README репо тоже устарел (PCT «ACTIVE»: `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:69`). Следствие: сайт с номером 0592.1 цитирует **действующий** номер; устарела PCT-часть. Не установлено: стадия 2025/0592.1 сегодня (в снимке кабинета её нет), обжаловано ли изъятие. → `maps/patents/axionetic.md`.
> 2. **Ruling 2026-07-14 «2026/0347.1 — перенумерация KZ 413554».** Документы с выводом «одна заявка» **согласны**, но механизм иной: 413554 — допрегистрационный (входящий) номер, 2026/0347.1 — номер, присвоенный при регистрации после подачи 2026-03-24 (`github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/README.md:174`; тождество выведено по дате, названию и побайтно равным текстам — документа, где оба номера стоят рядом, нет). Кабинетная «дата подачи 12.11.2025» — дата оплаты пошлины. По этой заявке есть запрос ведомства со сроком 2026-08-18 (см. строку риска в § Kazpatent). → `maps/patents/drift.md`.
> 3. **Ruling 2026-07-15 «Inspira-X 0914.1 — в ДРУГИХ патентных местах/аккаунтах».** Документы: заявка ведётся **в том же Kazpatent** — формальная экспертиза пройдена **2025-12-11** (`github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/translations/2025-12-11_PositiveFormalResult_EN_RU.md:15`), экспертиза по существу оплачена 2025-12-17, заявка включена в сводное письмо тому же ведомству ~2026-06-06 (`github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/translations/2026-06-06_Outgoing_Multi_ForeignApplicantResponse_EN_RU.md:61`). Это совместимо с «другим аккаунтом кабинета» (адресат положительного результата — Овсянникова), но **не** с «другим патентным местом». Статус `⏳ pending-materials` можно снять в части номера/дат; не установлено: началась ли экспертиза по существу. → `maps/patents/inspira-x.md`.
> 4. **Ruling 2026-07-15 «Body Food — в ДРУГИХ патентных местах/аккаунтах (существует)».** Публичные документы этого **не подтверждают и не опровергают**: номера, даты и документов заявки нет; в репо — только авторское право TXu002116250; в сводном письме по шести заявкам Body Food отсутствует. Статус остаётся `⏳ pending-materials`; до материалов заявка = **[заявлено]**, не [факт]. → `maps/patents/body-food.md`.
> 5. **Даты подачи: кабинет ≠ письма ведомства** (оба значения в § Kazpatent): FBHFS и GFS — кабинет 07.11.2025 vs ведомство 08.11.2025; drift — кабинет 12.11.2025 vs ведомство 24.03.2026; PCT — кабинет 08.11.2025 vs ведомство 07.03.2026. Снимок кабинета сам предупреждает, что авторитетна только «Дата подачи» (`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md:19`), — но именно она в трёх случаях расходится с письмами ведомства.
> 6. **«3 совпали … 5 заявок в кабинете».** Уточнение: из пяти записей кабинета четыре — национальные заявки (1095.1, 1096.1, 1097.1, 0347.1), пятая (2026/000010) — PCT-заявка; национальных 2025/0592.1 и 2025/0914.1 в снимке нет.

**(f) Kumu-migration (ADR-0002 Phase-1) — НЕ выполнять до prerequisites.** Investigation
2026-07-13 установило: kumu богаче (descriptionRu 147/147, labelRu 144, status 52, structured
registry/filed/jurisdiction), НО несёт **те же upstream-ошибки** в более богатой форме
(saccharomyces group-2, OSF-DOI, патент-count «8»). Миграция gen-entities.py на чтение kumu.json
**без предварительного исправления build_blueprint.py** ревертирует все 3 научные правки (e).
Последовательность: (1) port правок в этот реестр ✅ (этот пункт), (2) исправить upstream
build_blueprint.py, (3) разблокировать CI submodule-access для ecosystem-map, (4) затем миграция.
