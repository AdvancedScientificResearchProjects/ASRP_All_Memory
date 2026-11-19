---
title: "Study dossier — Hyperbolic Field Agricultural Study / Исследование Влияния Гиперболических Полей на Сельское Хозяйство"
title_ru: "Досье исследования — Hyperbolic Field Agricultural Study / Исследование Влияния Гиперболических Полей на Сельское Хозяйство"
type: moc
lang: ru
source: "sources/research-hub/studies/hyperbolic-agricultural/README.md"
related: ["[[hyperbolic-agricultural]]", "[[fbhfs-patent]]"]
status: draft
updated: 2026-11-19
---
# Hyperbolic Field Agricultural Study / Исследование Влияния Гиперболических Полей на Сельское Хозяйство

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/guide/FIGURES.md)

> История и смысл: [hyperbolic-agricultural](../stories/hyperbolic-agricultural.md) — зачем проект, что доказано/заявлено, откуда и куда, как говорить снаружи.

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

> **Обновлено 2026-11-19 глубоким чтением полного клона:** разделы «Доказано / заявлено» и «Поправки глубокого чтения» ниже уточняют и частично заменяют утверждения о sparse-клоне и непрочитанных данных.

## Суть

Репозиторий описывает рандомизированное контролируемое испытание (RCT) воздействия «гиперболического поля» на прорастание семян, рост растений и урожайность: прямое облучение, обработка через воду и через кристалл, 6 культур и 8 субстратов, включая симулянты марсианского и лунного реголита (`sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:58`).
Сам README прямо заявляет: протокол v8.3 завершён, но **количественных результатов RCT нет**; все целевые значения в таблицах — гипотезы протокола, а не измерения (`sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:60`).
Фактически в репозитории лежат не данные RCT, а побочные пилоты: предварительный набор из 23 фото, эксперимент 29 (2×2, семена × вода), три аналитических отчёта по фото/микроскопии микрозелени и один субъективный «перцепиентный» сеанс.
Все пилотные отчёты сами помечены как предварительные и неподтверждающие.
Коммерческая линия HFAS в репозитории **не упоминается ни разу** (поиск по `HFAS` — 0 совпадений во всех текстовых файлах).

## Статус и хронология

- Статус-бейдж «Protocol Complete» — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:11`.
- Итоговый статус: «Protocol Complete, Equipment Setup Pending», последнее обновление «July 2026» — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:360`, `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:362`.
- Версия протокола: v8.3 (March 2026) — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:99`.
- Плановая длительность: 196–226 дней (~7 месяцев), 7 фаз — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:100`, `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:44`.
- Задачи: #1 и #3 (протоколы) — Complete; #4 «Seed Germination Phase (15 days)» Q2 2026 — Open; #5 «Plant Growth Phase (60-90 days)» Q2–Q3 2026 — Open; #6 стресс-тест, #7 анализ воды, #8 валидация кристаллов — Q3 2026, Open — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:277`–`283`.
- Предварительные фото: 2026-05-02 → 2026-06-10 — `sources/research-hub/studies/hyperbolic-agricultural/data/README.md:47`.
- 2026-06-16: отчёт «Blind LLM Photo Analysis — Radish Microgreens», v1 — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-16_llm-blind-photo/report_en.md:5`.
- 2026-06-29: закладка эксперимента 29; результат ожидался ≈2026-07-02 — `sources/research-hub/studies/hyperbolic-agricultural/protocols/2026-06-29_exp29-irradiated-germination.md:3`–`4`.
- 2026-06-30: отчёт-наблюдение по фото закладки exp29 — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-29_exp29-setup-observation/report_ru.md:3`.
- 2026-07-02: отчёт по микроскопии брокколи, v2 — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-02_microscopy-cell-structure/report_en.md:5`.
- 2026-07-03: отчёт «pattern-embedding analysis», v1 — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-03_pattern-embedding-analysis/report_en.md:5`, `:9`.
- 2026-07-07: рабочая сводка по «цензорам» перед слепым протоколом по растениям — `sources/research-hub/studies/hyperbolic-agricultural/reports/percipient_reports/PLANT_CENSOR_EVIDENCE_SO_FAR.md:1`.
- 2026-07-08: поступила партия «earlier samples» (кадры 29.06–02.07) — `sources/research-hub/studies/hyperbolic-agricultural/data/incoming/2026-07-08_earlier-samples/MANIFEST.md:3`.
- Пре-регистрация (OSF и т. п.): в репозитории **не указана**.
- Команда (как публично указано): Valeria Ovsyannikova — главный исследователь и руководитель экспериментальных работ; Ivan Savelyev — научный директор; Mykhailo Kapustin — CTO; Kyryl Zmiienko — AI/ML-анализ; Alexandr Ovsyannikov — аппаратная часть; Denis Banchenko — директор программы, автор методологии; Olesya Chirkova — консультант (методология плазмы крови) — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:261`–`267`. Коллаборант: SASU Point Rouge, Франция — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:269`.

## Дизайн и протокол

**RCT по протоколу v8.3 (план):**
- 13 групп = 1 контроль + 12 обработок — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:101`; раскладка: `control` + каналы 17/19/21 × режимы direct/water/crystal/combined — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:80`, `sources/research-hub/studies/hyperbolic-agricultural/data/README.md:25`.
- 6 культур, 200 семян на группу, всего 15 600 семян — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:102`–`104`. **Сами культуры в README не названы.**
- 8 субстратов S0–S7: основа прорастания, питательная марля, бедная/средняя/богатая/каменистая почва, симулянт марсианского реголита (JSC Mars-1), симулянт лунного реголита (LMS-1) — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:143`–`150`.
- Каналы 17, 19, 21 + отдельно канал 14 («мутагенный») — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:106`. Гипотеза канала 14: гиперболическое излучение «предположительно» вызывает мутагенез аналогично гамма-облучению; комбинации 14, 14+17, 14+19 — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:135`.
- Обработка воды: дистиллированная, 5 л, стеклянный стакан, 10 см от эмиттера, 60 мин, каналы 17/19/21, 20–22 °C, использовать в течение 24 ч — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:156`–`163`.
- Конечные точки: первичные — T50, процент всхожести, однородность; вторичные — высота, число листьев, диаметр стебля, хлорофилл (SPAD), свежая/сухая биомасса, урожай семян — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:177`–`178`.
- Целевые эффекты (гипотезы): T50 −20–40 %; всхожесть +10–20 %; рост +15–30 %; выживаемость >80 % в реголите; урожай +10–25 % — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:115`–`119`.
- **Ослепление в RCT-протоколе в README не описано.** Слово «blind» относится только к LLM-панелям и перцепиентному сеансу. Дни измерений (Day N) не заданы — есть только длительности фаз (15 дней прорастание, 60–90 дней рост) — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:279`–`280`.
- **Площадки/сайты не указаны.** Единственная география — юридический адрес организации (Байконур, Казахстан) — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:350`–`352`. Слова «полевые испытания» в репозитории нет; фото — лотки на столе/стеллаже.

**Эксперимент 29 (выполнялся, 2×2):** семена (облучённые/обычные) × вода (облучённая/обычная), вода во всех группах замороженная; группы 29.1–29.4; облучение семян 12 ч; субстрат кокосовый, одинаков для всех — `sources/research-hub/studies/hyperbolic-agricultural/protocols/2026-06-29_exp29-irradiated-germination.md:10`–`26`. Канал облучения в протоколе exp29 не назван.

**LLM-пилот (16.06):** 1 кадр редиса (*Raphanus sativus*), CH17 vs контроль в одном кадре; слепая панель, 5 прогонов × 2 ориентации (оригинал/зеркало) — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-16_llm-blind-photo/report_en.md:6`–`7`, `:46`.

**Микроскопия (02.07 и 03.07):** эпидермис листа микрозелени брокколи (*Brassica oleracea*), съёмка телефоном через окуляр, без калибровки масштаба; 8 кадров (3 контроль / 5 обработка; **но `blind_key.tsv` — 9 строк, 3/6, и заметки incoming говорят, что отчёт использовал 9** — витрина репо, `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/guide/OPEN.md`, п. 4) и затем 52 кадра (34 контроль / 18 обработка) — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-02_microscopy-cell-structure/report_en.md:6`–`7`, `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-03_pattern-embedding-analysis/report_en.md:6`–`7`. Методы 03.07: DINOv2 + permutation-тест, blob-LoG ядра, structure-tensor, фрактальная размерность, слепая LLM-панель — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-03_pattern-embedding-analysis/report_en.md:27`–`31`.

## Данные и артефакты

- `data/photos/`: 23 фото (18 JPEG + 5 HEIC), объекты: plants 15, pea 4, chickpea 2, microgreens 2; с меткой irradiated — 1, control — 1, irradiated-ch17 — 2 — `sources/research-hub/studies/hyperbolic-agricultural/data/README.md:44`–`52`.
- 13 RCT-корзин (`control/`, `ch17-*`, `ch19-*`, `ch21-*`) — пустые плейсхолдеры — `sources/research-hub/studies/hyperbolic-agricultural/data/README.md:68`–`71`.
- `data/exp29-setup/` — 16 фото закладки + рукописный протокол — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-29_exp29-setup-observation/report_ru.md:4`.
- `data/incoming/2026-07-08_earlier-samples/`: 16 макро-фото роста, «первый день» (фото + 20 МБ видео, gitignored), 8 доп. кадров микроскопии — `sources/research-hub/studies/hyperbolic-agricultural/data/incoming/2026-07-08_earlier-samples/MANIFEST.md:10`–`21`.
- `results/llm_blind/runs.json`, `KEY.json` — 10 слепых прогонов и ключ — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-16_llm-blind-photo/report_en.md:133`–`134`.
- Скрипты: `scripts/llm_analysis/run_blind_panel.py`, скрипты отчётов (`embed_test.py`, `nuclei_test.py`, `pattern_analysis.py`, `color_greenness.py` и др.) — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-03_pattern-embedding-analysis/report_en.md:115`–`117`.
- 52 кадра микроскопии M52 лежат **локально вне репозитория** (`~/mc-work/drive_micro/...`) — `sources/research-hub/studies/hyperbolic-agricultural/reports/percipient_reports/PLANT_CENSOR_EVIDENCE_SO_FAR.md:55`–`56`. **Поправка 2026-11-19 (витрина репо — канон):** `per_frame_metrics.json` теперь закоммичен (`reports/2026-07-03_pattern-embedding-analysis/data/per_frame_metrics.json`), медианы доли ядер (0.094 против 0.146; плотность 7.5 против 11.4) пересчитаны из него витриной; сами кадры в репо по-прежнему нет, скрипты анализа не запускались (`github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/guide/EVIDENCE.md`, `guide/OPEN.md`).
- **Чего в репозитории нет:** текста самого протокола v8.3 (в `protocols/` только файл exp29, хотя дерево обещает «Experiment protocols (v8.3)» — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:227`); подсчётов всхожести, T50, высот, биомассы — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:76`; фото по каналам 19 и 21 — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:80`; данных о биомассе редиса («tracked separately») — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-16_llm-blind-photo/report_en.md:35`; результата exp29 на стадии роста.

## Результаты — как заявлено в репозитории

- RCT v8.3: количественных результатов нет — **план** — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:60`.
- Редис, слепая LLM-панель: 10/10 прогонов выбрали сторону обработки (5/5 в каждой ориентации), средняя уверенность 67/100 — **измерено** (перцептивно, одна модель, один кадр) — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-16_llm-blind-photo/report_en.md:80`–`84`. Номинальный биномиальный p ≈ 0.001 — описательный, прогоны не независимы — `:104`. Пиксельные метрики (покрытие зеленью, морфология листа) преимущества **не подтвердили** — `:102`.
- Exp29, стадия закладки: видимого эффекта облучения нет «и быть не может»; различия в пределах шума — **измерено** (наблюдение 3 LLM-агентов) — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-29_exp29-setup-observation/report_ru.md:10`–`13`, `:41`.
- Микроскопия 02.07 (8 кадров): ExG 12.2 (контроль) vs 16.6 (обработка); доля зелёных пикселей 0.12 vs 0.20; слепой ранг зелёности 5.17 vs 4.10 — **предварительно** — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-02_microscopy-cell-structure/report_en.md:25`–`27`. Циркулярность клеток — без различия (Δ ≈ +1–3 %) — `:38`. Самый зелёный кадр — контрольный; зелёность частично зависит от баланса белого — `:45`.
- Микроскопия 03.07 (52 кадра): DINOv2 LogReg balanced accuracy 0.921, p=0.001 (1000 перестановок); kNN 0.767; нег-контроль по яркости/зуму/цвету 0.418 (p=0.79); после регрессии прокси 0.902 — **предварительно** — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-03_pattern-embedding-analysis/report_en.md:42`–`45`.
- Там же: доля площади ядер 0.094 → 0.146 (+55 %, p=0.028, δ=+0.38); плотность ядер 7.5 → 11.4 (+51 %, p=0.002, δ=+0.54); когерентность 0.569 → 0.606 (+6.4 %, p=0.003, δ=+0.52); фрактальная размерность 1.234 → 1.388; лакунарность 5.82 → 4.27 — **предварительно** — `:55`–`59`.
- Там же: слепая LLM-панель — 51 % (уровень случайности) — **измерено** — `:68`. Зелёность на большом наборе не воспроизвелась (0.514 vs 0.517) — **измерено** — `:71`.
- «Направление биологически правдоподобно (облучение → изменение ядерной/тканевой структуры)» — **интерпретация**, сам отчёт называет это слабым аргументом — `:82`.
- Вывод отчёта 03.07: «не доказательство эффекта обработки» — `:91`.
- Перцепиентный сеанс 30.06 (n=3 лотка, слепо для участника): субъективные впечатления; коды «17А»/«22А» навешены исследователем пост-хок — **интерпретация** (авторская модель ASRP, не физическое измерение) — `sources/research-hub/studies/hyperbolic-agricultural/reports/percipient_reports/PLANT_CENSOR_EVIDENCE_SO_FAR.md:17`–`27`.
- Упоминание «Радис side-by-side 11.05 — ИИ угадал 10/10 с флип-контролем» — пересказ отчёта 16.06 — `sources/research-hub/studies/hyperbolic-agricultural/reports/percipient_reports/PLANT_CENSOR_EVIDENCE_SO_FAR.md:60`.

## Ограничения и оговорки

Заявленные самим репозиторием:
- Ни одно утверждение README не является подтверждённым, статистически значимым или дозозависимым — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:60`.
- Единственная маркированная в кадре пара (горох, 04.06): один повтор, канал не указан, на контрольном лотке обильная белая плесень — неконтролируемый конфаундер — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:78`.
- Атрибуция CH17 — только свободный текст манифеста, без парного контроля — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:79`.
- Отчёт 16.06: одна модель, n=1 кадр, градиент освещения/плотность посева не исключены — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-16_llm-blind-photo/report_en.md:113`–`117`.
- Отчёт 03.07: псевдорепликация (нет меток кадр→лист; 92 % и p завышены утечкой), нет калибровки масштаба, не скорректированы множественные сравнения (доля ядер не проходит Бонферрони), n=18 в меньшем классе, нет рандомизации — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-03_pattern-embedding-analysis/report_en.md:85`–`89`, `:94`–`98`.
- Отчёт 02.07: группа «обработка» объединяет разные режимы (17 и 17+18+фрактал) — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-02_microscopy-cell-structure/report_en.md:67`.
- Сессии «цензоров» по фракталу не слепые, ведущий подсказывает ответы: «внушение, ценности ноль» — `sources/research-hub/studies/hyperbolic-agricultural/reports/percipient_reports/PLANT_CENSOR_EVIDENCE_SO_FAR.md:47`–`49`.

Внутренние несоответствия, найденные при чтении:
- Метка обработки в отчёте 03.07 — «channels 17+19 + transferred fractal» (`sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-03_pattern-embedding-analysis/report_en.md:6`), тогда как исследователь поправил: везде, где «17+19+фрактал», был только канал 17 (`sources/research-hub/studies/hyperbolic-agricultural/data/incoming/2026-07-08_earlier-samples/MANIFEST.md:26`–`27`; `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-02_microscopy-cell-structure/report_en.md:60`).
- Отчёт 02.07 говорит о 8 уникальных кадрах, манифест — о «9 most representative frames» (`sources/research-hub/studies/hyperbolic-agricultural/data/incoming/2026-07-08_earlier-samples/MANIFEST.md:23`).
- В RCT заявлены каналы 17/19/21, а в пилотах фигурируют «17+18+фрактал», «22А», «F/R/O/FRAC» — вне протокольной сетки (`sources/research-hub/studies/hyperbolic-agricultural/data/incoming/2026-07-08_earlier-samples/MANIFEST.md:25`, `:41`).
- Три несогласованные системы кодировки групп на фото exp29 — `sources/research-hub/studies/hyperbolic-agricultural/data/incoming/2026-07-08_earlier-samples/MANIFEST.md:37`–`41`; две разные сетки 2×2 — `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-29_exp29-setup-observation/report_ru.md:31`–`34`.
- Подпись «сверху фракталы» на композите не подтверждается изображением — `sources/research-hub/studies/hyperbolic-agricultural/data/incoming/2026-07-08_earlier-samples/DESCRIPTIONS.md:63`.
- README-таблица «Active Issues: 5 Open» соответствует #4–#8, но статус «Equipment Setup Pending» расходится с тем, что облучение семян фактически велось (exp29).

## Связи с экосистемой ASRP

- [[fbhfs-patent]] — исследование использует технологию эмиттера/каналов, IP-основа — заявка KZ 2025/1095.1; собственных IP-притязаний нет — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:241`.
- [[hyperbolic-blood-plasma]] — родственное исследование семейства; консультант по «методологии плазмы крови» — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:324`, `:267`.
- [[hyperbolic-saccharomyces]] — родственное исследование — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:326`.
- [[hyperbolic-daat-crystal]] — родственное исследование — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:325`. Что «кристалл» в crystal-арме = DAAT Crystal, репозиторий не утверждает.
- [[uap-reverse-engineering]], [[asrp-art]] — в таблице связанных репозиториев — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:327`–`328`.
- [[channel-19-21-taxonomy]] — каналы 17/19/21 как оси групп RCT — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:106`.
- [[valeria-ovseannicova]] — главный исследователь, автор экспериментальной программы — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:261`.
- [[denis-banchenko]] — директор программы, автор методологии — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:266`.
- [[ivan-savelev]], [[mykhailo-kapustin]], [[kyryl-zmiienko]], [[alexander-ovsyannikov]] — роли в команде — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:262`–`265`.
- [[asrp-too-pnir-kazakhstan]] — организация в контактном блоке README (владение ИС не заявлено) — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:350`.
- [[gfs-patent]], [[axionetic-patent]], [[drift-patent]] — перечислены в патентном портфеле — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:340`–`342`.
- [[patrons]] — блок «Support our work», 7 уровней меценатства — `sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:25`.
- hyperbolic-emitter-programs — прямой ссылки нет; связь только через номера каналов.
- HFAS — **связи в репозитории нет** (0 упоминаний).

## Доказано / заявлено

> Глубокое чтение 2026-11-19, repo @`9dbf211f`. Префикс `S/` = `sources/research-hub/studies/hyperbolic-agricultural/`. Входные данные: `materials/harvest/deep/hyperbolic-agricultural.json` (не канон).

This repository holds the design of a planned randomized trial of hyperbolic-field exposure on seed germination and plant growth, plus early pilot observations (photos, a microscopy pattern analysis, one blind image-model comparison). The repository itself states that no quantitative RCT results exist yet and that the pilot analyses are preliminary and not evidence of a treatment effect. The study is exploratory, relies on the emitter technology described in patent application KZ 2025/1095.1 (an application, not a granted patent), and makes no separate IP claim.

### Доказано (есть в репозитории)

- Repo itself states the RCT (protocol v8.3) has produced no quantitative results; all README targets are hypotheses. (`S/archive/README_2026-11-19_pre-showcase.md:60`)
- G1-G7 effect ranges (T50 -20-40%, germination +10-20% etc.) are planned targets, not data. (`S/archive/README_2026-11-19_pre-showcase.md:60`)
- No photo is attributed to any of the 13 RCT bins; CH19 and CH21 have zero photos. (`S/data/README.md:96`)
- The only in-frame labelled irradiated/control pea pair has an uncontrolled mould confound. (`S/data/photos/README.md:80`)
- Blind LLM panel on ONE radish frame: 10/10 runs (5/5 per orientation) chose the treated side; reproduced from results/llm_blind/runs.json (10 runs, all correct, confidences 60-70, mean 67). (`S/reports/2026-06-16_llm-blind-photo/report_en.md:84`)
- Pixel metrics did NOT confirm the LLM's perceptual preference on the radish frame. (`S/reports/2026-06-16_llm-blind-photo/report_en.md:102`)
- The p-value is descriptive only; runs are one model on one frame, not independent. (`S/reports/2026-06-16_llm-blind-photo/report_en.md:104`)
- At exp29 setup stage (12 h soak) three blind LLM observers saw no effect; observation only confirms the set-up happened. (`S/reports/2026-06-29_exp29-setup-observation/report_ru.md:10`)
- 8-frame microscopy pilot (3 control / 5 treated): ExG 12.2 vs 16.6, green fraction 0.12 vs 0.20 - preliminary, partly white-balance dependent. (`S/reports/2026-07-02_microscopy-cell-structure/report_en.md:14`)
- Greenness cannot be attributed to treatment on uncalibrated phone-eyepiece frames. (`S/reports/2026-07-02_microscopy-cell-structure/report_en.md:45`)
- Cell shape (circularity) shows no treated-vs-control difference; cell size could not be measured (no scale). (`S/reports/2026-07-02_microscopy-cell-structure/report_en.md:41`)
- 52-frame set (34 control / 18 treated): DINOv2 logistic-regression balanced accuracy 0.921, permutation p=0.001 (frame-level, leakage-inflated by report's own admission). (`S/reports/2026-07-03_pattern-embedding-analysis/report_en.md:42`)
- Nuclear area fraction medians 0.094 vs 0.146; independently reproduced from committed per_frame_metrics.json (34+18 frames; also density 7.5 vs 11.4, coherence 0.569 vs 0.606). (`S/reports/2026-07-03_pattern-embedding-analysis/report_en.md:55`)
- Blind LLM panel on 16 balanced frames: 51% = chance. (`S/reports/2026-07-03_pattern-embedding-analysis/report_en.md:68`)
- The 07-02 greenness result does not reproduce on the 52-frame set (g_chroma 0.514 vs 0.517). (`S/reports/2026-07-03_pattern-embedding-analysis/report_en.md:71`)
- Report's own conclusion: reliably distinguishable at frame level but not proof of a treatment effect (pseudoreplication, uncontrolled capture). (`S/reports/2026-07-03_pattern-embedding-analysis/report_en.md:91`)

### Заявлено, но не доказано

- RCT of hyperbolic field on germination/growth/yield across 6 crops and 8 substrates - a PLAN (protocol text v8.3 is not in the repo). (`S/archive/README_2026-11-19_pre-showcase.md:58`)
- 15,600 seeds (13 groups x 200 x 6 crops) is a design number, not an executed trial. (`S/archive/README_2026-11-19_pre-showcase.md:104`)
- Channel 14 mutagenesis hypothesis (new plant varieties) - no data anywhere in repo. (`S/archive/README_2026-11-19_pre-showcase.md:135`)
- >80% survival in Mars/Moon regolith simulants is a target; no regolith data exists. (`S/archive/README_2026-11-19_pre-showcase.md:118`)
- Crystal-mediated treatment arm is designed but unexecuted; which crystal is used is not stated. (`S/archive/README_2026-11-19_pre-showcase.md:121`)
- ~7-month schedule is planned; issues #4-#8 are still Open. (`S/archive/README_2026-11-19_pre-showcase.md:100`)
- Biological plausibility of the pattern signal is interpretation, flagged weak by the report. (`S/reports/2026-07-03_pattern-embedding-analysis/report_en.md:82`)
- Only coherence and nuclei density survive Bonferroni; nuclear area fraction is marginal; fractal/lacunarity direction only. (`S/reports/2026-07-03_pattern-embedding-analysis/report_en.md:65`)
- Percipient (ECP) impressions on plant trays are subjective hypothesis-generation data, not measurement (n=3, post-hoc codes). (`S/reports/percipient_reports/PLANT_CENSOR_EVIDENCE_SO_FAR.md:5`)
- Censor fractal sessions were not blind - the summary itself rates them as suggestion, zero evidential value. (`S/reports/percipient_reports/PLANT_CENSOR_EVIDENCE_SO_FAR.md:49`)
- Exp29 (2x2 seed x water, coconut substrate) was only laid down 2026-06-29; its growth-stage result is expected, not present. (`S/protocols/2026-06-29_exp29-irradiated-germination.md:4`)
- Cross-model, replicated fixed-geometry imaging and independent morphometry still needed to upgrade the radish pilot. (`S/reports/2026-06-16_llm-blind-photo/report_en.md:119`)

### Статус сейчас

- Header status 'Protocol Complete, Equipment Setup Pending' (README dated July 2026) lags the pilot work already in the repo (exp29, microscopy). (`S/archive/README_2026-11-19_pre-showcase.md:362`)
- README last-updated July 2026; repo HEAD 9dbf211 dated 2026-07-18. (`S/archive/README_2026-11-19_pre-showcase.md:360`)
- README states exploratory nature and no own IP claim; patent KZ 2025/1095.1 is an APPLICATION, applicants individuals per owner ruling. (`S/archive/README_2026-11-19_pre-showcase.md:241`)
- Exp29 macro photos carry 3 inconsistent group-coding systems that must be reconciled before morphometry. (`S/data/incoming/2026-07-08_earlier-samples/DESCRIPTIONS.md:42`)
- Researcher intent (2026-07-08): urgent analysis and blind channel prediction of the new earlier-samples batch - not done yet. (`S/data/incoming/2026-07-08_earlier-samples/MANIFEST.md:47`)
- As of 2026-07-07 a blind plant protocol with percipients was being designed; BLIND_KEY_plant_round1.tsv holds the key for 6 frames (3 control/3 treated), no results. (`S/reports/percipient_reports/PLANT_CENSOR_EVIDENCE_SO_FAR.md:8`)
- data/ has two surfaces: flat photos/ (canonical, 23 images) and 13 empty RCT bins awaiting researcher attribution. (`S/data/README.md:22`)

### Связи по глубокому чтению

Только связи с цитатой; цель существует в памяти.

- [[hyperbolic-emitter-programs]] — упоминает: no direct repo link; connection only via channel numbers (`S/archive/README_2026-11-19_pre-showcase.md:241`: «hyperbolic-field emitter/channel technology»)

### Поправки глубокого чтения

Сверка досье с полным клоном; приоритет над утверждениями выше о sparse-клоне. Формат: было → в репозитории → поправка.

- **Было:** maps/studies/hyperbolic-agricultural.md L68: 52 frames and per_frame_metrics.json lie LOCALLY outside the repo → **В репозитории:** per_frame_metrics.json IS committed (34 control + 18 treated frames); medians recomputed from it reproduce the report (0.094/0.146, 7.5/11.4, 0.569/0.606). Only the 52 PNG/HEIC frames and the script input dir ~/mc-work stay local. (`S/reports/2026-07-03_pattern-embedding-analysis/data/per_frame_metrics.json:2`) → **Поправка:** Dossier: per-frame metrics are in repo (reports/2026-07-03_.../data/per_frame_metrics.json); raw frames and scripts' input path are not (embed_test.py:9, nuclei_test.py:7).
- **Было:** L144: results/llm_blind runs.json, KEY.json, blind_key.tsv, scripts and the 3 mermaid diagrams were not read (diagrams 'not visible') → **В репозитории:** Now read: runs.json = 10 runs (5 A + 5 B), all correct, confidence 60-70 (mean 67). Timeline diagram (root_2.png) plans Apr-26 equipment, May pilot, Jun main-experiment start, Q3-Q4 monitoring, Jan-27 data analysis, Feb-Mar 2027 publication, with literal '\n' rendering bug; diagram 3 shows FBHFS -> emitter tech -> agri/blood plasma/DAAT crystal. (`S/results/llm_blind/runs.json:13`) → **Поправка:** Add to dossier: planned timeline (main experiment from Jun 2026, publication 2027 Q1) is a PLAN contradicted by status 'Equipment Setup Pending'; panel numbers verified.
- **Было:** L115 and entity links: [[asrp-too-pnir-kazakhstan]] = 'организация-владелец' → **В репозитории:** README only lists the LLP in the Contact block as 'Organization'; it never says the company owns the study IP or patents (and owner ruling: applicants are individuals). (`S/archive/README_2026-11-19_pre-showcase.md:350`) → **Поправка:** Reword dossier link to 'организация в контактном блоке'; do not imply ownership.
- **Было:** Dossier treats README 'no quantitative results' vs reports as an unexplained gap ('investigate-later') → **В репозитории:** git history explains it: commits 8704260/3df2a28 (2026-06-15) deliberately stripped analytics for an 'appearance-only scope'; analytic reports (06-16..07-03) were added afterwards (PRs #14-#25) and README was never updated for them; README 'Active Issues' still lists only protocol phases. (`S/archive/README_2026-11-19_pre-showcase.md:60`) → **Поправка:** Dossier: explain two-layer status as scope history (README = RCT plan layer, reports = pilot layer), not contradiction.
- **Было:** L56/L74: radish pilot is one frame 'CH17 vs control' (dated 16.06); 'только одна маркированная в кадре пара' = pea 04.06 → **В репозитории:** The radish frame is named microgreens_2026-05-11.jpg (captured 11 May) and is NOT in data/photos manifest (23 photos, 2026-05-02..06-10 contain no radish side-by-side); its CH17 label is 'researcher-provided' only. README says only ONE in-frame labelled pair exists - it overlooks this radish side-by-side frame. (`S/reports/2026-06-16_llm-blind-photo/report_en.md:72`) → **Поправка:** Dossier: note capture date 2026-05-11 and that the frame lives only under reports/.../charts and results/llm_blind; provenance = researcher label.
- **Было:** L13/L21: HFAS absent; L106 patent link only → **В репозитории:** Confirmed (0 HFAS hits across all .md). Additionally README never mentions the 2026-05-18 Kazpatent patent-attorney requirement or any applicant (individual vs company) - patent line is just 'Substantive Exam'. (`S/archive/README_2026-11-19_pre-showcase.md:47`) → **Поправка:** No dossier change; for showcase, label patent as 'application KZ 2025/1095.1' and do not claim grant.
- **Было:** L146: percipient session file not quoted (name in path) → **В репозитории:** Participant's first name is in the directory name reports/percipient_reports/2026-06-30-<name>/ and in PLANT_CENSOR_EVIDENCE_SO_FAR.md; the summary also says the link of 'Цензор Е' to that person is unconfirmed. Owner ruling (all PII names public) concerns other names - this one is a private person without a memory entity page. (`S/reports/percipient_reports/PLANT_CENSOR_EVIDENCE_SO_FAR.md:1`) → **Поправка:** Showcase pages must not name the participant or link that path; ask owner whether to rename the folder.


## Расхождения с памятью

- Память: «Live agricultural field trials, Day-4+ measurements; double-blind activation» (`maps/entities/hyperbolic-agricultural.md`, строка «Что»). Репозиторий: «no quantitative results exist yet» (`sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:60`); слов «field trial», «Day 4», «double-blind» в текстах репозитория нет.
- Память: «полевые агро-испытания; коммерция — HFAS» (`maps/overview.md:99`). Репозиторий: HFAS не упоминается; исследование «exploratory and asserts no separate IP claim» (`sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:241`). Связь с HFAS держится только на источниках вне этого репо.
- Память: статус «Active» (`maps/overview.md:99`). Репозиторий: «Protocol Complete, Equipment Setup Pending» (`sources/research-hub/studies/hyperbolic-agricultural/archive/README_2026-11-19_pre-showcase.md:362`).
- Память (`maps/clusters/rnd.md:58`–`64`) верно передаёт протокол v8.3 и числа отчёта 03.07. Репозиторий добавляет не отражённое в памяти: exp29 (2×2), LLM-пилот 10/10 по редису с неподтверждающими пиксельными метриками, отчёт 02.07 по зелёности, результат LLM-панели 51 % и невоспроизведение зелёности, перцепиентный сеанс, партия 08.07.
- Память: «README/data говорят "0 quantitative"… зазор между README и reports — investigate-later» (`maps/clusters/rnd.md:215`). Подтверждается: README обновлён «July 2026», но числа отчётов в него не внесены.
- Память: «репо не утверждает, что treatment-кристалл = DAAT Crystal» (`maps/clusters/rnd.md:230`) — подтверждается.
- Память: таксономия «Channel-19 = acceleration, Channel-21 = deceleration» (`maps/entities/channel-19-21-taxonomy.md:14`). В этом репозитории смысл каналов 17/19/21 не раскрыт вовсе; определён только канал 14 как «мутагенный».

## Открытые вопросы

- Какие именно 6 культур входят в RCT и где он проводится (площадка, условия)?
- Есть ли в протоколе v8.3 рандомизация и ослепление — текст протокола не опубликован.
- Начата ли фаза прорастания RCT (#4, срок Q2 2026) и где её данные?
- Чем закончился exp29 на стадии роста (ожидался ≈2026-07-02)?
- Что означают коды «17А», «22А», «F/R/O/FRAC», «17+18+фрактал» и что такое «перенесённый фрактал»?
- Какой прибор/эмиттер и какие параметры экспозиции для прямого и crystal-режимов (описан только водный режим)?
- Какой кристалл используется в crystal-арме?
- Есть ли связь результатов исследования с коммерческими сделками HFAS — из репозитория не следует.

## Что не прочитано

- Бинарные данные (фото, видео, `manifest.json`, `runs.json`, `KEY.json`, `blind_key.tsv`, скрипты `.py`, диаграммы `charts/mermaid/*.png`) — отсутствуют в sparse-клоне; схемы групп и таймлайн (Diagram 1–3) поэтому не видны.
- Русские версии отчётов (`report_ru.md` за 16.06, 02.07, 03.07) — зеркала английских, не читались построчно.
- Файл сеанса в `reports/percipient_reports/2026-06-30-*/` прочитан, но не цитируется: имя участника входит в путь и текст (PII); использована анонимная сводка `PLANT_CENSOR_EVIDENCE_SO_FAR.md`. Замечание для владельца: имя участника сеанса присутствует в пути файла репозитория.
- GitHub Issues #1–#8 — вне репозитория (сеть запрещена).
