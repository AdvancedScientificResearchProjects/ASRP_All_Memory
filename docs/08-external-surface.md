---
title: "Внешняя поверхность: сайты, пресса, соцсети, gap"
type: moc
lang: ru
status: draft
updated: 2026-11-19
---

# Внешняя поверхность: сайты, пресса, соцсети, gap

> ⚠️ **Исторический проектный бриф (НЕ канон).** Актуальный протокол — [`AGENTS.md`](../AGENTS.md), вход — [`index.md`](../index.md).

> Часть брифа ASRP Second Memory. Индекс: [README.md](README.md).

---

## 6. Контент сайтов (`website-content/`)

- Спроектировать НОВЫЕ репо под извлечённый контент: `asrp.tech-website-content`,
  `asrp.science-website-content`, `asrp.media-website-content`, `arcanum12th-website-content`
  (и при необходимости market/art/gfs/donate).
- Источники извлечения (Vue-приложения, код НЕ входит): `asrp.tech-website`, `asrp.science-website`,
  `asrp.media-website`, `arcanum12th-website`, `asrp.market-website`, `asrp.art-website`, `gfs-website`,
  `asrp.donate-website-`, `asrp.author-profile-website`.
- На данной итерации: только спроектировать раскладку и создать пустые репо-заглушки + подключить субмодулями.
  Само извлечение текстов/видео — отдельная последующая задача.

---

## 6a. Упоминания в СМИ + лог аутрича (`asrp.press`)

Отдельный класс «внешней памяти» — как ASRP отражается во внешнем мире. Создать НОВЫЙ репо
`AdvancedScientificResearchProjects/asrp.press` (private по умолчанию), подключить под `press/`.

**Структура:**
- `press-mentions/` — сторонние публикации о ASRP (третьи лица). Каждая запись: заголовок, издание,
  дата, URL, язык, скриншот/копия текста (на случай удаления оригинала), к какому продукту относится.
- `outreach-log/` — собственный аутрич и публичные сигналы: LinkedIn-посты, кейсы контактов.

**Источники — УТОЧНЕНО веб-краулом 2026-07-07 (media-backup пустой, НЕ источник):**
1. **ВАЖНАЯ КОРРЕКЦИЯ МОДЕЛИ:** блок «О нас говорят» на asrp.tech/about — это **10 статей** (не 7),
   и ссылки ведут НЕ на внешние издания, а на **самохостящиеся mention-страницы asrp.media**
   (`asrp.media/{en,ru}/mentions/<uuid>`, пейволл после интро, версии EN/ES/UK/DE/FR/RU).
   Полный список с UUID зафиксирован веб-краулом (10 позиций: Экономика сновидений bca4a48c-…,
   Синхронизация биоритмов 75137d67-…, Качество сна 2cc80a0a-…, Инвестор 0e306fae-…, Рынок ОС
   20820d89-…, Два кейса инвестиций f51c12c3-…, Пет-проект 45085cc0-…, 4 технологии 22c8800c-…,
   Сон и код 6b889aa4-…, Биржа 0718ed9c-…; даты выборочно: 06.2024, 10.2023, 09.2023).
   → Значит контент mentions УЖЕ в БД asrp.media — извлекается тем же пайплайном, что и статьи
   (`documents_content_*.json` в `asrp.tech-backup` — 7.2 MB текстов, проверено). В `press-mentions/`
   хранить: реестр (кто внешнее издание-первоисточник, если есть, — напр. newsSamara) + тексты из БД.
2. **Outreach-материал** — секция «Outreach Dynamics» в `ASRP_ecosystem_marketing/README.md`: 3 кейса
   (NSWC IHD / Cardillo, Cortical Labs, Stanford / Nolan Lab) + LinkedIn-треки. → в `outreach-log/`.
3. `if24.ru/person/denis-banchenko` — внешний экспертный профиль с колонками (настоящее внешнее упоминание).

**Верифицированные ВНЕШНИЕ публикации (веб-ресёрч 2026-07-07) — seed для `press-mentions/`:**
| Издание | Материалы | Примечание |
|---|---|---|
| **tproger.ru** | 5+ статей: «Сон и код», «От пет-проекта до научного исследования», «4 технологии будущего», «Как нейросети помогают изучать ОС» (06.2023), «ОС и VR: тренировки швейцарской олимпийской сборной» (12.2024), «Пет-проекты, которые выстрелят в 2025» (экспертная вставка Банченко) | В осн. авторские Капустина (byline «CTO, ASRP») |
| **astanahub.com** | кросс-посты tproger-статей | |
| **samara.aif.ru** | «Будущее за снами. Зачем спецслужбы изучают ОС» (22.02.2022, авторская Банченко — у него есть авторская страница АиФ с биографией) · «Ключи к подсознанию» (17.11.2021, интервью, со скептическими контр-голосами Дорохова/РАН) | Наиболее «настоящая» пресса |
| **samaraonline24.ru** | «Гиперболические поля и пирамиды Гизы…» (06.08.2025, Марина Куцина) | = вероятный «newsSamara» из tech-backup |
| **habr.com** | «Мой первый AI & Blockchain хакатон: создание GFS на Theta EuroCon» (17.09.2025, Капустин; EN-близнец на Medium) | |
| **ru.wikipedia.org** | статья «Осознанные сновидения», секция с описанием «Алгоритма Банченко» (ссылка на JBN-статью 2023) | ⚠️ COI/notability-риск удаления — мониторить |
| **nexusmagazine.com** | «UFO Sightings Over Kazakhstan» — Vol 20 №6, **2013, автор Paul Stonehill** | НЕ связано с ASRP (предшествует); в реестре пометить как «контекст региона», не упоминание |

**⚠️ КРИТИЧЕСКИЙ ВЫВОД — link rot уже произошёл:** 4 из 10 mention-титулов НЕ находятся живыми нигде
(«Экономика сновидений», «Синхронизация биоритмов», «Товары и услуги на рынке ОС», «Биржа»).
Самохостящиеся копии на asrp.media — возможно ЕДИНСТВЕННЫЕ выжившие. → Архивный слой press-mentions
обязан хранить ПОЛНЫЕ копии текстов (не только URL), и это надо сделать скоро.

**Негативные результаты (ценно для реестра — пометить «lost/unverifiable»):** нулевое независимое
англоязычное покрытие (весь EN-след самиздат: Medium/LinkedIn/платные OA-журналы); нулевое критическое/
разоблачающее покрытие (ближайшее — скептические голоса внутри АиФ-статьи 2021); vc.ru/RBC/Lenta/Dzen/
Pikabu — ничего.

**Контекст-флаг для реестра публикаций (§5.1):** OAText, Opast, Science Excel часто числятся в списках
pay-to-publish изданий; наиболее мейнстримный журнал портфеля — Московский экономический журнал (ВАК).
Фиксировать в метаданных реестра тип издания — это часть честной внутренней картины.

**⭐ `asrp.tech/chronology` — датированная летопись 2017→2026 (наивысшая ценность для памяти):**
все регистрационные номера, DOI, RG-ID, вехи с датами: LLC Florida 10.10.2017 (#L17000209665) →
KZ ТОО Байконур 27.01.2024 → 5 Kazpatent-заявок 2025 → Tesla Business Program 22.08.2025 →
**NCI grant application 75N91025R00005** → GFS @ Theta Hackathon Berlin 11.09.2025 → DARPA BAA 16.09.2025 →
Cortical Labs переговоры → 2026: **OSF prereg osf.io/Jgt3h**, Stanford/Nolan, US Navy NSWC IHD, BCI report,
Inspira-X validation, UK reinstatement. → Спарсить в `materials/chronology.md` памяти как канон-таймлайн.

**`asrp.tech/collaborations` — 7 публичных партнёров (сшивается со слоем partnerships/!):**
Neiry (EEG, neiry.ru) · Medical Center «Strategy»/Grivtsova · Rebis (rebis.site) · **Woolf University**
(← в org есть репо `woolf`!) · **OSNOVA GmbH** (← `osnova-contract-docs`!) · Tesla for Business · DARPA (BAA).
→ Реестр partnerships/ должен покрыть все 7, а не только wirebee/osnova.

**Смежные структурные страницы (для materials/ и maps/):** /patents (7 позиций — сверено с графом),
/patrons (именованные доноры с суммами, 6 уровней), /team (7-8 человек с ORCID/RG-ссылками),
/investors (6 non-equity моделей), /transparency (KZ/US юрдокументы), /events (5 событий),
/projects (17), /researches (9 программ с GitHub-ссылками). ROR-профиль организации: `03v7hjb52`.

**Мёртвые домены (контент существует ТОЛЬКО как project-страницы asrp.tech):** asrp.art (ECONNREFUSED),
asrp.shop (TLS error), asrp.market (NXDOMAIN), asrp.exchange (NXDOMAIN). `asrp.tech/gfs-model/` — 404.
**asrp.science реально тонкий:** печатный выпуск Issue 07/2025 упомянут, ISSN не найден, публичного
списка статей нет → извлечение журнала (§5.4) может дать мало; проверить БД прежде чем строить пайплайн.
**arcanum12th.education:** 14 курсов в каталоге, у всех 0 уроков публично; маркетинговые цифры
(250K студентов, 1800 курсов) противоречат каталогу — в память класть каталог, не маркетинг.

⚠️ Разделять: press-mentions = что пишут О НАС третьи лица; outreach-log = что публикуем МЫ. Не смешивать.
⚠️ Часть outreach-материала чувствительна (переговоры, оборонка) — репо private по умолчанию.

## 6b. Соц-каналы и видео-архив (`channels/` внутри asrp.press или отдельный `asrp.social-archive`)

Инвентарь каналов — ground truth из `ASRP_ecosystem_marketing/README.md` («Distribution Channels», 2026-Q2):

| Платформа | Хэндлы | Охват (внутр. данные) | Уникальный контент? |
|---|---|---|---|
| TikTok | `@asrp.tech` (главный), `@asrp.media`, `@asrp.science`, `@asrp.art`, `@arcanum12th`, `@ovseannikova` | 6 014 подп. / 51.4K лайков (главный) | видео (фан-аут, в осн. деривативы) |
| YouTube | `@ASRPtech` (главный, с янв 2018!), `@ASRPart`, `@ASRPmedia`, `@ASRPfashion`, `@Arcanum12th` | 447 подп. · **22 видео** · 27K просмотров | ⭐ ДА — long-form видео/лекции/коллабы (Enigma), нигде больше не живут |
| Telegram | `@ASRPtech` (анонсы), `@electronics_MD` (технический) | — | анонсы + инженерные апдейты |
| LinkedIn | 2 company pages (`ADVANCED SCIENTIFIC RESEARCH PROJECTS LLC`) + проектные группы | 50+ подп. | ⭐ ДА — B2B long-form, кейсы аутрича (Cortical Labs/NSWC/Stanford) |
| Facebook | `facebook.com/asrp.tech` («ASRP. AI technologies») | активен | кросс-пост |
| X (Twitter) | `@ASRPtech` | активен | анонсы |
| Instagram | `@asrp.media` | активен (login-gated) | кросс-пост |

**Выводы для памяти:**
- Ценность НЕ равномерна: **YouTube long-form (22 видео с 2018) и LinkedIn-посты — первичный контент**,
  остальное — авто-фан-аут (Vidrush/DOHOO-конвейер: 1 ассет → ≈11 единиц на ≈10 платформах) = деривативы.
  Архивировать первоисточники, НЕ деривативы.
- В память: (a) `channels.md` — канонический реестр всех хэндлов (конвенция: идентичность = концепт, не хэндл:
  `@asrp.tech`(TikTok)=`@ASRPtech`(YT/TG)); (b) архив LinkedIn-постов (→ `outreach-log/`);
  (c) метаданные YouTube-видео (титул/дата/URL/описание), сами видео — по ссылке, не байтами.
- Планируемые (ещё не запущены): каналы `asrp.drift`, `asrp.exchange`, `asrp.fashion`, `kapusta.money`,
  `body_food_system`, `inspira-x`; платформы Pinterest/Matador/VK. Реестр должен это отражать как roadmap.

**Верификация извне (веб-ресёрч 2026-07-07) + НОВЫЕ находки, которых нет во внутренней таблице:**
- **Medium — два аккаунта, разная ценность:**
  - `medium.com/@lorddenisbanchenko` (27 фолловеров, ~10 статей, спит с мая 2023) — ЗЕРКАЛА интервью
    asrp.media → дедуплицировать против сайта, канон = asrp.media.
  - `medium.com/@kapustinomm` (13 фолловеров, ~10 статей, АКТИВЕН до июня 2026) — ⭐ УНИКАЛЬНЫЕ инженерные
    write-ups (GFS build @ Theta EuroCon Hackathon Berlin 09.2025, Docling, voice AI, Google ADK) —
    первоисточник, нигде не зеркалится полностью.
- **Udemy:** `udemy.com/user/denis-banchenko` — 180 студентов, 2 курса, рейтинг 4.7 (35 отзывов) —
  внешняя платформа курсов (lucid dreaming, артефакты/амулеты) → слой courses/ должен ссылаться.
- **⭐ КНИГИ (новый класс контента):** изданные книги Дениса Банченко (таро/эзотерика) на Litres,
  Knigogid, LitPortal («Денис Юрьевич Банченко»). Связано с репо `TARO`. → добавить `books/`-полку
  в реестр (метаданные + ссылки; сами тексты — по правам).
- **if24.ru/person/denis-banchenko** — экспертный профиль, колонки на RU-инновационном портале (→ press).
- **Верифицировано:** LinkedIn company `asrptech` = 65 фолловеров, 8 сотрудников, St. Petersburg FL;
  TG `@asrpmedia` = 112 подп. (с 04.2023), `@asrptech` = 29 подп.; боты `arcanum12thbot` (OpenAI-интерпретация
  снов), `@ASRPROMOS`. asrp.media заявляет **100+ статей на 13 языках**. Лицензия СМИ Казахстана
  KZ20VPY00087939. GitHub org: 36 публичных репо, 5 фолловеров (UAP-study — 10★).
- **Мёртвые/не найдены:** asrp.art domain (connection refused), Wirebee (нулевой публичный след),
  вторая LinkedIn-компания (asrpmedia) не подтверждена.
- **Дедуп-правило для памяти:** уникальны GitHub + сайты + Medium Капустина + Udemy; Telegram/соцсети —
  в осн. ре-анонсы сайтов (хранить канон, не копии).

---

## 6c. GAP-АНАЛИЗ: знание без дома — что ещё собрать и какие репо создать

### A. Новые репозитории (сверх уже запланированных research-hub / press / science-documents / website-content)

| Репо | Слой | Что внутри | Источник данных |
|---|---|---|---|
| `asrp.grants` | legal/grants/ | Заявки на гранты/программы: **NCI 75N91025R00005**, DARPA BAA (регистрация+заявки), AstanaHub pitch, Tesla Business Program (аккредитация). Тексты заявок = переиспользуемое знание для будущих подач | головы команды + почта + порталы |
| `asrp.corporate-records` | legal/corporate/ | Юрлица: Sunbiz FL (L17000209665, reinstatement 2025), KZ ТОО (BIN ***REMOVED***, налоговые/декларации с /transparency), UK reinstatement, медиа-лицензия KZ20VPY00087939, **4 US Copyright сертификата** (§4b), ROR 03v7hjb52 | asrp.tech/transparency + реестры + почта |
| `asrp.av-archive` | knowledge/ | Аудио/видео-первоисточники: **7 подкастов .wav** (about_ASRP/gms/gfs/arcanum12th/media/science — найдены в tech-backup!), интервью-видео (`gritsenko-banchenko.mp4`+), 22 YouTube-мастера (с 2018), видео событий (GFS hackathon). Байты → внешнее хранилище/`update=none`, в репо — манифест+метаданные | `asrp.tech-backup/media/` + YouTube + личные архивы |
| `asrp.books` | knowledge/ | Полка изданных книг: Litres/Knigogid (таро/эзотерика Банченко), таро-курс TXu002122428 (2018). Метаданные+обложки+тексты по правам | Litres + личные архивы |
| зеркала 7 Kazpatent-репо | legal/patents/kazpatent/ | губернанс-перенос из `denisbanchenko` в org (§4b) | fork/transfer |
| (опц.) `asrp.brand` | knowledge/ | Брендбук (есть в `presentations/brand/`), логотипы, диаграммы. Альтернатива: оставить в мозге `materials/brand.md` | presentations + marketing repo |

### B. Действия по сбору (extraction, не репо) — приоритизировано
1. **СРОЧНО (link rot):** извлечь тексты mentions+статей из `asrp.tech-backup` `documents_content_*.json`
   (7.2 MB) — 4 из 10 упоминаний уже мертвы во внешнем интернете.
2. Достать подкасты/видео из `asrp.tech-backup/media/` → av-archive (единственная известная копия).
3. **Wayback-снапшоты всех живых сайтов СЕЙЧАС** (chronology, patents, team, patrons, collaborations) —
   защита от следующей волны rot; затем регулярно (cron).
4. LinkedIn: ручной экспорт постов и outreach-тредов (боты блокируются) → `outreach-log/`.
5. ResearchGate: ручной PDF-экспорт + периодические Wayback-снапшоты профилей (RG 403 ботам;
   статистика reads/citations меняется — снапшотить с датой).
6. YouTube: метаданные всех видео (yt-dlp --skip-download) + мастера, если есть локально.
7. Udemy: экспорт материалов 2 курсов (платформенный риск — контент на чужой платформе).
8. Официальные PDF: Sunbiz-выписки, US Copyright records (API работает), сертификаты.
9. Wikipedia-watch: секция «Алгоритм Банченко» в ru-wiki (COI-риск удаления) — снапшот + мониторинг.
10. БД журнала asrp.science: проверить реальное наполнение ДО построения пайплайна §5.4.

### C. Явно НЕ собирать в git / отдельное решение владельца
- **Персональные данные студентов** (EEG, генетика, КГР, дневники снов из бота/платформы) — GDPR/этика:
  в git НЕ класть; в memory-policy прописать явный запрет; хранение — только защищённые БД с указателем-манифестом.
- **Неопубликованные онкологические наблюдения** (pending IP, из marketing README) — только по явному
  решению владельца, только в приватном репо (`update=none`, доступ ограничен на уровне GitHub).
- Секреты/токены/креды — стандартный запрет (уже в memory-policy шаблоне wirebee).
