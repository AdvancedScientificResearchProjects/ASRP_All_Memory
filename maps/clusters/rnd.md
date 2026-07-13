---
title: "Cluster — R&D / Deep Tech"
title_ru: "Кластер — R&D / Deep Tech"
type: moc
lang: en
cluster: rnd
status: verified
updated: 2026-07-13
---

# ⚙️ R&D / Deep Tech

UAP reverse engineering, hyperbolic field studies, forecasting (GFS/GMS), нейроинтерфейсы,
биомед, hardware, AI. Самый связанный слой графа (хаб FBHFS/Hyperbolic Field).

> **Роль этой карты.** Навигация + кросс-синтез со ссылками на канон. Данные/протоколы живут
> в study-репо (`sources/research-hub/studies/<x>`) и в реестре research-hub — здесь их НЕ
> дублируем. Провенанс у каждого пункта: DOI / номер патента / путь репо. Синтез собран harvest-
> проходом 2026-07-11 из вычекнутых study-репо; тяжёлые gitlink (blood-plasma 948 MB,
> saccharomyces 2.4 GB, daat-crystal, emitter) не тянуты — их выводы даны «как заявлено» в
> platform-синтезе, не сверены с сырыми данными.

## Хаб Hyperbolic Field / FBHFS
Зонтичная платформа: один H-field/temporal-kinetics механизм → сдвиг кинетики в биологически
несвязанных субстратах (семена, плазма крови, дрожжи, автономная/когнитивная функция человека).
Именно эта кросс-субстратная конвергенция — уникальный тезис платформы; ни одно отдельное
под-исследование его не заявляет. Внешний theory-repo: study `hyperbolic-platform` (теор-зонтик).

- **Патент [[fbhfs-patent]]** — Fractal Biomedical Hyperbolic Field System, заявка **KZ 2025/1095.1**,
  держатель [[asrp-too-pnir-kazakhstan]] (BIN ***REMOVED***); научная база под [[daat-crystal]],
  [[asrp-fashion]], blood-plasma, agricultural. Это несущая связка семейства (у платформы своей
  публикации нет — она теоретико-синтетическая). ⚠️ **Статус экспертизы НЕ сверён** — конфликт
  источников: platform-study = «TO VERIFY», agricultural README = «экспертиза по существу»
  (не подтверждено в Kazpatent, неканонично до сверки). (prov: analysis/fbhfs-patent.md)
- Исследования (активные): [[hyperbolic-agricultural]] (RCT протокол v8.3: 13 групп × 6 культур ×
  8 субстратов вкл. Mars/Moon-реголит JSC Mars-1/LMS-1, 15 600 семян, каналы 17/19/21 + ch14 мутагенный;
  **двухслойный статус**: README/data — protocol-complete, наблюдательно, «0 quantitative»; но
  `reports/2026-07-03_pattern-embedding-analysis/` уже содержит preliminary non-confirmatory числа
  (LogReg 92.1% / permutation-p=0.001, nuclear area fraction +55%, coherence δ=0.52), не влитые в
  README-резюме; cross-study мост — консультант Olesya Chirkova «Blood plasma methodology» в росте;
  space-agriculture — distinctive scope, historical-context NASA Veggie/Chang'e-4/Lunar Palace 1/BIOS-3) ·
  [[hyperbolic-blood-plasma]]
  (воспроизв. Ovseannicova single-operator → драйвер входа к Cortical Labs; анализ Zmiienko;
  T₊/T₀/T₋ фото → Nolan; ECP-2026-04-04) · [[hyperbolic-saccharomyces]] («stat. group-2 superiority»,
  когорта April 2026, лаб arcanum12th.education) · [[hyperbolic-daat-crystal]] (протокол
  EEG/HRV/GSR/autonomic, валидирует DAAT Crystal) · [[hyperbolic-emitter-programs]] (private, URL TO VERIFY).
- Планируемые (репо нет): [[hyperbolic-plants]] · [[hyperbolic-fish-caviar]] — OSF-preregistration
  заявлена 2026-04-22, факт регистрации TO VERIFY (окно прошло).
- Hardware: [[hiperbolic-generator]] (.3mf эмиттеры) · [[qtdsa]] (биохрональная сенсорная линия).

## GFS / GMS (экономика сознания)
Слоёный стек, один общий whitepaper. **GMS = субстрат/маркетплейс** (токенизация «Mental Objects»,
биржа, реестр прав); **GFS = форкаст-слой поверх**. Пайплайн: [[arcanum12th-education]] (сырая
биодата) + [[arcanum12th-bot]] (дневник снов + биосенсоры) → GFS 5-pass пайплайн → форкасты на
ASRP.exchange, расчёт в Kapusta.money поверх QRL (quantum-resistant ledger).

- [[gfs]] — Global Forecasting System: сны + биосенсоры → прогноз социо/гео/эконом-событий (B2G/B2B),
  живой версионируемый продукт (API, 5-pass: Event→Sphere→NAICS→News→Verification, FAISS, GDELT).
  ⚠️ Имя: 2018 US Copyright **TXu002114560** = «Global **Foresight** System»; текущий продукт =
  «Global **Forecasting** System» — источники трактуют как тот же GFS (эволюция имени); коллизия с
  NOAA «Global Forecast System». (prov: studies/global-forecasting-system/…/MASTER_product.md)
- [[gms]] — Global Mental System: мета-кластер/субстрат + маркетплейс, объединяет 5 проектов
  (GFS, Arcanum12th, ASRP.science, ASRP.dance/art, ASRP.exchange) токенизацией состояний сознания.
  Своей публикации/кода/API нет — координирующая роль. (prov: studies/gms/…/MASTER_gms-ecosystem.md)
- [[gfs-patent]] — заявка **KZ 2025/1096.1**, держатель ASRP LLP; защищает incentive-механизм
  (точность прогноза ↔ кредит Kapusta). (prov: GFS study catalog/identifiers.md)
- [[gms-patent]] — ⚠️ **номер НЕ подтверждён** (`patent.connected: false`, TODO owner) — не выдумывать.
- [[kapusta-money]] — рейтинг-субстрат (не просто валюта): точность прогноза поставщика двигает его
  кредит Kapusta — эта петля и есть механизм под GFS-патентом; расчёт поверх QRL.
- [[pub-gms-gfs-whitepaper]] — общий архитектурный whitepaper GMS/GFS, *J. of Investment Banking &
  Finance*, Jan 2025, DOI **10.33140/JIBF.03.01.03**, 7 авторов. (Не путать с OSF DOI 10.17605/OSF.IO/P9KHU.)
- Событие: [[theta-hackathon-berlin]] — Theta EuroCon Berlin, 7–11 Sep 2025; 5-дневный билд → GFS
  v0.1.0 MVP; подача на [[astanahub-digital-bridge-2025]] — отбор НЕ прошли.

## Нейроинтерфейсы / биомед
- [[inspira-x]] — платформа респираторной диагностики: двухканальный торако-абдоминальный
  пневмограф + ЭКГ-синхронизация + AI-анализ паттернов дыхания (медицина/спорт/реабилитация);
  также «респираторный биосенсор» в стеке DAAT Crystal и нейромодуль в ASRP.drift. (prov: studies/inspira-x)
- [[inspira-x-patent]] — «Inspira-X Respiratory Analysis», заявка **KZ 2025/0914.1 (№ 399693)**;
  формальная экспертиза пройдена, по существу — pending; держатель ASRP ТОО ПНИР.
- [[inspira-x-crowdfunding]] — кампания в подготовке, **дата запуска не зафиксирована**; pre-launch
  donate asrp.tech/ru/donate/asrp, преордеры → ASRP LLC (Florida).
- [[biophotonic-patent]] — «Biophotonic Neurodiagnostic System», заявка **KZ 2025/1097.1**
  (формальная→по существу); нейродиагностический комплемент к Inspira-X, НЕ основной патент.
- Валидация Inspira-X: self-published статья, ASRP Science 2026, DOI **10.66082/asrp-2026-001**.
  ⚠️ НЕ путать с 10.33425/2690-8077.1119 (GFS Forecasting paper — задокументированная прошлая
  ошибка атрибуции). [[daat-crystal]] — премиум-когнитивное устройство под FBHFS.

## UAP
Тезис — не «мы реверс-инжинирили аппарат», а гипотезное поле: свести независимые архивы
(Lazar E-115/gravity-propulsion; Chernobrov время-пространство; JINR-Dubna реальный синтез E-115;
PURSUE федеральная дисклоза) + ECP+AI артефакт-study + генеалогия оборонных подрядчиков. Источники
подчёркивают: конвергенции — навигационные, НЕ взаимное подтверждение.

- [[uap-reverse-engineering]] — мультитрек (11 треков) «Reverse Engineering Hub»; ядро UAP-FRAG-001
  (ECP+AI, сессия ECP-2026-04-04, 7/10 точных совпадений, ⚠️ **скомпрометированная слепота у 2 из 3
  перципиентов**; AI/CV → биологический/коралловый класс материала, состав по RGB неопределим).
- Аутрич-цепочка (обе — LinkedIn Банченко, обе без ответа, НЕ коллаборация/признание):
  [[nswc-ihd]] / [[nswc-ihd-outreach]] (инженер R. Cardillo, пост Langley — «добавим в исследование»,
  intake-trigger). ⚠️ **Коллизия имён**: ex-директор NGA (2014–2019) [[robert-cardillo]] («Gabriella
  Rev A» framework) ≠ инженер NSWCIHD с тем же именем — разные люди.
- Архивы: [[bob-lazar]] (Track 2; S-4, element-115, Gravity-A/B; провал 5/5 OSINT-критериев) ·
  [[vadim-chernobrov]] (Track 3; Kosmopoisk, «Lovondatr» микро-темпоральные эксперименты) ·
  [[jinr-dubna]] (Track 4; с LLNL синтез E-115 2003, Moscovium 2016; интервью ASRP.media с
  анонимизированным представителем) · [[doe-los-alamos]] / [[us-doe-lanl]] (LANL: PURSUE R02 DOE-
  records; ⚠️ источник НЕ различает два лос-аламосских юр.лица — разбиение слуга = кураторское решение).
- **Element-115 = центральный кросс-архивный мост** (Tracks 1↔2↔4↔7): Lazar-lore «stable-115 fuel»
  (failed-validation) ↔ Dubna реальный синтез Moscovium (positive-control). Хаб самоконтролируемо их
  разделяет (`analysis/cross-archive-synthesis.md:15-17`) — референс-модель «navigational, not
  evidentiary»-дисциплины для всей экосистемы.
- ⚠️ **Graph-слой опережает аналитический корпус** (harvest 2026-07-13): `graph/build_blueprint.py`
  объявляет три нагрузочные связи — FBHFS = «scientific base» для UAP, Nolan = получатель core-hypothesis
  via Dalton (Feb 2026), Cortical Labs = «active negotiations 2026-Q2». Все три **существуют только в
  graph-метаданных** — grep по `analysis/`/`reports/`/`experiments/` = 0 хитов. → маркировать как
  *declared, undeveloped*; сверять backing в репо перед повышением глубины. Теория Pavlov (H-field/Finsler)
  в UAP **отсутствует** (50 «Pavlov»-хитов — всё физиолог Иван Павлов + топонимы); она локальна для
  platform-study, не распространяется в UAP. См. [[2026-07-13-uap-agricultural-ecosystem-relations]].

## Аутрич-таргеты (institution)
- [[cortical-labs]] · [[stanford-nolan]] · [[nci-nih]] · [[darpa]] · [[boeing]] · [[koniku]] ·
  [[neurable]] · [[paradromics]] · [[michael-j-fox-foundation]] · [[va]].

## Theory-anchors
- [[temporal-desynchronization]] — центральная патогенная гипотеза платформы: рак = десинхронизация
  кинетики биопроцессов (не классическое мутагенное повреждение), терапия = ре-синхронизация;
  коммуницирована Nolan/Stanford. Одиночный внутренний источник, confidence: medium.
- [[three-dimensional-time]] — формализм T₊/T₀/T₋, темпоральный бэкбон. **Внешняя** публикация
  (World Scientific), DOI **10.1142/S2424942425500045** — НЕ статья ASRP; DOI не сверен с журналом (TO VERIFY).
- [[channel-19-21-taxonomy]] — таксономия каналов H-field (17/19/21 + ch14 мутагенный); применяется
  в blood-plasma, биннится в agricultural RCT (direct/water/crystal/combined).
- [[hyperbolic-dispersion-cancer]] — внешняя рецензируемая статья hyperbolic-fields × онкология;
  **DOI не на учёте (TODO — найти + сверить)**; не результат ASRP.

> ⚠️ Внешние форки (`JOR_PYMC_V3_1`, `PLFM_RADAR`, биоакустика…) — не собственная память ASRP (§4.6).

## TO VERIFY (сводка harvest 2026-07-11 + расширение 2026-07-13)
- **FBHFS KZ 2025/1095.1** — стадия экспертизы. ⚠️ **Конфликт подтверждён 3-й независимой сверкой**
  (map → verify-platform → verify-agricultural): agricultural `README.md:33` безоговорочно
  «Substantive Exam / Экспертиза по существу» (единственное нагрузочное место в 146 файлах) vs platform
  «TO VERIFY». **Приоритет 1** — сверка с Kazpatent напрямую.
- **Agricultural quantitative (новое 2026-07-13)** — README/data говорят «0 quantitative», но
  `reports/2026-07-03_pattern-embedding-analysis/` уже имеет preliminary non-confirmatory числа
  (92.1%/p=0.001, +55% nuclear area, δ=0.52). Локальная правка канона выполнена (см. выше); репо-зазор
  между README и reports — investigate-later.
- **UAP graph-vs-corpus (новое 2026-07-13)** — 3 нагрузочные связи в `build_blueprint.py`
  (FBHFS=base, Nolan-handoff via Dalton, Cortical active-negotiations) без backing'а в `analysis/`.
  Не фабрикация (graph — легитимный слой), но declared-vs-developed gap; сверять перед повышением глубины.
- **GMS Kazpatent** — номера нет (`connected:false`), не выдумлять.
- **DOI**: hyperbolic-dispersion-cancer (не на учёте) · three-dimensional-time 10.1142/S2424942425500045
  (не сверен) · точные заголовки статей JIBF / Japan Journal (10.33425/2690-8077.1119) — плейсхолдеры.
- **OSF pre-registration** plants/fish-caviar (окно 2026-04-22 прошло) — факт регистрации не подтверждён.
- **Видимость** hyperbolic-platform: metadata «public # TO VERIFY» ↔ research-hub реестр «private».
- **Slug-варианты**: `hyperbolic-blood-plasma` (wikilink) ↔ `hyperbolic-field-blood-plasma` (metadata) — свести.
- **Emitter Programs** repo URL (private) · Inspira-X: список 22 методик + метрики статьи (только с DOI-страницы).
- **Agricultural crystal-arm** (новое 2026-07-13) — репо не утверждает, что treatment-кристалл = DAAT
  Crystal device (ambiguity); уточнить у владельца.
- **Coverage**: 8/13 study-хабов выверены map→verify; 6 пустых submodule'й (blood-plasma/saccharomyces/
  daat-crystal/emitter/qtdsa/axionetic) не заимплечены — их cross-связи пока только односторонние.

## Автодополнено линтом (сироты, привязанные к кластеру)
- [[astanahub-digital-bridge-2025]]
- [[cortical-labs-outreach]]
- [[ecp-2026-04-04-session]]
- [[gms-patent]]
- [[mjff-outreach]]
- [[nci-sbir-fy26]]
- [[nswc-ihd-outreach]]
- [[stanford-university]]
- [[us-doe-lanl]]
