---
title: "Cluster — R&D / Deep Tech"
title_ru: "Кластер — R&D / Deep Tech"
type: moc
lang: en
cluster: rnd
status: verified
updated: 2026-11-19
---

# ⚙️ R&D / Deep Tech

UAP reverse engineering, hyperbolic field studies, forecasting (GFS/GMS), нейроинтерфейсы,
биомед, hardware, AI. Самый связанный слой графа (хаб FBHFS/Hyperbolic Field).

## Источники кластера (sources/)
Субмодули с первичными документами кластера (описания — из `index.md` § Источники). Папка может быть пуста → `git submodule update --init --checkout --depth 1 sources/<x>`. 🔒 = PII, не цитировать · ⬜ = стаб без контента.
- `sources/research-hub` — реестр публикаций (DOI), 14 study-репо (`studies/`), PDF-отчёты (`reports/`), журнал. Здесь: study-репо `studies/<x>` (данные/протоколы), реестр публикаций, отчёты.
- `sources/legal/patents-hub` — патентный портфель: снимок кабинета Kazpatent, Atlant (вложенный субмодуль). Здесь: ground-truth статусов заявок: `patents/kazpatent/cabinet-status-2026-07-14.md`.
- `sources/ecosystem-map` — граф экосистемы (kumu), whitepaper, MONEY_FLOW, маркетинговая карта — исходник seed. Здесь: graph-слой (`graph/`), whitepaper.
- `sources/knowledge/presentations` — деки ASRP (master / research / investor), исходники и планы.
- `sources/website-content/tech` — извлечённый контент asrp.tech: team, patents, collaborations, chronology, projects. Здесь: страницы проектов `pages/projects/`.
- `sources/legal/grants` — ⬜ стаб: только README-спецификация грантов.

> **Роль этой карты.** Навигация + кросс-синтез со ссылками на канон. Данные/протоколы живут
> в study-репо (`sources/research-hub/studies/<x>`) и в реестре research-hub — здесь их НЕ
> дублируем. Провенанс у каждого пункта: DOI / номер патента / путь репо. Синтез собран harvest-
> проходом 2026-07-11 из вычекнутых study-репо; тяжёлые gitlink (blood-plasma 948 MB,
> saccharomyces 2.4 GB, daat-crystal, emitter) не тянуты — их выводы даны «как заявлено» в
> platform-синтезе, не сверены с сырыми данными.

## Ключевые сущности
Подробные карточки — в тематических секциях ниже (хаб Hyperbolic Field / FBHFS · GFS / GMS · нейроинтерфейсы / биомед · UAP · аутрич-таргеты · theory-anchors). Якоря секций: [[fbhfs-patent]] · [[gfs]] · [[gms]] · [[inspira-x]] · [[uap-reverse-engineering]].
Сущности кластера, не описанные в секциях ниже (описание = строка «Что» entity-страницы):
- [[cortical-labs-outreach]] — ⚠️ **Self-asserted, `external-unverified`** — 0 third-party подтверждений, контрагент не реагировал (claims-ledger C2; `investigations/2026-07-14-cortical-labs-verification.md`). Это НЕ подтверждённое партнёрство. Outreach playbook: capability built (Valeria reproduces) → repo published → LinkedIn content during DishBrain hype window → inbound → review (Q2 2026)
- [[ecp-2026-04-04-session]] — Internal session producing the dataset later cited in plasma study
- [[mjff-outreach]] — Feb 28 / Mar 2 2026 correspondence dates · no public signal yet
- [[nci-sbir-fy26]] — Submitted 22 Aug 2025 (Notice 75N91025R00005) · NCI cancelled October 2025 due to SBIR/STTR statutory-authorization expiry · materials retained for re-submission
- [[stanford-university]] — UAP-adjacent oncology research
- `cluster: rnd` во frontmatter, подробно — в других MOC:
  - [[drift-patent]] — Kazpatent · neurointegration isomorphic-resonance platform (ASRP.drift) · публично (сайт) — KZ 413554; **в кабинете Kazpatent — 2026/0347.1, стадия «Формальная экспертиза»**, дата подачи 12.11.2025 (cabinet snapshot 2026-07-14) · owner-ruling: перенумерация той же заявки (identifiers.md caveat h). Источник: `sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md`. (см. [[consciousness]], [[science]])
  - [[quantum-resistant-ledger]] — Quantum-resistant blockchain for secure transmission and storage of Mental Objects · substrate for Kapusta.money settlement layer (см. [[science]], [[consciousness]])

## Хаб Hyperbolic Field / FBHFS
Зонтичная платформа: один H-field/temporal-kinetics механизм → сдвиг кинетики в биологически
несвязанных субстратах (семена, плазма крови, дрожжи, автономная/когнитивная функция человека).
Именно эта кросс-субстратная конвергенция — уникальный тезис платформы; ни одно отдельное
под-исследование его не заявляет. Внешний theory-repo: study `hyperbolic-platform` (теор-зонтик).

- **Патент [[fbhfs-patent]]** — Fractal Biomedical Hyperbolic Field System, заявка **KZ 2025/1095.1**,
  держатель [[asrp-too-pnir-kazakhstan]] (BIN ***REMOVED***); научная база под [[daat-crystal]],
  [[asrp-fashion]], blood-plasma, agricultural. Это несущая связка семейства (у платформы своей
  публикации нет — она теоретико-синтетическая). ✅ **Статус СВЕРЁН (cabinet 2026-07-14):** FBHFS
  `2025/1095.1` = **Экспертиза по существу** (аутентифицированный кабинет `newcab.kazpatent.kz`) — см.
  [[identifiers]] caveat (h). Прежний конфликт источников (platform «TO VERIFY» vs README «по существу»)
  разрешён в пользу cabinet-ground-truth. Коммерческая продуктизация → **HFAS** ([[commerce]], 4 draft-сделки).
  (prov: analysis/fbhfs-patent.md + patents-hub cabinet-status)
- Исследования (активные): [[hyperbolic-agricultural]] (RCT протокол v8.3: 13 групп × 6 культур ×
  8 субстратов вкл. Mars/Moon-реголит JSC Mars-1/LMS-1, 15 600 семян, каналы 17/19/21 + ch14 мутагенный;
  **двухслойный статус**: README/data — protocol-complete, наблюдательно, «0 quantitative»; но
  `reports/2026-07-03_pattern-embedding-analysis/` уже содержит preliminary non-confirmatory числа
  (LogReg 92.1% / permutation-p=0.001, nuclear area fraction +55%, coherence δ=0.52), не влитые в
  README-резюме; cross-study мост — консультант Olesya Chirkova «Blood plasma methodology» в росте;
  space-agriculture — distinctive scope, historical-context NASA Veggie/Chang'e-4/Lunar Palace 1/BIOS-3) ·
  [[hyperbolic-blood-plasma]] (воспроизв. Ovseannicova single-operator → драйвер входа к Cortical Labs;
  анализ Zmiienko; T₊/T₀/T₋ фото → Nolan; ECP-2026-04-04; ⚠️ Cortical/Nolan/ECP — **graph-only,
  0 хитов в 554 файлах хаба** (bilateral-verify 2026-07-13); OSF `osf.io/8q42f`, DOI 10.17605/OSF.IO/GWA9E;
  README quantitative-forward: p=0.027, −37%/−42%/+28%/+113% effects) · [[hyperbolic-saccharomyces]]
  (**CH17 +83% cell count** superiority, cycles 2–3, preliminary non-confirmatory; ⚠️ ранее в каноне
  значилось «group-2 superiority» — group-2 был провальным spilled-сэмплом, не headline; canonical
  claim «lab arcanum12th.education» — **0 хитов в 2051 файле**, memory-only) · [[hyperbolic-daat-crystal]]
  (протокол EEG/HRV/GSR/autonomic, валидирует DAAT Crystal; bilateral-confirmed Inspira-X bundle
  §"InspirA-X Connection"; Cyprus Research Institute collab pending; статус: recruitment, данных нет) ·
  hyperbolic-emitter-programs (future entity; ⚠️ **reclassified 2026-07-13**: содержит **эзотерические аудио-терапевтические
  MP3** — Adam Kadmon «human egregore» calibration, Muladhara chakra healing, kidney «G-channel» — **НЕ
  emitter control software**, как значилось в sibling-таблицах; visibility: **public**, не «private TO VERIFY»)
- Планируемые (репо нет): [[hyperbolic-plants]] · [[hyperbolic-fish-caviar]] — OSF-preregistration
  заявлена 2026-04-22, ✅ **факт регистрации ПОДТВЕРЖДЁН** (`osf.io/Jgt3h` = `10.17605/OSF.IO/JGT3H`
  резолвится 200, direct-verify 2026-07-14; → [[identifiers]]).
- Hardware: hiperbolic-generator (future entity; .3mf эмиттеры) · qtdsa (future entity; биохрональная сенсорная линия;
  ⚠️ submodule пуст — 1 файл `.git`, 0 контента; «biochronal sensor line» unverifiable без репо-контента).

## GFS / GMS (экономика сознания)
Слоёный стек, один общий whitepaper. **GMS = субстрат/маркетплейс** (токенизация «Mental Objects»,
биржа, реестр прав); **GFS = форкаст-слой поверх**. Пайплайн: [[arcanum12th-education]] (сырая
биодата) + [[arcanum12th-bot]] (дневник снов + биосенсоры) → GFS 5-pass пайплайн → форкасты на
  ASRP.exchange, расчёт в Kapusta.money поверх QRL. ⚠️ **Provenance-caveat (harvest 2026-07-13):**
  этот операционный claim подтверждён только концептуально (Banchenko-Technology paper DOI
  10.33425/2690-8077.1119 + app-store sentiment pipeline в arcanum12th-documents), **не** в архиве —
  zero biosensor/biodata/Pinecone хитов across 65 docs. Роль arcanum12th-bot dream-diary→GFS —
  seed-memory-derived, TO VERIFY (см. education.md:54-58). Pinecone-стек озвучен в прессе (tproger
  2023-06-16, Kapustin), но пресса **не называет его GFS**.
ASRP.exchange, расчёт в Kapusta.money поверх QRL (quantum-resistant ledger).

- [[gfs]] — Global Forecasting System: сны + биосенсоры → прогноз социо/гео/эконом-событий (B2G/B2B),
  живой версионируемый продукт (API, 5-pass: Event→Sphere→NAICS→News→Verification, FAISS, GDELT).
  ⚠️ Имя: 2018 US Copyright **TXu002114560** = «Global **Foresight** System»; текущий продукт =
  «Global **Forecasting** System» — источники трактуют как тот же GFS (эволюция имени); коллизия с
  NOAA «Global Forecast System». (prov: studies/global-forecasting-system/…/MASTER_product.md)
  ⚠️ **Re-verified 2026-08-11** (сплошная реконсиляция организации, GFS study Трек 4) — **три поправки
  к строке выше**: (1) **«живой API» больше не верно** — `/gfs-api` → **410 Gone** с 2026-08-06
  (security-fix: неаутентифицированный прокси, ~77 маршрутов, `POLYMARKET_PRIVATE_KEY` в env);
  заменивший NestJS-сервис жив, но среди его **33 операций нет ни одного analyze/forecast-маршрута** —
  модуль `forecast-requests` описан спекой и не построен (→ [[claims-ledger]] **C9**);
  (2) **«5-pass» — не число из кода**, а пересчёт буллетов продуктовой страницы: в организации
  сосуществуют **пять** схем нумерации, «Pass 5» имеет **пять** референтов, единого честного числа
  сегодня нет — стабильны только стадии 1–4 (**C9**); (3) **биосенсорный вход кодом не подтверждён** —
  `/analyze` принимает только free-text (**C10**; ниже уже стоял self-flag, теперь проверено на коде).
- [[gms]] — Global Mental System: мета-кластер/субстрат + маркетплейс, объединяет 5 проектов
  (GFS, Arcanum12th, ASRP.science, ASRP.dance/art, ASRP.exchange) токенизацией состояний сознания.
  Своей публикации/кода/API нет — координирующая роль. (prov: studies/gms/…/MASTER_gms-ecosystem.md)
  ✅ **Подтверждено на коде и проде 2026-08-11** (адверсариальная проверка): дизайна Mental Object /
  QRL / токена Kapusta не реализует ничто — сплошной обход манифестов 220 репо по 15 chain-библиотекам
  + `.sol`/`.vy` дал **0 хитов**; 53 «неочевидных» репо и 6 личных аккаунтов проверены; Polkadot-след
  из Devpost — тупик. ⚠️ **Но формулировку пришлось сузить:** код подписи кошелька и биржевого расчёта
  в организации **есть** — в `gfs-model/app/services/betting/` (реальный приватный ключ, Polymarket,
  `chain_id=137`, таблица `dream_bets`). Это фича **GFS**, нулевое пересечение с брендингом Kapusta/GMS
  (→ **C14**). Верная формулировка: «нет кода, реализующего дизайн GMS», а не «блокчейн-кода нет».
- [[gfs-patent]] — заявка **KZ 2025/1096.1**, держатель ASRP ТОО ПНИР; защищает incentive-механизм
  (точность прогноза ↔ кредит Kapusta). (prov: GFS study catalog/identifiers.md)
  ⚠️ **2026-08-11:** в самой заявке **заявители — три физлица** (Овсянникова, Банченко, Капустин), ТОО —
  только адрес для переписки, документа об уступке не найдено (→ **C13**). Первая заявка
  **KZ 329742 (2024/1018.1) отозвана 2025-04-01**, переподана как KZ 412106 (2025/1096.1); дата подачи по кабинету Kazpatent — **2025-11-07** (README патент-репо: 08.11).
  Защищаемый incentive-механизм (точность ↔ кредит Kapusta) **в коде не реализован** (→ **C11**).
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
  держатель ASRP ТОО ПНИР. ⚠️ Не в этом кабинете — ✅ owner-ruling 2026-07-15: **в другом патентном
  месте/аккаунте** (существует, материалы pending; см. identifiers caveat h).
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
- [[three-dimensional-time]] — формализм T₊/T₀/T₋, темпоральный бэкбон. **Внешняя** публикация:
  «Three-Dimensional Time: A Mathematical Framework for Fundamental Physics», Gunther Kletetschka,
  *Reports in Advances of Physical Sciences* (World Scientific, 2025), DOI **10.1142/S2424942425500045**
  — ✅ верифицировано через Crossref 2026-07-14; НЕ статья ASRP.
- [[channel-19-21-taxonomy]] — таксономия каналов H-field (17/19/21 + ch14 мутагенный); применяется
  в blood-plasma, биннится в agricultural RCT (direct/water/crystal/combined).
- [[hyperbolic-dispersion-cancer]] — внешняя рецензируемая статья hyperbolic-fields × онкология:
  «Evaluating Hyperbolic Dispersion Materials for Cancer Detection», Zafar & Iatsunskyi, *Biosensors*
  (MDPI, 2023), DOI **10.3390/bios13060595** — ✅ верифицировано через Crossref 2026-07-14 (near-verbatim
  title-match); не результат ASRP.

> ⚠️ Внешние форки (`JOR_PYMC_V3_1`, `PLFM_RADAR`, биоакустика…) — не собственная память ASRP (§4.6).

## Сущности из харвеста источников (2026-11, draft)

Добавлены из кандидатов харвеста публикаций и study-репозиториев; не из граф-seed, владельцем не утверждены.

- [[hyperbolic-field-theory]] — Теоретическая рамка всей линии FBHFS: гиперболическая (финслерова) геометрия поля, восходящая к работам Д
- [[hyperbolic-field-platform]] — Зонтичный теоретико-синтетический репозиторий гиперболической платформы: общий механизм T₊/T₀/T₋ для семян, плазмы, дрожжей и когнитивных тестов
- [[hyperbolic-emitter-programs]] — Каталог аудиопрограмм (MP3/M4A) для излучателей гиперболического поля, организованный по «древу сефирот»: 8 активных программ, 138 файлов
- [[qtdsa]] — Концепт-спецификация детектора нестабильности массива осцилляторов (FPGA + TDC, цель ≤10–50 пс, 8–64 каналов)
- [[grivtsova-method]] — ЭЭГ→аудио альфа-нейротренинг И
- [[strategy-medical-center]] — Центр И
- [[neiry]] — Производитель ЭЭГ-нейроинтерфейсов (neiry.ru)
- [[rebis]] — Разработчик неинвазивных нейроинтерфейсов (rebis.site
- [[dna-resonance-research-foundation]] — Внешняя аффилиация И
- [[pub-chrono-regulatory]] — Статья журнала ASRP Science, DOI 10.66082/asrp-2026-003 (собственный префикс ASRP

## Связанные реестры и обзоры
- [maps/overview.md](../overview.md) — обзор: чем занимается ASRP, как работает экосистема, 18 проектов сайта.
- [maps/publication-lineage.md](../publication-lineage.md) — линия публикаций: что на чём стоит.
- [identifiers](../../materials/identifiers.md) — DOI, Kazpatent / PCT (+ caveat h), OSF.
- [claims-ledger](../../materials/claims-ledger.md) — C2 (Cortical Labs), C9–C14 (GFS / GMS: код vs заявления).
- [glossary](../../materials/glossary.md) — концепции и именные методы · [chronology](../../materials/chronology.md) — даты.
- [GFS — Founder Catalyst 2026 deck](../../materials/presentations/gfs-founder-catalyst-2026/README.md) — презентация GFS (EN/RU).
- [hub-drafts/README](../hub-drafts/README.md) — черновики relation-синтезов (UAP, agricultural, blood-plasma, saccharomyces; не канон).
- Связи и упоминания в источниках: [relations-ledger](../../materials/relations-ledger.md) (A→B с path:line) · [evidence-map](../../materials/evidence-map.md) (сущность → документы) · [aliases](../../materials/aliases.md) (написания в текстах).

## Открытые вопросы / TO VERIFY
_Сводка: harvest 2026-07-11 + расширение 2026-07-13._
- ✅ **FBHFS KZ 2025/1095.1 — РАЗРЕШЕНО 2026-07-14** (было приоритет-1). Аутентифицированный кабинет
  `newcab.kazpatent.kz` (org-tool + ЭЦП): **Экспертиза по существу** (в работе). Прежний конфликт
  (3 хаба «по существу» vs blood-plasma «Подан» vs platform «TO VERIFY»; ни один не цитировал Kazpatent-
  первоисточник, только self-published GitHub) — снят cabinet-ground-truth. Подача 2025-11-07. → [[identifiers]] caveat (h).
- **Agricultural quantitative (новое 2026-07-13)** — README/data говорят «0 quantitative», но
  `reports/2026-07-03_pattern-embedding-analysis/` уже имеет preliminary non-confirmatory числа
  (92.1%/p=0.001, +55% nuclear area, δ=0.52). Локальная правка канона выполнена (см. выше); репо-зазор
  между README и reports — investigate-later.
- **UAP graph-vs-corpus (новое 2026-07-13)** — 3 нагрузочные связи в `build_blueprint.py`
  (FBHFS=base, Nolan-handoff via Dalton, Cortical active-negotiations) без backing'а в `analysis/`.
  Не фабрикация (graph — легитимный слой), но declared-vs-developed gap; сверять перед повышением глубины.
- **GMS Kazpatent** — номера нет (`connected:false`), не выдумлять.
- **DOI** ✅ (оба сверены 2026-07-14): hyperbolic-dispersion-cancer `10.3390/bios13060595` ·
  three-dimensional-time `10.1142/S2424942425500045` (Kletetschka, World Scientific). Остаются плейсхолдеры:
  точные заголовки статей JIBF / Japan Journal (10.33425/2690-8077.1119).
- **OSF pre-registration** plants/fish-caviar (окно 2026-04-22 прошло) — ✅ факт регистрации подтверждён 2026-07-14 (`materials/identifiers.md`, `10.17605/OSF.IO/JGT3H`).
- **Видимость** hyperbolic-platform: metadata «public # TO VERIFY» ↔ research-hub реестр «private».
- **Slug-варианты**: `hyperbolic-blood-plasma` (wikilink) ↔ `hyperbolic-field-blood-plasma` (metadata) — свести.
- **Emitter Programs** repo URL (private) · Inspira-X: список 22 методик + метрики статьи (только с DOI-страницы).
- **Agricultural crystal-arm** (новое 2026-07-13) — репо не утверждает, что treatment-кристалл = DAAT
  Crystal device (ambiguity); уточнить у владельца.
- **Coverage**: 14/14 study-хабов выверены map→verify (6 submodule'й подняты 2026-07-13: blood-plasma/
  saccharomyces/daat-crystal/emitter-programs/qtdsa/axionetic-art; qtdsa — пустой stub). Пресса 29/29,
  arcanum12th-documents 65/65 картографированы. См. [[2026-07-13-press-knowledge-drift-bilateral]].
- **NEW edge (bilateral 2026-07-13):** axionetic-art (future entity) ↔ [[uap-reverse-engineering]] —
  `TECHNICAL_SPECIFICATION.md:48-53`: *«Create a bridge for technology-art exchange with other
  civilizations (including UAP/extraterrestrial representatives)»*. Нагрузочная стратегическая цель ASRP.art,
  ранее отсутствовала в UAP-кластере.
- **Press coverage asymmetry:** весь R&D/deep-tech слой (GFS/GMS/hyperbolic/DAAT/Inspira-X/UAP/патенты)
  имеет **ZERO** verbatim-прессового подкрепления. Пресса = одноосный Banchenko/lucid-dreaming нарратив
  (Banchenko во всех 29 записях, Kapustin в 6). См. [[2026-07-13-press-knowledge-drift-bilateral]] §A.
- **Arcanum12th → GFS:** операциональный claim *«raw biodata + dream diary + biosensors → 5-pass
  pipeline»* (rnd.md выше) **живёт только в памяти** — архив даёт **zero** biosensor/biodata/Pinecone
  хитов across 65 docs; только концептуальная связь (Banchenko-Technology paper + app-store pipeline).
