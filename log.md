---
title: "Work Log"
title_ru: "Журнал работ"
type: moc
lang: ru
status: verified
updated: 2026-11-19
---

# log.md — append-only журнал

Датированный журнал ingest/изменений курируемого слоя. Только append, новые записи сверху.
Не писать сюда транзиентное — только durable-вехи.

- **2026-11-19 — прогон оценки слоя смысла (ветка `eval/2026-11-19-meaning`).** `.eval/golden.json` 52→70 (M1–M18; ref D2/D3/N10/S5 поправлены по канону); Haiku x3 на 70 вопросах: верно 97.1%, ложных 0%, M1–M18 100%; Sonnet на M: 94.4%, 1 ложь (M3 — «воспроизведён» из story без отметки). Причины и 5 предложенных правок памяти — `investigations/2026-11-19-meaning-eval-run.md` (правки не применялись).
- **2026-11-19 — цитаты после бампа пина `sources/research-hub` (ветка `fix/cites-after-pin-bump`).** После showcase-реструктуризации README каждого study-репо (и `journal/documents`) переписан; прежний лежит в `archive/README_2026-11-19_pre-showcase.md` и побайтно совпадает с README на SHA, по которому делались цитаты (проверено `git show <sha>:README.md`) — ~600 цитат `S/README.md:N` и `…/README.md:N` перепривязаны к архиву на ту же строку (blood-plasma story: `:43`/`:386` не совпадали исходно — исправлены по тексту на `archive…:84`/`:438`). Daat-crystal: README на main отличается от `6910e48` — 127 цитат перенесены по diff. Не-README файлы на SHA и на пине совпадают — цитаты держатся. Префикс `J/` исправлен на `journal/documents/`; устаревшие пометки «пин/origin/main/смонтированная копия» убраны. Новый `scripts/check-cites.py` (stdlib, read-only; тест `tests/test_check_cites.py`) резолвит `S/ J/ sources/…:line`, показывает missing/range и shift?-подсказки. Не резолвится: `S/original_research/data/patient-NN/en/README.md:15` (шаблон пути, hyperbolic-blood-plasma).
- **2026-11-19 — проверка согласованности (ветка `feat/memory-consistency`).** `scripts/check-consistency.py` (stdlib, read-only; тест `tests/test_check_consistency.py`; раздел в `guide/QUALITY*.md`). Находки и правки: `maps/overview.md` — «ТОО держит патентный портфель» помечено **[заявлено]** (иначе читалось как факт, C13/C15); `materials/identifiers.md` — добавлены ID, использовавшиеся в картах без реестровой строки: DOI Kletetschka `10.1142/S2424942425500045`, Zafar&Iatsunskyi `10.3390/bios13060595`, OSF `osf.io/8q42f` и OSF-DOI `BKFHX` (ошибка цитирования). Конфликтов дат подачи патентов после учёта предшественников/PCT нет.
- **2026-11-19 — сверка памяти с витринами study-репо (ветка `feat/study-showcase-ingest`).** После рестуктуризации 15 study-репо (страницы `guide/EVIDENCE.md`, `OPEN.md`, `FIGURES.md` на `main`; DAAT — страниц нет, QTDSA — только EVIDENCE) память сверена с ними (репо — канон над памятью). (1) `materials/claims-ledger.md`: новый блок из 91 строки `S-<исследование>-<n>` (proven / claimed / not-done) + оговорки в C17–C21; `materials/evidence-map.md`: раздел «Витрины study-репозиториев» (генератор `scripts/link-harvest.py`, константа `SHOWCASE`). (2) Новый реестр `materials/open-questions.md` (type moc): 71 пункт из `OPEN.md` по классам (data-inconsistency 27, documentation-stale 13, legal-status 12, needs-owner 19) + «Решения владельца — очередь» (11 вопросов, ничего не решено). (3) Строка «Витрина репозитория» (README, guide/EVIDENCE, OPEN, FIGURES) в 15 досье `maps/studies/` и 15 историях `maps/stories/`. (4) **Исправлены факты памяти, опровергнутые репо:** (а) `maps/studies/hyperbolic-agricultural.md` — «`per_frame_metrics.json` лежит локально вне репо» → файл закоммичен (`reports/2026-07-03_pattern-embedding-analysis/data/per_frame_metrics.json`, `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/guide/EVIDENCE.md`); (б) там же — микроскопия 07-02 «8 кадров (3/5)» → отчёт 8, но `blind_key.tsv` 9 строк (3/6) (`.../guide/OPEN.md` п. 4); (в) `maps/studies/hyperbolic-emitter-programs.md` — RAW_DATA «75 файлов / 54 аудио» (заявлено) → посчитано 89 нетекстовых / 68 аудио, разница = 14 аудио пирамид (`github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Emitter_Programs/blob/main/guide/OPEN.md`); (г) `maps/studies/hyperbolic-saccharomyces.md` — «нельзя установить, была ли формулировка CH19 в OSF до данных» → файл `OSF_PREREGISTRATION.md` впервые закоммичен 2026-06-10, после данных и отчёта 06-09 (`github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/guide/EVIDENCE.md`); (д) `maps/studies/uap-reverse-engineering.md` — счёт Lazar «24 выступления» дополнен: на диске 26 файлов транскриптов (`github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/guide/OPEN.md` п. 3); (е) claims-ledger C19 — p=0.027 → точный биномиальный 0.024, метод 0.027 не указан; C20 — дата файла пререгистрации; C21 — текст протокола v8.3 отсутствует, шапка README отстаёт; C18 — 5 из 12 процентов не пересчитываются; C17 — ссылки на строки README теперь указывают на `archive/README_2026-11-19_pre-showcase.md`. (5) Подключено: маршрут «что не сходится / открытые вопросы» в `index.md` (`scripts/gen-index.py`), `llms.txt` (`scripts/gen-llms.py`), `maps/home.md`, дерево README (`tools/tree.py`, `tools/build_facts.py`), граф пересобран (`tools/build_graph.py`). Решения владельца не затронуты (ruling `identifiers.md` caveat h не менялся). Не слито в main.

- **2026-11-19 — слой нитей и картина компании (ветка `feat/meaning-threads`).** `maps/threads/` — 9 сквозных нитей между проектами (сон → прогноз; Kapusta/QRL; гиперболическое семейство и каналы; FBHFS как хаб; заявители vs «ТОО держит»; стек Inspira-X/drift/DAAT; контур журнал ↔ исследования; UAP-рёбра только из графа; «соседство ≠ зависимость») + `README.md`, и `maps/company-overview.md` (картина компании). Только перекомпоновка уже зафиксированного (истории, реестры, claims-ledger); новых фактов нет; формулировки «заявители — физлица», «KZ 37070 не выдан», «API GFS не работает» — по решениям владельца. Подключено: маршруты в `index.md` (`scripts/gen-index.py`), `llms.txt`, `maps/home.md`, дерево README (`tools/tree.py`), узлы графа (`tools/build_graph.py`, группа `thread`). Eval — `investigations/2026-11-19-meaning-eval.md`. Не слито в main.
- **2026-11-19 — ревью историй `maps/stories/` (ветка `fix/stories-review`).** Состязательное ревью: самоотчёты/планы/абсентные утверждения вынесены из «Что доказано» или помечены («по README», «статья сообщает», «самоотчёт»); битые цитаты заменены строками файлов; вопрос «уступка на ТОО» снят по решению владельца 2026-11-19; статус экспертизы Drift/Inspira-X/GFS — «не подтверждён»; для DAAT/emitter/art/qtdsa указано, к какому SHA относятся строки (пины не менялись).
- **2026-11-19 — слой смысла `maps/stories/` (ветка `stories-2026-11`).** По одной истории на каждое из 15 исследований
  (`maps/studies/*`) + `README.md` (индекс): зачем, что доказано, что заявлено, цепочка «откуда и куда» с отметками ✅/🟡/❌,
  как говорить снаружи, слабые места, материалы. Источники — только досье (`maps/studies|patents|courses/`), реестры `materials/`,
  `publication-lineage`, `maps/articles/`; новых фактов нет, расхождения памяти названы, не выбраны. Подключено: ссылка «История и смысл»
  в каждом досье (относительная markdown-ссылка — слаги совпадают со слагами entity), строка в маршрутизации `index.md`
  (`scripts/gen-index.py`), `llms.txt` (`scripts/gen-llms.py`), `maps/home.md`, дерево README (`tools/tree.py`). Узлы графа не добавлялись.
  Сквозные нити между проектами и обзор компании — отдельная задача. Решения владельца 2–5 не затронуты.

- **2026-11-19 — глубокое чтение 15 репозиториев исследований (ветка `deep-read-2026-11`).** Прочитаны полные клоны 13 исследований
  + журнал `asrp-science-documents` + GFS (Sonnet/Haiku, цитаты проверены точным поиском; входы — `materials/harvest/deep/*.json`, не канон)
  и код 4 репозиториев Telegram-ботов. Итого 15 файлов находок: 491 связь (389 с целью в памяти), 141 расхождение «память vs репо»,
  все досье `maps/studies/` получили разделы «Доказано / заявлено», «Связи по глубокому чтению» и «Поправки глубокого чтения»
  (чтение на коммите репо; указатель research-hub местами старше). Главное: рёбра UAP → DoE/LANL/Stanford/NCI/Boeing/VA опираются
  только на граф `uap_kumu.json` → помечены «заявлено» (entity UAP → draft); arcanum12th-bot отдаёт в GFS только текст сна
  (платный необязательный `/analyze` в старом Telegraf-боте, теперь `forecast: false`; биосенсорного кода нет); Kapusta на QRL —
  по whitepaper p.13 (нарратив); рёбра «ТОО owns патент» → «source says: owns; registry: applicants are individuals»;
  DAAT — результатов нет; протоколы плазмы расходятся (экспозиция 30/35–40/68–94 мин, пробирки, p=0.027 vs 0.024 + позиционный
  confound); журнал — self-published (рецензентов/ISSN нет), таблицы 001 не сходятся; claim drift называет подсистему GFS; R²=0.111
  при N=10 — цифра статьи 2024; VAu 001-625-508 — по-прежнему не подтверждён реестром. Решения 2–5 не затронуты.

- **2026-11-19 — триаж реестра связей (ветка `ledger-triage-2026-11`).** Из 11 конфликтов «память неверна»: применено 8
  (таксономия каналов 19/21 + CH17, заголовок дрожжевого репо, DAAT «protocol to test» вместо «validates», 52 агента вместо 14,
  TXu002122428 отвязан от репо TARO, статус kapusta-money «не развёрнуто», счёт `maps/home.md` = 181 страница, «28» → 29 статей
  в harvest-входе); 2 уже были исправлены (gms/GFS «ASRP LLP», Lazar «5/5»); 1 опровергнут пересчётом: статей медиа 29, не 28
  (`maps/articles/media.md` верен). Новых entity-страниц 9 (`status: draft`): channel-17, gfs-code-repositories, asrpart-exp-001,
  kz-media-license, asrp-trademark-kz-94456, banchenko-tarot-copyright (последние три — только указатель на `materials/identifiers.md`,
  ADR-0002), traktor-camp-6, gitex-ai-central-asia-2026, uap-proof-of-concept-berlin-2026; `dmitry-pavlov` не создан (нужно решение
  владельца). Алиасы: 4 дописаны в существующие строки + 9 новых строк; остальные alias-of/merge — уже присутствуют, шум либо
  затрагивают отложенные решения 2–5 (Axionetic/PCT, Body Food/KZ 37070, Kazpatent) и не тронуты. Пересобраны ledger, index, llms, README-числа.

- **2026-11-19 — решения владельца по патентам (вопросы 1–2 отчёта навигируемости).** (1) Заявители по патентам
  остаются физическими лицами, уступку на ТОО пока не оформлять; это не блокер. Агентам: в публичных текстах не
  писать, что патенты принадлежат компании, — заявители физлица. (2) Требование Kazpatent о патентном поверенном
  и состояние заявок в кабинете — пока не обсуждается, отложено владельцем. (3) Axionetic `2026/000010`,
  (4) Body Food / `KZ 37070`, (5) 53 файла вне субмодулей в `sources/legal/` — отложены владельцем, не трогать.
  Агентам: номер `KZ 37070` не подавать как выданный патент — статус не подтверждён. (13) Паспорт
  `arcanum12th-documents` влит в его `main` (cherry-pick на текущий main, `0d6b219`); указатель субмодуля обновлён,
  связи статей пересобраны без потерь. (14) Владелец подтвердил: API прогнозов GFS сейчас не работает.
  (11) 19 репозиториев раздела «Не классифицировано» в `materials/repositories.md` (камеры/фотофиксация, экология ЛО,
  Smart City СПб и др.) — по решению владельца не трогать: вне ASRP, не классифицировать, не харвестить.

- **2026-11-19 — навигируемость для нового агента + связи материалов.** Эталонный набор 52 вопроса, чистый агент
  Haiku ×3: верно 78.2% → 96.8%, ложные утверждения 3.8% → 0%, вызовов на вопрос 8.91 → 6.70. Досье исследований,
  патентов и курсов; реестр связей (1046); реестр репозиториев (262); карты статей школы и СМИ `maps/articles/`
  (серии и темы внутри проекта, связи статья → курс / исследование / патент с проверкой цитатой). Отчёт и решения
  владельца: `investigations/2026-11-19-agent-navigability.md`.

- **2026-08-11 — сплошная реконсиляция GFS/GMS по всей организации; канон догнал cutover 2026-08-06.**
  Журнал молчал с 2026-07-24 — 18 дней, полностью перекрывающих окно cutover; канон о нём ничего не знал.
  Проведён обзор **220 репозиториев** + живых доменов + внешних реестров (Crossref ×5, Kazpatent,
  US Copyright, Devpost, org-профиль): 10 параллельных кластеров + **4 адверсариальных прохода**.
  Результат оформлен как **Трек 4 «Ecosystem Reconciliation»** в `Global_Forecasting_System_Study`
  (артефакт для владельца: `analysis/gfs-gms-ecosystem-map.md`; копия в
  `asrp.gfs-core/docs/research/2026-08-11-gfs-gms-ecosystem-map.md`).
  **Что изменилось в каноне:** [[claims-ledger]] — новые строки **C9–C14**; `rnd.md` — дата-каветы к
  [[gfs]], [[gms]], [[gfs-patent]] (Conflict Rule сработал: живой источник победил три утверждения
  канона); `commerce.md` — перепроверка мёртвых доменов на 2026-08-11 (+3 новых NXDOMAIN, 2 парковки).
  **Ключевое:** живой API GFS **не отдаёт ни одного analyze/forecast-маршрута** — `/gfs-api` выключен
  в 410 как security-fix (неаутентифицированный прокси, ~77 маршрутов, приватный ключ в env), а
  заменяющий модуль описан спекой и не построен → биллинг-плоскость без продуктовой. «5-pass» — не
  число из кода: сосуществуют **пять** схем нумерации, «Pass 5» имеет пять референтов. Дизайн GMS кодом
  не реализован (подтверждено адверсариально, охват измерим), **но** формулировку пришлось сузить:
  реальный код подписи кошелька и расчёта против Polymarket есть — в betting-подсистеме `gfs-model`,
  как фича GFS, без связи с Kapusta/GMS.
  **Методологическая веха:** все четыре адверсариальных прохода вернули «частично опровергнуто» или
  «сужено». Ни одна ключевая находка не пережила контакт без правки, и при этом ни одна не была ложной
  по существу — все были **переоценены по охвату**. Аргумент за адверсариальный второй проход как норму.
  ⚠️ Открыто: продовое значение `SELF_API_URL`/`GFS_MODEL_API_URL` в `asrp.tech-api` (решает, жива ли
  вторая дверь к `/analyze`) — нужен доступ к серверу. Не закрыт также вопрос NCI SBIR / IONS.

- **2026-07-24 — `arcanum12th-documents` ушёл в публичный доступ.** По итогам
  [[2026-07-19-readiness-audit]] владелец закрыл оба блокера: (1) git-history scrub выполнен
  (`git-filter-repo`, удалены `data/raw/documents_202606231336.json` +
  `data/raw/documents_content_202606231336.json` из всех коммитов, force-push в `origin/main`,
  подтверждено независимым bare-клоном с GitHub — старые SHA `1cb0718`/`8810a33`/`677ac2e`/`07eba1d`
  более не существуют, новый tip `52709d9`); (2) Zelle-донат-email
  (`zelle.notrhamerica.usa@gmail.com`) в `documents/philosophy-and-the-secret-meaning-donation/` —
  owner-решение: оставить как есть (намеренно публичный реквизит, не PII-риск по мнению владельца).
  Visibility flip `PRIVATE → PUBLIC` выполнен ([gh api](https://github.com/AdvancedScientificResearchProjects/arcanum12th-documents)).
  **Очередь публикации сиблинг-репо уточнена:** `arcanum12th-documents` не значился в
  исходной последовательности `Drift → Banchenko → GFS → Hyperbolic → Inspira-X → GMS` (это
  project-очередь, не repo-очередь) — владелец решил выпустить его вне этой очереди, немедленно.
  Остаются PRIVATE и всё ещё блокированы (см. [[2026-07-19-readiness-audit]] §3): `asrp.corporate-records`
  (history scrub не выполнен), `asrp.press` (copyright-политика не решена); `asrp.research-hub`
  ранее оценён как не-блокированный (частично public 7/7).

- **2026-07-23 — ASRP LLC (Florida) почтовый адрес добавлен в канон (LIVE Sunbiz).** Пользователь
  запросил адрес US-компании; прямой live-запрос к `search.sunbiz.org` по Document Number
  L17000209665 дал Principal/Mailing/Registered-Agent address = 7901 4th St N Ste 300,
  St. Petersburg, FL 33702, USA (changed 2026-02-28), FEI/EIN 82-3065295. Ранее в каноне был
  только registry_url без физического адреса. ⚠️ Это адрес registered agent (Registered Agents
  Inc), не операционный офис ASRP. Обновлено: `maps/entities/asrp-llc-florida.md`,
  `materials/identifiers.md`.

- **2026-07-20 — GFS Techstars Founder Catalyst 2026 deck сохранён.** Пользователь передал
  EN+RU PDF (заявочная презентация в Techstars Founder Catalyst 2026) → сохранены verbatim в
  `materials/presentations/gfs-founder-catalyst-2026/` (README.md с frontmatter + summary).
  Контент сверен с каноном: команда/патент/copyright/DOI GMS-GFS whitepaper — все совпадают с
  `identifiers.md`. **Новое, не в каноне (флаг для `ingest`):** DOI `10.66082/asrp-2026-003`
  (Article, Jul 2026, следующий в self-published серии после `-001`/`-002`) и упоминание IONS
  submission (Jul 2026) рядом с уже известной NCI SBIR (см. [[nci-sbir-fy26]]). Требует
  owner-верификации перед канонизацией.

- **2026-07-19 (2) — MVP-проход: agent-executable пункты плана Fable исполнены.** По итогам
  [[2026-07-19-readiness-audit]] + [[2026-07-19-fable-workplan]] §1, владелец подтвердил старт.
  Пять изменений: (1) **title_ru × 34** — весь оставшийся пробел закрыт сверкой `title` каждой
  project/publication-сущности против живого `sources/ecosystem-map/graph/asrp_kumu.json`
  (labelRu 34/34 совпали 1:1, ничего не придумано); lint (d) 34→0. (2) **orphans 26→0 —
  НЕ через 3 новых MOC-файла** (как предлагал план): проверка показала, что все 26
  cross-cutting сущностей (team/external/legal/outreach/accreditation) уже полностью
  перечислены в auto-generated `index.md` («по типу»: Команда/Внешние лица/Юрлица/
  Аккредитации/Раскрытия) — просто `lint.py`'s orphan-check (b) сканировал только
  `home.md`+`clusters/*.md`, не `index.md`. Фикс — `scripts/lint.py` MOC_FILES += `index.md`
  (одна строка) вместо трёх новых ручных файлов, которые дублировали бы уже-производный
  index.md и нарушали бы «один writable дом» (ADR-0002). (3) **BFS→commerce.md ingest**
  (владелец подтвердил владение материалом) — 5-модульная архитектура, именованные
  конкуренты (QuickResto/PosterPOS/iiko/mcstatus.ru/treegene.kz/XBODYBUILD), «BFS-генетический
  паспорт», тех-стек-caveat (2018 draft) добавлены в `maps/clusters/commerce.md` под
  `[[body-food-system]]`; бюджет/цена/SLA сознательно НЕ канонизированы (шаблонные примеры).
  (4) **19→5 битых wikilinks**: 14 инстансов в `maps/clusters/*.md` (hyperbolic-emitter-programs,
  qtdsa, axionetic-art, hiperbolic-generator, pub-reincarnation, crossref, asrp-books, taro,
  mental-object, neurointerface — все указывали на будущий контент вне 147-сущностного графа)
  переведены в обычный текст с пометкой «future entity», убраны wikilink-скобки — страниц для
  них по-прежнему нет, ничего не выдумано, просто перестали ложно матчиться линтом как «битая
  ссылка на существующий слаг». 1 инстанс в `maps/hub-drafts/README.md` (иллюстративный
  wikilink-пример синтаксиса, не реальная ссылка) → placeholder-многоточие. Оставшиеся 5 — в датированных
  `investigations/*.md`/`log.md` (историческая запись, задним числом не переписываем). (5)
  `investigations/README.md` статусы обновлены: Arcanum Landing Engine 📋→🟡, BFS-analysis ⏳→✅.
  Канон-health после прохода: lint (a) 5 (все historical) · (b) 0 · (c) 2 (неизменно, patent
  без ID — не пробел) · (d) 0 · (e) 0. `index.md`/`llms.txt` перегенерены.
  **Остаётся из плана Fable:** §2 owner-батч (PII-ruling×4, Ф3 да/нет, Zelle) · §3 owner-only
  (git-history scrub, Inspira-X патент-материалы — ссылка ожидается отдельно).

- **2026-07-19 — Readiness audit (Workflow, 3 агента параллельно) + Fable work-plan**
  (`investigations/2026-07-19-readiness-audit.md`, `investigations/2026-07-19-fable-workplan.md`).
  По запросу владельца ("привести asrp.memory в порядок" + параллельно Phase-1 + Fable в процесс):
  запущен `Workflow` — 3 параллельных Sonnet-аудитора (canon health / backlog status / Phase-1
  сиблинг-репо через `gh`) → 1 Fable-агент (`claude-fable-5`) independent second-opinion synthesis
  (прецедент [[2026-07-10-fable-review]], метод — [[ADR-0003-research-method]]). **Находки:** канон
  улучшился с 07-15 (broken links 27→19, orphans 31→26, 0 новых мёртвых ID); 5 backlog-пунктов
  перепроверены живьём — все всё ещё open (Inspira-X/Body Food, Ф3, PII-ruling×4, BFS→commerce.md
  ingest), кроме Arcanum README-статуса (stale-бухгалтерия, канонизация уже случилась); Phase-1: все
  5 PR смержены, все репо всё ещё PRIVATE, git-history scrub НЕ выполнен на 2 репо
  (`asrp.corporate-records` home-cities, `arcanum12th-documents` data/raw) — жёсткий блокер для
  паблика. Отдельным вызовом Fable сформировал секвенированный план работ (agent-executable /
  owner-batch / owner-only / навигация-без-Ф3 / параллельные дорожки) — рекомендация: НЕ ждать Ф3
  kumu-migration для навигации, а закрыть 26 orphan-сущностей type-MOC'ами
  (`maps/people.md`/`legal.md`/`outreach.md`) + точечно долить `related:` из уже живого
  `asrp_kumu.json`. Канон не тронут — только 2 investigation-снимка + этот лог + строка в
  `investigations/README.md`. Метод зафиксирован как повторяемый (владелец планирует такие
  ресёрчи регулярно).

- **2026-07-16 (3) — Investigation: Arcanum Landing Engine (`investigations/2026-07-16-arcanum-landing-engine.md`).**
  Read-only обзор 4 репо ASRP full-stack AI-системы лендингов для кейс-стади портфолио. Findings:
  agent `agent-landing-builder` (FastAPI + OpenAI `gpt-4o-mini`, headless JSON) — пайплайн
  planner→composer→validator→repair с deterministic-fallback; контракт `{sections:[{id,type,props}],
  themeStyles}` реплицируется по конвенции в 3 местах (agent-каталог / author-web editor-map /
  website `SectionRenderer.vue`), wire-тип opaque `GraphQLJSON`. Бэкенд — Node Apollo Server 4 +
  Sequelize/Postgres (не Python). **Timeline подтверждён: Arcanum-агент (первый коммит 2026-06-06)
  ПРЕДШЕСТВУЕТ Osnova-ребилду `osnova-gmbh/agent-landing-builder` "Landing Architect" (2026-07-07)
  ~на месяц** — Arcanum оригинал, Osnova позднейший форк. ⚠️ 2 замечания: (a) AI `LandingBuilderService`
  есть только в `asrp-core/arcanum12th-core/api` (клон `arcanum12th/arcanum12th-api` на 85 коммитов
  позади, без AI-фичи); (b) telegram-bot — отдельная линейка (dream-diary), не часть landing-пайплайна.
  Дословный dossier — вне репо (`ARCANUM_INVESTIGATION.md`). PII/секретов нет (собственный публичный
  прод-стек ASRP). Канон не менялся — process snapshot.

- **2026-07-16 (1) — Новый хаб `sources/commerce-hub` + BFS проектные документы.** Владелец
  прислал скриншот US Copyright-сертификата TXu002116250 (Body Food System, подтверждает уже
  канонизированную запись `identifiers.md`/`body-food-patent.md`, ничего нового по внешнему ID)
  + 3 PDF (`Body Food System v1.6.pdf`, `v1.8.pdf`, `BFS Vision Document.pdf`, 2018) + майндмэп
  архитектуры BFS. Под commerce-кластер не было sources-хаба (в отличие от research-hub/courses-hub/
  partnerships-hub/patents-hub) — создан новый приватный репо `asrp.commerce-hub` (owner-confirm
  получен), подключён субмодулем `sources/commerce-hub` (`update = none`, по образцу остальных
  хабов), структура `documents/<project-slug>/` копирует паттерн `research-hub/reports/`. 3 PDF
  запушены в `documents/body-food-system/`. Wikilink добавлен в `maps/clusters/commerce.md` (не
  сирота). **PII-флаг:** сертификат содержит контакт Rights-and-Permissions третьего лица (Anna
  Kornilova — личный email/телефон/домашний адрес) — не публичный research-контрибьютор/staff
  (в отличие от 6 имён `2026-07-15-pii-author-dossier.md`), поэтому НЕ канонизирован и нигде не
  закоммичен, включая сам скан сертификата. Майндмэп-картинка получена только как inline-вложение
  в чате (нет файлового пути) — не заингещена, ждёт файла от владельца.

- **2026-07-16 (2) — Анализ BFS-документов (`investigations/2026-07-16-bfs-document-analysis.md`).**
  3 параллельных GLM-агента запущены на 3 PDF; 2 из 3 упали (`Bash` заблокирован permission-
  правилом сессии, агенты пытались вызвать `pdftotext` вместо `Read`) — исправлено retry без Bash,
  но не дождался: `pdftotext -layout` сработал напрямую в основной сессии и дал точный текстовый
  слой всех 3 файлов быстрее и надёжнее OCR-по-картинке (третий агент, v1.8, честно отказался
  фабриковать нечитаемые по слайду детали — верно по ADR-0003, но неполно). **Находки (дословные
  цитаты, file:line):** v1.6/v1.8/Vision — не независимые документы, а кумулятивные версии одного
  текста (parity-diff подтверждён); 5-модульная архитектура; концепция «BFS-генетический паспорт»;
  именованные конкуренты с URL — QuickResto/PosterPOS/iiko (автоматизация ресторанов),
  mcstatus.ru/nutrigenetics + treegene.kz (ДНК-лаборатории), XBODYBUILD (потребительское приложение);
  тех-стек Java/Spring/MySQL/IntelliJ/Gradle/Git — но только для суб-модуля BFS-Restaurant, 2018
  draft, не подтверждён как актуальный. **Граница фабрикации:** разделы 4.4-6.5 Vision Document —
  шаблонные примеры («10 сек», «1Гб/месяц» и т.п.), НЕ реальные цифры BFS — бюджет/цена/SLA нигде
  не подтверждены, не канонизировать. PII не найдено. Ничего из этого ещё не внесено в
  `commerce.md`/`identifiers.md` — ждёт owner-confirm (см. investigation §10).

- **2026-07-15 (22) — INGEST: dream-sync журнальный DOI + чистка фабрикованного RG в каноне.**
  Пре-публикационный аудит study-хабов вскрыл canon-gap: verified журнальный DOI
  `10.33140/IIMJ.02.01.06` (Opast, Intl Internal Medicine J, Crossref ✅ 2024) статьи о синхронизации
  снов не был заингещен — `identifiers.md` #6 нёс только OSF-препринт `mgpxn`; добавлен (рекоменд.
  `2026-07-14-doi-resolution` §B). Плюс устранена self-inconsistency: `identifiers.md` #8 всё ещё нёс
  `RG 370913525` в колонке, хотя caveat (строки 128-129) уже флагует его фабрикованным — убран. Оба —
  из adversarial-verify. → `materials/identifiers.md`.
- **2026-07-14 (8) — RESEARCH: капитализация ASRP — asset-based синтез.** По запросу владельца
  (asset-based, canon-only, без догрузки приватных субмодулей). Собрал существующий verified-канон
  (identifiers.md, claims-ledger.md, commerce.md HFAS-раздел) в одну valuation-рамку с explicit
  confidence per компонент — новых фактов не верифицировал, только синтез. Ключевой вывод: единой
  денежной цифры канон честно не поддерживает (MONEY_FLOW-цифры — founder-disclosed, 0 realised);
  единственный medium-confidence числовой якорь — HFAS revenue-pipeline (€120k–7M/год diapазон,
  контрактно оформлен, 0 подтверждённых платежей). IP-портфель high-confidence по наличию/статусу,
  none по денежной оценке (pending-заявки, нет роялти-истории). → `investigations/2026-07-14-capitalization-asset-based.md`.
- **2026-07-15 (21) — MILESTONE: фаза постройки ЗАКРЫТА (оба owner-decisions решены + Ф3 отложена).**
  **Owner-rulings 2026-07-15:** #1 ✅ Inspira-X/Body Food = другие патентные аккаунты (материалы pending);
  #2 ✅ все 6 PII-имён = PUBLIC (публичные контрибьюторы, не студенты; 4 без entity → при Ф3); **Ф3 ⏸️ ОТЛОЖЕНА**
  (план готов `2026-07-15-f3-prep`, ADR-0002 Phase-1 помечена deferred). **Определение done выполнено:**
  (1) оба owner-decisions вынесены ✅; (2) Ф3 = явное решение (отложить) ✅; (3) freshness-cron wired ✅
  (первый плановый прогон — пн 07:00 UTC). Остаточные пункты — исполнение, НЕ решения: Inspira-материалы (когда
  дашь) + Ф3 (когда взять) + 4 PII-entity (при Ф3). Дальше память в steady-state: новое знание → skill ingest →
  канон; еженедельный freshness. За 07-14/15: 21 log-запись · Track B полный (M1-M6) · 6 GLM-пачек (N/P/Q/R + M1-judge + PII/Ф3).
- **2026-07-15 (20) — RESEARCH: PII-author досье для owner-decision #2 (GLM-4.7 → verified).** PII-safe harvest
  (снимки + docdump-метаданные, НЕ student-DB). Результат: **6 уникальных имён** (не 7 — Gonta дублировался),
  **все 6 = публичные research-контрибьюторы/staff/патроны** (Zmiienko/A.Ovseannicov/Chirkova/G.Ovseannicova/
  Raud/Gonta) — НЕ студенты; подтверждено OSF-авторством/study-ролями/patron-list/LinkedIn (verified мной:
  Zmiienko GFS:154, Chirkova OSF-prereg+$20k patron). 2 уже канонические entity. Досье:
  `investigations/2026-07-15-pii-author-dossier.md`. **Рекомендация: все 6 → PUBLIC; ждёт owner-confirm**
  (governance-решение — не канонизирую bulk сам). owner-decisions #2 → рекомендация готова.
- **2026-07-15 (19) — PREP: Ф3 execution-план (`investigations/2026-07-15-f3-prep.md`).** Ordered-план исполнения
  Ф3 kumu-migration: Шаг0 gate (аппрув ADR-0002 Phase-1) → Шаг1 upstream-фикс 4 багов в build_blueprint.py
  (точные diff'ы: d:66 patent-8, a:168 saccharomyces, b:304 OSF-DOI, c:318 fab-RG) → Шаг2 gen-entities kumu-reader
  (title_ru×34 + status + url; bug-c url-guard; regen-protection) → Шаг3 CI drift-check (нужен SUBMODULE_PAT).
  ⚠️ НЕ исполнено намеренно (до upstream-фикса миграция реимпортирует баги = регресс, R1-warning). Шаги 0/1/3 —
  владелец (чужой репо + аппрув + PAT); Шаг2-код готов написать по команде. Канон не тронут (prep-док).
- **2026-07-15 (18) — OWNER-RULING #1: Inspira-X/Body Food в других патентных местах.** Владелец: заявки
  `2025/0914.1` (Inspira-X) + Body Food **существуют в других патентных аккаунтах/местах** (не в этом кабинете —
  не пробел/отзыв); материалы предоставит позже. Статус `⏳ pending-materials` (ingest номеров/стадий при
  получении через skill `ingest`). Правки: `identifiers.md` caveat (h), `rnd.md` inspira-x-patent,
  `investigations/2026-07-14-owner-decisions` #1 → РЕШЕНО. Остаётся open только owner-decision #2 (PII-authors).
- **2026-07-15 (17) — DIAGNOSTIC: R1 kumu-migration readiness (GLM-5 → verified).** Ф3-готовность (ADR-0002
  Phase-1). Снимок `investigations/2026-07-15-kumu-migration-readiness.md`. **Локализованы 4 upstream-бага**
  (verified file:line в `build_blueprint.py`): a=saccharomyces group-2 (:168), b=OSF-DOI-как-статья (:304),
  c=сфабрикованный RG 370913525 (:318), d=patent-count «8» (:66). Выигрыш миграции (verified grep): title_ru×34
  (сейчас 0/147), status×52, url×29 structured. ⚠️ Порядок: upstream-fix ПЕРЕД Ф3 (иначе 4 бага реимпортируются
  richer); блокеры = CI submodules:false (4 workflow) + upstream-PR + owner-аппрув + bug-c утечёт через url.
  Канон НЕ трогал (диагностика). Движок: GLM-5, verified мной.
- **2026-07-15 (16) — INGEST: R2 arcanum + R3 presentations deep-harvest (GLM-4.7 → verified/selective).**
  Оба пула: **coverage подтверждён** (канон дозрел), минимум genuinely-нового. R2 (arcanum, 66 доков):
  +**Yulia Khimyak** (межд. психолог/гипнолог, интервью «Касты» ч.IX-X) → person-candidates #14; +**C8**
  claims-ledger («temporal medicine: pilot tests striking» — unbacked medical efficacy-claim, сам док хеджирует
  «requires controlled trials»). Отклонено: 8 внешних научных DOI (Popp/Ahn/Reimann/Luke… = контекст-цитаты в
  блог-доках, НЕ ASRP-канон — иначе identifiers = библиография всего), Miraglia (внешний автор). R3 (presentations
  + docdump): 0 genuinely-нового, но +chronology 2024 «**Русская галерея XXI»** №6/2024 (первое печатное упоминание
  ASRP.art, panor.ru). Движок: GLM-4.7, verified мной (file:line).
- **2026-07-14 (15) — FIX: docs/process-канон дрейф (Q1, GLM-5 audit → verified) + log dedup.** Q1 верно
  выделил: docs/01-10 = self-declared архив (docs/README:5), его незнание 07-14-тулинга by-design (НЕ дрейф).
  Реальный дрейф — в живых канонах, исправлено: (1) `README.md` — +claims-ledger в реестры (было 5/6),
  +ADR-0002/0003 в decisions (был только 0001), +freshness.yml в CI-строку; (2) `.github/workflows/README.md`
  — «Три»→«Четыре» workflow + новая секция `freshness.yml` (M2); (3) `AGENTS.md` — Lint +M2-freshness строка,
  Ingest +указатель на ADR-0003 (research-метод перестаёт быть устным). CLAUDE.md чист (наследует AGENTS).
  Бонус (Q1 side-finding): убран **дубликат H1** в log.md (был `# log.md` дважды — артефакт append). Движок:
  GLM-5, verified мной (все file:line сверены). docs/ архив НЕ трогал (верное решение — не churn'ить).
- **2026-07-14 (14) — FIX: Q2 science/consciousness + Q3 ID-sweep (GLM → verified/selective).** Q3 (ID-sweep,
  GLM-4.7): **реестр подтверждён полным** — 65+ внешних ID уже в identifiers, 0 критических пробелов (валидирует
  N-раунды + фикс №94456). Найдено: OSF `osf.io/Jgt3h` (chronology) — я проверил живьём (резолвится 200 +
  `10.17605/OSF.IO/JGT3H` 200) → **снят TO-VERIFY** hyperbolic-plants/fish-caviar (rnd.md), добавлен в identifiers
  как verified pre-registration. 2 IDNO контрагентов (PAPA'S/Organic Protect) — ОТКЛОНЕНЫ (это ID контрагентов,
  дом = commerce HFAS `sensitivity:internal`, не реестр ASRP). Q2 (science/consciousness, GLM-4.7): в основном
  **подтвердил консистентность** (валидирует N1/N3); «5 отсутствующих entity» = галлюцинация (все 4 существуют,
  verified); +2 минорных cabinet-divergence caveat в consciousness.md (axionetic/drift патенты). Движок: GLM, verified мной.
- **2026-07-14 (13) — INGEST: media consistency + person·external (P1, GLM-5 → verified).** (1) **D1 (HIGH):**
  trademark **KZ №94456** (логотип ASRP, NIIP Минюст РК 30.09.2024) был в media.md, но НЕ в реестре → добавлен
  в `identifiers.md` §Реестровые + квалифицирован в media.md (логотип, не продукт). Verify: media-documents/asrpart
  content.en.md:43,45. (2) **Blokhin-дизамбигуация:** гипотеза бэклога (T20) опровергнута — Sleep-Cube/Dreaming-Cell/
  Dream-Network = ОДНО лицо (Ilya S. Blokhin, соавтор Dorokhov); реальный 2-й = Tatyana Blokhina (ИВНД РАН), media
  её опускала → glossary квалифицирован, оба добавлены. (3) **person·external консолидация:** 13 кандидатов (+5
  упущенных: T.Blokhina, Pavlov, Gorelik, Cao, Piazolo) → снимок `investigations/2026-07-14-person-candidates.md`
  (entity НЕ создаём — генерируются, ждут Ф3); media.md:75-77 расширен + ссылка. (4) media.md stale «TO VERIFY
  handles» снят (P2: хэндлы в channels.md). Skip: `[[asrp-books]]` (принятая заглушка), press meta↔README status-
  drift (source-owned, нужен web), транслитерации (D6, ждут entity). Движок: GLM-5, verified мной.
- **2026-07-14 (12) — INGEST: partnerships completeness (P3, GLM-4.7 → verified) + channels confirmed (P2).**
  P3: сверка `partnerships-registry.md` против `website-content/tech/pages/collaborations` — **+2 партнёра**,
  значившихся на публичной странице, но отсутствовавших в реестре: **Waverox** (нейроинтерфейс/когнитивная
  аналитика, со-упомянут с Neiry) + **NeuroSputnik** (лаборатория нейротех, кластер Rebis/NeuroSputnik/Strategy);
  Rebis получил тип (был «—»); claim «7 партнёров»→«9». WireBee корректно остаётся непубличным (caveat). Verified
  мной (collaborations content.en:42-49). P2: channels.md **подтверждён полным** через website-content (все
  корп-хэндлы; VK уже в planned; личные LinkedIn команды = person-данные, НЕ каналы → не добавлены) — правок нет.
- **2026-07-14 (11) — FIX: cross-link/nav completeness (N3, GLM-5 audit → verified).** GLM-5 нашёл 7 сирот +
  9 missing-link среди фактов сессии. Применено (verified мной): (1) **home.md** — добавлен `claims-ledger` в
  реестры (был недостижим из точки входа); (2) **rnd.md STALE-fix** — FBHFS `2025/1095.1` статус «НЕ сверён»/
  «Приоритет-1» → «✅ Экспертиза по существу (cabinet 2026-07-14)» + снят TO-VERIFY + линк [[identifiers]] +
  HFAS-продуктизация (rnd не линковал identifiers вообще); (3) **consciousness.md** — новая секция Theory-anchors
  (4 классик-DOI LaBerge/Voss/Hameroff-Penrose/Tononi были осиротевшими в identifiers-таблице); (4) **commerce.md**
  — Молдова 4-я гео-точка (address не юрисдикция); (5) **education.md** — C3 seeded-метрики → claims-ledger.
  Сирота-остаток: Gromyko-ORCID (нет кластера без owner-роли — оставлен). Движок: GLM-5, verified мной.
- **2026-07-14 (10) — INGEST: glossary completeness (N4, GLM-4.7 → selective).** GLM-4.7 нашёл 27 кандидатов;
  adversarial-селекция: добавлены **4 концепт-якоря** (Temporal Desynchronization, 3DT `10.1142/S2424942425500045`,
  Channel Taxonomy H-field 17/19/21, QRL) — все истинно концептуальные, уже entity-страницы, но без glossary-опр.
  Отвергнуто 23: платформы/продукты (Inspira-X/DAAT/ASRP.drift·art·exchange/Kapusta/hyperbolic-*) = дублировали
  бы entity-страницы (против «одного дома»); UAP-субъекты (Lazar/Chernobrov/Dubna) = entity, не концепты (GLM сам
  флагнул); Blokhin/Biophotonic = уже в glossary. Движок: GLM-4.7, verified мной (все 4 wikilink резолвятся).
- **2026-07-14 (9) — FIX: canon self-consistency (N1, GLM-5 audit → verified).** GLM-5 прошёлся по всем 6
  реестрам + 6 кластерам + log; 0 🔴 (худшее — UK reinstatement — уже снято сессией), 5 🟠 + 6 🟡. Применены
  (verified мной file:line): identifiers.md ASRP LLC + «reinstated 2025-06-10»; chronology UK «reinstatement
  опровергнут»; rnd.md gfs-patent держатель «ASRP LLP»→«ТОО ПНИР» (ошибка); rnd.md inspira-x ⚠️ «не в кабинете»
  (owner-decision #1); glossary GFS +«офиц. title Foresight» caveat; commerce streams #2/#3 «✅ realised»→«🟡
  founder-disclosed» (→claims-ledger C6/C7); commerce DARPA «active»→«portal-access (НЕ award)». Adversarial-skip:
  `[[asrp-books]]` (media) — принятая Phase-1 заглушка, не баг; entity-транслитерации — генерируются. Движок:
  GLM-5, verified мной. lint (f): 0 ⚠️ review (инвариант «один дом» здоров).
- **2026-07-14 (8) — INGEST: chronology enrichment (N2, GLM-4.7 → verified, pilot-drain M1).** Обогащение
  `materials/chronology.md` через метод ingest-skill. Добавлено (verified file:line): точные даты подачи 5
  Kazpatent-заявок (2025-11-07 FBHFS+GFS · 11-08 Biophotonic+art · 11-12 drift) вместо расплывчатого «2025 —
  подача 5+»; FL reinstatement 2025-06-10; CEO-directive 2026-04-21; нейтральная HFAS-агрегат-строка (без
  контрагентов, sensitivity:internal → commerce). **Исправлено:** ложная строка «2026 UK reinstatement»
  УДАЛЕНА (противоречила 2019 DISSOLVED — уже в секции 2019); восстановлен хронопорядок 2025. Adversarial-drop:
  whitepaper «Journal January 2025» = дубль строки 2025-01; VAu-дата уже была. Провенанс: cabinet-status,
  corporate/README, whitepaper. Движок: GLM-4.7, verified мной (curl/grep file:line).
- **2026-07-14 (7) — INFRA (Track B M5+M6+M2-cron): coverage-manifest + research-ADR + freshness-CI.**
  (1) **M5 `scripts/coverage-manifest.py`** — content-file coverage по 21 субмодулю (не raw). Находки:
  arcanum12th-documents = **118 content, НЕ 1340** (алярм §10.3 снят); courses-hub (15) + partnerships-hub (3)
  держат **тёмный nested-контент** (не вычекучен) = видимый coverage-gap. (2) **M6 `decisions/ADR-0003`** —
  research-method (map→adversarial-verify + model-routing + PII-граница) канонизирован (перестаёт
  переизобретаться). (3) **M2-cron `.github/workflows/freshness.yml`** — еженедельно гоняет verify-freshness.py,
  auto-issue на НОВЫЙ dead (read-only, без секретов, KNOWN_DEAD не роняет). (4) **owner-decisions doc**
  (`investigations/2026-07-14-owner-decisions`) — #1 patent-account + #2 PII-authors вынесены с рекомендациями.
  Track B ПОЛНЫЙ: ✅ M1·M2(seed+cron)·M3·M4·M5·M6. Applier-скрипт + hard-gate lint(f) отложены (YAGNI —
  формат ещё не в ходу). Pilot-drain: де-факто сделан (8 ingest'ов сессии тем же методом).
- **2026-07-14 (6) — INFRA (Track B M1): ingest write-path построен + patent owner-ruling.**
  По аппруву владельца (дизайн — GLM judge-panel, `investigations/2026-07-14-m1-cheap-ingest-design`):
  (1) **skill `.claude/skills/ingest/SKILL.md`** — finding-record → type→registry routing → IN_CANON? →
  canon-ready patch (аппрув пачкой) → ритуал; границы owner-judgment. (2) **`scripts/lint.py` проверка (f)**
  — advisory «один дом» (ADR-0002): fact-key (patent/DOI/copyright/ORCID/ROR/BIN) в >1 writable-реестре,
  identifiers=канон-дом → 0 ⚠️ review на текущем каноне (инвариант здоров), не gate (exit 0). (3) AGENTS.md
  Ingest-процесс ссылается на skill+lint(f). **OWNER-RULING:** `2026/000010`+`2026/0347.1` = ПЕРЕНУМЕРАЦИЯ
  существующих (0592.1/413554), НЕ новые патенты → identifiers.md caveat (h) закрыт, «2 новые entity» из
  очереди снято. Track B: ✅ M2-seed · ✅ M3 · ✅ M4 · ✅ M1-write-path (skill+lint, applier-скрипт опционален позже).
- **2026-07-14 (5) — INFRA (Track B M2-seed): `scripts/verify-freshness.py`.** Read-only машинный
  freshness-верификатор канона (реализует verifier-feasibility matrix §10.2): извлекает DOI/ORCID/ROR/
  copyright/Companies-House из `materials/*.md`, проверяет против живых реестров, репортит ALIVE/DEAD/
  UNVERIFIABLE-OFFLINE. **НЕ мутирует канон** (уважает «M1 раньше M2»); stdlib+curl (CI-ready, exit-1 на
  НОВЫЙ dead; KNOWN_DEAD allowlist для уже-помеченного trbq5). Прогон end-to-end 2026-07-14: 21 ID live,
  1 known-dead. 🆕 при отладке пойман баг доверия к источнику: **DataCite JSON-API даёт false-dead на
  OSF-preprint-DOI** (3 живых DOI звал мёртвыми) → все DOI-проверки переведены на авторитетный doi.org-
  резолвер. CI-cron НЕ подключён (standing-config = решение владельца). Ловит именно тот класс дефекта
  (`trbq5`), из-за которого рефлексия сессии била тревогу о протухании.
- **2026-07-14 (4) — INGEST: 🟢 tail drain — HFAS glossary + 4 классик-DOI + 2 team-ORCID.** Sonnet web-verify,
  все нагрузочные перепроверены мной (independent curl Crossref / pub.orcid.org). `glossary.md`: **HFAS**
  (Hyperbolic Field Agricultural Systems, product-brand поверх FBHFS-патента). `identifiers.md`: 2 team-ORCID
  (Kapustin `0009-0004-6680-7349`, Gromyko `0009-0004-1664-5927` — имена совпали, аффилиаций нет) + новая секция
  **«Внешние референс-DOI»** (LaBerge 2000 / Voss 2009 / Hameroff-Penrose 2014 / Tononi 2008 — все Crossref-verified;
  Kaplan 2024 честно НЕ найден, не выдуман). Провенанс: `investigations/2026-07-14-wave2-arcanum-axionetic`,
  `-contracts-commerce-groundtruth`. Person-entities T20-22 НЕ тронуты (нет writable-дома до kumu-миграции Ф3).
- **2026-07-14 (3) — INGEST: claims-ledger СОЗДАН (M4) + MONEY_FLOW claim-audit + Молдова 2-й источник.**
  GLM-флот (GLM-5 T14/T24 ‖ GLM-4.7 T16), findings verified мной (file:line). Создан **`materials/claims-ledger.md`**
  — третий тип истины (claim ASRP ≠ факт): C1 patent-divergence, C2 Cortical, C3 seeded-метрики, **C4-C7
  MONEY_FLOW founder-disclosed** (≈$165k «confirmed», $100k lead, DAAT-Forbes, affiliate — строгих `realised`
  с внешней привязкой: 0). Ключевая находка (GLM-5 поймал ошибку моей посылки): `commerce.md:38` **унаследовал**
  цифры из `MONEY_FLOW:22` без независимой верификации → добавлен evidence-caveat в `commerce.md`.
  `identifiers.md` caveat (g): Молдова подтверждена 2-м независимым источником (`whitepaper/README.md:73`,
  Ovseannicova Co-Founder&CBE), но evidence склоняет к «адрес claimant/локация участника, НЕ юрисдикция»
  (молд. реестрового entity нет). Провенанс: `investigations/2026-07-14-moneyflow-geography`.
- **2026-07-14 (2) — INGEST: M3 sensitivity-policy + HFAS commerce.** Ратифицирована 3-я категория
  `sensitivity: internal` в `memory-policy.md` (собственные верифицированные чувствительные бизнес-факты:
  draft-сделки/pipeline/seeded-метрики — нейтрально, факт≠интерпретация, без контрагентского PII). Залито в
  `commerce.md`: **HFAS** (Hyperbolic Field Agricultural Systems, продуктизация FBHFS) + 4 draft B2B-сделки
  (3 MD агро + 1 UA hair, корп-IDNO, без PII), pipeline €120k→7M/год (projected/draft). Cortical Labs
  понижен до `external-unverified`. Провенанс: `investigations/2026-07-14-contracts-commerce-groundtruth`,
  `-cortical-labs-verification`.

- **2026-07-14 — INGEST: канонизация верифицированных находок (GLM+Sonnet research round).** Первый
  реальный ingest после большой research-волны (12 investigation-снапшотов 2026-07-14). Правки в
  `materials/identifiers.md` (writable-канон): (1) US Copyright LIVE-верифицированы через
  `api.publicrecords.copyright.gov` PDF-endpoint — GFS = «Foresight» (не Forecasting), TXu002122428
  офиц. опечатка «couse», VAu → адрес Кишинёв/Молдова; (2) мёртвый OSF DOI `trbq5` помечен (404 verify),
  → живой JGUBD; (3) Kazpatent статусы LIVE из аутентифицированного кабинета — FBHFS/GFS/Biophotonic =
  Экспертиза по существу; art 0592.1→кабинет 2026/000010, drift 413554→2026/0347.1 (номера разошлись);
  Inspira-X/Body Food отсутствуют в кабинете; (4) caveat (a) UK DISSOLVED — РАЗРЕШЕНО прямым Companies
  House; (5) новые caveat (g) Молдова-юрисдикция, (h) кабинет↔канон patent-divergence. В `maps/clusters/rnd.md`:
  DOI 3DT `10.1142/S2424942425500045` (Kletetschka) + hyperbolic-dispersion-cancer `10.3390/bios13060595`
  сверены через Crossref → сняты TO-VERIFY. Patents-hub: сохранён cabinet-status снимок + 19 non-PII тех-док
  (submodule asrp.patents-hub@23c2cb6). Все находки перепроверены вручную (adversarial-verify).
  Провенанс: `investigations/2026-07-14-*`. Ещё в очереди (owner-decisions): commerce.md HFAS/deals +
  Cortical downgrade, M3 sensitivity-policy, PII-author ruling, patent-account вопрос (Inspira-X/BodyFood).

- **2026-07-13 (5) — audit + hub-drafts: canonical ecosystem-relations черновики для 4 хабов.**
  Audit (explore-агент) 6 существующих `analysis/ecosystem-relations.md` (gms, hyperbolic-platform,
  asrp-drift, inspira-x, banchenko-dream-research, global-forecasting-system) vs memory-investigations.
  Вердикт: **0 фактических противоречий**, хаб-файлы — строгое надмножество (расширены ~3-5× с file:line
  цитатами). 2 материала дропнуты при заливке в хабы: OSF companion-DOI для GMS whitepaper + АиФ
  «Экономика сновидений» для GFS (надо восстановить). Template-spec задокументирован (hyperbolic-platform
  378 строк = exemplar).

  Создан `maps/hub-drafts/` — canonical-черновики ecosystem-relations для 8 хабов БЕЗ существующих
  (по решению владельца: только в памяти, не коммитить в submodule-репо). 4 готово:
  - `uap-reverse-engineering` (1518 файлов) — graph-vs-corpus gap (FBHFS/Nolan/Cortical declared-
    undeveloped), Element-115 как модельный cross-archive bridge, ECP честно самофлагован.
  - `hyperbolic-agricultural` (146 файлов) — FBHFS 4-pass conflict (3rd confirmation), quantitative
    two-layer gap (README/reports), Chirkova → blood-plasma cross-study bridge, space-agriculture scope.
  - `hyperbolic-blood-plasma` (554 файла) — Cortical/Nolan/ECP все bilateral-unbacked (0 хитов в 554
    файлах), FBHFS "Filed" = 3rd dissenting voice, saccharomyces bilateral companion, quantitative-forward.
  - `hyperbolic-saccharomyces` (2051 файл) — canon-correction group-2→CH17 (крупнейшая правка серии),
    FBHFS 2nd consensus voice, blood-plasma bilateral, exemplary-transparency, arcanum12th-lab memory-only.

  Все 4 по шаблону 6 существующих хаб-файлов: билингвальный EN/RU, numbered relations с Depth/What
  establishes/What NOT establishes/Verification note/Investigate-later, headline 🔴/🟠, Considered-and-
  rejected, Summary, closing footer. home.md обновлён указателем на hub-drafts. PII/секретов не добавлено.

- **2026-07-13 (4) — media-documents harvest (9-й прогон серии) + axionetic patent canon-fix.**
  Ecosystem-relations map собственного медиа-корпуса ASRP (`sources/knowledge/media-documents/`,
  29 документов). Снимок: `investigations/2026-07-13-media-documents-relations.md`. Главный тезис:
  media-documents **заполняет deep-tech-gap прессы на теоретическом уровне** — содержит канонические
  source-документы для zero-press entities (Pavlov hyperbolic-interview, JINR Dubna Element-115, GFS/GMS
  naming, ASRP.art/exchange, EG&G-triad). НО experimental/material R&D (DAAT Crystal, Inspira-X,
  FBHFS-acronym, Cortical/Nolan, патенты) **невидим в обоих публичных корпусах** — только в приватных
  study-хабах. Bilateral gap сужается до experimental-layer.

  **Canon-fix M1 (axionetic patent №327274):** `asrpart/content.ru.md:53` документирует эволюцию заявки —
  первичная (сохранение приоритета) №327274 от 18.11.2024 (рег. № 2024/0998.1) → текущая №380648
  (рег. № **2025/0592.1**, полная экспертиза). №327274 — **НЕ отдельный 9-й патент**, а priority-claim-
  предшественник KZ 2025/0592.1. Правка в `axionetic-patent.md` + provenance-row в `identifiers.md`.
  Авторы: Banchenko, Ovsyannikova, Kapustin.

  **Заметные находки (investigate-later):** Pavlov «new matter/isotopes/unlimited energy» — экстраординарный
  claim без citation (`hyperbolic-fields:139`); Dubna-interview «psycholinguistic examination» — ASRP-framing
  device, не evidence (`dubna:99-109`); Banchenko hub-document races/Third-Reich topic (политически
  чувствительный, отсутствует в `denis-banchenko.md`); £1M NFT canvases (rarible token-links, on-chain
  verify pending); Kapusta-gap (canonical `media.md` называет Kapusta внутренней валютой asrp.media, но
  media-documents её не упоминают — 0 хитов). media.md обогащён deep-tech-narративом + bilateral-gap-caveat.

- **2026-07-13 (3) — structural fixes: canon-flags + MONEY_FLOW integration + kumu-migration assessment.**
  (a) **Patent-count «8 vs 7» canon-fix:** `identifiers.md:19` + `asrp-too-pnir-kazakhstan.md` — «8 патентов
  (6 Kazpatent + PCT + biophotonic + ASRP.art)» внутренне ошибочно (biophotonic уже в 6, ASRP.art =
  Axionetic с PCT). Корректный счёт: **7 KZ-заявок + 1 PCT**. Upstream `MONEY_FLOW.md` + seed + kumu
  остаются ошибочными — pending fix в `build_blueprint.py`.
  (b) **MONEY_FLOW.md → commerce.md integration:** 8 income streams + per-project revenue route +
  UBO-triad (Ovsyannicova/Kapustin/Banchenko) перенесены formal-структурой. Cortical Labs Q2 2026
  engagement помечен graph-only caveat (bilateral-verify подтвердил 0 backing в blood-plasma hub).
  (c) **Identifiers.md caveats expansion:** добавлены (c) 2 numberless patents (gms + banchenko-
  technology — type:patent без ids, investigate-later), (d) 2 registry-pubs без entity (Reincarnation
  10.66082/asrp-2026-002, Banchenko Business Model NFT OSF 3k7tn), (e) **regen-protection layer для
  3 hand-edits** (saccharomyces/OSF-DOI/fabricated-RG), (f) kumu-migration blocker note.
  (d) **Kumu-migration assessment** (`investigations/2026-07-13-kumu-migration-assessment.md`):
  технический план готов, НО миграция НЕ должна выполняться до upstream-fix в `build_blueprint.py`
  (4 правки: saccharomyces, OSF-DOI, fabricated-RG, patent-count) — иначе kumu реимпортирует ошибки
  в более богатой форме. Prerequisites 1-2 (regen-protection + patent-count) выполнены в этой сессии.
  PII/секретов не добавлено.

- **2026-07-13 (2) — quad-pass harvest: press + arcanum12th-knowledge + canon-drift + 6-hub bilateral.**
  Восьмой прогон серии map→adversarial-verify, 4 параллельных прохода одной лентой (3 explore-агента +
  bilateral-verify 6 поднятых submodule'й). Снимок: `investigations/2026-07-13-press-knowledge-drift-
  bilateral.md`. Coverage: study-хабы **14/14** (подняты blood-plasma/saccharomyces/daat-crystal/
  emitter-programs/qtdsa/axionetic-art), пресса **29/29**, arcanum12th-documents **65/65**, commerce/
  education first-pass.

  **Канон-правки (приоритет 1, все локальные):** (1) `hyperbolic-saccharomyces.md` + seed + `rnd.md` —
  «stat. group-2 superiority» заменено на «CH17 +83% cell count superiority (cycles 2–3, preliminary)»;
  group-2 был провальным spilled-сэмплом, не headline (bilateral-verify). (2) `rnd.md` — emitter-programs
  reclassified: содержит эзотерические аудио-терапевтические MP3 (Adam Kadmon/chakra healing), **НЕ**
  control software; visibility: public, не «private TO VERIFY». (3) 5 pub-entities получили недостающий
  `doi:` key из identifiers.md (pub-inspira-x-validation 10.66082/asrp-2026-001, pub-grivtsova-stress
  10.58372/2835-6276.1206, pub-dream-synchronisation 10.31219/osf.io/mgpxn, pub-banchenko-market
  10.55186/2413046X_2023_8_8_414, pub-lucid-dreaming-induction 10.15761/JBN.1000134 + RG-фабрикация-flag).
  (4) `pub-gms-gfs-whitepaper.md` — deprecated `10.17605/OSF.IO/P9KHU` заменён на канонический
  `10.33140/JIBF.03.01.03` (Conflict Rule identifiers.md:62-63).

  **Главные находки:** FBHFS-конфликт углублён 4-м прогоном — «Substantive Exam» теперь заявляют **3
  хаба** (agricultural/saccharomyces/daat-crystal) vs blood-plasma «Filed/Подан» vs platform «TO VERIFY»,
  но ни один не цитирует Kazpatent-первоисточник (только self-published GitHub). Пресса = одноосный
  Banchenko/lucid-dreaming нарратив (Banchenko во всех 29, Kapustin в 6), весь R&D/deep-tech слой имеет
  ZERO verbatim-прессового подкрепления. Arcanum12th→GFS операционный claim (*raw biodata + dream diary
  + biosensors → 5-pass pipeline*) **живёт только в памяти** — архив даёт zero biosensor/biodata/Pinecone
  хитов, только концептуальная связь (Banchenko-Technology paper + app-store pipeline). Bilateral-verify
  подтвердил graph-layer vs corpus gap (blood-plasma → Cortical/Nolan/ECP — 0 хитов в 554 файлах, graph-only).
  NEW edge: axionetic-art ↔ uap-reverse-engineering (inter-civilization bridge, TECHNICAL_SPECIFICATION.md:48-53).

  **Adversarial-verify поймал 1 ложную находку canon-drift-агента:** заявленная «TXu-typo в education.md:42»
  (якобы TXu002116250 вместо TXu002122428 для tarot) — **не подтвердилась**, education.md:42 содержит
  правильный TXu002122428. Map-агент галлюцинировал drift на ровном месте — та же природа дефекта, что
  RG 370913525 в 1-м прогоне. PII/секретов не добавлено. qtdsa — пустой stub (1 файл), unverifiable.

- **2026-07-13 — harvest ecosystem-relations map→verify для UAP + hyperbolic-agricultural (7-й прогон,
  coverage 6/13→8/13).** Применён тот же метод, что в серии 2026-07-11: map (два explore-агента собрали
  verbatim-цитаты) → adversarial-verify (перепроверка нагрузочных находок напрямую против первоисточника
  с задачей опровергнуть). Снимок: `investigations/2026-07-13-uap-agricultural-ecosystem-relations.md`.
  UAP-хаб (1518 файлов, 11 треков): element-115/Moscovium — модельный кросс-архивный мост (Lazar-lore
  vs Dubna-синтез, явно разделено); ECP-2026-04-04 = Track 1, compromised-blinding честно флагуется.
  Главный precision-дефект серии: **UAP graph-слой (`build_blueprint.py`) опережает аналитический
  корпус** — FBHFS=«scientific base», Nolan=«core-hypothesis via Dalton», Cortical=«active negotiations
  2026-Q2» объявлены в графе, но 0 backing'а в `analysis/` (grep Nolan/Dalton по analysis/reports = 0
  хитов) → маркировать как declared-undeveloped. Pavlov-теоретик (H-field/Finsler) — 0 хитов в UAP
  (50 «Pavlov» = физиолог + топонимы), теория локальна для platform-study. Agricultural (146 файлов):
  FBHFS-конфликт **подтверждён 3-й раз** (`README.md:33` безоговорочно «Substantive Exam» vs platform
  «TO VERIFY») → приоритет 1 для Kazpatent-сверки; новая canon-находка — README/data говорят «0
  quantitative», но `reports/2026-07-03_pattern-embedding-analysis/` уже имеет preliminary non-confirmatory
  числа (92.1%/p=0.001, +55%, δ=0.52), не влитые в README-резюме. Канон: `maps/clusters/rnd.md`
  обогащён (UAP: element-115-мост + graph-vs-corpus caveat; agricultural: двухслойный статус quantitative +
  Chirkova cross-study мост к blood-plasma + space-agriculture distinctive scope; TO-VERIFY сводка
  расширена). PII/секретов не добавлено. 6 пустых submodule'й (blood-plasma/saccharomyces/daat-crystal/
  emitter/qtdsa/axionetic) всё ещё не заимплечены — coverage 8/13, их cross-связи пока односторонние.

- **2026-07-11 — исправления Phase 0 (ADR-0002) + регенерация.** Реализованы механические фиксы из
  аудита/ревью, источник генерации НЕ менялся (kumu-миграция = Phase 1, ждёт владельца — см.
  `decisions/ADR-0002-canonical-writable-layer.md`). Скрипты: снят cap `related[:12]` (T1/T2 —
  asrp-llc-florida теперь 23 связи, не 12); даты не захардкожены в gen-entities/gen-index (B2);
  regex kz_patent требует цифру → нет мусорного `ids:{kz_patent:"KZ/"}` (B3a); счётчики
  сущностей/рёбер вычисляются в gen-llms (B9); `lint.py` мутирует только под `--fix`, добавлена
  проверка (e) ключей `ids` вне словаря (T3, B3b); `submodule_walk` показывает реальный статус диска
  (C3 — 4 субмодуля теперь «initialized»); убран dead-ref `asrp-books` (T5). Канон: init-команда с
  `--checkout` в CLAUDE.md/AGENTS.md/index.md (C2); единая точка входа = index.md (C6); словарь ключей
  `ids` расширен в схеме AGENTS.md (B3b); typo в chronology исправлен, перенесён в раздел 2019 (C7);
  `investigations/**` подключён к index.md/llms.txt/lint (B7); добавлен `.gitignore` (pycache).
  Контент через seed (переживает regen): UK-юрлицо помечено DISSOLVED/UNVERIFIED вместо ложного
  «reinstatement, verified» (B4 — протокол больше не выдаёт уверенную ложь); GFS-патент получил
  `KZ 2025/1096.1` (C1). Перегенерированы 147 entity + index.md + llms.txt (index.md заодно исправил
  устаревший gitlink research-hub). lint (read-only): 27 broken (baseline-заглушки), 31 orphan
  (cross-cutting), 2 patent без id (GMS/banchenko-technology — номера нет в реестре, не выдумано),
  34 без title_ru (закроется Phase 1 из kumu), (e)=0. PII/секретов не добавлено.

- **2026-07-10 — Fable second-opinion поверх аудита (investigations).** Независимая adversarial-проверка
  (Claude Fable 5) → `investigations/2026-07-10-fable-review.md`. Все 7 load-bearing находок аудита
  подтверждены до цифры. Ключевое, что аудит пропустил: **seed — не первоисточник**, а расплющенная
  ручная копия живого `sources/ecosystem-map/graph/asrp_kumu.json` (совпадение ребро-в-ребро; JSON
  богаче — `descriptionRu` 147/147, `labelRu` 144, `status` 52) → развилка ADR-0002 «seed vs entity»
  неверна, канон = kumu JSON, `gen-entities.py` должен читать его напрямую + drift-check. Новые дефекты:
  B2 даты захардкожены (`gen-entities.py:23`, `gen-index.py:105`) — свежесть мертва by construction;
  B3 грязный `ids:{kz_patent:"KZ/"}` + ключи вне схемы; B4 протокол выдаёт уверенно-ложный ответ про
  UK-юрлицо (entity «reinstatement/verified» vs identifiers «DISSOLVED 2019»); B8 regen затирает ручную
  прозу; B6 токен-экономика инвертирована; B7 investigations/ вне глобов конвейера. Тезис: единственный
  writable-слой = `materials/`, граф — производная read-only навигация из kumu. Addendum вписан в
  `2026-07-10-liveness-audit.md`; исправлен frontmatter `updated` этого лога (был 2026-07-09).

- **2026-07-10 — аудит живости (investigations).** Проведён глубокий аудит второй памяти →
  `investigations/2026-07-10-liveness-audit.md`. Вердикт: память «родилась, но не живёт» — 0 событий
  ingest с момента генерации 8–9 июля, все 164 файла заморожены на `updated: 2026-07-09`, 147/147
  entity-страниц — скелет без тела. Подтверждены дефекты: T1 `related[:12]` режет рёбра у 5 хаб-узлов
  (`scripts/gen-entities.py:334`; asrp-llc-florida −11, asrp-too-pnir −9) → T2 27 асимметричных рёбер
  во frontmatter; T3 `lint.py` мутирует MOC вопреки докстрингу (`## Автодополнено линтом` во всех 6
  кластерах); C1 seed↔`identifiers.md` дрейф (GFS-патент `KZ 2025/1096.1` есть в реестре, нет в entity);
  C2 команда init субмодулей сломана (нужен `--checkout` для `update=none`); C4/C5 docs/README устарели
  после консолидации хабов. PII/секретов в git НЕТ (policy соблюдена). Роадмап оживления — 3 горизонта,
  предложенный старт: Горизонт 1 + ADR-0002. Файлы контента/скриптов НЕ менялись — только зафиксирован
  аудит (investigations + этот лог).

- **2026-07-09 — машинный слой сгенерирован (Фаза 3).** `scripts/gen-entities.py` спарсил
  `ECOSYSTEM_GRAPH_SEED.md` → 147 entity-страниц `maps/entities/<slug>.md` (256 типизированных
  связей, frontmatter по П2 `docs/10-appendices.md`). `scripts/gen-index.py` собрал `index.md`
  (мастер-каталог по кластерам/типам + обход `.gitmodules` через `scripts/submodule_walk.py`,
  graceful degradation для приватных/неинициализированных субмодулей). `scripts/gen-llms.py`
  собрал `llms.txt` (входная дверь агента). `scripts/lint.py`: 27 битых wikilink (заглушки
  Фазы 1 на будущий контент вне графа-seed — курсы/пресса/концепты, известный пробел, не чинится
  генерацией из графа), 57 сирот → 26 автопривязано к своему кластерному MOC по типу
  (channel/tooling-class), 31 осталось как cross-cutting (person/legal-entity/outreach без
  единого навигационного кластера — ожидаемо), 3 patent без внешнего id (Kazpatent-заявки без
  присвоенного номера в seed), 34 project/publication без `title_ru` (нет русской пары в seed).
  Ничего не выдумано сверх seed; `docs/`, `.gitmodules`, курируемый «мозг» Фазы 1 не менялись.

- **2026-07-09 — инициализация курируемого слоя (Фаза 1).** Создан «мозг» `asrp.memory`:
  `AGENTS.md` (схема + Ingest/Query/Lint), `CLAUDE.md`, `memory-policy.md`, `_taxonomy.md` (16 типов),
  `decisions/ADR-0001`, реестры `materials/` (identifiers, chronology, glossary, channels,
  partnerships-registry), карты `maps/home.md` + 6 кластеров. Источник истины — `docs/*` +
  `ECOSYSTEM_GRAPH_SEED.md`. Субмодули (`sources/`) и entity-страницы (`maps/entities/`) — следующие фазы.

- **2026-07-09 — CI-автоматизация настроена (Фаза 5).** Три GitHub Actions workflow в
  `.github/workflows/` (описание — `.github/workflows/README.md`): `regen.yml` (регенерация
  `index.md`/`llms.txt` через `scripts/gen-index.py`+`scripts/gen-llms.py` при push в `main` по
  путям курируемого слоя, защита от петли двойная — path-фильтр без index.md/llms.txt + `[skip
  ci]` в коммите бота), `lint.yml` (запуск `scripts/lint.py` на PR+push, неблокирующий
  `continue-on-error: true` из-за известных 27 битых wikilinks/31 сироты — задокументировано в
  workflow, как сделать блокирующим позже — тоже), `bump-submodules.yml` (ручной+еженедельный
  bump gitlink-указателей `sources/*` без клонирования байт через новый `scripts/bump-
  submodules.py` + `gh api .../commits/HEAD`; требует секрет `SUBMODULE_PAT` — org-scoped
  fine-grained PAT с read-доступом к приватным репо; guard-шаг делает workflow no-op, если
  секрет не настроен, вместо падения). Ни `docs/`, ни entity-страницы, ни записи
  `.gitmodules` не тронуты — только новый `scripts/bump-submodules.py` и `.github/workflows/*`.

## 2026-08-04 — ingest: uap-course-agent-team (tooling-class)
Добавлена entity-страница `maps/entities/uap-course-agent-team.md` + wikilink в MOC `maps/clusters/education.md`. Сущность описывает 14-агентную opencode-команду для флагманского курса `uap-reverse-engineering-course` (создана CEO Денисом Банченко): live-агенты в `courses/uap-reverse-engineering-course/.opencode/agent/`, каталог `agents/README.md`, репо-контракт `AGENTS.md`, Wave-2 план `docs/uap-course-build/CURRICULUM-MASTER-PLAN.md`, open-data crawler `tools/ingest/harvest_sources.py`. Наследует паттерны prp-happiness-formula-course и Oncology. Related: [[arcanum12th-education]] [[denis-banchenko]] [[asrp-llc-florida]] [[asrp-too-pnir-kazakhstan]].

## 2026-08-04 (v2) — update: uap-course-agent-team 14→24 agents
Owner expansion directive: broader scope (parallel worlds / deep space / time travel / local high-tech / sensor artifacts), priority patent jurisdictions IRAN/China/Russia/Kazakhstan, and explicit prerequisite ladder (embedded-systems hard gate + RTOS soft). Added 10 agents: prerequisite-bridge-architect, embedded-firmware-reverser, black-programs-analyst, interstellar-astrodynamicist, chrono-physicist, multiverse-physicist, global-patent-analyst, iran-research-analyst, china-research-analyst, russia-eurasia-research-analyst. Source registry 30→69 seeds / 16→24 families. Prerequisite-ladder doc + master-plan v1.1 addendum. arcanum12th RTOS articles (7) integrated as ASRP our-works; /public-graphql is 410 Gone (mirror only).

## 2026-08-04 (v3) — Chief-Architect stage: 24->31 agents + org architecture
Owner directive: full multi-agent org (Council/Leads/Standing/Temporary/Critics tiers), Agent Factory, Claim-based evidence system, 7 trajectories, Arcanum12th platform audit, Chernobrov time-rate vertical slice (grade-D claim correctly classified; null=teaching; critic 9/10 SHIP). New agents: agent-factory-architect, agent-registry-auditor, evidence-provenance-director, research-to-curriculum-integrator, laboratory-designer, source-authenticity-agent, vadim-chernobrov-kosmopoisk-researcher. Docs in course repo docs/{agents,curriculum,research,reports,platform}/.

## 2026-08-05 — Consilium: 31->52 agents + global source sweep
Owner directive: convene all agents, create the army, harvest everything everywhere, scan patents in ALL 200+ countries. 21 new agents (4 regional patent completing the world; 5 OSINT harvest forum/news/books/gov/deep-web; 5 engineering quantum/metamaterials/microwave-thz/MHD/PCB-reverse; 5 pedagogy/platform assessment/visual/IA/knowledge-graph/a11y; 2 meta consilium-coordinator/circular-citation). Sources 69->113 seeds / 24->31 families incl. patents-global (200+ countries), forums, deep-web, news-media, books-theses, gov-contracts, scientific-db. Overlaps blocked+merged (CONSILIUM_GAP_REPORT.md). Multi-cycle consilium loop with independence rule.
- 2026-11-20 · v2 · fold duplicate neurons axionetic/biophotonic/body-food/drift/fbhfs → *-patent; GFS study part_of GFS project; dropped 3 wrong same_as between channels
- 2026-11-20 · v2 · AGENTS.md/CLAUDE.md переписаны под протокол v2 (START.md, facts/links/pages) в рамках ADR-0005; START.md создан
- 2026-11-20 · v2 · фаза 7: v1 (maps, materials, investigations, docs, guide, graph, index, llms, старые README/ONBOARDING, scripts, showcase-tools, tests) → archive/v1/ (git mv), REDIRECTS.md 453/453; scripts → tools/; CI переписан (check/losscheck/redirects/speech/views); README на один экран
- 2026-11-20 · v2 · фаза 9: tools/SLEEP.md (повторяемый «сон»); дополнение ADR-0005 (финализация схемы, уроки)
- 2026-11-20 · v2 · usage засеян из eval v2b (111 строк); learn.py: 54 перевзвешены, 19 рождены, 11 кандидатов weak→strong в proposals/promote-links.yaml
- 2026-11-20 · v2 · чистка от шума (слово владельца, раньше срока ADR-0005 D4): удалены archive/v1 (453 файла), REDIRECTS.md, STATE.md, DECISIONS-PENDING.md, разовые tools (migrate_entities, gen_redirects, losscheck, summarize_before), отчёты coverage/ (кроме registry-dirs.tsv, conflicts.tsv), 15 старых прогонов .eval (оставлены base-v1-* и v2c-*); 4 источника archive/v1/… → v1:…; v1 = git d4e801b
- 2026-11-20 · v2 · ответы владельца: вне памяти documents/backups, Neiry_BCI, Atlant_Patents, исследование hyperbolic-emitter-programs (приватное) → rules/excluded.yaml (coverage/weave не обходят, check.py падает на ссылке); удалены 2 нейрона (neiry-bci, hyperbolic-emitter-programs) + производный tree-of-sephirot-scheme, 25 фактов, 7 strong + 17 weak связей, 10 страниц переписаны, 38 строк реестра → excluded; Банченко = CEO (asrp.banchenko-title-owner-2026-11-20 supersedes конфликт); курс веб-разработки — скорее мёртв (dormant); Plants vs agro — владелец не знает; golden W5/W12/W20/N6 подрезаны (результаты v2c сняты на прежних эталонах)
- 2026-11-20 · v2 · ответы владельца (2): один аккаунт — регистрация через asrp.tech, работает во всех проектах (факт supersedes «not verified», страницы flow/direction/asrp-tech); патроны ≈$165k — можно наружу (опубликовано на сайте), имена — вне памяти; «ТОО — правообладатель» во внешних текстах — не трогать
- 2026-11-20 · v2 · ответы владельца (3): каналы исследований = арканы школы 2020 — одна схема (факт + strong grew_out_of); бейджи «Patent» не трогать; п.18 — оставить открытым; п.33 уточнён (Kapusta = баллы, не человек)
- 2026-11-20 · v2 · ответы владельца (4): DAAT 2020 → кристалл 2026 одна линия (факт + strong grew_out_of); даты 2020–21 настоящие (только время суток проставлено массово); бот с 2023 — «2021» Kapusta = метка в имени миграции asrp.tech-api/20210623075501-users.js, файл добавлен первым коммитом 2024-09-16 (gh), 3 факта → refuted; канал 19 шоколада — «скорее тот же, проверить»
- 2026-11-20 · v2 · ответы владельца (5): курс PRP — вне памяти (rules/excluded.yaml; нейрон, 3 факта, страница, строки реестра убраны); онкология разрешена там, где есть связи (memory-policy, ADR-0005 D5, coverage.py, SLEEP.md; данные пациентов — никогда); серия «Как я нашёл дорогу домой» — содержание можно; Александр Овсянников: участник команды дрожжей (Head Hardware Engineer) = главный патрон (факт + role)
- 2026-11-20 · v2 · владелец не знает п.11 (KZ 37070), 19 (Axionetic перенумерация), 26 (отзыв/переподача), 29 (Drift срок) → раздел «для Банченко / поверенного» в QUESTIONS-FOR-OWNER; факты остаются open
- 2026-11-20 · v2 · ответы владельца (6): курсы — канон GitHub (N-10 закрыт); дизайн задаёт asrp.tech, брендбук не утверждён; контакт для инвесторов info@asrp.tech (check.py: разрешён только этот адрес организации); QUESTIONS-FOR-BANCHENKO.md (П1–П7, И1–И13), QUESTIONS-FOR-OWNER.md сокращён до 4 открытых
- 2026-11-20 · v2 · владелец одобрил 4 связи weak→strong: drift-patent protects asrp-drift, pub-inspira-x-validation describes inspira-x, axionetic-patent protects asrp-art, pub-gms-gfs-whitepaper describes global-forecasting-system (proven, источники — README исследований); в proposals/promote-links.yaml осталось 7
- 2026-11-20 · v2 · серия «Как я нашёл дорогу домой» (11 частей, 2021): 6 нейронов, 52 факта (все утверждения автора — stated; external no/caveat), 7 strong + 5 weak связей; writer Sonnet → verifier Sonnet (56 OK, 9 FIXED: убраны детали частных знакомых, связь с эпохой школы 2020 → weak); раздел на people/denis-banchenko.md
- 2026-11-20 · v2 · «о целом»: 3 writer-агента (IP / наука / компания) дописали 6 страниц (таблица статусов заявок и расхождений, юрлица, готовность данных по направлениям, где рвётся цепочка, своё/внешнее, эпохи, связка медиа-школа-журнал, аудит цифр лендингов); verifier: 18 новых фактов (7 OK, 11 FIXED), ~20 правок завышений на страницах; G6 в proposals
- 2026-11-20 · v2 · замер «о целом» (golden-v2 после подрезки): Haiku ×3 60.0% → 60.0% (ложь 6.7% → 6.7%); Sonnet ×1 75%, ложь 0% (v2c на прежних эталонах: 65%, 5%). Haiku читает ~1.4 файла и отвечает по выдаче recall — правки страниц до него почти не доходят
- 2026-11-20 · структура: 17 папок в корне → 8 по ролям: pages/ (рассказы), brain/ (entities, facts, links, usage), views/, owner/ (вопросы, proposals), rules/ (+schema.md, memory-policy.md), tools/ (+coverage), decisions/, sources/. Ссылки пересчитаны скриптом (0 битых), инструменты и CI обновлены; log.md и decisions/ — история, не переписаны
- 2026-11-20 · eval нового recall (страницы и таблицы в выдаче): W20 Haiku ×3 60.0% → 63.3% (ложь 6.7% → 8.3%, ±1 ответ); 70 старых Haiku ×3 93.3% (ложь 0.5%) после переоценки 6 сбоев судьи и пересчёта эталонов M14 (очередь владельца разделена 2026-11-20) и T1 (дата подачи по письму ведомства 11-08). Остаток провалов прежний: M4, M18, R9, S1, S3, P4 (агент не находит имя главного мецената)
- 2026-11-20 · первый «сон» (tools/SLEEP.md): learn (веса, кандидаты), coverage (реестр пересобран; новых папок нет), weave (новые co-mention гипотезы); найден онко-репо = лечение одного пациента → НЕ внесён, вопрос владельцу п.5; убран факт tatyana-burilova.patron-5k (имена доноров вне памяти); главному меценату добавлены RU-синонимы
- 2026-11-20 · v2 · краудфандинг-партия: 4 writer-агента (hyperbolic-core, hyperbolic-bio, consciousness-forecast, devices-art-uap; анализ в ASRP_Crowdfunding_Research/campaigns/_shared/studies-analysis-2026-11-20/) дописали 168 фактов `origin: agent:2026-11-20` по 31 нейрону (gfs 27, hyperbolic-daat-crystal 15, hyperbolic-saccharomyces 15, portfolio 10, inspira-x 8, asrp-art 8, uap-reverse-engineering 8, hyperbolic-agricultural 8, hyperbolic-blood-plasma 6, hyperbolic-emitter-generator 6, pub-inspira-x-validation 5, banchenko-dream-research 5, asrp-drift 5, asrp-ecosystem-map 5, crowdfunding-inspira-x 4, gms 4, lucid-dreams 3, daat-crystal 3, uap-course-agent-team 3, qtdsa 3, channel-19-21-taxonomy 2, hyperbolic-plants 2, hyperbolic-fish-caviar 2, hypercomplex-hyperbolic-math 2, hyperbolic-field-theory 2, arcanum12th-bot 2, kapustin-dream-match-search 2, pub-gms-gfs-whitepaper 1, mental-object 1, hyperbolic-field 1, hyperbolic-platform 1). Verifier (Fable, другой агент): все 119 фактов proven сверены с цитируемой строкой (PDF — по извлечённому тексту страниц, счётчики — пересчётом на диске, головы репозиториев — по git/gh); подтверждены без правок 113, исправлены 6: номера строк у 3 фактов (hyperbolic-emitter-generator.field-at-sample-calculated и .pyramid-not-a-lens — README переписан 20.11; crowdfunding-inspira-x.pilot-not-cited), число файлов у 3 (asrp-drift.study-inventory 75→74, banchenko-dream-research.file-inventory 128→127, qtdsa.showcase-files-2026-11 25→24: writer считал служебный файл .git), понижений до stated нет; PII в новых фактах не найдено. Повторные пересчёты: окна GFS «20 из 39 дней» подтверждены (новая версия gfs.window-coverage-arithmetic-verified-2026-11-20, supersedes); разбивка дрожжей по средам и ковариация резкости подтверждены вторым прогоном из white_counts.csv + journal-mapping.csv, но в файл hyperbolic-saccharomyces.yaml verifier не писал (занят другим агентом) — результат в owner/proposals/crowdfunding-2026-11-20.md. Страницы: 15 правок по спискам «Page corrections» (hyperbolic-daat-crystal, hyperbolic-emitter-generator, directions/hyperbolic-field, channel-19-21-taxonomy, hyperbolic-saccharomyces, hyperbolic-blood-plasma, hyperbolic-agricultural, gfs, gms, asrp-drift, qtdsa, banchenko-dream-research, inspira-x, axionetic-art, uap-reverse-engineering). entities.yaml: hyperbolic-daat-crystal → direction hyperbolic-field, status planned; daat-crystal name_ru без опровергнутого «премиум-устройства». Связи: +5 strong (tests, describes, built_on, cites, promotes), +11 weak (found_by agent:fable, вес 0.3–0.5). Чувствительное (данные людей в публичных репозиториях, OSF, патентные формулировки, деньги) → owner/proposals/crowdfunding-2026-11-20.md. check.py --schema 0 ошибок, --cites 0 за пределами файла.
- 2026-11-21 · memory-verify (второй агент, не писавший факты): сверены с источниками все 491 факт `origin: agent:2026-11-20`, не покрытые проверкой 20.11 (440 фактов четырёх корпусов + 51 stated/open/refuted из 31 файла исследований). Подтверждены 475, исправлены 16 (счёты и пересчёты: 46/21→47/20 папок хаба, сумма слоёв 69, 13→15 и 5→6 вопросов интервью, 188→193 строки, «около половины»→8 из 28 в прессе, 21→около 22 эссе, «две слияния»→три коммита, «220 манифестов»→220 репозиториев; обобщения: «дословно», «каждый материал подписан», ошибка подписи и в RU; неверно прочитанная фраза о Праге; say_en, добавлявшие авторов или «ASRP участвовало»). Понижений статуса нет, неподтверждённых нет, персональных данных в фактах нет (имена участников есть в зеркалах опубликованных PDF — пути в owner/proposals/memory-verify-2026-11-21.md). У всех 491 `checked: 2026-11-21`, `verified_by: agent:memory-verify-2026-11-21`, у исправленных — `note`. Внешние проверки: 36 DOI в Crossref, 13 аннотаций PubMed, полный текст Aspy 2020 и Lai 2012, OSF API, gh (головы репозиториев, файлы курсов UAP и снов, RevA Inspira-X, time_window.py). Связи из дайджестов корпусов: +83 strong (в т. ч. DAAT→18 внешних работ, курс снов→6 работ, 7 интервью→волна 2023 и ASRP.media, same_as для дубля книги Кокарева-Павлова), +4 weak; правки 7 страниц (axionetic-art, asrp-drift, consciousness-dreams, banchenko-dream-research, gfs, asrp-science-journal, asrp-media). check.py --schema 0 ошибок.
- 2026-11-21 · memory wave · uap-dossier: досье направления UAP — новый нейрон-направление `uap` (страница pages/directions/uap.md), `uap-literature-base`, `crowdfunding-uap-archive-book`; 34 факта `origin: agent:2026-11-21` (uap-literature-base 14, uap-reverse-engineering 8, crowdfunding-uap-archive-book 7, uap 1, bob-lazar 1, asrp-media-dubna-interview-2025 1, uap-course-agent-team 1, uap-proof-of-concept-berlin-2026 1; 22 proven, 6 stated, 2 open, 4 refuted; поле basis у каждого); +15 strong, +3 weak; страница проекта uap-reverse-engineering дополнена; персональные данные публичного репо (только пути) и юр. риски → owner/proposals/uap-2026-11-21.md; отчёт ASRP_Crowdfunding_Research/campaigns/_shared/memory-wave-2026-11-21/uap-dossier.md. check.py --schema 0 ошибок.
- 2026-11-21 · v2 · media-analysis (агент, ветка agent/media-analysis-2026-11-21): реестр публичных заявлений — нейрон-поток public-claims, 58 фактов (подтверждено 4, только заявлено 11, опровергнуто 13, НЕ НАЙДЕНО 30; медицинских 16, ни одно не подтверждено), страница pages/flows/public-claims.md; +4 нейрона-работы (tproger 2024-12-05 и 2024-12-09, Habr 2025-09-17, Astana Hub — 403), +12 фактов (живые сайты asrp.media/asrp.tech/asrp.science 2026-11-21, активность по годам, издания, тон, повторы, пробелы, отсутствие независимых публикаций); +11 strong-связей; asrp-media.md дополнена картиной активности; медицинское и опровергнутое → owner/proposals/media-2026-11-21.md. check.py --schema 0 ошибок.
- 2026-11-21 · dreams-dossier (memory wave): страница pages/directions/consciousness-dreams.md расширена (что исследуем, инвентарь 84 позиции, хронология, измерено/заявлено, курсы, устройства, медиа, 17 искажённых ссылок в двух статьях, что безопасно говорить трём кампаниям, ПДн — только пути, открытые вопросы); +3 нейрона кампаний, 25 фактов `origin: agent:2026-11-21`, 7 сильных и 2 слабые связи; предложения owner/proposals/dreams-2026-11-21.md.
- 2026-11-21 · forecasting-dossier (memory wave): +2 нейрона (`sealed-log` idea со страницей pages/ideas/sealed-log.md, `gfs-sealed-log-campaign` project), +30 фактов `origin: agent:2026-11-21` (gfs-sealed-log-campaign 12, sealed-log 9, gfs 4, global-forecasting-system 4, asrp-exchange 1), +6 strong-связей; pages/projects/gfs.md (инвентарь 23 пунктов, «сделано / запечатано / оценено», внешняя литература) и gms.md дополнены; ссылка на pages/flows/public-claims.md (ветка media-analysis). Главное: оценённой истории прогнозов у GFS нет (gfs.no-scored-track-record). Чувствительное → owner/proposals/forecasting-2026-11-21.md. check.py --schema 0 ошибок. Отчёт: ASRP_Crowdfunding_Research/campaigns/_shared/memory-wave-2026-11-21/forecasting-dossier.md
- 2026-11-21 · волна памяти, агент crystals-field-dossier: досье «гиперболическое поле и кристаллы DAAT»; страница pages/directions/hyperbolic-field.md расширена (заявления C1-C9, измерено/заявлено, результаты по исследованиям с каналами, внешняя литература и вердикты, открытые вопросы, что можно говорить кампаниям кристаллов и дрожжей); +23 факта `origin: agent:2026-11-21` (hyperbolic-daat-crystal 11, hyperbolic-saccharomyces 3, channel19-chocolate-study 3, daat-crystal 3, hyperbolic-blood-plasma 1, hyperbolic-field 1, ref-escola-gascon 1), +15 сильных связей (tests ×6, contradicts ×2, cites ×7); предложения владельцу owner/proposals/crystals-field-2026-11-21.md; отчёт ASRP_Crowdfunding_Research/campaigns/_shared/memory-wave-2026-11-21/crystals-field-dossier.md
- 2026-11-21 · v2 · выемка курсов (agent courses-mining): 15 курс-репозиториев хаба + каталог arcanum12th.education (2026-07-09) + выгрузка платформенного курса Таро; 60 новых фактов `origin: agent:2026-11-21` по 15 нейронам, нейрон `taro-app`, 26 сильных связей (16 part_of школы, authored_by, 9 contradicts), 7 гипотез; страница `pages/projects/arcanum12th-education.md` дополнена каталогом, сводкой утверждений, кандидатами в кампании; предложение владельцу `owner/proposals/courses-2026-11-21.md`; персональные данные — только пути
- 2026-12-07 · ADR-0006 (accepted): уголки знаний — стандарт в rules/, знание в своём репозитории (исследование → хаб → память), две оси статуса вывода (точность записи + сила E0–E4), источники внутри исследований (Git LFS), исполнение Claude Code с журналом прогонов; O1–O5 закрыты (D10 все виды хаба, D11 EN основной + RU пишется, D12 максимальный охват в автономном режиме, D13 видимость, D14 без потолка для своего журнала, аффилированность всегда записывается). Ветка adr/0006-knowledge-corners.
- 2026-12-07 · стандарт знаний v1.0.0 (ADR-0006, шаг 1): `rules/knowledge-standard.md`, JSON-схемы `rules/knowledge/{sources,findings,argument,run}.schema.json`, проверка уголка `tools/check_knowledge.py` (правила K1–K11: схема, ID, ссылки, цитата дословно на `path:line`, потолок ИИ, verifier ≠ writer, подпись Капустин+Банченко, критичный уровень, EN/RU, аффилированность, sha256 файлов), фикстуры `tools/fixtures/knowledge/{good,bad}`, `--selftest`. Ветка feat/knowledge-standard.
- 2026-12-07 · ADR-0007 (proposed) и стандарт знаний 1.1: ядро/сырьё (`tier`), основа цитаты (`basis`), реестр утверждений хаба `claims.yaml`, выводы по файлам документов, индекс SQLite; проверка K12–K14; уголки 1.0 проходят без ошибок. Ветка feat/knowledge-standard-1.1 (поверх #12).
- 2026-12-09 · ADR-0008 (proposed) и стандарт знаний 1.2: школа и СМИ — `content-hub`; запись документа `knowledge/documents/<slug>.yaml` (тезис, rests_on, база источников, связи внутри хаба, с исследованиями, с другими хабами), атрибуция и разрешение источника, `asrp_ref`, основа `own-text` и типы teaching/opinion/personal-account/hypothesis, пересказ исследования ASRP — только `explains`, реестр утверждений контент-хаба; схема `documents.schema.json`, проверка K17–K23, фикстуры `content-{good,bad}`; уголки 1.0/1.1 проходят без изменений. Ветка feat/knowledge-standard-1.2 (поверх 1.1), не слита.
- 2026-12-07 · схема (ADR-0006, шаг 2): вид нейрона `finding`; 5 новых типов сильных связей (supports, undermines, qualifies, hypothesis_source, replicates); таблица соответствия 441 метки импортированных графов (5794 связи) → закрытый словарь `rules/link-label-map.yaml` (генератор `tools/build_label_map.py`, без правила → слабая `semantic`, 64 метки / 177 связей). Ветка feat/schema-knowledge-vocab.
- 2026-12-07 · импорт верхнего слоя уголков знаний (ADR-0006, волна 4; обновлён после строгой проверки и чтения источников, ADR-0007): `tools/import_corners.py` — 115 фактов (+ ядро, k-sources, k-context); `<нейрон>.k-*` (тезис, сводка E0–E4, критичные посылки) из 14 уголков, все stated / external no; новый нейрон `research-hub`; уголок hyperbolic-emitter-programs пропущен по rules/excluded.yaml; выводы остаются в уголках (ссылки по глобальным ID). Ветка feat/import-knowledge-corners.
- 2026-12-09 · импорт верхнего слоя контент-уголков (стандарт 1.2, ADR-0008): `tools/import_corners.py --content` — школа `arcanum12th-documents` (25 фактов, из них 21 утверждение хаба), СМИ `media-documents` (28 / 24), пресса → нейрон `asrp-press` (21 / 17), карта экосистемы → `asrp-ecosystem-map` (4 факта-счётчика; реестра утверждений нет); только утверждения со смысловой проверкой `pass`, все stated / external no / origin agent:2026-12-09; 18 прошедших утверждений (коммерция, деньги, ИС, юридическое, люди) — в owner/proposals/content-corners-2026-12-09.md вместе со сводкой для владельца (живые сайты, asrp.tech, мёртвые ссылки, цены, зачистка приватности); новые нейроны arcanum12th-documents, media-documents, asrp-press; 17 сильных связей (3 уголок → канал, 14 исследование ↔ уголок; пересказ = describes, не supports), 7 слабых (гипотезы); страницы pages/projects/{arcanum12th-documents,media-documents,asrp-press}.md, раздел уголка на asrp-ecosystem-map.md; удержания run/hierarchy/memory-holds.md соблюдены. Ветка feat/import-content-corners (база knowledge-standard-1.2 + import-knowledge-claims).
- 2026-12-12 · импорт проверенных нейтральных фактов глубокого исследования (DATA_PROVENANCE_SPECIALIST, субагент без квитанции иерархии): 33 факта (`origin: agent:2026-12-12`, все `external: no`), из них 8 новых версий с `supersedes` (k-corpus/k-evidence школы, СМИ, прессы, k-corpus карты экосистемы — уголки выросли после 09.12; год и том статьи об индукции); 4 новых нейрона (`asrp-agents-hierarchy`, `ref-storm-2017-dream-esp-meta`, `ref-kekecs-2023-transparent-psi`, `ref-ritchie-2012-failing-the-future`); сильных связей нет (единственная уверенная, дрожжи ← плазма, уже есть как grew_out_of); 13 страниц — по одной-две фразы с `[f:…]`. Каждая строка источника перечитана; пропуски (дубликаты памяти, анализ с допущениями, патенты/деньги/люди, holds A–C, нет строки в репозитории) перечислены в отчёте прогона.
- 2026-12-13 · обновление после трёх доработок глубокого исследования (DATA_PROVENANCE_SPECIALIST, субагент без квитанции иерархии): документ владельца `owner/proposals/deep-study-2026-12-12.md` — числа дрейфа заменены большинством трёх судей (`run/deep/drift-final/`, подсчёт `count.py`: 484 перехода, 210 меняют утверждение, 67 «страница старше оговорки», 170 без изменений, 30 не решены; согласие 3 из 3 — 242, 2 из 3 — 155 из 427 пересуженных); пункты 3–14 плана доказательств помечены по `evidence-plan.verify-3-14.yaml` (1 подтверждён, 6 исправлены, 5 отклонены); счёт «partly» обновлён (+16: школа 7, экосистема 9). Новые версии фактов-счётчиков уголков с `supersedes` (школа k-corpus/k-evidence, карта экосистемы k-corpus/k-evidence/k-checks, СМИ и пресса k-bridges) и новые k-checks школы, СМИ, прессы; ни один факт импорта 12.12 не опирался на метку дрейфа. Формулировку «6 KZ patents» не трогали (решение владельца). views/ пересобраны (`tools/gen_views.py`).
- 2026-12-13 · сбалансированная версия документа глубокого исследования (RESEARCH_METHODOLOGIST с правкой ASRP_MEDIA_SCIENCE_EDITOR, субагент без квитанции иерархии) по раунду защиты (19 тем, решения судьи в `run/deep/defence/*.judge.yaml`; взяты только поддержанные пункты): новый раздел «What holds and what is strong» (25 пунктов, из них 5 — проверяемые зацепки, не эффекты), подраздел «Where our own checks were too harsh», приложение с вердиктами по 19 темам; ключевые выводы: 16 переформулированы, 5 оставлены, 2 убраны из списка (устаревшие счётчики хабов → хозяйство, QTDSA → сильные стороны), у каждого помечено, где ошибка; цифры дрейфа из `count.py` не менялись; русская сводка начинается с того, что держится. 7 новых нейтральных фактов о сильных сторонах (`origin: agent:2026-12-13`, `external: no`, строки перечитаны в research-hub 6a51575) и по строке на 7 страницах.
- 2026-12-13 · перенос проверок «частично» в `check.result: partly` (ADR-0008 A13, согласие владельца): школа 143, СМИ 50, пресса 8, маркетинг 10; виды расхождения подтверждены проверяющим по каждой записи; повторный импорт четырёх уголков одним запуском `tools/import_corners.py --content` (вошли 20 утверждений хаба карты экосистемы), `tools/gen_views.py`.
- 2026-12-13 · пять новых уголков (патенты, журнал, курсы, коммерция, партнёрства; согласие владельца): `tools/import_corners.py` расширен на пять уголков и правило «весь уголок — владельцу»; импорт одним запуском для девяти уголков; в память фактами вошли утверждения журнала (12) и курсов (17); утверждения патентов (24), коммерции (15), партнёрств (19) и 1 журнала — в `owner/proposals/new-corners-2026-12-13.md`; там же отмечено расхождение дат подачи 2026/000010 с фактами памяти (факты не менялись). Проверка утверждений — другим агентом. Уголки лежат в несмерженных ветках.
- 2026-12-14 · уголок курсов дочитан до самих курсов (15 репозиториев, 463 документа, 7799 находок, 62 утверждения хаба: 57 прошли независимую проверку, 5 открыты); повторный импорт девяти уголков одним запуском: фактами вошли 40 утверждений курсов, 17 (влияние на тело, здоровье, способности; названный публичный человек) — в `owner/proposals/courses-2026-12-14.md`; заметки по браузерным проверкам — `owner/proposals/browser-followups-2026-12-14.md`; `check.py --schema` 0/0.
- 2026-12-14 · курсы дочитаны полностью (480 документов, 8136 находок, 63 утверждения: 58 прошли, 5 открыты); в архив прессы добавлено 27 внешних публикаций записями «только ссылка» (найдены через браузер, проверены вторым агентом); повторный импорт девяти уголков; `check.py --schema` 0/0.
- 2026-12-14 · courses page: note on heads vs pins (lessons unchanged at pins; guide folders and course READMEs differ). Press index rebuilt in the press repo (61 entries); no fact changed.
- 2026-12-19 · репозиторий хаба исследований переименован на GitHub по просьбе владельца: `asrp.research-hub` → `ASRP_Research_Hub` (форма ASRP_Title_Snake_Case, как у переименованных study-репо). В .gitmodules обновлён url подмодуля `sources/research-hub` (путь не менялся, ссылки фактов `sources/research-hub/...` прежние). decisions/ и log.md — история, не переписаны; graph/ обновится при следующей сборке.
- 2026-12-19 · ADR-0007 (accepted с изменениями, решение владельца): стандарт знаний 1.1 — D1–D6 (ядро/сырьё, `basis`, реестр `claims.yaml`, файлы по документам, индекс SQLite, проверка агентами) и D7–D8 (оценка источника `appraisal`, судьба источника `followup`, контекст тезиса), проверки K12–K16 (K16 — предупреждение). Изменения: D6 — сводки/аннотации и выборочную проверку делают агенты, затем независимый обзор сильной моделью (класс Opus); заменяет выборку 5 % агентом и ручные 10 % (ADR-0006 D8 шаг 5), verifier «отклонять по умолчанию» остаётся; новые D9 (`claims.yaml` и виды подчиняются `hub_public`, приватное хаба — в закрытом submodule `ASRP_Research_Hub_Sensitive`, study-репо не чистятся и видимость не меняется) и D10 (в публичном хабе полные тексты только CC0/CC-BY; подписи только для E3/E4 и `external: ok`). O1–O7 закрыты. `rules/knowledge-standard.md` §10 п. 4 обновлён. Ветка feat/knowledge-standard-1.1.
- 2026-12-09 · ADR-0008 (proposed) и стандарт знаний 1.2: школа и СМИ — `content-hub`; запись документа `knowledge/documents/<slug>.yaml` (тезис, rests_on, база источников, связи внутри хаба, с исследованиями, с другими хабами), атрибуция и разрешение источника, `asrp_ref`, основа `own-text` и типы teaching/opinion/personal-account/hypothesis, пересказ исследования ASRP — только `explains`, реестр утверждений контент-хаба; схема `documents.schema.json`, проверка K17–K23, фикстуры `content-{good,bad}`; уголки 1.0/1.1 проходят без изменений. Ветка feat/knowledge-standard-1.2 (поверх 1.1), не слита.
- 2026-12-13 · переименование репозиториев организации (по просьбе владельца): `arcanum12th-documents` → `ASRP_Arcanum12th_Documents`, `asrp.press` → `ASRP_ASRP.press_Documents`. Обновлены url в `.gitmodules` (пути сабмодулей, id нейронов и исторические строки не тронуты); факт `asrp-media.migrated-documents-29-en-ru-only` заменён новой версией `asrp-media.repo-migrated-documents-29-en-ru-only-v2` (`supersedes`, `origin: agent:2026-12-13`), страницы переведены на новый id. check.py --schema — см. PR.
- 2026-12-19 · ADR-0008 (accepted с изменениями, решение владельца): стандарт знаний 1.2 — контент-хабы школы и СМИ (D1–D7, поправки A1–A13, проверки K17–K25). Изменения: D7 — проверка по ADR-0007 D6 (агенты + независимый обзор сильной моделью, без ручной выборки); D6 — утверждение, общее для школы и СМИ, хранится в общем реестре `ASRP_All_Memory`; новый D8 — общий вид и реестры подчиняются `hub_public` и закрытому модулю (ADR-0007 D9). Вопросы закрыты: учение школы можно цитировать наружу с пометкой «учение школы» (не результат исследования, `external: caveat`); курсы не становятся контент-хабами. Ветка feat/knowledge-standard-1.2 перенесена на main.
- 2026-12-19 · press corner re-counted at ASRP_ASRP.press_Documents main 7bfc845 (PR #3 merged): 55 documents, 875 findings (was 28 / 822); new fact versions k-corpus, k-evidence, k-bridges (corner main holds no research links now), k-checks (partly); claim source lines refreshed; submodule sources/press bumped. Merged origin/main (standard 1.2 accepted) into the branch.
- 2026-12-19 · press pin bumped to ASRP_ASRP.press_Documents main 8271966 (PR #5, presentation layer; knowledge/ unchanged since 7bfc845, so counts re-checked and equal: 55 documents, 875 findings); research-hub pin moved to rewritten-history main 001b1c7; no fact changed.
- 2026-12-09 · реальность кода продуктов (ветка feat/code-reality): импорт трёх проверенных отчётов о коде (run-code-gfs-gms-exchange-0201, run-code-media-science-0201, run-code-school-0201); +78 фактов `<нейрон>.code-*` `origin: agent:2026-12-09`, все `external: no` (gfs 22, asrp-science 22, arcanum12th-education 14, asrp-media 9, arcanum12th-bot 4, gms 2, asrp-exchange 2, asrp-tech 2, kapusta-money 1); новые версии с supersedes: asrp-science.site-no-editorial-pages, arcanum12th-education.courses-remote-id-empty, arcanum12th-bot.last-commit-2026-11-07; нейрон `product-code-reality` и страница pages/projects/product-code-reality.md; поправлены страницы asrp-tech, arcanum12th-education, asrp-science-journal, arcanum12th-bot, gms, gfs; 10 сильных связей (built_on asrp-tech ×3, part_of ×1, describes ×6); удержания арбитров дебатов A и C соблюдены; отчёт art-tech-core не импортирован (нет проверки); секреты, пути к персональным данным, деньги и тексты сайтов — owner/proposals/code-reality-2026-12-09.md
- 2026-12-11 · реальность кода продуктов, второй заход (ветка feat/code-reality): импорт проверенного отчёта art-tech-core (верификатор code-verify-art-tech-core: 55 подтверждено, 16 исправлено, 0 отклонено); +34 факта `<нейрон>.code-*` `origin: agent:2026-12-11`, все `external: no` (asrp-art 12, asrp-tech 10, aion-command-center 6, asrp 3, wirebee 2, asrp-exchange 1; proven 24, stated 8, refuted 2); новые версии с supersedes: asrp-art.c17-operational → asrp-art.code-operating-platform, asrp-tech.code-account-and-commerce-hub → asrp-tech.code-hub-for-products, asrp-tech.site-18-projects → asrp-tech.code-site-projects-static; новый нейрон `aion-command-center`; 4 сильные связи (asrp-art built_on asrp-tech, describes ×3); дополнена страница product-code-reality, поправлены axionetic-art, asrp-tech, portfolio, gms, company, universal-operating-system; деньги (платежи, комиссия, выплаты, оценка AION), патентный текст сайта, пути к ключам, сидам, real-works, users.ts и .env.test — owner/proposals/code-reality-2026-12-09.md; удержания арбитров (memory-holds) соблюдены
- 2026-12-19 · school corner re-counted at ASRP_Arcanum12th_Documents main 0e7df17 (PR #6 merged): new fact versions k-corpus and k-evidence (record status proven 919, stated 1399; sources resolved 212, probable 330, unresolved 257; 67 runs; E0 1336, E1 1177); generated block and claim source lines refreshed; 2 claims left the registry (time-as-medicine-stronger-than-studies, crystal-eeg-two-works-overstated) so their facts and 3 links are removed; claim registry 48 (20 passed, 19 facts, 1 routed). Pins: school bccb819 (PR #7 merged after the recount; only new views added to knowledge/, counts and claim lines equal), research-hub 5540e8b.
- 2026-12-19 · PR #19 follow-up: merged origin/main (research-hub pin 5540e8b); `check.py --cites` run with pinned submodules checked out: 85 hub-claim facts re-anchored (texts unchanged; 8 to the public hub `knowledge/claims.yaml`, 77 + 1 `also` to `ext/ASRP_Research_Hub_Sensitive/knowledge/claims.yaml` at 0927f91, the closed module since the hub went public); 2 stale lines left for the owner (`hyperbolic-fish-caviar.hub-readme-declared`, `asrp-ecosystem-map.roadmap-plasma-tick-and-agri-status`). 28 failed school claims reviewed (none from line drift; reasons in owner/proposals/content-corners-2026-12-09.md addendum); routed `c-commercial-frame` line fixed (2200). --cites how-to in tools/check.py and README.
- 2026-12-19 · school and press went public with rewritten history: merged origin/main into PR #19; pins moved to school c7f83ad (was 43e4686), press 72db795, research-hub 5d8d099; stale school SHAs replaced (e9b5329 → 0e7df17, 43e4686 → bccb819); school corner re-counted with tools/import_corners.py content_corner() at c7f83ad: counts equal (68 documents, 2513 findings, 799 sources, 67 runs; E0 1336, E1 1177), generated block unchanged.
