---
title: "Identifiers Registry"
title_ru: "Реестр идентификаторов"
type: moc
lang: en
status: verified
updated: 2026-07-09
---

# materials/identifiers.md — сводный реестр внешних ID

Стабильные foreign keys памяти. Ссылка по ID переживает переименования файлов. Seed = П1 `context/10`.
Ключуй entity-страницы и реестры по этим ID, не по внутренним README (они сами ошибаются).

## Юридические лица
| Entity | ID | Юрисдикция | Примечание |
|---|---|---|---|
| ASRP LLC | Sunbiz **L17000209665** | Florida, USA | filed 2017-10-10; операц./коммерческая; держит US Copyright; members: Banchenko (Playa del Carmen MX), Kapustin (Berlin), Ovseannicova (Chișinău); агент сменён 06.2025 |
| ASRP ТОО ПНИР | BIN *****REMOVED***** | Kazakhstan (Baikonur) | рег. 2024-01-27; ДЕРЖИТ весь патентный портфель (8 патентов) |
| ASRP UK entity | Companies House **11022831** | United Kingdom | ⚠️ см. caveat (a) |

## Реестровые/лицензионные
- **ROR:** `03v7hjb52` (профиль организации)
- **Медиа-лицензия KZ:** `KZ20VPY00087939` (выдана 2024-02-21)
- **Crossref DOI-префикс:** `10.66082` (registrant: Advanced Scientific Research Projects LLC — ASRP как собственный издатель)
- **Грант-заявка:** NCI SBIR `75N91025R00005` (см. `chronology.md`, отменена 10.2025)
- **ORCID (Banchenko):** `0000-0002-1286-2981`

## US Copyright (4 регистрации — верифицировано через publicrecords.copyright.gov)
| Рег. номер | Произведение | Дата | Claimant |
|---|---|---|---|
| **TXu002114560** | Global Foresight System (GFS) | 2018-08-27 | Banchenko ⚠️(b) |
| **TXu002116250** | Body Food System (BFS) | 2018-09-08 | Banchenko ⚠️(b) |
| **TXu002122428** | The short divination tarot course for beginners | 2018-10-23 | Banchenko ⚠️(b) |
| **VAu001586295** | картина «Bearer of Souls» | рег. 2026-01-04 (2024) | **ASRP LLC** (info@asrp.art) |

## Kazpatent / PCT (внешне НЕ верифицируются до гранта; ед. источник документации — 7 репо `denisbanchenko` ⚠️(b))
| Патент | Продукт | Репо |
|---|---|---|
| KZ **2025/1095.1** | FBHFS (база DAAT Crystal + fashion + plasma) | `Kazpatent_Fractal_Biomedical_System_Patent` |
| KZ **2025/0914.1** (№ 399693) | Inspira-X respiratory analysis | `Kazpatent_Inspira-X_Respiratory_Analysis_Patent` |
| KZ **2025/1096.1** | GFS (Global Forecasting System) | `Kazpatent_Global_Forecasting_System_Patent` |
| KZ **2025/1097.1** | Biophotonic Neurodiagnostic System | `Kazpatent_Biophotonic_Neurodiagnostic_System_Patent` |
| KZ **2025/0592.1** + **PCT 412362** | Axionetic Sensing Reactions Platform in Art | `Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent` |
| KZ **413554** | ASRP.drift (deep resonant sync) | `Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent` |
| KZ-заявка (Body Food) | связан с US Copyright TXu002116250 | `Kazpatent_Body_Food_System_Patent` |

## DOI публикаций (верифицировано через Crossref/Wayback; ключ реестра — DOI, НЕ RG-ID)
| # | Работа | DOI | RG ID |
|---|---|---|---|
| 1 | Inspira-X clinical validation | `10.66082/asrp-2026-001` (self-published) | 404163473 |
| 2 | BCI / Neural Interfaces review | — (technical report) | 396126506 |
| 3 | GMS/GFS whitepaper | `10.33140/JIBF.03.01.03` (Opast) · OSF `10.31219/osf.io/yq5wt` | 388438082 |
| 4 | Grivtsova stress diagnostics | `10.58372/2835-6276.1206` (AJMCRR) · OSF `10.31219/osf.io/trbq5` | 394039715 |
| 5 | Forecasting (Banchenko-Technology) | `10.33425/2690-8077.1119` (Japan J. of Research) | 381995064 |
| 6 | Dream-synchronisation | OSF `10.31219/osf.io/mgpxn` | 378492219 |
| 7 | Banchenko-Market (funding) | `10.55186/2413046X_2023_8_8_414` (Moscow Econ. J., ВАК) | 378492156 |
| 8 | Lucid dreaming induction (Banchenko Algorithm) | `10.15761/JBN.1000134` (OAText) | 370913525 |
| 9 | Reincarnation as object of interdisciplinary research | `10.66082/asrp-2026-002` (self-published) | — |
| 10 | Banchenko Business Model (NFT-funding вариант) | OSF `10.31219/osf.io/3k7tn` | — |

**Коррекция (Conflict Rule):** внутренние README заявляли DOI `10.17605/OSF.IO/P9KHU` как DOI статьи
GMS/GFS — это OSF-project-DOI, НЕ Crossref-статья; реальный журнальный DOI — `10.33140/JIBF.03.01.03`.

---

## ⚠️ CAVEAT-ФЛАГИ (требуют проверки/решения владельца)

**(a) UK-юрлицо `11022831` — расхождение статуса.** По Companies House значится **DISSOLVED
(2019-03-26)**. Внутренние доки и граф говорят «reinstatement в процессе». Расхождение НЕ разрешено —
требует верификации владельцем по официальному реестру Companies House. Статус: `status/caveat`.

**(b) Governance-риск: IP под личными аккаунтами (единая точка отказа).**
- 3 из 4 US Copyright (TXu002114560, TXu002116250, TXu002122428) оформлены на **Banchenko лично**,
  НЕ на ASRP LLC. Только VAu001586295 на ASRP LLC.
- Все 7 Kazpatent-репо (полная документация патентного портфеля) — под личным аккаунтом
  **`denisbanchenko`**, вне организации. Это единственный источник документации до гранта →
  сохранность критична вдвойне.
- Рекомендация (§4b `context/06`): перенести/зеркалировать в org; закрепить канонический источник
  по каждому пересечению. Решение — за владельцем. Статус: `status/caveat`.
