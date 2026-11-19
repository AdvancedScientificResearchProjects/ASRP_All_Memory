---
title: "Study dossier — Hyperbolic Field DAAT Crystal Study"
title_ru: "Досье исследования — Hyperbolic Field DAAT Crystal Study"
type: moc
lang: ru
source: "sources/research-hub/studies/hyperbolic-daat-crystal/README.md"
related: ["[[hyperbolic-daat-crystal]]", "[[daat-crystal]]"]
status: draft
updated: 2026-11-19
---
# Hyperbolic Field DAAT Crystal Study

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).
(в репозитории: «Crystals grown in hyperbolic space-time — one for each neuroendocrine centre — and their test in a randomised, double-blind, placebo-controlled human study»; `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:9-10`)

Префикс путей ниже: `S/` = `sources/research-hub/studies/hyperbolic-daat-crystal/`.

## Суть
Репозиторий — НЕ отчёт о результатах и НЕ коммерческая страница, а пакет протоколов и литературных баз для будущего исследования. Вопрос: меняет ли кристалл, выращенный под гиперболическим эмиттером ASRP и носимый у «своего» нейроэндокринного центра, физиологию этого центра; флагман — DAAT-1, CuSO₄·5H₂O у Anahata (сердечное сплетение + тимус) (`S/README.md:33-34`). Исследование двухстадийное: Stage A — рост кристаллов без людей (проверка эмиттера, гипотеза H8), Stage B — рандомизированный двойной слепой AB/BA-кроссовер «активный vs идентичный sham-кристалл», первичная конечная точка ln RMSSD (HRV) (`S/README.md:35-38`). Репозиторий сам пишет: «no human-subject data has been collected yet — every effect on this page is a hypothesis» (`S/README.md:39-40`). Значительная часть объёма (~330k слов) — литературные базы EVIDENCE_*, ASSEMBLY_POINT, PENROSE и т.п. (719 источников) и дублирующие EN/RU-версии.

## Статус и хронология
- Статус «recruitment» (бейдж и At a glance), но данных нет — `S/README.md:12`, `S/README.md:39-40`; `S/protocols/README.md:35` («20+ (recruitment phase; no data collected)»).
- Протокол v1.3 — март 2026, зарегистрирован на OSF `osf.io/m9h6g` — `S/protocols/README.md:23`; `S/README.md:40`.
- Протокол v2.0 — ноябрь 2026, «Draft amendment — not yet registered or approved»; должен быть одобрен этическим комитетом и подан на OSF ДО первого участника v2.0 — `S/protocols/README.md:24`, `S/protocols/README.md:17`; `S/docs/STUDY_DESIGN.md:21`.
- Предложенная поправка v2.1 (17 ноября 2026): только эксплораторные тесты (A1 водные флаконы, A11 кварцевые генераторы, HB1 ЭПР Cu²⁺, UPE, GDV, поверхностный потенциал, PSLC-I) — `S/docs/STUDY_DESIGN.md:444` (раздел 13.1), таблица ниже него; зарегистрированные конечные точки не меняются.
- Последнее обновление README и protocols: 14 ноября 2026, стандарт UNIFIED_ASRP_STANDARD v6.1 — `S/README.md:870`; `S/protocols/README.md` (футер).
- Единственный коммит в клоне: 2026-11-17, merge PR #18 `feat/daat-v6-evidence` (git log клона). Истории v1.3-текста в клоне нет; README указывает на коммит `7597cf2` — `S/protocols/README.md:27`.
- 11 issues на GitHub: #3 набор участников (≥40, «high · Q2 2026», open), #4 baseline, #5 раздача кристаллов, #7 post-exposure «Q3 2026» — все open при дате документов ноябрь 2026 — `S/README.md:781-799`.
- Исполнители/команда (публично указанные роли): Valeria Ovsyannikova (директор биомед. отдела; координация, дизайн протокола, EEG/GSR-перчатки), Ivan Savelyev (научный директор), Mykhailo Kapustin (CTO), Kyryl Zmiienko (Chief AI Engineer), Alexandr Ovsyannikov (hardware, перчатки), Denis Banchenko («Programme Director, author of the methodology and technology») — `S/README.md:765-773`.
- Международное сотрудничество: «research institute, Cyprus — details pending» — `S/README.md:776`.
- Чек-лист «до сбора данных v2.0»: все 7 пунктов «Open» (поля TO CONFIRM, Stage A runs, инкапсуляция/leach-тест, одобрение этики, OSF-поправка, третья сторона и запечатанный seed, валидация скальп-EEG) — `S/protocols/README.md:62-72`.

## Дизайн и протокол
Что такое кристалл физически и как производится (как заявлено):
- DAAT-1 — CuSO₄·5H₂O (халькантит), триклинный P1̄, центросимметричный ⇒ пьезоэффекта нет («If an effect is found, it is not piezoelectric») — `S/README.md:403-406`; `S/docs/CRYSTAL_GROWTH_PROTOCOL.md:56`. Внутренняя спецификация ошибочно писала «trigonal» — исправлено — `S/docs/CRYSTAL_GROWTH_PROTOCOL.md:56`; `S/docs/internal/README.md` (Rules, п.2).
- Семейство: 7 центров × соединения (NaCl, сахароза, лимонная кислота·H₂O [MODEL], CuSO₄·5H₂O, бура, квасцы, гексамин), тона C-мажор 256–480 Гц; DAAT-1 = 341.3 Гц (4/3) — `S/README.md:393-401`. Привязка центр↔соединение↔частота — «catalogue convention (L1)».
- Рост: раствор CuSO₄ в деионизованной воде, druse/seed, ≈37 г гидрата на 100 г воды при 20 °C («VERIFY») — `S/docs/CRYSTAL_GROWTH_PROTOCOL.md:58-59`. Эмиттер: две взаимно перпендикулярные катушки + полая пирамида из 4 «стрел», образец ≈10 мм перед вершиной (патент KZ 2025/1095.1), программа SEPHIROT/DAAT (9 mp3-файлов, 1 ч 15 м 15 с) — `S/README.md:218`; `S/docs/CRYSTAL_GROWTH_PROTOCOL.md:123-125`. Поле у образца ≈1.16 мкТл на ампер-виток, ≈150 мкТл непрерывно (расчёт, катушки реальных устройств не измерялись) — `S/docs/CRYSTAL_GROWTH_PROTOCOL.md:27`, `:117`.
- Параметры эмиттера (канал, расписание, частоты, модель усилителя) — все «TO CONFIRM»; файла CH21 в репозитории программ нет — «BLOCKER» для E4 — `S/docs/CRYSTAL_GROWTH_PROTOCOL.md:88`, `:124-128`.

Stage A (без людей): блоки ON / CF («classical field only», фазо-рандомизированный суррогат) / true-OFF (ни один усилитель в здании); единица анализа — блок; E1 = ON − T-OFF (первичная, =H8), E2, E3 (Holm), E4 CH19 vs CH21 (эксплораторная); ≥6 блоков на тип × ≥6 сосудов, мощность 80% для d≈0.90 при ρ=0.1 — `S/docs/CRYSTAL_GROWTH_PROTOCOL.md:77-88`, `:103`; `S/README.md:35-36`. Обоснование блоков: по гипотезе G1 гиперболическая компонента однородна и в 10 м, поэтому соседний «выключенный» сосуд не контроль — `S/README.md:281`, `S/docs/CRYSTAL_GROWTH_PROTOCOL.md:75`.

Stage B (люди): рандомизированный двойной слепой sham-контролируемый AB/BA-кроссовер; 7 д baseline + 14 д период 1 + 10 д washout + 14 д период 2 = 45 дней — `S/README.md:558-561`; `S/docs/STUDY_DESIGN.md:28-29`. Sham = тот же состав/партия реагента/seed, выращен в соседнем true-OFF-блоке, идентичная непрозрачная капсула; сопоставление по массе (±5%), размеру, цвету; третья сторона кодирует кристаллы и хранит ключ; индекс Bang, CEQ — `S/README.md:565-566`; `S/docs/STUDY_DESIGN.md:216-226`. Размещение — рандомизированный фактор HEART vs SACRUM (H7).

n: целевой d_z=0.5 ⇒ 34 анализируемых; набор ≥40 (15% attrition), рекомендовано 48 (12 на страту sex × тревожность); мощность v1.3 при N=20 — 0.56 — `S/docs/STUDY_DESIGN.md:29`, `:364`, `:352-358`. Если набор остановится на 20–34 — отчёт как pilot — `S/docs/STUDY_DESIGN.md:364`.
Критерии включения: 18–65, здоровые по самоотчёту; исключения: аритмия/импланты, влияющие на HRV препараты, психиатрия/неврология, беременность, болезни кожи, аллергия на медь/смолу, болезнь Вильсона и др. — `S/docs/STUDY_DESIGN.md:378-390`.

Конечные точки: первичная — изменение утреннего resting ln RMSSD (среднее последних 5 дней периода минус baseline периода), домашний нагрудный датчик — `S/docs/STUDY_DESIGN.md:292-294`. Ключевая вторичная — «subjective minute» (H2). Гипотезы H1–H8 (+H9 эксплораторная — латерализация альфа LI_α вправо): H1 vagal tone, H2 subjective minute ↑, H3 subjective decimeter ошибка ↓, H4 AUT/рисунки, H5 2-back/digit span, H6 theta/alpha/интероцепция, H7 специфичность центра, H8 эмиттер меняет рост — `S/README.md:570-580`; `S/docs/STUDY_DESIGN.md:116-133`. SESOI d=0.3, нулевой результат ожидается «inconclusive» (P(TOST)≈0.04–0.31 при N=34–48) — `S/docs/STUDY_DESIGN.md:112`, `:366-376`.

Измерительный протокол (v2.0, черновик): скальп-EEG ≥19 каналов (10–20; рекомендовано 32 кан. 10–10), sEMG (frontalis, trapezius, предплечье), ECG/HRV (лаб. 3-отв., дома — нагрудный датчик), EDA/GSR (Ag/AgCl, 0.5 В), респирация (2 пояса), температура кожи; опционально fNIRS и пупиллометрия; LSL+TTL синхронизация, данные BIDS-EEG — `S/docs/MEASUREMENT_PROTOCOL.md:84-95`, `:26-30`. 7 лабораторных сессий; «donning»-сессии на днях 8 и 32 (≈2 ч, включая 35 мин подготовки) с непрерывной записью; признаки F1–F13, композит APSI (эксплораторный) — `S/docs/MEASUREMENT_PROTOCOL.md:121-129`, `:168-199`. Когнитивные/поведенческие тесты: subjective second/minute/decimeter, 2-back, backward digit span, AUT, Schandry — `S/docs/MEASUREMENT_PROTOCOL.md:143`; максимум 1.5 ч тестов в день. Скальп-EEG — «validated system only»; перчатки EEG/GSR «in development», «hand electrodes cannot record cortical EEG» — `S/docs/MEASUREMENT_PROTOCOL.md:287`.

Стек устройств (как в репозитории):
- InspirA-X (KZ 2025/0914.1) — «intervention device of the team (COI declared); it is NOT operated during any v2.0 session»; как респираторный сенсор — только после валидации против поясов; синергия кристалл×InspirA-X (E-SYN) требует отдельной поправки 2×2 — `S/docs/MEASUREMENT_PROTOCOL.md:289`; `S/docs/STUDY_DESIGN.md:125`.
- В v1.3: «wearing a DAAT crystal processed by the InspirA-X device, together with an EEG neurointerface»; «InspirA-X processing of crystals in v1.3 is to be confirmed» — `S/README.md:628-631`; `S/protocols/README.md:40`.
- EEG-«нейроинтерфейс» = коммерческий dry-headset (BLE consumer/BCI) только как вторичный после валидации — `S/docs/MEASUREMENT_PROTOCOL.md:288`; перчатки — `S/README.md:797-798` (issue #10).
- ASRP.drift: в репозитории встречается ТОЛЬКО как строка в таблице патентов (KZ 413554, статус «—») — `S/README.md:810`. Роли ASRP.drift в протоколе нет.

## Данные и артефакты
- Есть в репо (по тексту): протоколы v1.3/v2.0, SAP, SAFETY_AND_ETHICS, каталог кристаллов, литературные базы (`references/sources.json`, `bibliography.bib`), скрипты `power_analysis.py` и `randomize.py` — `S/protocols/README.md:42-49`; `S/README.md:660-662`.
- Фото: 4 референсных образца `ASRP-CRYSTAL-DAAT-SPF-HF-202602_*` (VORTEX 000111, MOSEDEUS 001111, MOZO 011110, ZEURTEX 111100) — «reference/pilot specimens» без sham-близнецов, в основное сравнение не входят — `S/README.md:495-497`; `S/protocols/README.md:39`. Серия 2026-11: 82 фото + 9 видео получено 2026-11-13 (specimen 32, growth 22, encapsulation 15, in-use 2); EXIF удалён — `S/data/crystals/photos/2026-11_raw/MANIFEST.md:5,20`. (README Fig. 15 пишет «64 photos and 7 videos» — расхождение с манифестом, см. ниже.)
- Структурные данные: CIF из COD (COD 9008253 для CuSO₄·5H₂O), проверка плотности в пределах 2% — `S/README.md:410-433`; `S/data/structures/STRUCTURES.md`.
- Каталоги `data/baseline/`, `exposure/`, `post-exposure/` указаны в дереве, но сырые данные участников «never go into git» — `S/README.md:828-833`. Данных людей нет.
- Внутренняя спецификация `DAAT_internal_specification_DSP.docx` (RESTRICTED) — `S/docs/internal/README.md`; в sparse-клоне не присутствует (docx). Видео/PDF/CIF/XRD/Raman — отсутствуют (в репо нет даже плана-измерений кристаллов с результатами).
- Репозиторий «must be private» (содержит RESTRICTED-материал) — `S/README.md:832-834`.

## Результаты — как заявлено в репозитории
Собственных измеренных результатов по кристаллам или людям НЕТ. Всё, что похоже на числа, — одно из: расчёт, мощностной анализ, чужие данные ASRP или литература.
- Данные по людям — отсутствуют: «none collected» — `S/protocols/README.md:11`; `S/docs/STUDY_DESIGN.md:21` — [измерено: ничего].
- Расчёт мощности: crossover N=34 (d=0.5), v1.3 N=20 → 0.56, при d=0.3 — 0.25 — `S/docs/STUDY_DESIGN.md:344-358` — [план/расчёт].
- Расчёт полей: |B| меняется на 21% по сосуду и ~60% по чашке, гиперб. компонента однородна до 2·10⁻⁴…10⁻¹³ — `S/README.md:307` — [интерпретация: модель L1/расчёт L3; амплитуда гиперболической компоненты «unknown»].
- Рендеры роста («front shifts 2–3·10⁻⁴ of a layer vs EM 0.23») — `S/README.md:252` — модельная визуализация с преувеличением, «not data».
- «Prior ASRP data» (чужие исследования, не про людей/кристаллы): плазма — коагуляция CH19 78% > контроль 65% > CH21 41%, слепая оценка Gemini 57.9%, p=0.027, 7 доноров [предварительно]; дрожжи CH17 +83%, CH21 −21%, 2 из 3 циклов [предварительно]; растения — DINOv2 balanced accuracy 92%, p=0.001, kale +34% [предварительно; псевдорепликаты] — `S/README.md:643-646`; `S/docs/STUDY_DESIGN.md:70-80`. Независимый аудит генератора: tier C («exploratory observation»), в плазме анализ по всем вердиктам на уровне шанса (55/164, p=0.51); «The data can neither confirm nor exclude one» — `S/README.md:648-655`. Комбинированный отчёт DOI 10.66082/asrp-2026-003 (19.07.2026) — `S/README.md:638-640`.
- Литературный вывод репозитория: «No blinded test has found a crystal-specific effect… the effect followed belief» (French 2001; Escolà-Gascón 2025, RCT n=138) — `S/README.md:485` — [интерпретация авторов обзора]. Аудит внутренней спецификации: из 32 ссылок 9 не существуют, 7 указывают на посторонние работы («typical sign of an AI-generated list») — `S/README.md:665-668`.
- Числа об подготовке: 719 источников (713 проверены), 131 курированный + шесть баз; «653 entries, 620 unique» — `S/README.md:660`, `:483`.

## Ограничения и оговорки
- «No medical claims»: кристаллы НЕ медицинские устройства, не диагностируют/лечат — `S/README.md:848-852`; `S/docs/SAFETY_AND_ETHICS.md:21`. Соединения класса B носят только в запечатанной капсуле, класс X не допускается — `S/README.md:851-852`.
- Многие звенья цепи — L1 (авторская модель/традиция): гиперболическое поле, «питание» центров, точка сборки — измеряется только прокси — `S/README.md:42-46`; `S/docs/MEASUREMENT_PROTOCOL.md:61-74`.
- Нулевой результат — «inconclusive», а не опровергающий (мощность на SESOI 0.46–0.53) — `S/README.md:582`; `S/docs/STUDY_DESIGN.md:112`.
- Конфликт интересов исследователей (автор метода и держатели патентов в команде): риск HIGH, митигирован внешней рандомизацией и слепым анализом — `S/docs/STUDY_DESIGN.md:515`; InspirA-X: «COI declared» — `S/docs/MEASUREMENT_PROTOCOL.md:289`.
- Скользкие места дизайна: кристалл выращивается под эмиттером ⇒ ожидаются визуальные различия (habit, цвет), слепота кристалла под вопросом — `S/docs/STUDY_DESIGN.md:225`; вокруг медь (Cu²⁺ растворяется в поту) — только запечатанные wearable, leach-тест 37 °C/7 дней — `S/docs/SAFETY_AND_ETHICS.md:27`, `:131`.
- Внутренние расхождения: (1) статус «recruitment» vs «none collected» и все 7 пунктов чек-листа Open (`S/README.md:12` vs `S/protocols/README.md:62-72`); (2) issues #3–#7 с due «Q2–Q3 2026» остаются open в ноябре 2026 (`S/README.md:781-799`); (3) README Fig. 15 (`S/README.md:513`) «64 photos and 7 videos» vs манифест «82 photos + 9 videos», 72 ряда по категориям (`S/data/crystals/photos/2026-11_raw/MANIFEST.md:5,20`); (4) «719 sources» (131+шесть баз) vs «653 entries, 620 unique» шести баз — суммы не сходятся (`S/README.md:660` vs `:483`); (5) в README статус патентов InspirA-X «scientific publication pending», ASRP.drift «—» (`S/README.md:808-810`) — не соответствует кабинету Kazpatent по реестру памяти; (6) число CH21 audio: программа SEPHIROT/DAAT содержит CH17/19/21, но файла CH21 нет — E4 заблокирован (`S/docs/CRYSTAL_GROWTH_PROTOCOL.md:88`, `:126`).
- Медицинские «диапазоны» subjective minute (65–70 с — calm и т.д.) не валидированы психометрически — `S/docs/STUDY_DESIGN.md:432`.

## Связи с экосистемой ASRP
- [[hyperbolic-daat-crystal]] — это сама запись; продукт [[daat-crystal]] — «кристалл» исследования; repo НЕ называет его продуктом и не упоминает продажи — `S/README.md:33-34`
- [[fbhfs-patent]] — эмиттер запатентован как KZ 2025/1095.1 (Fractal Biomedical Hyperbolic Field System), статус «substantive examination» — `S/README.md:807`, `:799`
- [[inspira-x]] / [[inspira-x-patent]] — устройство команды (KZ 2025/0914.1); не используется в сессиях v2.0, v1.3 H3 «Crystal + InspirA-X synergy» → E-SYN, отложено — `S/docs/MEASUREMENT_PROTOCOL.md:289`; `S/docs/STUDY_DESIGN.md:125`
- [[asrp-drift]] / [[drift-patent]] — только строка патентной таблицы (KZ 413554) — `S/README.md:810`
- [[hyperbolic-blood-plasma]] — «sister study», мотивирующие предварительные данные (CH19/CH21) — `S/README.md:222`, `:644`
- [[hyperbolic-saccharomyces]] — sister study, CH17 +83% — `S/README.md:223`, `:645`
- [[hyperbolic-agricultural]] — sister study, RCT v8.3; растения 92%/p=0.001 — `S/README.md:224`, `:646`
- [[pub-inspira-x-validation]] — не цитируется; InspirA-X сенсор требует собственной валидации против поясов — `S/docs/MEASUREMENT_PROTOCOL.md:289`
- [[denis-banchenko]] — «author of the methodology and technology», hyperbolic field physics — `S/README.md:773`
- [[valeria-ovseannicova]] — директор биомед. отдела, дизайн протокола и перчатки — `S/README.md:769`
- [[ivan-savelev]], [[mykhailo-kapustin]], [[kyryl-zmiienko]] — научный директор / CTO / Chief AI Engineer — `S/README.md:770-772`
- [[alexander-ovsyannikov]] — Head Hardware Engineer, EEG/GSR-перчатки — `S/README.md:772`
- [[patrons]] — ссылка «Support our work» asrp.tech/en/patrons, 7 patron tiers; «Investment inquiries: pending» — `S/README.md:25`, `:114-116`
- [[osf]] — предрегистрация osf.io/m9h6g (v1.3) — `S/README.md:813`
- [[three-dimensional-time]] / [[temporal-desynchronization]] — родственная теория не цитируется; в репо — double numbers / Berwald–Moor H4 «no experiment tests H4 directly» — `S/README.md:345`
- [[axionetic-patent]], [[gfs-patent]], [[biophotonic-patent]] — перечислены в патентной таблице как экосистема — `S/README.md:809`, `:811-812`

## Расхождения с памятью
- Память (`maps/clusters/rnd.md:72`): hyperbolic-daat-crystal — «протокол EEG/HRV/GSR/autonomic, валидирует DAAT Crystal». Репозиторий: протокол НЕ validates продукт; тест эмиттер-кристаллов vs sham, первичная точка ln RMSSD, «no human data», «not a medical device» (`S/README.md:39-40`, `:850`). Продукт-слово «DAAT crystal» в репо — исследовательский образец.
- Память (`maps/overview.md:96`): «результаты “pending”; продажи — C6». Репо: результатов не «ожидается как pending», а протокол не стартовал (чек-лист all Open, ethics не получена) — `S/protocols/README.md:62-72`; продаж/пилотных носителей в репо НЕТ (grep: ни sale/price/customer, ни pilot-wearers). «Pilot» в репо — только референсные образцы без sham — `S/README.md:497`.
- Память (`maps/entities/daat-crystal.md`, `overview.md:62`): «кристалл + Inspira-X + нейроинтерфейс + ИИ-слой asrp-drift». Репо: Inspira-X «not operated during any v2.0 session», нейроинтерфейс — вторичный валидируемый headset, ASRP.drift — только патентная строка; стек в исследовании НЕ комбинируется — `S/docs/MEASUREMENT_PROTOCOL.md:288-289`, `S/README.md:810`.
- Память (`materials/identifiers.md:49`): KZ 2025/1095.1 = FBHFS — «Экспертиза по существу». Репо: то же — `S/README.md:807` (совпало). Для 0914.1 память: «НЕ в кабинете»; репо: «scientific publication pending» — `S/README.md:808`. Для KZ 413554 память: кабинет 2026/0347.1 (формальная экспертиза); репо ссылается на «KZ 413554» без статуса — `S/README.md:810`.
- Новое для памяти: первичная точка ln RMSSD; N≥40 (48), crossover; OSF m9h6g (v1.3, март 2026); DOI комбинированного отчёта 10.66082/asrp-2026-003 (19.07.2026); аудит «tier C»; 4 образца с каталожным префиксом `ASRP-CRYSTAL-DAAT-SPF-HF-202602`.
- Память (`maps/publication-lineage.md:47`): у H-поля журнальных публикаций нет — репо не противоречит: комбинированный отчёт — на asrp.science, не рецензируемый — `S/docs/STUDY_DESIGN.md:77`.

## Открытые вопросы
- Фактическое число включённых участников: репо говорит «none collected», но «recruitment» — сколько уже набрано/скринировано?
- Одобрена ли этика, подана ли OSF-поправка v2.0/v2.1? Какой этический комитет и юрисдикция (в т. ч. Кипр)?
- Кем, когда и в каких условиях выращены 4 референсных образца и серия 2026-11; проходил ли какой-либо кристалл XRD/Raman и leach-тест?
- Фактическая конфигурация эмиттера (канал, мощность, расписание, расстояние) — все поля TO CONFIRM; файл CH21 отсутствует.
- Обрабатывался ли кристалл на InspirA-X в v1.3 («to be confirmed»)? Как связан со стеком «DAAT-кристалл + Inspira-X + drift» из маркетинга?
- Продажи DAAT, «пилотные носители», цены — в репо отсутствуют; источник этих утверждений вне исследования.
- Какова связь «DAAT-1 на пересечении каналов 15 и 17 Древа Сефирот» с реальными параметрами эмиттера — «naming and programme convention» (`S/docs/THEORY.md`, At a glance п.6).

## Что не прочитано
- Полностью не прочитаны литературные/доказательные базы: `docs/EVIDENCE_BIOFIELD_WATER*.md`, `EVIDENCE_MERIDIANS*`, `EVIDENCE_CHAKRAS*`, `EVIDENCE_CRYSTALS_BIOLOGY*`, `LITERATURE*`, `ASSEMBLY_POINT*`, `PENROSE_QUANTUM_BIOLOGY_BRIDGE*`, `INTEGRATED_MODEL*`, `references/bibliography.bib` (≈150k слов; просмотрены только заголовки/выборки, это обзоры внешней литературы, не результаты ASRP).
- `.ru.md`-дубликаты (проверены выборочно; считаются зеркалом EN).
- `docs/MATHEMATICAL_BASIS*`, `HYPERBOLIC_COMPONENT*`, `THEORY*` (кроме At a glance), `STATISTICAL_ANALYSIS_PLAN*`, `CRYSTAL_CATALOG*` — прочитаны точечно.
- `reports/qa/*` (внутренние UX/QA-отчёты по оформлению README, не про результаты; просмотрены IMPROVEMENTS/readme), `agents/*`, `scripts/visuals/README*`, `docs/assets/audio/README*`.
- Недоступно в sparse-клоне: данные, фото/видео, CIF, DOCX, JSON моделей, код скриптов.
