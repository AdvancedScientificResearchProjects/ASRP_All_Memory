---
id: qtdsa
kind: project
lang: ru
title: "QTDSA (Quantum-Grade Time Deviation Sensor Array): массив датчиков отклонения времени"
status: draft
updated: 2026-12-21
visibility: public
---

# QTDSA (Quantum-Grade Time Deviation Sensor Array)

**Материалы исследования** · [Репозиторий](https://github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA) · [Скрипты для документации](https://github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA/tree/main/tools)

## О чём речь

QTDSA — спецификация массива датчиков отклонения времени. В ней описано, как сравнивать множество генераторов колебаний с эталоном. Это не биологический датчик [f:qtdsa.definition](../../docs/facts/qtdsa.ru.md#qtdsa.definition) [f:qtdsa.design-components](../../docs/facts/qtdsa.ru.md#qtdsa.design-components). Проект существует только как спецификация, с патентной заявкой ASRP не связан [f:qtdsa.c24-readme-only](../../docs/facts/qtdsa.ru.md#qtdsa.c24-readme-only). Устройство задумано для обнаружения нестабильности генераторов, а не как часы. В спецификации оговорено, что кварц не даёт абсолютного времени, микроконтроллер (MCU) не служит точным источником времени, а беспроводная связь не обеспечивает точное измерение [f:qtdsa.self-stated-limits](../../docs/facts/qtdsa.ru.md#qtdsa.self-stated-limits). В открытом репозитории есть документация, схемы и вспомогательные скрипты. Аппаратной части, прошивки и данных измерений нет [f:qtdsa.showcase-files-2026-11](../../docs/facts/qtdsa.ru.md#qtdsa.showcase-files-2026-11).

## Пересчёт опубликованных чисел

В начале каждого пункта — ответ на вопрос, воспроизводится ли опубликованное число. Для проверки расчётов использована указанная версия материалов. Совпадение расчёта само по себе не подтверждает независимое воспроизведение.

- **Данных недостаточно.** В проверенной версии QTDSA есть целевые параметры, но нет ряда измерений. Сверить предполагаемое разрешение с показаниями нельзя [f:qtdsa.reanalysis-readout](../../docs/facts/qtdsa.ru.md#qtdsa.reanalysis-readout) · [код](../../tools/reproductions/qtdsa/reproduce.py).

## Карточка проекта

| Поле | Сведения |
|---|---|
| Вопрос авторов | Обнаружение нестабильности. «Эта система не часы, она обнаруживает нестабильность» [f:qtdsa.self-stated-limits](../../docs/facts/qtdsa.ru.md#qtdsa.self-stated-limits) |
| Вид | Техническая спецификация на стадии концепции [f:qtdsa.s-qtd-4](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-4) |
| План | Групп, контроля, случайного распределения и слепой проверки нет. Проектные параметры: кварцевые резонаторы от 32 кГц до 50 МГц, термокомпенсированные кварцевые генераторы (TCXO), термостатированные кварцевые генераторы (OCXO), тактовые генераторы микроконтроллера (MCU) как вспомогательный экспериментальный канал. Измерительный блок с программируемой вентильной матрицей (FPGA) и время-цифровым преобразователем. Эталоны: генератор, синхронизированный по GPS (GPSDO), рубидиевый стандарт, резервный OCXO. Выходные показатели: Δf/f, отклонение фазы во времени и отклонение Аллана. Ничего из этого не собрано и не измерено [f:qtdsa.design-components](../../docs/facts/qtdsa.ru.md#qtdsa.design-components) |
| Выборка | Неприменимо: аппаратной части и данных нет [f:qtdsa.s-qtd-1](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-1) |
| Воздействие | Нет [f:qtdsa.s-qtd-4](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-4) |
| Показатели результата | Измерений нет. Показатели только запланированы [f:qtdsa.design-components](../../docs/facts/qtdsa.ru.md#qtdsa.design-components) |
| Предрегистрация | Нет DOI и записи в OSF [f:qtdsa.c24-readme-only](../../docs/facts/qtdsa.ru.md#qtdsa.c24-readme-only) |
| Открытые исходные данные | Данных нет. В открытом репозитории 24 отслеживаемых файла документации по пересчёту проверяющего. Автор насчитал 25 [f:qtdsa.showcase-files-2026-11](../../docs/facts/qtdsa.ru.md#qtdsa.showcase-files-2026-11) |
| Открытый код | Прошивки и программы для прибора нет [f:qtdsa.showcase-files-2026-11](../../docs/facts/qtdsa.ru.md#qtdsa.showcase-files-2026-11) |
| Независимое воспроизведение | В открытых фактах не задокументировано |
| Публикация | Нет DOI [f:qtdsa.c24-readme-only](../../docs/facts/qtdsa.ru.md#qtdsa.c24-readme-only). Сведения о рецензировании не задокументированы |
| Состояние | Стадия концепции и проектирования. Запланированная структура репозитория не создана, состав команды не опубликован [f:qtdsa.s-qtd-4](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-4). Аппаратной части, прошивки, данных и патентной заявки нет [f:qtdsa.s-qtd-1](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-1) |

## Опубликованные числа

| Число | Что обозначает | Основа числа | Оговорка |
|---|---|---|---|
| Не менее 8 каналов, целевой диапазон 16–64 | Проектный параметр | Нет аппаратной части | Целевое число без аппаратной части и измерений [f:qtdsa.s-qtd-2](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-2) |
| 10–50 пс | Целевое разрешение | Нет | Формула не проверена. Ни один этап не начат [f:qtdsa.s-qtd-2](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-2) |
| 4 этапа | План работ, атомные часы на последнем этапе | Нет | Ни один этап не начат [f:qtdsa.s-qtd-2](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-2) |
| От 32 кГц до 50 МГц | Диапазон кварцевых резонаторов в проекте | Нет | Проектное значение, устройство не собрано [f:qtdsa.design-components](../../docs/facts/qtdsa.ru.md#qtdsa.design-components) |
| 409 строк | Длина первоначальной спецификации в одном README | Неприменимо | До переустройства демонстрационного репозитория [f:qtdsa.c24-readme-only](../../docs/facts/qtdsa.ru.md#qtdsa.c24-readme-only) |
| 24 | Отслеживаемые файлы в открытом репозитории | Неприменимо | По пересчёту проверяющего. Автор насчитал 25 [f:qtdsa.showcase-files-2026-11](../../docs/facts/qtdsa.ru.md#qtdsa.showcase-files-2026-11) |

## Известные проблемы, зафиксированные в памяти

- Значение «Quantum-Grade» в названии не определено в документе [f:qtdsa.s-qtd-3](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-3).
- Формула спецификации не проверена. Числа описывают цели проекта [f:qtdsa.s-qtd-2](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-2).
- Запланированная структура репозитория не создана. Состав команды не опубликован [f:qtdsa.s-qtd-4](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-4).

## Чего работа не показывает

- Аппаратной части, прошивки, данных и патентной заявки нет [f:qtdsa.s-qtd-1](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-1).
- Характеристики заданы как цели. Аппаратной части и измерений нет [f:qtdsa.s-qtd-2](../../docs/facts/qtdsa.ru.md#qtdsa.s-qtd-2).
- Связь с патентными заявками ASRP отсутствует [f:qtdsa.c24-readme-only](../../docs/facts/qtdsa.ru.md#qtdsa.c24-readme-only).

## Что не задокументировано

- Состав команды и уровень безопасности.
- Независимая проверка проекта.
- Сборка или измерения.

## Основания

Не задокументировано.

## Что из этого следует

Не задокументировано.
