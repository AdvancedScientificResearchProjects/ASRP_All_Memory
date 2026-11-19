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
>
> **Сверка 2026-11-19.** Тексты всех 14 study-репо, журнала и 7 патент-репо теперь прочитаны — см. досье
> `maps/studies/*.md` и `maps/patents/*.md` (перечень — в конце § Ключевые сущности). Ниже устаревшие формулировки
> исправлены с указателем на досье; метки **[факт] / [заявлено] / [дизайн]** — как в [overview](../overview.md).
> Данные, скрипты и PDF по-прежнему не читались — числа цитируются «как заявлено в отчётах репо».

## Ключевые сущности
Подробные карточки — в тематических секциях ниже (хаб Hyperbolic Field / FBHFS · GFS / GMS · нейроинтерфейсы / биомед · UAP · аутрич-таргеты · theory-anchors). Якоря секций: [[fbhfs-patent]] · [[gfs]] · [[gms]] · [[inspira-x]] · [[uap-reverse-engineering]].
Сущности кластера, не описанные в секциях ниже (описание = строка «Что» entity-страницы):
- [[cortical-labs-outreach]] — ⚠️ **Self-asserted, `external-unverified`** — 0 third-party подтверждений, контрагент не реагировал (claims-ledger C2; `investigations/2026-07-14-cortical-labs-verification.md`). Это НЕ подтверждённое партнёрство. Outreach playbook: capability built (Valeria reproduces) → repo published → LinkedIn content during DishBrain hype window → inbound → review (Q2 2026)
- [[ecp-2026-04-04-session]] — сессия ECP 2026-04-04: по UAP-репо — завершённая ECP-сессия по артефакту UAP-FRAG-001 (`sources/research-hub/studies/uap-reverse-engineering/README.md:148`); **[заявлено]** «дала датасет плазмы» — плазменные данные собраны 2026-01-24…02-07, метки ECP в плазменном репо нет, хотя статья `10.66082/asrp-2026-003` называет датасет плазмы «ECP-2026-04-04» → claims-ledger C28
- [[mjff-outreach]] — Feb 28 / Mar 2 2026 correspondence dates · no public signal yet
- [[nci-sbir-fy26]] — Submitted 22 Aug 2025 (Notice 75N91025R00005) · NCI cancelled October 2025 due to SBIR/STTR statutory-authorization expiry · materials retained for re-submission
- [[stanford-university]] — **[заявлено]** UAP-adjacent oncology research (формулировка seed). В UAP-корпусе онкологической гипотезы и T₊/T₀/T₋-фото нет; Nolan там — только автор PiAS-статьи в каталоге литературы (`maps/studies/uap-reverse-engineering.md`; claims-ledger C22)
- `cluster: rnd` во frontmatter, подробно — в других MOC:
  - [[drift-patent]] — заявка Kazpatent **2026/0347.1** (вх. № KZ 413554 — тот же объект; по решению владельца — «перенумерация», caveat h; по документам 413554 — допрегистрационный номер), краткое название в заявке «ПНИРдрифт»; **подана 2026-03-24** по запросу ведомства (кабинетные «12.11.2025» — дата оплаты пошлины); стадия по кабинету 2026-07-14 — формальная экспертиза; заявители — два физлица; ⚠️ **срок ответа на запрос о патентном поверенном истёк 2026-08-18, исход неизвестен**. → [досье](../patents/drift.md), `materials/identifiers.md` § Kazpatent. (см. [[consciousness]], [[science]])
  - [[quantum-resistant-ledger]] — **[дизайн]** Quantum-resistant blockchain for secure transmission and storage of Mental Objects; «substrate for Kapusta.money settlement layer» — формулировка seed, ни одним источником не подтверждена (claims-ledger C25, C14) (см. [[science]], [[consciousness]])

### Досье первичных источников (2026-11-19; «что говорит сам репозиторий», с путями)
Исследования:
- [hyperbolic-platform](../studies/hyperbolic-platform.md) — теоретико-синтетический зонтик [[hyperbolic-field-platform]]; своих данных нет, источник непроверенных заявлений о Cortical/Nolan/ECP.
- [hyperbolic-blood-plasma](../studies/hyperbolic-blood-plasma.md) — [[hyperbolic-blood-plasma]]: 7 доноров, 101 фото; «suggestive but inconclusive».
- [hyperbolic-saccharomyces](../studies/hyperbolic-saccharomyces.md) — [[hyperbolic-saccharomyces]]: CH17 +83% в 2 циклах из 3, цикл 1 с обратным знаком.
- [hyperbolic-agricultural](../studies/hyperbolic-agricultural.md) — [[hyperbolic-agricultural]]: протокол RCT v8.3 не исполнен; предварительные фото-отчёты.
- [hyperbolic-daat-crystal](../studies/hyperbolic-daat-crystal.md) — [[hyperbolic-daat-crystal]]: пакет протоколов, людей не набирали.
- [hyperbolic-emitter-programs](../studies/hyperbolic-emitter-programs.md) — [[hyperbolic-emitter-programs]]: каталог аудиопрограмм по «древу сефирот».
- [qtdsa](../studies/qtdsa.md) — [[qtdsa]]: README-ТЗ метрологического детектора; связь с H-полем репо отрицает.
- [global-forecasting-system](../studies/global-forecasting-system.md) — [[gfs]]: 4 трека, реконсиляция кода и прода (C9–C14).
- [gms](../studies/gms.md) — [[gms]]: архитектура по whitepaper, кода/API нет.
- [inspira-x](../studies/inspira-x.md) — [[inspira-x]]: хаб + статья N=77.
- [asrp-drift](../studies/asrp-drift.md) — [[asrp-drift]]: синтез data-pack, кода и данных нет.
- [axionetic-art](../studies/axionetic-art.md) — [[asrp-art]]: спецификация и аудит, не платформа.
- [uap-reverse-engineering](../studies/uap-reverse-engineering.md) — [[uap-reverse-engineering]]: 11 треков; аутрич в репо не документирован.
- [banchenko-dream-research](../studies/banchenko-dream-research.md) — [[banchenko-dream-research]]: три трека линии сновидений.
- [asrp-science-journal](../studies/asrp-science-journal.md) — [[asrp-science]]: 3 статьи с DOI `10.66082/…`, вкл. первую по H-полю ([[pub-chrono-regulatory]]).

Патентные заявки (выданных патентов нет):
- [fbhfs](../patents/fbhfs.md) — [[fbhfs-patent]] KZ 2025/1095.1, экспертиза по существу.
- [gfs](../patents/gfs.md) — [[gfs-patent]] KZ 2025/1096.1, экспертиза по существу; предшественник отозван.
- [biophotonic](../patents/biophotonic.md) — [[biophotonic-patent]] KZ 2025/1097.1, экспертиза по существу.
- [inspira-x](../patents/inspira-x.md) — [[inspira-x-patent]] KZ 2025/0914.1, формальная экспертиза пройдена 2025-12-11.
- [axionetic](../patents/axionetic.md) — [[axionetic-patent]] KZ 2025/0592.1; PCT-заявка считается изъятой с 2026-05-12.
- [drift](../patents/drift.md) — [[drift-patent]] KZ 2026/0347.1; срок ответа ведомству истёк 2026-08-18.
- [body-food](../patents/body-food.md) — [[body-food-patent]]: только US Copyright, заявка Kazpatent не подтверждена.

## Хаб Hyperbolic Field / FBHFS
Зонтичная платформа: один H-field/temporal-kinetics механизм → сдвиг кинетики в биологически
несвязанных субстратах (семена, плазма крови, дрожжи, автономная/когнитивная функция человека).
Именно эта кросс-субстратная конвергенция — уникальный тезис платформы; ни одно отдельное
под-исследование его не заявляет. Внешний theory-repo: study `hyperbolic-platform` (теор-зонтик).

- **Патентная заявка [[fbhfs-patent]]** — Fractal Biomedical Hyperbolic Field System, заявка **KZ 2025/1095.1**;
  **[факт]** заявители — три физлица-сооснователя, [[asrp-too-pnir-kazakhstan]] (BIN ***REMOVED***) — только адрес
  переписки, уступки нет (прежнее «держатель ТОО» снято — [досье](../patents/fbhfs.md), claims-ledger C15).
  **[заявлено]** научная база под [[daat-crystal]], [[asrp-fashion]], blood-plasma, agricultural — в тексте заявки
  ни DAAT, ни одежда, ни плазма не упомянуты; связь с плазмой/кристаллами есть только в README/issue патент-репо.
  Это несущая связка семейства (у платформы своей публикации нет — она теоретико-синтетическая; первая публикация
  линии — самиздат-отчёт [[pub-chrono-regulatory]], 2026-07-19). ⚠️ 2026-05-18 ведомство потребовало назначить
  патентного поверенного РК — исход неизвестен (`materials/identifiers.md` § Kazpatent). ✅ **Статус СВЕРЁН (cabinet 2026-07-14):** FBHFS
  `2025/1095.1` = **Экспертиза по существу** (аутентифицированный кабинет `newcab.kazpatent.kz`) — см.
  [[identifiers]] caveat (h). Прежний конфликт источников (platform «TO VERIFY» vs README «по существу»)
  разрешён в пользу cabinet-ground-truth. Коммерческая продуктизация → **HFAS** ([[commerce]], 4 draft-сделки).
  (prov: analysis/fbhfs-patent.md + patents-hub cabinet-status)
- Исследования («активные» — ярлык сайта; фактическая стадия у каждого — в досье): [[hyperbolic-agricultural]] (RCT протокол v8.3: 13 групп × 6 культур ×
  8 субстратов вкл. Mars/Moon-реголит JSC Mars-1/LMS-1, 15 600 семян, каналы 17/19/21 + ch14 мутагенный;
  **двухслойный статус**: README/data — protocol-complete, наблюдательно, «0 quantitative»; но
  `reports/2026-07-03_pattern-embedding-analysis/` уже содержит preliminary non-confirmatory числа
  (LogReg 92.1% / permutation-p=0.001, nuclear area fraction +55%, coherence δ=0.52), не влитые в
  README-резюме; cross-study мост — консультант Olesya Chirkova «Blood plasma methodology» в росте;
  space-agriculture — distinctive scope, historical-context NASA Veggie/Chang'e-4/Lunar Palace 1/BIOS-3;
  ⚠️ **2026-11-19 ([досье](../studies/hyperbolic-agricultural.md), claims-ledger C21):** статус репо — «Protocol Complete,
  Equipment Setup Pending», RCT не исполнен; слов «field trial», «Day 4», «double-blind» и HFAS в репо нет. Сверх
  отчёта 03.07 в репо есть: exp29 (2×2, на стадии закладки эффекта нет), LLM-пилот по редису 10/10 при
  неподтверждающих пиксельных метриках, отчёт 02.07 по зелёности, **слепая LLM-панель 51 % и невоспроизведение
  зелёности** на большом наборе, перцепиентный сеанс, партия 08.07; вывод отчёта 03.07 — «не доказательство эффекта
  обработки». Смысл каналов 17/19/21 в этом репо не раскрыт, определён только канал 14 («мутагенный»)) ·
  [[hyperbolic-blood-plasma]] (воспроизв. Ovseannicova single-operator → драйвер входа к Cortical Labs;
  анализ Zmiienko; T₊/T₀/T₋ фото → Nolan; ECP-2026-04-04; ⚠️ Cortical/Nolan/ECP — **graph-only,
  0 хитов в 554 файлах хаба** (bilateral-verify 2026-07-13); OSF `osf.io/8q42f`, DOI 10.17605/OSF.IO/GWA9E;
  README quantitative-forward: p=0.027, −37%/−42%/+28%/+113% effects;
  ⚠️ **2026-11-19 ([досье](../studies/hyperbolic-blood-plasma.md), claims-ledger C19, C28):** n = 7 доноров, 101 фото,
  19 триплетов от 5 доноров; сбор 2026-01-24…02-07 — датасет не может быть «ECP-2026-04-04», первоисточник прозы о
  Cortical/Nolan/ECP — platform-синтез, сам помечающий её external-unverified; в протоколе только каналы 0/19/21 (17 и 14
  нет); −37%/−42% получены детектором с «95%+ false positive rate», p=0.027 — один прогон на 19 триплетах, итог
  CV-отчёта — «suggestive but inconclusive»; OSF-регистрация рамочная и датирована днём позже первой сессии; плановая
  журнальная публикация (апрель–май 2026) не вышла) · [[hyperbolic-saccharomyces]]
  (**CH17 +83% cell count** superiority, cycles 2–3, preliminary non-confirmatory; ⚠️ ранее в каноне
  значилось «group-2 superiority» — group-2 был провальным spilled-сэмплом, не headline; canonical
  claim «lab arcanum12th.education» — **0 хитов в 2051 файле** study-репо; ⚠️ 2026-11-19: статья `10.66082/asrp-2026-003`
  сама пишет «at arcanum12th.education, the April 2026 cohort» (`sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:67`) —
  т.е. claim не memory-only, а заявление авторов, не подкреплённое репо;
  ⚠️ **2026-11-19 ([досье](../studies/hyperbolic-saccharomyces.md), claims-ledger C20):** +83% — счёт клеток на статичных
  полях 100×, **не** кинетика ферментации (OD600/окрашивание/ферментация — pending); счёт держится на N=2 циклах,
  **цикл 1 инвертирует порядок (CH21 +74%)**, CH21 −21%, гипотеза CH19 не поддержана; провален один образец `2-0-P1`, а не
  «группа 2»; CH14 здесь нет, есть комбинированная группа CH17+CH19 (в README, но не в пре-регистрации и не в данных);
  OSF `osf.io/vxkum` 2026-04-04, непубличная) · [[hyperbolic-daat-crystal]]
  (**[дизайн]** протокол: эмиттер-кристаллы vs идентичный sham, AB/BA-кроссовер, первичная точка ln RMSSD (HRV), N≥40;
  ⚠️ прежнее «валидирует DAAT Crystal» **снято**: репо — пакет протоколов, «no human-subject data has been collected
  yet», «not a medical device», чек-лист готовности весь Open, этическое одобрение не получено; «bilateral-confirmed
  Inspira-X bundle» тоже снято — Inspira-X «not operated during any v2.0 session», стек в исследовании не комбинируется;
  OSF `osf.io/m9h6g`; Cyprus Research Institute collab pending; статус: recruitment, данных нет →
  [досье](../studies/hyperbolic-daat-crystal.md), claims-ledger C16) ·
  [[hyperbolic-emitter-programs]] (⚠️ **reclassified 2026-07-13**: содержит **аудиопрограммы (MP3/M4A)** — **НЕ
  emitter control software**, как значилось в sibling-таблицах. 2026-11-19 ([досье](../studies/hyperbolic-emitter-programs.md)):
  суть подтверждена, но слов «egregore» и «healing» в текущей редакции нет — Adam Kadmon описан как «species-level
  reference field… baseline calibration», Muladhara — «Field program for the… Root centre»; репо реорганизован
  2026-11-10 по «древу сефирот»: 22 канала + 11 сефирот, 8 активных / 35 резервных программ, архив RAW_DATA, активны
  каналы 14/17/19 и DAAT-1, канал 21 — «Reserved slot — audio pending»; железа, прошивок и результатов нет.
  Видимость: канон противоречил сам себе (public / private) — репо её не сообщает, объявлена только проприетарная
  лицензия → **не установлено**)
- Планируемые (репо нет): [[hyperbolic-plants]] · [[hyperbolic-fish-caviar]] — OSF-preregistration
  заявлена 2026-04-22, ✅ **факт регистрации ПОДТВЕРЖДЁН** (`osf.io/Jgt3h` = `10.17605/OSF.IO/JGT3H`
  резолвится 200, direct-verify 2026-07-14; → [[identifiers]]).
- Hardware: hiperbolic-generator (future entity; .3mf эмиттеры) · [[qtdsa]] — ⚠️ **исправлено 2026-11-19**
  ([досье](../studies/qtdsa.md), claims-ledger C24): это **не** «биохрональная сенсорная линия» и **не** часть
  гиперболического семейства — репо описывает метрологический «hardware/metrology concept» (детектор нестабильности
  массива осцилляторов) и сам пишет, что, в отличие от Hyperbolic Field-исследований, не привязан ни к одной заявке
  ASRP в Kazpatent. Сабмодуль больше не пуст: один README (409 строк ТЗ); аппаратуры, прошивки, данных, патента,
  DOI и OSF нет — **[дизайн]**.

## GFS / GMS (экономика сознания)
Слоёный стек, один общий whitepaper. **GMS = субстрат/маркетплейс** (токенизация «Mental Objects»,
биржа, реестр прав); **GFS = форкаст-слой поверх**. Пайплайн: [[arcanum12th-education]] (сырая
биодата) + [[arcanum12th-bot]] (дневник снов + биосенсоры) → GFS 5-pass пайплайн → форкасты на
  ASRP.exchange, расчёт в Kapusta.money (**[дизайн]**; «поверх QRL» — не подтверждено ни одним источником, C25).
  ⚠️ **Provenance-caveat (harvest 2026-07-13):**
  этот операционный claim подтверждён только концептуально (Banchenko-Technology paper DOI
  10.33425/2690-8077.1119 + app-store sentiment pipeline в arcanum12th-documents), **не** в архиве —
  zero biosensor/biodata/Pinecone хитов across 65 docs. Роль arcanum12th-bot dream-diary→GFS —
  seed-memory-derived, TO VERIFY (см. education.md:54-58). Pinecone-стек озвучен в прессе (tproger
  2023-06-16, Kapustin), но пресса **не называет его GFS**.
  ⚠️ **2026-11-19:** строка «ASRP.exchange, расчёт в Kapusta.money поверх QRL» отсюда снята как факт: study-репо GMS —
  «No source states that Kapusta.money itself runs on the QRL» (`sources/research-hub/studies/gms/analysis/ecosystem-relations.md:198`); по
  реконсиляции GFS ничего из этого не реализовано (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:50-53`)
  → claims-ledger C25; досье [gms](../studies/gms.md), [global-forecasting-system](../studies/global-forecasting-system.md).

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
  Досье 2026-11-19 ([global-forecasting-system](../studies/global-forecasting-system.md)) согласно с C9–C14 по всем шести строкам;
  добавляет: второй вход `asrp.tech/public-graphql` — «probably dead», но не проверен без доступа к серверу; ярлык сайта
  «Active» при выключенной с 2026-08-06 продуктовой плоскости.
- [[gms]] — Global Mental System: мета-кластер/субстрат + маркетплейс, объединяет 5 проектов
  (GFS, Arcanum12th, ASRP.science, ASRP.dance/art, ASRP.exchange) токенизацией состояний сознания.
  Своей публикации/кода/API нет — координирующая роль. (prov: studies/gms/…/MASTER_gms-ecosystem.md)
  Статус — три разных ярлыка: сайт researches «Development», study-репо «Preliminary», страница продукта «Active, 2023–2026»
  ([досье](../studies/gms.md)). [[rebis]] указан партнёром по нейроинтерфейсам для GMS и ASRP.art, но самим study-репо
  понижен до тематической связи: в архитектурных файлах GMS отсутствует (`sources/research-hub/studies/gms/analysis/ecosystem-relations.md:250-259`).
  ✅ **Подтверждено на коде и проде 2026-08-11** (адверсариальная проверка): дизайна Mental Object /
  QRL / токена Kapusta не реализует ничто — сплошной обход манифестов 220 репо по 15 chain-библиотекам
  + `.sol`/`.vy` дал **0 хитов**; 53 «неочевидных» репо и 6 личных аккаунтов проверены; Polkadot-след
  из Devpost — тупик. ⚠️ **Но формулировку пришлось сузить:** код подписи кошелька и биржевого расчёта
  в организации **есть** — в `gfs-model/app/services/betting/` (реальный приватный ключ, Polymarket,
  `chain_id=137`, таблица `dream_bets`). Это фича **GFS**, нулевое пересечение с брендингом Kapusta/GMS
  (→ **C14**). Верная формулировка: «нет кода, реализующего дизайн GMS», а не «блокчейн-кода нет».
- [[gfs-patent]] — заявка **KZ 2025/1096.1** (вх. № KZ 412106); ⚠️ прежнее «держатель ASRP ТОО ПНИР» **снято** —
  см. ниже и C13/C15; описывает incentive-механизм (точность прогноза ↔ кредит Kapusta). (prov: GFS study
  catalog/identifiers.md; [досье](../patents/gfs.md))
  ⚠️ **2026-08-11:** в самой заявке **заявители — три физлица** (Овсянникова, Банченко, Капустин), ТОО —
  только адрес для переписки, документа об уступке не найдено (→ **C13**). Первая заявка
  **KZ 329742 (2024/1018.1) отозвана 2025-04-01**, переподана как KZ 412106 (2025/1096.1); первая подача — 2024-11-27; дата переподачи: кабинет Kazpatent — **2025-11-07**, переписка
  заявителей и ведомства — **2025-11-08** (оба значения; письмо ведомства авторитетнее). В ответе ведомству 2026-04-04 название
  унифицировано как «Global Foresight (Forecasting) System». ⚠️ 2026-05-18 — требование о патентном поверенном, исход неизвестен.
  Защищаемый incentive-механизм (точность ↔ кредит Kapusta) **в коде не реализован** (→ **C11**).
- [[gms-patent]] — ⚠️ **номер НЕ подтверждён** (`patent.connected: false`, TODO owner) — не выдумывать.
- [[kapusta-money]] — **[дизайн]** рейтинг-субстрат (не просто валюта): точность прогноза поставщика двигает его
  кредит Kapusta — эта петля описана в заявке GFS; **в коде** Kapusta — целочисленный баланс за активность (C11).
  ⚠️ «расчёт поверх QRL» **снято как факт**: не подтверждено ни одним источником (C25, [досье gms](../studies/gms.md)).
- [[pub-gms-gfs-whitepaper]] — общий архитектурный whitepaper GMS/GFS, *J. of Investment Banking &
  Finance*, Jan 2025, DOI **10.33140/JIBF.03.01.03**, 7 авторов. (Не путать с OSF DOI 10.17605/OSF.IO/P9KHU.)
- Событие: [[theta-hackathon-berlin]] — Theta EuroCon Berlin, 7–11 Sep 2025; 5-дневный билд → GFS
  v0.1.0 MVP; подача на [[astanahub-digital-bridge-2025]] — отбор НЕ прошли.

## Нейроинтерфейсы / биомед
- [[inspira-x]] — платформа респираторной диагностики: двухканальный торако-абдоминальный
  пневмограф + ЭКГ-синхронизация + AI-анализ паттернов дыхания (медицина/спорт/реабилитация);
  также **[заявлено]** «респираторный биосенсор» в стеке DAAT Crystal и «respiratory module» ASRP.drift (не «нейромодуль» —
  `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:117`); связь с DAAT сам study-репо называет «declarative — not a documented
  technical interface», а в исследовании DAAT Inspira-X не используется. (prov: studies/inspira-x; [досье](../studies/inspira-x.md))
- [[inspira-x-patent]] — «ИНСПИРА-Х (INSPIRA-X)», заявка **KZ 2025/0914.1** (399693 — входящий/«внутренний» номер, **не номер
  патента**); **[факт]** подана 2025-09-20, формальная экспертиза пройдена **2025-12-11**, экспертиза по существу оплачена
  2025-12-17; заявитель — физлицо (второй записан двусмысленно «Банченко / ТОО»), прежнее «держатель ASRP ТОО ПНИР» снято.
  ⚠️ Не в снимке кабинета — owner-ruling 2026-07-15: **в другом патентном месте/аккаунте** (ruling сохранён; документы
  показывают тот же Kazpatent — identifiers caveat h, блок 2026-11-19). → [досье](../patents/inspira-x.md)
- [[inspira-x-crowdfunding]] — кампания в подготовке, **дата запуска не зафиксирована**; pre-launch
  donate asrp.tech/ru/donate/asrp, преордеры → ASRP LLC (Florida).
- [[biophotonic-patent]] — офиц. «Биофотонная оптическая нейродиагностическая система», заявка **KZ 2025/1097.1**,
  подана 2025-11-08 (кабинет: экспертиза по существу); заявители — три физлица; нейродиагностический комплемент к
  Inspira-X, НЕ основной патент. ⚠️ Хронология переписки в патент-репо ненадёжна (штрихкоды заимствованы у FBHFS) —
  авторитетен только кабинет. → [досье](../patents/biophotonic.md)
- «Валидация» Inspira-X — **[заявлено]**: self-published статья, ASRP Science (шапка «Sept. 13, 2025», БД 2026-04-11),
  DOI **10.66082/asrp-2026-001**; по тексту — пилотное наблюдение **N=77** «до/после» без контроля, рандомизации и
  статистических тестов; DAAT, ЭКГ-канал и «22 методики» в статье не упоминаются (claims-ledger C18).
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
  2026-11-19 ([досье](../studies/uap-reverse-engineering.md)): контрольный AI-тест на полном фото — 0.8912, «статистически
  неразличим» от окаменелостей эхиноидов; **chance-baseline для 7/10 не рассчитан**.
- Аутрич-цепочка — **[заявлено]** (обе — LinkedIn Банченко, обе без ответа, НЕ коллаборация/признание; в самом study-репо
  нет ни писем, ни ответов, ни дат контактов с DoE/LANL, NSWC, Stanford; «first reader DoE/LANL» не найден вообще;
  NSWCIHD в репо — автор внешнего поста, не адресат → claims-ledger C22):
  [[nswc-ihd]] / [[nswc-ihd-outreach]] (инженер R. Cardillo, пост Langley — «добавим в исследование»,
  intake-trigger). ⚠️ **Коллизия имён**: ex-директор NGA (2014–2019) [[robert-cardillo]] («Gabriella
  Rev A» framework) ≠ инженер NSWCIHD с тем же именем — разные люди.
- Архивы: [[bob-lazar]] (Track 2; S-4, element-115, Gravity-A/B; ⚠️ прежнее «провал 5/5 OSINT-критериев» **снято**:
  такой формулировки в репо нет — OSINT-таблица идёт по трём нарративам, провалы по критериям 1–3 у S-4 и
  gravity-propulsion, а Element 115 (реальный синтез) проходит как стандартная физика,
  `sources/research-hub/studies/uap-reverse-engineering/osint-intelligence-analysis/analysis/uap-application.md:21`) ·
  [[vadim-chernobrov]] (Track 3; Kosmopoisk, «Lovondatr» микро-темпоральные эксперименты) ·
  [[jinr-dubna]] (Track 4; с LLNL синтез E-115 2003, Moscovium 2016; интервью ASRP.media с
  анонимизированным представителем) · [[doe-los-alamos]] / [[us-doe-lanl]] (LANL: PURSUE R02 DOE-
  records; ⚠️ источник НЕ различает два лос-аламосских юр.лица — разбиение слуга = кураторское решение).
- **Element-115 = центральный кросс-архивный мост** (Tracks 1↔2↔4↔7): Lazar-lore «stable-115 fuel»
  (нарративы S-4 / gravity-propulsion не проходят OSINT-критерии 1–3) ↔ Dubna реальный синтез Moscovium (positive-control). Хаб самоконтролируемо их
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
  **[заявлено]** коммуницирована Nolan/Stanford (в study-репо UAP и плазмы следов нет — C22). Одиночный внутренний источник, confidence: medium.
- [[three-dimensional-time]] — формализм T₊/T₀/T₋, темпоральный бэкбон. **Внешняя** публикация:
  «Three-Dimensional Time: A Mathematical Framework for Fundamental Physics», Gunther Kletetschka,
  *Reports in Advances of Physical Sciences* (World Scientific, 2025), DOI **10.1142/S2424942425500045**
  — ✅ верифицировано через Crossref 2026-07-14; НЕ статья ASRP.
- [[channel-19-21-taxonomy]] — таксономия каналов H-field (19/21; 17 — только дрожжи/агро, 14 «мутагенный» — только агро); в blood-plasma применяются лишь 0/19/21; биннится в agricultural RCT (direct/water/crystal/combined). ⚠️ 2026-11-19 по досье: набор каналов
  **разный в каждом репо** — плазма: только 0/19/21; дрожжи: 0/17/19/21 + группа 17+19, без 14; агро: 17/19/21 без раскрытия
  смысла, 14 = «мутагенный»; emitter-programs: каналы — «пути Древа» с арканами, 21 — зарезервирован без аудио; platform-репо
  знает только «channel-19-21». В статье `10.66082/asrp-2026-003` каналы названы «software identifiers», не физическими
  параметрами. Семантика «19 = ускорение, 21 = замедление» — предсказание из плазмы, в дрожжах для CH19 не подтвердилось.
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
- [[channel-17]] — канал 17 эмиттера: headline +83% в дрожжах, в плазме не тестировался; таксономия 19/21 его не покрывает
- [[gfs-code-repositories]] — приватные репо кода GFS (`gfs-model`/`gfs-api`/`gfs-website`/`gfs-mcp`), созданы 2026-08-06; состояние — в досье

## Связанные реестры и обзоры
- [maps/overview.md](../overview.md) — обзор: чем занимается ASRP, как работает экосистема, 18 проектов сайта.
- [maps/publication-lineage.md](../publication-lineage.md) — линия публикаций: что на чём стоит.
- [identifiers](../../materials/identifiers.md) — DOI, Kazpatent / PCT (+ caveat h), OSF.
- [claims-ledger](../../materials/claims-ledger.md) — C2 (Cortical Labs), C9–C14 (GFS / GMS: код vs заявления), C15–C28 (2026-11-19: досье vs канон — держатель патентов, DAAT, ASRP.art, Inspira-X, плазма, дрожжи, агро, UAP-аутрич, drift, QTDSA, QRL, журнал, Body Food, ECP).
- [glossary](../../materials/glossary.md) — концепции и именные методы · [chronology](../../materials/chronology.md) — даты.
- [GFS — Founder Catalyst 2026 deck](../../materials/presentations/gfs-founder-catalyst-2026/README.md) — презентация GFS (EN/RU).
- [hub-drafts/README](../hub-drafts/README.md) — черновики relation-синтезов (UAP, agricultural, blood-plasma, saccharomyces; не канон).
- Связи и упоминания в источниках: [relations-ledger](../../materials/relations-ledger.md) (A→B с path:line) · [evidence-map](../../materials/evidence-map.md) (сущность → документы) · [aliases](../../materials/aliases.md) (написания в текстах).

## Открытые вопросы / TO VERIFY
_Сводка: harvest 2026-07-11 + расширение 2026-07-13._
- ✅ **FBHFS KZ 2025/1095.1 — РАЗРЕШЕНО 2026-07-14** (было приоритет-1). Аутентифицированный кабинет
  `newcab.kazpatent.kz` (org-tool + ЭЦП): **Экспертиза по существу** (в работе). Прежний конфликт
  (3 хаба «по существу» vs blood-plasma «Подан» vs platform «TO VERIFY»; ни один не цитировал Kazpatent-
  первоисточник, только self-published GitHub) — снят cabinet-ground-truth. Подача: кабинет 2025-11-07, письмо ведомства 2025-11-08. → [[identifiers]] caveat (h).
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
- **Видимость** hyperbolic-platform — ✅ снято 2026-11-19: metadata уже «private», подтверждено 2026-07-18
  (`sources/research-hub/studies/hyperbolic-platform/metadata.yaml:24`); «public» осталось только в `sources/research-hub/studies/hyperbolic-platform/SPEC.md:208`.
  ⚠️ Обратное: по FBHFS-статусу, DOI three-dimensional-time / hyperbolic-dispersion-cancer и OSF plants/fish-caviar
  platform-репо отстаёт от памяти (там всё ещё «TO VERIFY») — канон опирается на более сильные источники и сохранён.
- **Slug-варианты**: `hyperbolic-blood-plasma` (wikilink) ↔ `hyperbolic-field-blood-plasma` (metadata) — свести.
- **Emitter Programs** — видимость репо не установлена (см. выше) · Inspira-X: метрики статьи теперь доступны в журнальном
  субмодуле (N=77, см. C18); **списка «22 методик» нет ни в study-репо, ни в статье** (в статье 3 режима тренировки +
  сравнение с Buteyko) — заявление без источника.
- **⚠️ Патентный процессуальный риск (новое 2026-11-19)** — требование Kazpatent о патентном поверенном от 2026-05-18
  (FBHFS, GFS, Biophotonic; drift — срок **2026-08-18** истёк); ответ ведомства на сводное письмо ~2026-06-06 неизвестен →
  `materials/identifiers.md` § Kazpatent.
- **ECP-2026-04-04** (новое 2026-11-19) — одна метка для UAP-сессии и для датасета плазмы, собранного в январе–феврале → C28.
- **Agricultural crystal-arm** (новое 2026-07-13) — репо не утверждает, что treatment-кристалл = DAAT
  Crystal device (ambiguity); уточнить у владельца.
- **Coverage**: 14/14 study-хабов выверены map→verify (6 submodule'й подняты 2026-07-13: blood-plasma/
  saccharomyces/daat-crystal/emitter-programs/qtdsa/axionetic-art; qtdsa — стаб по содержанию работ (0 артефактов), но
  не пустой: README-ТЗ на 409 строк). 2026-11-19: по всем 14 + журналу собраны досье `maps/studies/`. Пресса 29/29,
  arcanum12th-documents 65/65 картографированы. См. [[2026-07-13-press-knowledge-drift-bilateral]].
- **NEW edge (bilateral 2026-07-13):** axionetic-art (future entity) ↔ [[uap-reverse-engineering]] —
  `TECHNICAL_SPECIFICATION.md:48-53`: *«Create a bridge for technology-art exchange with other
  civilizations (including UAP/extraterrestrial representatives)»*. ⚠️ 2026-11-19: прежняя оценка «нагрузочная
  стратегическая цель ASRP.art» **понижена** — сам репо помечает её LEGACY CONCEPT, «⛔ out of scope»
  (study-репо axionetic-art, `CONCEPT_TERMINOLOGY_MAP.md:35` → [досье](../studies/axionetic-art.md)).
- **Press coverage asymmetry:** весь R&D/deep-tech слой (GFS/GMS/hyperbolic/DAAT/Inspira-X/UAP/патенты)
  имеет **ZERO** verbatim-прессового подкрепления. Пресса = одноосный Banchenko/lucid-dreaming нарратив
  (Banchenko во всех 29 записях, Kapustin в 6). См. [[2026-07-13-press-knowledge-drift-bilateral]] §A.
- **Arcanum12th → GFS:** операциональный claim *«raw biodata + dream diary + biosensors → 5-pass
  pipeline»* (rnd.md выше) **живёт только в памяти** — архив даёт **zero** biosensor/biodata/Pinecone
  хитов across 65 docs; только концептуальная связь (Banchenko-Technology paper + app-store pipeline).
