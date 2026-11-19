---
title: "Story — UAP reverse engineering hub: one own experiment, ten compilation tracks"
title_ru: "История — хаб UAP reverse engineering: один собственный эксперимент и десять компиляционных треков"
type: moc
lang: ru
source: "sources/research-hub/studies/uap-reverse-engineering/README.md"
related: ["[[uap-reverse-engineering]]", "[[bob-lazar]]", "[[vadim-chernobrov]]", "[[doe-los-alamos]]", "[[stanford-nolan]]"]
status: draft
updated: 2026-11-19
---
# UAP reverse engineering: история и смысл

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/guide/FIGURES.md)

> Смысловой слой (draft, не канон). Досье: [studies/uap-reverse-engineering](../studies/uap-reverse-engineering.md). `S/` = `sources/research-hub/studies/uap-reverse-engineering/`.

## Зачем
Не одно исследование, а «Хаб реверс-инжиниринга»: программа из 11 треков (`S/archive/README_2026-11-19_pre-showcase.md:74`–`76`). Только Трек 1 — собственный эксперимент: артефакт UAP-FRAG-001, 3 перципиента ECP и AI/CV-конвейер. Остальные треки — компиляции внешнего материала (Лазар, Чернобров, Дубна/элемент 115, OSINT, архивы людей и компаний). По содержимому хаба: набор методов (ECP как «инструмент порождения гипотез», OSINT-проверка нарративов, граф связей) и эталон стиля для других хабов (в drift указан как образец, `sources/research-hub/studies/asrp-drift/STYLE_GUIDE.md:4`).

## Что доказано
- Сессия ECP дала только описательные совпадения: 7 точных / 2 частичных / 1 промах из 10 референсных параметров — описательный счёт, случайный baseline в отчёте не приведён, перципиентов 3 и ослепление нарушено; отчёт сам отрицает независимую конвергенцию (`S/analysis/ecp_validation_report.md:87`–`89`).
- Ослепление нарушено у 2 из 3 перципиентов (общий групповой звонок) (`S/analysis/ecp_validation_report.md:162`).
- Контрольный AI-тест: артефакт визуально внутри диапазона окаменелостей ежовых и далеко выше отрицательных контролей; тест сам говорит, что визуальный классификатор не отличает окаменелость от небиологического двойника; происхождение не подтверждает и не исключает (`S/reports/ai_reports/AI-2026-04-09-control-test.md:141`, `:157`, `:241`).
- 10-стадийный CV-конвейер (s0–s9) описан как код: список стадий — `S/pipeline/run.py:25`–`36`, таблица этапов — `S/pipeline/README.md:9`–`13`; запуск и закоммиченные выходы здесь не проверялись.
- OSINT-методика на нарративах Лазара: проходит только элемент 115, и как стандартная физика (синтез JINR+LLNL — опубликованный внешний результат) (`S/osint-intelligence-analysis/analysis/uap-application.md:21`).
- Заявка Черноброва в РФ прекращена, не выдана (`S/chernobrov-archive/README.md:209`); архивы Треков 6–7 не приписывают смерть/реверс-инжиниринг конкретным лицам и компаниям (`S/people-analysis/README.md:177`, `S/corporate-economic-analysis/README.md:177`).

## Что заявлено, но не доказано
- Функция артефакта «навигационный маяк/триангуляция» держится на одной ссылке директора программы; независимых измерений нет (`S/analysis/ecp_validation_report.md`); «биометалл» и «переменная радиоактивность» — тоже справки, SEM/XRF/гамма-отчётов нет (`…:58`).
- Категория «темпоральный» — рабочая гипотеза по одной фразе (`S/analysis/uap-taxonomy.md:116`); таблица гипотез помечает «Supported» при нарушенном ослеплении (`S/archive/README_2026-11-19_pre-showcase.md:181`).
- Лазар S-4 и гравитационная тяга — одиночные свидетельства (`S/analysis/uap-taxonomy.md:46`); цепочка топлива Лазар → 115 → JINR/LLNL → Amentum — карта гипотез, не институциональный конвейер (`S/archive/README_2026-11-19_pre-showcase.md:329`).
- Связь геологии Казахстана с UAP — домысел, который должен стать проверяемым (`S/dubna-element-115-analysis/analysis/kazakhstan-uap-geological.md:3`).
- Рёбра UAP → DoE/LANL/Stanford/NCI/Boeing/VA опираются только на граф `uap_kumu.json` — «заявлено» (log.md, запись «глубокое чтение»; claims-ledger C22).

## Откуда и куда
- Один артефакт + ECP + CV → «результат»: ✅ код и отчёты есть; ❌ вывод о происхождении артефакта не делается самим отчётом.
- Хаб → гиперболическое поле / FBHFS / гипотеза десинхронизации: 🟡 только граф-узел `pat-fbhfs`/`th-hyperbolic` (`build_blueprint.py` не в клоне) (досье § Открытые вопросы); [платформа](hyperbolic-platform.md).
- Хаб → аутрич (DoE/LANL, NSWC IHD, Stanford/Nolan): 🟡 граф; ❌ контактов в репо нет.
- Хаб → курс «UAP reverse engineering»: 🟡 курс косвенно (SYLLABUS), явной ссылки на study в репо курса нет (`maps/courses/uap-reverse-engineering.md:23`).
- Хаб → статьи СМИ: ✅ «Dubna against or together with Area S4…» ([articles/media](../articles/media.md)).
- Хаб → патент / публикация: ❌ собственных нет.

## Как честно говорить снаружи
Хаб — подборка компиляций с одним малым собственным экспериментом: сессия ECP с нарушенным ослеплением и AI-контроль, не позволяющий судить о происхождении артефакта. Это инструмент порождения гипотез, а не доказательство аномального происхождения. Связи с государственными институциями — предположения графа, не подтверждённые контакты.

## Слабые места и открытые вопросы
- Кто и как проверил «референс» артефакта (упомянута электронная микроскопия, отчёта нет); какой chance-baseline для 7/10 при открытой формулировке.
- Размеры графа в README (275/447/64) расходятся с JSON (499/896/83) (досье § Поправки).
- Реальные контакты с DoE/LANL, NSWC IHD, Stanford/Nolan не подтверждены.
- Состояние курса и ID/дата OSF-регистрации.

## Материалы
[studies/uap-reverse-engineering](../studies/uap-reverse-engineering.md) · [articles](../articles/README.md) · [course](../courses/uap-reverse-engineering.md) · `S/analysis/ecp_validation_report.md` · `S/reports/ai_reports/AI-2026-04-09-control-test.md` · `materials/claims-ledger.md` C22
