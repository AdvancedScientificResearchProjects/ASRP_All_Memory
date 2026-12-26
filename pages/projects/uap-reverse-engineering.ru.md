---
id: uap-reverse-engineering
kind: project
lang: ru
title: "Исследование обратной разработки UAP"
status: draft
updated: 2026-12-21
visibility: public
---

# Исследование обратной разработки UAP (UAP Reverse Engineering Study)

**Материалы исследования** · [Репозиторий](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study) · [Обработанные данные](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/tree/main/data/processed) · [Код обработки](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/tree/main/pipeline)

## О чём речь

Исследование обратной разработки неопознанных воздушных явлений (UAP) объединяет 11 направлений. Десять посвящены сбору и анализу открытых материалов. Одно — собственному небольшому эксперименту ASRP [f:uap-reverse-engineering.tracks-eleven](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.tracks-eleven). В репозитории есть одна групповая сессия расширенного когнитивного восприятия (ECP, протокол сессии восприятия), один контрольный тест классификатора изображений и один рисунок участника. Вместе с ними опубликованы протоколы, 13 контрольных изображений и обработанные результаты [f:uap-reverse-engineering.own-experiment-inventory](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.own-experiment-inventory). Лабораторных измерений объекта нет, папка аппаратных материалов пуста [f:uap-reverse-engineering.own-experiment-inventory](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.own-experiment-inventory). На сайте asrp.tech проект указан как действующая исследовательская программа [f:uap-reverse-engineering.site-listing](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.site-listing).

## Пересчёт опубликованных чисел

В начале каждого пункта — ответ на вопрос, воспроизводится ли опубликованное число. Для проверки расчётов использована указанная версия материалов. Совпадение расчёта само по себе не подтверждает независимое воспроизведение.

- **Да.** В отчёте о контрольном тесте указано z = 0,916. Пересчёт по опубликованной оценке, среднему и стандартному отклонению даёт z = 0,915995. Оценка изображения попадает в диапазон контроля и не устанавливает происхождение объекта [f:uap-reverse-engineering.reanalysis-score](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.reanalysis-score) · [код](../../tools/reproductions/aggregate/reproduce.py).
- **Зависит от расчёта.** В отчёте стандартное отклонение пяти контролей 0,1738 обозначено как отклонение генеральной совокупности (делитель n). Для одного невзвешенного набора контролей указанные диапазон и среднее дают при делителе n−1 отклонение больше 0,1924 даже с учётом округления. Для проверки опубликованного отклонения нужны оценки каждого изображения [f:uap-reverse-engineering.reanalysis-sd](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.reanalysis-sd) · [код](../../tools/reproductions/aggregate/reproduce.py).

## Карточка исследования

| Поле | Сведения |
|---|---|
| Вопрос авторов | Единого вопроса здесь не приведено. Проект объединяет исследование фрагмента, архивы сторонних материалов, их анализ и каталог публикаций [f:uap-reverse-engineering.tracks-eleven](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.tracks-eleven) |
| Вид | Поисковый проект. Одно эмпирическое направление с описательными результатами, десять архивных, аналитических или каталогизационных направлений [f:uap-reverse-engineering.tracks-eleven](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.tracks-eleven) |
| План исследования | Групповая сессия расширенного когнитивного восприятия, три участника. Только совпадения в описаниях. Для двоих из троих условия слепого теста нарушены (групповой звонок), первый участник уже видел объект. Ожидаемый уровень случайных совпадений не рассчитан [f:uap-reverse-engineering.s-uap-1](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-1) [f:uap-reverse-engineering.s-uap-7](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-7). Контрольный тест с ИИ: классификатор оценивал снимок фрагмента в сравнении с пятью ископаемыми морскими ежами и отрицательными контролями [f:uap-reverse-engineering.s-uap-2](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-2) |
| Выборка | Одна сессия, три участника, один объект [f:uap-reverse-engineering.s-uap-7](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-7). В собственном перечне материалов три отчёта участников, три отчёта ИИ, 14 изображений (13 контрольных и снимок фрагмента) [f:uap-reverse-engineering.own-experiment-inventory](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.own-experiment-inventory) |
| Воздействие | Нет, исследование описательное [f:uap-reverse-engineering.s-uap-1](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-1) |
| Показатели результата | Ответы участников сравнили с десятью эталонными параметрами. Совпадения только описательные [f:uap-reverse-engineering.s-uap-1](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-1). Оценка классификатора по запросу «bio/organic» («биологическое/органическое») [f:uap-reverse-engineering.control-test-numbers](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.control-test-numbers) |
| Предрегистрация | Нет, регистрация в OSF не выполнена [f:uap-reverse-engineering.s-uap-7](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-7) |
| Открытые исходные данные | Исходного снимка по нужному для запуска пути нет. Из клона репозитория в зафиксированном состоянии обработка не запускается. В README исследования сказано, что копия снимка лежит в `data/raw/control-images/` [f:uap-reverse-engineering.s-uap-3](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-3). В репозитории есть протоколы, отчёты и обработанные результаты [f:uap-reverse-engineering.own-experiment-inventory](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.own-experiment-inventory) |
| Открытый код | В репозитории есть код десяти этапов обработки изображений и результаты каждого этапа [f:uap-reverse-engineering.s-uap-3](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-3) |
| Независимое воспроизведение | Нет. Повторную сессию с ослеплением каждого участника по отдельности не проводили [f:uap-reverse-engineering.s-uap-7](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-7) |
| Публикация | В открытых фактах не задокументирована: ни DOI, ни статьи. Сведения о рецензировании не задокументированы |
| Состояние | В репозитории исследование указано как активное, а Research Hub указывает описательные результаты. В контрольном тесте с ИИ от 9 апреля 2026 года оценка снимка объекта попала в диапазон пяти ископаемых морских ежей [f:uap-reverse-engineering.s-uap-2](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-2). Тест не отличил объект от окаменелостей [f:uap-reverse-engineering.current-status](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.current-status). По снимку нельзя установить состав или происхождение [f:uap-reverse-engineering.s-uap-2](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-2). Курс UAP Reverse Engineering разрабатывается и на 21 декабря 2026 года не продаётся [f:uap-reverse-engineering.course-in-development-2026-12-21](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.course-in-development-2026-12-21). Patents Hub не приводит документов о выдаче патента ни по одной из своих заявок. В README исследования сказано, что у исследования нет патента [f:kazpatent.no-grant-documented](../../docs/facts/kazpatent.ru.md#kazpatent.no-grant-documented) [f:uap-reverse-engineering.s-uap-6](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-6) |

## Опубликованные числа

| Число | Что обозначает | Основа числа | Оговорка |
|---|---|---|---|
| 7 точных, 2 частичных, 1 несовпадение (из 10 параметров) | Совпадения ответов участников с эталоном | 3 участника, 1 сессия | Только описательные результаты. Это сводные числа отчёта. В его таблице 6 точных совпадений, 2 частичных или косвенных и 2 несовпадения. Отчёт указывает, что эти числа не подтверждают независимого совпадения ответов. У двоих из троих условия слепой проверки нарушены. Первый участник уже видел объект. Ожидаемый уровень случайных совпадений не рассчитан [f:uap-reverse-engineering.s-uap-1](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-1) |
| 0,8912 | Оценка снимка фрагмента по запросу «bio/organic» | 1 снимок | Для пяти ископаемых морских ежей диапазон 0,4441–0,9870, среднее 0,7320, стандартное отклонение генеральной совокупности 0,1738. Для фрагмента z = 0,916. Среди непохожих биологических изображений самая высокая оценка — 0,2093 (живой морской ёж). Два небиологических отрицательных контроля получили 0,0226 (камень) и 0,0001 (ржавый металл) [f:uap-reverse-engineering.control-test-numbers](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.control-test-numbers) |
| 0,98 | Прежняя оценка в README | 1 обрезанный снимок | Получена на фрагменте снимка. Для полного снимка 0,89 [f:uap-reverse-engineering.s-uap-4](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-4) |
| 11 направлений, 1 517 отслеживаемых файлов | Размер исследовательского репозитория | Неприменимо | Один раздел посвящён эксперименту [f:uap-reverse-engineering.tracks-eleven](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.tracks-eleven) |
| 222 файла, 10 сводок, 8 схем | Содержимое архива рассекреченных материалов PURSUE, посчитанное по файлам | Неприменимо | В README архива всё ещё стоят числа выпуска 01 [f:uap-reverse-engineering.pursue-disk-counts](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.pursue-disk-counts) |
| 163 исходных файла на 161 запись | Выпуск 1 архива | Неприменимо | Один файл за 1944–1945 годы повреждён в источнике [f:uap-reverse-engineering.pursue-r01-163-files-161-records](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.pursue-r01-163-files-161-records) |
| 64 записи | Выпуск 2 архива от 22 мая 2026 года | Неприменимо | В основном видео. Коды записей не пересекаются с выпуском 1 [f:uap-reverse-engineering.pursue-r02-composition](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.pursue-r02-composition) |
| 7 ведомств, 225 записей | Источники архива в двух выпусках | Неприменимо | В истории изменений архива стоит «от 11 до 13 ведомств», пояснения нет [f:uap-reverse-engineering.pursue-seven-agencies](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.pursue-seven-agencies) |

## Известные проблемы, зафиксированные в памяти

- У двоих из троих участников условия слепой проверки нарушены. Первый участник уже видел объект. Ожидаемый уровень случайных совпадений не рассчитан [f:uap-reverse-engineering.s-uap-1](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-1).
- Обработку нельзя воспроизвести: исходного снимка нет [f:uap-reverse-engineering.s-uap-3](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-3).
- Назначение фрагмента, его свойства как «биометалла» и «переменная радиоактивность» не подтверждены измерениями [f:uap-reverse-engineering.s-uap-4](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-4).
- Утверждения о работе с аудиторией и целях финансирования существуют лишь как узлы графа. Переписка не задокументирована [f:uap-reverse-engineering.s-uap-5](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-5).
- Связь с патентом в графе не подтверждена. Схема с лицензированием курса описана в README исследования и отсутствует в графе. Это только заявленная модель [f:uap-reverse-engineering.s-uap-6](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-6).
- На главной странице изложена схема коммерциализации. На той же странице она названа заявленной моделью без результатов [f:uap-reverse-engineering.patrons-and-course-loop](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.patrons-and-course-loop).
- Не выполнены повторная слепая сессия, лабораторный анализ, расчёт ожидаемых случайных совпадений, регистрация в OSF и подача патентной заявки [f:uap-reverse-engineering.s-uap-7](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-7).

## Чего работа не показывает

- Независимых совпадений между ответами участников. Авторы отчёта говорят, что подсчёт совпадений этого не показывает [f:uap-reverse-engineering.s-uap-1](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-1).
- Необычного происхождения фрагмента. Контрольный тест его не подтверждает и не исключает [f:uap-reverse-engineering.s-uap-2](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.s-uap-2).
- Лабораторных измерений объекта. В репозитории их нет [f:uap-reverse-engineering.own-experiment-inventory](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.own-experiment-inventory).

## Что не задокументировано

- Выводы за пределами описания. Research Hub указывает описательные результаты [f:uap-reverse-engineering.current-status](../../docs/facts/uap-reverse-engineering.ru.md#uap-reverse-engineering.current-status).
- Происхождение снимка фрагмента.
- Доход от меценатов или курса, запущенный курс.
- Сведения о рецензентах опубликованных материалов.

> **Публичное использование.** Не воспроизводить индивидуальные профили, сканы и описания, по которым можно узнать человека. Одних псевдонимов недостаточно для анонимности. Исторические ссылки не подтверждают, что доступ сейчас открыт или что материалы можно переиздавать.

## Основания

- [[uap]], [[arcanum12th-education]], [[study-toolchain]], [[uap-literature-base]].

## Что из этого следует

- [[ecp-2026-04-04-session]], [[asrp-media-banchenko-uap-interview-2025]].
