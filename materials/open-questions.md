---
title: "Open Questions Registry"
title_ru: "Реестр открытых вопросов: что не сходится внутри study-репо"
type: moc
lang: ru
source: "github.com/AdvancedScientificResearchProjects/<repo>/blob/main/guide/OPEN.md"
related: ["[[claims-ledger]]", "[[evidence-map]]", "[[identifiers]]", "[[overview]]"]
status: draft
updated: 2026-11-19
---

# materials/open-questions.md — открытые вопросы и несходящиеся места study-репо

- **Что здесь:** пункты `guide/OPEN.md` каждого study-репозитория (после рестуктуризации — «витрина»): неувязки ВНУТРИ репо, которые само репо записало и не исправило. Это не опровержение исследования, а список мест, где нельзя цитировать цифру/статус без оговорки.
- **Не канон решений:** раздел «Решения владельца — очередь» только собирает вопросы; **ничего здесь не решено**. Решённое → `identifiers.md` / `claims-ledger.md`; рулинги владельца (напр. `identifiers.md` caveat h) не меняются.
- **Связанные реестры:** [claims-ledger.md](claims-ledger.md) (граница доказанного, строки `S-…` из `guide/EVIDENCE.md`) · [evidence-map.md](evidence-map.md) (страницы витрин) · [identifiers.md](identifiers.md) · [overview](../maps/overview.md); досье — `maps/studies/<slug>.md` (раздел «Открытые вопросы» — глубокое чтение первичных документов, шире).
- **Источник и охват:** `guide/OPEN.md` в ветке `main` на 2026-11-19. Нет страниц: `hyperbolic-daat-crystal` (guide/ отсутствует), `qtdsa` (OPEN в репо нет — разделы «Open questions» вшиты в `guide/EVIDENCE.md`). Пути — от корня репо, формат ссылки `github.com/AdvancedScientificResearchProjects/<репо>/blob/main/<путь>`.

## Классы

| класс | смысл | пунктов |
|---|---|---|
| `data-inconsistency` | расхождение данных/цифр внутри репо | 27 |
| `documentation-stale` | устаревшая документация (репо знает, но не правил) | 13 |
| `legal-status` | юридический/патентный статус не подтверждён | 12 |
| `needs-owner` | нужен владелец или внешний источник | 19 |
| **всего** | | **71** |

Один пункт = одна группа родственных неувязок из `OPEN.md` (счёт по группам, не по строкам таблиц репо; полный перечень строк — в самом репо).

## По исследованиям

### ASRP.art / Axionetic (`axionetic-art`)

Досье: [studies/axionetic-art](../maps/studies/axionetic-art.md) · репо: `github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| AXA-1 | `legal-status` | Исход содержательной экспертизы KZ 380648 (OQ-001); восстановимость PCT после отзыва по ст. 14(3) (OQ-002) — вопрос для патентного поверенного | `github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/docs/governance/OPEN_QUESTIONS.md` |
| AXA-2 | `needs-owner` | Права ASRP.art на метод RU 2848137 (OQ-017): лицензии/уступки/соглашения не найдено; решения основателя и поверенных OQ-023…OQ-053 открыты (52 из 53 строк реестра OPEN) | `github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/docs/governance/OPEN_QUESTIONS.md` |
| AXA-3 | `legal-status` | Вопросы поверенному: иностранные заявители и казахстанский патентный поверенный (OQ-040); основание приоритета PCT и оплата пошлины PCT за месяцы до подачи (OQ-041) | `github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/docs/governance/OPEN_QUESTIONS.md` |
| AXA-4 | `data-inconsistency` | Реестр зависимостей называет патент-репо axionetic «KZ 2025/1097.1 core patent», тогда как реестр патентов и аудит семьи — KZ 2025/0592.1 (KZ 380648); 1097.1 — номер biophotonic | `github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/data/registries/ECOSYSTEM_DEPENDENCIES.csv` |
| AXA-5 | `data-inconsistency` | Дата приоритета первой казахстанской заявки: 2024-11-18 против 2024-11-24 (OQ-003); петиция 2024-12-19 о добавлении соавтора против реестра с тремя заявителями при подаче | `github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/docs/patents/ASRP_ART_PATENT_FAMILY.md` |
| AXA-6 | `data-inconsistency` | RU 2823580: «withdrawn» в executive summary; число пунктов формулы 5 против 9 в раннем черновике (OQ-046); PDF BCI-обзора встраивает дату 2025-01-12, репо маркирует 2026 (OQ-022) | `github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/docs/governance/OPEN_QUESTIONS.md` |
| AXA-7 | `data-inconsistency` | Executive summary: кода платформы нет; прежний README: реализовано ограниченное синтетическое демо; реестр сырья — 9 строк при 8 файлах корпуса (один дубликат) | `github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/docs/executive/EXECUTIVE_SUMMARY.md` |
| AXA-8 | `documentation-stale` | Корневой `TECHNICAL_SPECIFICATION.md` — легаси, отличается от канонического; прежний README «Last reviewed: October 2026», а видео добавлено 2026-11-17; один из 55 юнит-тестов упал в чистом срезе (самоотчёт, не CI) | `github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/blob/main/TECHNICAL_SPECIFICATION.md` |

### ASRP.drift (`asrp-drift`)

Досье: [studies/asrp-drift](../maps/studies/asrp-drift.md) · репо: `github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| DRF-1 | `legal-status` | Статус экспертизы заявки KZ 413554 не подтверждён (`exam_status: TO VERIFY`); какой номер текущий — сайт показывает KZ 413554, кабинет присвоил рабочий номер той же заявке | `github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/analysis/patent-kz-413554.md` |
| DRF-2 | `needs-owner` | Согласовать с владельцем: формулировка «holder = ТОО» (у заявки заявители, не держатель; физлица не названы); русское написание и граф-id третьего члена команды; URL репо FBHFS и Biophotonic; контрольные суммы PDF | `github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/metadata.yaml` |
| DRF-3 | `data-inconsistency` | `metadata.yaml`: visibility «public», а репо private на GitHub (проверено 2026-11-19); карта патента «examination is ongoing» против `TO VERIFY`; три разных граф-id для общего слоя Kapustin Markers | `github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/metadata.yaml` |
| DRF-4 | `documentation-stale` | Ссылки на строки `MASTER_asrp-drift.md` в `ecosystem-relations.md` устарели (feeds list теперь на стр. 116); STYLE_GUIDE и `build_blueprint.py` всё ещё про «track-hub»; заметки «PNG not yet rendered» при закоммиченном PNG | `github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/analysis/ecosystem-relations.md` |
| DRF-5 | `needs-owner` | Что GFS реально потребляет от drift, если поток существует — не задокументировано ни с одной стороны; модели ЭЭГ-железа — TO VERIFY; содержание 184-страничного BCI-обзора (PDF надо прочитать) | `github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/analysis/ecosystem-relations.md` |

### Hyperbolic Agricultural (`hyperbolic-agricultural`)

Досье: [studies/hyperbolic-agricultural](../maps/studies/hyperbolic-agricultural.md) · репо: `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| AGR-1 | `needs-owner` | Текст протокола v8.3 отсутствует в репо; цели и дизайн 15 600 семян к нему не прослеживаются; какой кристалл в плече G7 (DAAT или иной); дальнейшие размещения security-уровней папок | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/README.md` |
| AGR-2 | `documentation-stale` | Шапка статуса отстаёт от работ: README июля 2026 «Protocol Complete, Equipment Setup Pending», при том что exp29, микроскопия и редис-панель уже в репо; график планов (issues #4–#8, старт в июне 2026) против записанного отсутствия основного эксперимента; hot-linked диаграммы старого имени репо | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/README.md` |
| AGR-3 | `data-inconsistency` | README «no quantitative results» против трёх отчётов с числами (пилотные прокси, не RCT); кадры микроскопии 07-02: отчёт — 8 (3/5), `blind_key.tsv` — 9 строк (3/6); кадр редиса не в манифесте из 23 фото; в exp29 примешан «experiment 17» без протокола и три системы кодов групп | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/reports/2026-07-02_microscopy-cell-structure/blind_key.tsv` |
| AGR-4 | `legal-status` | Статус патента: прежний README — «substantive examination», независимого подтверждения нет, заявители не названы | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/README.md` |
| AGR-5 | `needs-owner` | Согласие участников на упоминание в (публичном) репо перципиентского слоя не зафиксировано | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/reports/percipient_reports/` |

### Hyperbolic Blood Plasma (`hyperbolic-blood-plasma`)

Досье: [studies/hyperbolic-blood-plasma](../maps/studies/hyperbolic-blood-plasma.md) · репо: `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| BLP-1 | `data-inconsistency` | Протоколы расходятся: время экспозиции (≈1 ч 12 мин / 35–40 / 30 мин / окна 68–94 мин в логах); пробирки и центрифуга (EDTA, 3000 об/мин, 10 мин в issue 3 против без антикоагулянта в issue 1 и 2000 об/мин, 5 мин в логах); **тип антикоагулянта NOT VERIFIED** | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/original_research/reports/experiment_protocol_en.md` |
| BLP-2 | `data-inconsistency` | Часы: EXIF-метки фото и протокольные времена не совпадают у нескольких доноров (фото раньше/вместе с окном облучения у четырёх; сдвиг ≈3 ч согласовал бы, но не задокументирован) — ось времени свёртывания построить нельзя; дата OSF 25.01.2026 против более раннего лога донора | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/original_research/data/` |
| BLP-3 | `data-inconsistency` | Счётные единицы: 7 доноров, 101 фото, 40 одноканальных, 33 «образца», 19 триплетов от 5 доноров, «41 unique comparison sets»; 24 против 34 мультиканальных фото (сходятся арифметикой 24+10, это вывод); p 0.027 против точного 0.024; метод 0.027 не указан | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md` |
| BLP-4 | `data-inconsistency` | Внутри отчётов: 02-25 говорит ch19 высший лизис, таблица даёт ch21 выше (0.626 vs 0.595); 03-12 ставит ch19 > ch21 > контроль, при том что в строке Gemini контроль 26.3 % выше ch21 15.8 %; issue 5: фибриноген «In Progress», но r=0.72; PT/APTT «Complete» при папках «planned»; «8 LLM+CV моделей» против 4 семейств провайдеров | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/original_research/reports/` |
| BLP-5 | `needs-owner` | Персональный e-mail внешнего коллаборатора остаётся в трёх файлах зеркала (`ISSUE_1_UPDATED.md`, `ISSUE_2_UPDATED.md`, зеркальный README); удаление — решение мейнтейнеров; согласие доноров и скрининг не подтверждены артефактом; публикация статьи, DOI и журнал не названы (внешний факт) | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_1_UPDATED.md` |
| BLP-6 | `legal-status` | Продвинулась ли KZ 2025/1095.1 дальше «Filed» — в репо не записано | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/README.md` |
| BLP-7 | `documentation-stale` | Зеркальный README (423 строки) расходится с корневым (504 в прежней версии); issues 4, 7, 9 существуют только строками таблицы | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/README.md` |

### Hyperbolic DAAT Crystal (`hyperbolic-daat-crystal`)

Досье: [studies/hyperbolic-daat-crystal](../maps/studies/hyperbolic-daat-crystal.md) · репо: `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_DAAT_Crystal_Study`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| DAT-1 | `needs-owner` | Страниц guide/EVIDENCE.md, guide/OPEN.md, guide/FIGURES.md в репо нет ни в main, ни в ветке `fix/showcase-rules-2026-11` — сверка C16 держится на прежнем чтении; повторить после рестуктуризации репо | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_DAAT_Crystal_Study/blob/main/README.md` |

### Hyperbolic Emitter Programs (`hyperbolic-emitter-programs`)

Досье: [studies/hyperbolic-emitter-programs](../maps/studies/hyperbolic-emitter-programs.md) · репо: `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Emitter_Programs`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| EMP-1 | `data-inconsistency` | Muladhara: каталог 25 файлов/1 ч 12 м 17 с/41.36 МБ против посчитанных 24/1 ч 12 м 00 с/41.20 МиБ; строки каталога дают 139, итог 138; RAW_DATA: заявлено 75 файлов/54 аудио/≈46 МБ, посчитано 89 нетекстовых/68 аудио (разница — 14 аудио пирамид); папка пирамид — бейдж 8 файлов, на деле 14 аудио ≈173 МиБ; чистые тоны «10 мин» против 10 секунд | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Emitter_Programs/blob/main/docs/CATALOG.md` |
| EMP-2 | `data-inconsistency` | Даты: «Last Updated 10 November 2026» против коммитов до 2026-11-13; нумерация единственных файлов Channel 14/Systems «3»; раздел «Verification» в UX-аудите пуст | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Emitter_Programs/blob/main/docs/UX_REVIEW.md` |
| EMP-3 | `needs-owner` | Происхождение 8 программ не задокументировано при pending-трансформе; записи Великой пирамиды без источника/лицензии (имена похожи на ID видеоплатформы); протокол исследований и логи сессий не в репо; что такое «система Аваддон»; как Adam Kadmon нормирует; где описан излучатель; соответствуют ли каналы 14/17/19/21 каналам других исследований | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Emitter_Programs/blob/main/RAW_DATA/WORK_LOG.md` |
| EMP-4 | `legal-status` | В `LICENSE.md` и прежнем README — излучатели «protected by patent KZ 2025/1095.1» (зелёный бейдж); это заявка, новые страницы так и говорят; ранняя формулировка в терминах исцеления остаётся в истории git | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Emitter_Programs/blob/main/LICENSE.md` |
| EMP-5 | `documentation-stale` | Контактный блок содержит почтовый адрес и общий корпоративный e-mail ASRP; репо без Git LFS (~1.2 ГБ, pack ≈552 МиБ) | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Emitter_Programs/blob/main/README.md` |

### Hyperbolic Platform (`hyperbolic-platform`)

Досье: [studies/hyperbolic-platform](../maps/studies/hyperbolic-platform.md) · репо: `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Platform_Study`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| PLT-1 | `legal-status` | Стадия экспертизы KZ 2025/1095.1: это репо — TO VERIFY, а `hyperbolic-agricultural` называет конкретную стадию для того же номера; нужен реестр или сама заявка | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Platform_Study/blob/main/analysis/fbhfs-patent.md` |
| PLT-2 | `needs-owner` | Формулировка «holder = компания» в `metadata.yaml` и прежнем README при ненаименованных заявителях (нужна правка у владельца); ссылка на приватный репо Emitter Programs; граф содержит детали без источника (замечание о контрагенте Cortical Labs, поля ролей/личных данных узлов) — источник или удалить до широкого релиза | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Platform_Study/blob/main/metadata.yaml` |
| PLT-3 | `data-inconsistency` | Охват патента: синтез (раздел 1) — семена, плазма, дрожжи, когниция; страница патента и метаданные — четыре заявки (DAAT Crystal, ASRP.fashion, плазма, агро), дрожжей нет; заголовок дрожжей «cell count» (EN) против «cell mass» (RU); «Павлов 10+ раз» против двух строк | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Platform_Study/blob/main/analysis/MASTER_platform-synthesis.md` |
| PLT-4 | `documentation-stale` | `SPEC.md` — visibility public/TO VERIFY, `metadata.yaml` — private (2026-07-18); дата «today» 2026-07-11 в roadmap делает окно OSF устаревшим; `graph/README.md` называет `preview.html` и `libs/`, которых нет | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Platform_Study/blob/main/SPEC.md` |
| PLT-5 | `needs-owner` | Внешние источники: верификация DOI трёхмерного времени; DOI статьи о дисперсии и раке; регистрация OSF исследований растений и икры; удержится ли эффект плазмы за пределами одного оператора | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Platform_Study/blob/main/analysis/theory-foundations.md` |

### Hyperbolic Saccharomyces (`hyperbolic-saccharomyces`)

Досье: [studies/hyperbolic-saccharomyces](../maps/studies/hyperbolic-saccharomyces.md) · репо: `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| SAC-1 | `data-inconsistency` | Файл пререгистрации содержит уже полученный результат («found: raises cell count ×1.6–1.8») и впервые закоммичен 2026-06-10, после данных и отчёта; ранний README первичными ставил ферментацию, файл — счёт клеток, окклюзию и LLM-оценку; нужен замороженный апрельский текст OSF | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/OSF_PREREGISTRATION.md` |
| SAC-2 | `data-inconsistency` | README «reproducible» против отчёта «not yet a reproducible effect» (строже отчёт); крепость окраски «0.1 % MB + 0.01 % цитрата» против «0.1 мг/мл в 2 % цитрата»; журнал «ускорение 19-й частоты» против «номера каналов — идентификаторы ПО, не частоты» | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/reports/2026-06-09_density-analysis/report_en.md` |
| SAC-3 | `data-inconsistency` | Группа CH17+CH19 в README/гипотезах H9–H11, но не в условиях OSF, не в маппинге журнала, не в данных (N=25–50 под пять групп, в данных четыре); `data/README.md` — 198 фото/180 HEIC и «NOT attribute photos», против 990 изображений и маппинга; пилотные слепые прогоны предполагают окраску, которой не было; заголовок OSF («…Cell Dynamics and Morphology») против подзаголовка README («…Fermentation Dynamics»); «randomized double-blind» без записи рандомизации | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/README.md` |
| SAC-4 | `legal-status` | Статус казахстанской заявки KZ 2025/1095.1 и её заявителей не установлен: репо знает номер и «Substantive Exam» | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/README.md` |
| SAC-5 | `needs-owner` | Нужен доступ вне репо: страница OSF (что зарегистрировано 2026-04-04, DOI «TBD - pending»), рукописный лабораторный журнал (3 страницы, в репо только транскрипция), оригиналы HEIC; заявление аппаратного руководителя о каналах; рецепт окраски; лог рандомизации; цитата «синие киты» | `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/OSF_PREREGISTRATION.md` |

### QTDSA (`qtdsa`)

Досье: [studies/qtdsa](../maps/studies/qtdsa.md) · репо: `github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| QTD-1 | `data-inconsistency` | Минимум каналов: ТЗ — 8, Фаза 1 — 4–8, issue-шаблон — не менее 8 (какой — ворота Фазы 1?); разрешение «≤10–50 пс» против «≤50 пс»; атомные часы Фазы 4 против эталонов GPSDO/рубидий/OCXO | `github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA/blob/main/archive/README_2026-11-19_pre-showcase.md` |
| QTD-2 | `needs-owner` | Уровень безопасности для публичного репо (четыре уровня заданы, ни одному не присвоен); кто и когда заполняет состав команды («TBD»); контакт для инвестиций («pending», без URL) | `github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA/blob/main/archive/README_2026-11-19_pre-showcase.md` |
| QTD-3 | `documentation-stale` | Планируемые файлы (`metadata.yaml`, три `docs/`) не созданы, дата создания не указана; «Last Updated» июль 2026. OPEN/FIGURES-страниц в репо нет (есть только EVIDENCE) | `github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA/blob/main/archive/README_2026-11-19_pre-showcase.md` |

### UAP Reverse Engineering (`uap-reverse-engineering`)

Досье: [studies/uap-reverse-engineering](../maps/studies/uap-reverse-engineering.md) · репо: `github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| UAP-1 | `data-inconsistency` | Статистика графа: `graph/README.md` 275 сущностей/447 связей/64 факта, JSON — 499/896/83; PURSUE: README 164 карточки/8 синтезов/6362 строки MASTER, на диске 222/10/9306; Lazar: «24 выступления» против «25 + 1 внешний» транскриптов, на диске 26; «14 reference images» против 13 контролей + фото артефакта | `github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/graph/uap_kumu.json` |
| UAP-2 | `data-inconsistency` | Слепота хуже «2 из 3»: первый перципиент тоже частично не слеп; 10 параметров оценены после раскрытия референса; кросс-сравнение — другая таблица из 14 тем; протокол имеет только TP/FP-шаблон; ИИ-результат (тёмный эхиноид 0.9870) против референса «biometal» не согласован; 0.98 (кроп) против 0.8912 (полное фото) | `github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/analysis/ecp_validation_report.md` |
| UAP-3 | `data-inconsistency` | Граф связывает FBHFS-заявку с «UAP-adjacent oncology», README говорит, что патента под исследованием нет; граф-узлы outreach/Boeing/DARPA без источников; в README колонка Application пишет «KZ 413554» (не верифицировано); эскиз перципиента датирован 2026-04-02, за два дня до сессии (согласие на воспроизведение — только с разрешения перципиента и руководителя) | `github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/graph/uap_kumu.json` |
| UAP-4 | `documentation-stale` | Русский текст прежнего README: «все десять треков доступны, Трек 10 зарезервирован» против таблицы из 11 и 62 транскриптов Трека 10; Track 7 «placeholder» в README графа; папка `mermaid/` (60 PNG) не в дереве README; интервью Dubna архивировано дважды без перекрёстных ссылок; репо назван `UAP_Reverse_Engineering_Study`, папка — `ASRP_UAP_Reverse_Engineering_Study` | `github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/archive/README_2026-11-19_pre-showcase.md` |
| UAP-5 | `needs-owner` | Решения: OSF-пререгистрация и намерение подавать патент; источники (письма, ответы, даты) для каждого outreach-утверждения графа либо удаление узлов; название и ссылка на репо курса; дата ФБР 2026-04-19 (единственный автор YouTube) — не верифицирована | `github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/graph/uap_kumu.json` |

### Banchenko Dream Research (`banchenko-dream-research`)

Досье: [studies/banchenko-dream-research](../maps/studies/banchenko-dream-research.md) · репо: `github.com/AdvancedScientificResearchProjects/Banchenko_Dream_Research_Study`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| DRM-1 | `data-inconsistency` | Падение люцидных: −33 % в статье и MASTER против арифметики 62 → 48 = −23 %; три фазы дают 76 дней при окне 87 дней; период 2 — «дни 1–30 после старта» в статье (перекрывает дни просмотра), «30 дней после» в README/MASTER; группа-сны 21 → 55 («в 2.5 раза»), люцидные среди них 20 → 10 | `github.com/AdvancedScientificResearchProjects/Banchenko_Dream_Research_Study/blob/main/dream-synchronization/analysis/MASTER_dream-synchronization.md` |
| DRM-2 | `data-inconsistency` | «Клетка» определена для 7 участников, в пилоте 8; диаграмма потока ведёт дневники через бота Arcanum12th, в статье — Telegram; единственная ссылка на Arcanum12th (2020) — общая статья о нейросетях, hold-out не описан; Track 1 N=18 только в PDF; два разных механизма названы Banchenko-Market | `github.com/AdvancedScientificResearchProjects/Banchenko_Dream_Research_Study/blob/main/analysis/ecosystem-relations.md` |
| DRM-3 | `documentation-stale` | Прежний README: DOI `verified_against_source: false`, `metadata.yaml`: все 3 сверены в Crossref 2026-07-11; «Last Updated July 2026» при более поздней правке visibility на private | `github.com/AdvancedScientificResearchProjects/Banchenko_Dream_Research_Study/blob/main/metadata.yaml` |
| DRM-4 | `needs-owner` | Номер KZ-заявки для «Banchenko-Technology Set» и заявители не записаны; текст статьи Трека 3 отсутствует; оригинальный источник пресс-публикации о Треке 2 не найден; hops 2–4 «сны → бот → GFS → прогнозы» не доказаны (действие прогноза скрыто в живом боте, API GFS заявлено недоступным на 2026-11-19) | `github.com/AdvancedScientificResearchProjects/Banchenko_Dream_Research_Study/blob/main/metadata.yaml` |

### Global Forecasting System (`global-forecasting-system`)

Досье: [studies/global-forecasting-system](../maps/studies/global-forecasting-system.md) · репо: `github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| GFS-1 | `needs-owner` | 8 владельческих форков D1–D8 (ставки Polymarket; какая правда о числе пассов; бот grammY; как GFS вернёт вызываемый endpoint; Foresight vs Forecasting; 8 публичных утверждений, не пережившие проверку; статус GMS; исправление `study_repo: null`) — в очереди, не решены | `github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/ecosystem-reconciliation/analysis/decision-queue.md` |
| GFS-2 | `needs-owner` | Доступ к серверу: жив ли второй вход `/analyze` (GraphQL на корпоративном сайте); соответствует ли nginx закоммиченному конфигу; NCI SBIR/IONS — та же заявка, что отменённый солицитейшн, или новая; личности трёх несопоставленных имён; кусал ли дефект конфигурации в продакшене; 14 TO VERIFY gaps | `github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/ecosystem-reconciliation/NEXT.md` |
| GFS-3 | `legal-status` | Патентообладатель: ≈10 мест study говорят «ASRP LLP», в заявке — три физлица; нужен инструмент уступки или заявление владельца | `github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/ecosystem-reconciliation/analysis/decision-queue.md` |
| GFS-4 | `data-inconsistency` | Прежний README: три независимых направления против четырёх в таблице; сырых дампов 14 против 15; «callers mapped» 11 против 10 строк таблицы; Track 2 «working product with a live API» против Track 4 «no route»; маршруты 65 против 77 | `github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/ecosystem-reconciliation/analysis/QA_REVIEW.md` |
| GFS-5 | `documentation-stale` | Track 1–3 страницы всё ещё несут «held by ASRP LLP»; точные названия двух статей — `TODO(worker)`, хотя Crossref их даёт; две видеозаписи (≈250 МБ) в Git LFS вопреки `STYLE_GUIDE.md` §4; Track 2 README `raw/` «Planned» при трёх заглушках; последняя датированная проверка API — 2026-08-11, состояние 2026-11-19 («API down») — устное заявление владельца, не запись в репо | `github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/guide/OPEN.md` |

### Global Mental System (`gms`)

Досье: [studies/gms](../maps/studies/gms.md) · репо: `github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| GMS-1 | `needs-owner` | TODO: owner — номер заявки Kazpatent для GMS (в реестре нет, не утверждается); русские написания фамилий трёх членов команды; URL запросов об инвестициях; остаётся ли `intake/` в публичном репо | `github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/metadata.yaml` |
| GMS-2 | `data-inconsistency` | Kapusta и QRL: `ecosystem-relations.md:198` «no source states Kapusta runs on QRL» против `ecosystem-relations.md:373` «settled on the QRL ledger» и `gms-whitepaper-elements.md` §3 (список бок о бок); счёт упоминаний «Banchenko-Market» 4 файла против 8 по поиску; номер патента ASRP.art «327274 от 18.11.2024» (внешний) не связан с KZ 2025/0592.1 + PCT 412362 | `github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/analysis/ecosystem-relations.md` |
| GMS-3 | `documentation-stale` | DOI: `metadata.yaml:35` — verified (Crossref 2026-07-11), прежний фронт, `gms-whitepaper-elements.md` §1 и `QA_REVIEW.md:40` — «verify on journal page»; ярлык статуса Preliminary vs «Active, 2023–2026»; старые цепочки жизненного цикла остаются над поправкой в `gms-whitepaper-elements.md` §4; `whitepaper-figures.md` и `ecosystem-relations.md` не в индексе прежнего фронта и `metadata.yaml` | `github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/analysis/gms-whitepaper-elements.md` |
| GMS-4 | `legal-status` | Формулировка «одного патентообладателя ASRP ТОО ПНИР» для GMS/GFS без названных заявителей; номер патента для GMS не существует | `github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/analysis/MASTER_gms-ecosystem.md` |

### Inspira-X (`inspira-x`)

Досье: [studies/inspira-x](../maps/studies/inspira-x.md) · репо: `github.com/AdvancedScientificResearchProjects/Inspira-X_Study`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| INX-1 | `needs-owner` | Содержание статьи 10.66082/asrp-2026-001 (аннотация, N, результаты — извлечь только со страницы DOI); перечень 22 методик; даты roadmap; дата краудфандинга; проверка протокола DAAT на каналы Inspira-X; какой сигнал Inspira-X передаёт в drift | `github.com/AdvancedScientificResearchProjects/Inspira-X_Study/blob/main/clinical-validation/analysis/MASTER_clinical-validation.md` |
| INX-2 | `legal-status` | KZ 2025/0914.1 в аутентифицированном кабинете отсутствует, официальные материалы pending; статус KZ 2025/1097.1 — «formal → substantive» в `metadata.yaml`, «corroborated by cabinet (substantive)» в анализе экосистемы, ни то ни другое не подтверждено здесь; в `patents.md` указан «Holder» при ненаименованных заявителях | `github.com/AdvancedScientificResearchProjects/Inspira-X_Study/blob/main/analysis/ecosystem-relations.md` |
| INX-3 | `data-inconsistency` | `metadata.yaml`: публикация `verified_against_source: true`, при том что аннотация/N/результаты в репо отсутствуют; роль drift — «neuro-integration modules» против «respiratory module»; `patents.md` ссылается на раздел 9 дата-пака, а дата-пак заканчивается разделом 7 | `github.com/AdvancedScientificResearchProjects/Inspira-X_Study/blob/main/metadata.yaml` |
| INX-4 | `documentation-stale` | `SPEC.md` — visibility public, `metadata.yaml` — private (исправлено 2026-07-18); диаграммы «In progress»/«PNG — TODO owner» при наличии Mermaid и PNG | `github.com/AdvancedScientificResearchProjects/Inspira-X_Study/blob/main/SPEC.md` |

### ASRP.science Documents (`asrp-science-journal`)

Досье: [studies/asrp-science-journal](../maps/studies/asrp-science-journal.md) · репо: `github.com/AdvancedScientificResearchProjects/asrp.science-documents`

| # | класс | что не сходится / открыто | источник |
|---|---|---|---|
| JRN-1 | `data-inconsistency` | Статья 001: 5 из 12 процентов не пересчитываются из своих до/после (RR 32.00 % против 27.6 %; QoL табл. 2 19.11 % против 27.6 %; QoL табл. 3 28.48 % против 33.2 % и др.); текст «>25 %» против −24.70 %; строка Inspira-X табл. 4 расходится с табл. 1–2; сравнительные «arms» без описания; нет статметода и этики при выборке с детьми и пожилыми; дата 13 сентября 2025 против года DOI 2026 и даты БД 2026-04-11 | `github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/documents/inspira-x/content.en.md` |
| JRN-2 | `legal-status` | Статья 003: §2 «protected by patent KZ 2025/1095.1», §11 — заявка, патент не выдан, «rights holder ASRP LLP» (единственное место, где репо называет держателя) | `github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/documents/chrono-regulatory-hyperbolic-field/content.en.md` |
| JRN-3 | `data-inconsistency` | Статья 003: «confirmed» (§6) против потери значимости после поправки (§3); «preregistered prior to data collection» против ссылки [1] — общая рамочная регистрация и [2] (дрожжи) недоступна; Figure 1 показывает детектор Groq 33.3 %, не упомянутый в тексте; даты (обложка июнь, Crossref 2026-07-18, БД 2026-07-19); 002 «Issue №2» против «Issue 1 · Article 2»; 002 (май) ссылается на эмпирические корреляты в растениях/плазме, а 003 (июнь) говорит, что фото растений не несут доказательной силы | `github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/documents/chrono-regulatory-hyperbolic-field/content.en.md` |
| JRN-4 | `needs-owner` | Нет рецензента, редактора, отчёта, даты подачи/принятия — при том что прежний README называет журнал peer-reviewed; ISSN; этика/согласие для участников 001 и доноров 003; сырые данные (локально); английский полный текст 002; ответы Crossref не сохранены | `github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/archive/README_2026-11-19_pre-showcase.md` |
| JRN-5 | `documentation-stale` | Прежний README: DOI 003 «not yet registered» (в `metadata.yaml` verified 2026-07-19); «2 migrated / 2 active» при 3 опубликованных (две мигрированы, одна вставлена напрямую); «Last Updated» июль 2026, статус «Built» | `github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/archive/README_2026-11-19_pre-showcase.md` |

## Решения владельца — очередь

Сводка пунктов класса `needs-owner` по всем репо. Ни один не решён и не предрешён: нужна воля владельца, документ из его рук или доступ к внешнему источнику. Порядок — по числу затронутых исследований.

| # | вопрос владельцу | исследования | ссылки |
|---|---|---|---|
| Q1 | Патентообладатель: «ТОО держит» против заявителей-физлиц — сверить формулировки `holder` в метаданных и README (нужна правка у владельца или инструмент уступки) | DRF, PLT, INX, GFS, GMS | DRF-2, PLT-2, INX-2, GFS-3, GMS-4 |
| Q2 | Стадия и заявители KZ 2025/1095.1 (FBHFS) и KZ 2025/0914.1 / 1097.1 (Inspira-X / biophotonic): подтвердить по реестру или самой заявке и поправить репо, где неверно | PLT, AGR, BLP, SAC, EMP, INX, JRN | PLT-1, AGR-4, BLP-6, SAC-4, EMP-4, INX-2, JRN-2 |
| Q3 | Исходы и права по ASRP.art: KZ 380648 (экспертиза), PCT (восстановление), RU 2848137 (права), вопросы поверенному OQ-040/041 и решения OQ-023…053 | AXA | AXA-1, AXA-2, AXA-3 |
| Q4 | Согласие участников и доноров, этика: перципиенты на планшетах агро, доноры плазмы, участники статьи 001, перципиенты ECP (эскизы), лишний персональный e-mail в зеркале плазмы (удалить?) | AGR, BLP, JRN, UAP | AGR-5, BLP-5, JRN-4, UAP-5 |
| Q5 | Решение по публичности и состав команд: security-уровни, видимость репо/`intake/`, URL запросов об инвестициях, русские написания, состав команды QTDSA | AGR, QTD, GMS, DRF | AGR-1, QTD-2, GMS-1, DRF-2 |
| Q6 | Очередь решений GFS: D1–D8 (ставки Polymarket, число пассов, endpoint, naming Foresight/Forecasting, 8 публичных утверждений, статус GMS, исправление `study_repo: null`); доступ к серверу (второй вход, nginx, дефект конфигурации); NCI SBIR/IONS; три несопоставленные личности | GFS | GFS-1, GFS-2 |
| Q7 | Происхождение и полнота данных: 8 программ эмиттера без происхождения, записи пирамиды без лицензии; рецептура окраски, лог рандомизации, замороженный текст OSF, лабжурнал (дрожжи); текст протокола v8.3 и кристалл G7 (агро); статья Трека 3 и пресс-публикация (сны) | EMP, SAC, AGR, DRM | EMP-3, SAC-5, AGR-1, DRM-4 |
| Q8 | Решения по UAP: OSF-пререгистрация, намерение подавать патент, источники для outreach-узлов графа (или удаление узлов), репо курса, дата события ФБР | UAP | UAP-5 |
| Q9 | Журнал ASRP.science: рецензирование/ISSN/этика/сырые данные (при заявленном «peer-reviewed»), английский текст статьи 002 | JRN | JRN-4 |
| Q10 | Inspira-X: извлечь результаты статьи 001 со страницы DOI, перечень 22 методик, roadmap и дата краудфандинга | INX | INX-1 |
| Q11 | DAAT Crystal: страниц `guide/` в репо нет — решить, делать ли витрину (сверка C16 без неё держится на прежнем чтении) | DAT | DAT-1 |

Ссылки `XXX-n` ведут на строки таблиц выше.
