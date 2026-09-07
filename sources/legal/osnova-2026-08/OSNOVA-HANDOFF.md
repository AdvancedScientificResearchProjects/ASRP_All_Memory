# Osnova / Cogit — handoff brief

**Подготовлен** 2026-08-24 · **Держится вне обоих git-репозиториев намеренно** (`portfolio/` не
является репозиторием).

**Парный документ:** [`WIREBEE-HANDOFF.md`](WIREBEE-HANDOFF.md). Это **разные клиенты, разные
юрлица, разные договоры** — не смешивать. Но структура проблемы одинакова, и уроки переносятся.

**Статус конфликта:** в отличие от WireBee, **юридического требования нет**. Есть три содержательных
возражения по email. Тон рабочий. Это ещё можно решить разговором — и именно поэтому важно не
повторить последовательность, которая привела к письму WireBee.

---

## 0. Состояние на сейчас

| | |
| --- | --- |
| **Письменного согласия** | **нет** — ни на один кейс |
| **Опубликовано сейчас** | `ai-agent-platform` (обезличенный) в репозитории `asrp-portfolio-public`, который **сейчас PRIVATE** на GitHub |
| **Возражений получено** | 3, последнее не прояснено |
| **Черновик ответа** | готов (см. §6), **не отправлен** |
| **Удалено** | ничего |
| **Дедлайнов** | нет |

---

## 1. Кто есть кто — и это надо уточнить

- **Cogit** — так клиент назван в материалах: `client: "Cogit"`, `client_context: "A European SaaS
  vendor building a platform to create and deploy business AI agents across web chat, email, and
  Outlook"`. Файл: `asrp.portfolio/projects/ai-org-platform/meta.yaml`.
- **Osnova** — фигурирует только как получатель адресного экспорта:
  `asrp.portfolio/outbound/ai-org-platform-osnova/` (`meta.yaml` содержит единственную строку
  `org: asrp-us`). Пользователь в переписке называет возражающую сторону «Osnova».
- **Неясно и требует уточнения в первую очередь:** Osnova — это то же юрлицо, что Cogit
  (владелец/материнская компания), или отдельный получатель материалов? От этого зависит, чьи
  обязательства о конфиденциальности применяются и с кем вести разговор.
- **Исполнитель:** `org: asrp-us` = **Advanced Scientific Research Projects LLC**, 7901 4th St N,
  Ste 300, St. Petersburg, FL 33702, USA, Florida Doc. No. L17000209665. То есть **другое юрлицо**,
  чем по WireBee (там физлицо dba ASRP Ltd., Казахстан).
- **Работы:** мультитенантная платформа ИИ-агентов, с 2025-10, `end: null` — **проект, судя по
  метаданным, продолжается**. Статус `production`. Тип — контракт.
- **Договор:** не найден и не изучен в этой работе. **Найти и прочитать — обязательный первый шаг.**
  Есть ли там пункт о предварительном согласии на публикацию, как Schedule A 8.8 у WireBee, —
  неизвестно.

## 2. Что публиковалось и когда

Репозиторий `AdvancedScientificResearchProjects/asrp-portfolio-public`, создан 2026-07-16.
**Сейчас PRIVATE**, форков и звёзд нет. Оба репозитория проверены:
`gh repo view <repo> --json visibility,forkCount,stargazerCount`.

| Дата | Коммит | Что появилось |
| --- | --- | --- |
| 2026-07-19 | `1f2bac4` | Кейс `projects/ai-org-platform/` — **с именем Cogit**, `confidentiality: public`, то есть писался как именной. Плюс **три видеозаписи продукта** с постерами и README: `cogit-ai-organizations-overview`, `cogit-create-agent-router`, `cogit-50-agents-test` |
| 2026-08-07 | `72d7cd9` | Добавлены **ещё два именных кейса**: `projects/cogit-agent-sdk-runtime/` и `projects/proorder-ai/`, каждый с EN/RU PDF |
| 2026-08-07 | `9001e80` | «Anonymize customer names in ProOrder.ai matching example» — **до этого коммита в репозитории были имена заказчиков ProOrder**, то есть данные третьих лиц |
| 2026-08-07 | `2f86a90`, `0905660`, `b52f576` | Исправление метрики точности «~70% → 90-100%», удаление раздела Known limitations, упоминание ограничения Business Central API |
| 2026-08-09 | `b0b78b7` | «Withdraw three case studies and their demos pending client consent» — все три кейса и все три записи сняты |
| 2026-08-20 | `3e15703` | История свёрнута в один root-коммит и **force-push**. Обезличенный `ai-agent-platform` — единственный оставшийся |
| 2026-08-22 | `c65b795` | Удалены все 32 упоминания «доступно по NDA» |

**Итого экспозиция:** три именных кейса и три видеозаписи продукта находились в репозитории
примерно с 19 июля (записи и `ai-org-platform`) и с 7 августа (ещё два кейса) по 9 августа.

**КЛЮЧЕВОЙ НЕРАЗРЕШЁННЫЙ ВОПРОС — тот же, что по WireBee.** Был ли `asrp-portfolio-public` когда-либо
установлен в public на GitHub в период 2026-07-16 … 2026-08-24? `gh` показывает только текущее
состояние. Источник ответа: **GitHub → Organization → Settings → Audit log**, фильтр `repo.access`.
Ответ определяет всё: «нигде не публиковалось» — правда или нет.

**Также:** после force-push от 2026-08-20 доперезаписные коммиты недостижимы с ветки, но могут
сохраняться на GitHub по SHA до сборки мусора. Локальные теги `backup/old-main` и
`backup/pre-history-rewrite` в `asrp-portfolio-public` хранят полную доперезаписную историю.

## 3. Что удерживается сейчас

| Материал | Где | Имя клиента |
| --- | --- | --- |
| Расширенный мастер, именной | `asrp.portfolio/projects/ai-org-platform/` + 2 PDF | **да**, `client: "Cogit"`, `confidentiality: public` |
| Обезличенный консолидированный кейс | `asrp.portfolio/projects/ai-agent-platform/` + 2 PDF | нет |
| Опубликованное зеркало | `asrp.portfolio/published/projects/ai-agent-platform/` + 2 PDF | нет |
| **Адресный экспорт для Osnova** | `asrp.portfolio/outbound/ai-org-platform-osnova/` (`index.md`, `index-en.md`, `meta.yaml`) | **да** |
| **Три видеозаписи продукта**, Git LFS, ~52 МБ | `asrp.portfolio/demos/cogit-ai-organizations-overview/` (22M), `cogit-50-agents-test/` (17M), `cogit-create-agent-router/` (13M) | **да**, в README |
| Кейсы `cogit-agent-sdk-runtime` и `proorder-ai` | **только в истории публичного репо** — в приватном их нет вообще | **да** |
| Файлы с именем в приватном рабочем дереве (10) | `.gitignore`, `README.md`, `demos/README.md`, три `demos/cogit-*/README.md`, `outbound/README.md`, `outbound/ai-org-platform-osnova/index.md` и `index-en.md`, `projects/ai-org-platform/index.md` и `meta.yaml` | |

Опубликованный сейчас `ai-agent-platform` проверен: **ноль упоминаний** Cogit, Osnova, ProOrder,
Business Central, Outlook.

## 4. Три возражения Osnova

**Первое** — отражено в коммите `b0b78b7` от 2026-08-09: три кейса и записи сняты «pending client
consent». Формулировка возражения в переписке, не в репозитории.

**Второе, 2026-08-22, по существу и юридически верное.** Два фрагмента:

> 9. Deeper detail — An extended version of this case … is maintained in ASRP's private engineering
> reference and is available under NDA

> Can you show the system? Recorded walkthroughs exist … They are available under NDA.

Их довод: *«you should not be sharing architecture diagrams, decisions or recordings of the product
to some 3rd parties … They are NOT available under NDA, as you cannot disclose business secrets of
your clients independent of agreements with our clients.»*

**Это верно, и это была наша ошибка.** NDA между ASRP и третьим лицом — соглашение между этими
двумя; оно не даёт права раскрывать конфиденциальную информацию клиента, потому что обязательство
несётся перед клиентом. Фраза была не предохранителем, а постоянно действующим предложением
нарушить обязательство.

**Третье, тогда же, не прояснено.** Дословно: *«The whole reference of this kind usually ends here»*
— после списка в разделе What was built. Возможные прочтения: снести всё после §3; либо просто
замечание, что такие документы обычно короче; либо речь о **рекомендательном письме**, а не об этом
документе. **Не выяснено. Выяснять прямым вопросом, а не догадкой.**

## 5. Что уже исправлено (2026-08-22)

Все 32 упоминания «available under NDA» удалены из обоих кейсов и каталога:
раздел Deeper detail удалён целиком · пункт FAQ про записи удалён · предложение убрано из баннера
раскрытия, подвала, `summary` в `meta.yaml`, индекса проектов, генератора каталога, и из строки в
конце Hard problems, которая рекламировала расширенную версию **без слова NDA** (поэтому первый
проход её пропустил). Ничего не поставлено взамен.

`asrp.portfolio/scripts/lint.py` **теперь валит сборку** на любой такой формулировке. До этого он
делал обратное — предупреждал, если страницы *не* предлагают материалы по NDA, то есть требовал
нарушения. Правило записано в `asrp.portfolio/PUBLISHING.md`.

Список в разделе What was built **сохранён** — решение пользователя, вопреки третьему возражению.

## 6. Черновик ответа — готов, не отправлен

Согласован с пользователем построчно. Отправлять файлом (`ai-agent-platform-en.pdf`), **без ссылки
на GitHub**.

> Hi,
>
> You were right, and thank you for being specific. An NDA between ASRP and a third party is an
> agreement between those two — it cannot authorise us to disclose your confidential information,
> because that obligation is owed to you. Offering an extended version "under NDA" did not protect
> your information. It was an open, standing offer to disclose it. That was our error.
>
> The attached version removes it rather than rewording it:
>
> — The "Deeper detail" section is gone in full.
> — The FAQ entry about recordings is gone. We are not offering recordings to anyone, on any terms.
> — The same offer is removed from the notice at the top of the document, from the closing
> paragraph, and from one sentence at the end of "Hard problems" that pointed at an extended version
> without using the word "NDA".
>
> Nothing replaces any of it.
>
> One clarification before I change anything else. The attached document is our own portfolio case
> study: written by us, about our engineering work, and published on our site. When you say "a
> reference of this kind", do you mean this document, or a reference letter from you about ASRP? If
> you mean this one, tell me what you had in mind for the sections after "What was built".
>
> Separately, and unrelated to the above: if you would be willing to write a short reference letter
> about working with ASRP, we would value it.
>
> Best,

**Осознанно НЕ включено, держится в резерве:**

- Наблюдение, что раздел **What was built — самый «продуктовый»** во всём документе (перечень
  возможностей их продукта), а разделы после него описывают инженерный подход ASRP и не содержат
  ничего специфичного для их системы. То есть если их беспокоит продукт, сокращать надо ровно
  наоборот. Приложить это к вопросу сразу — значит спорить вместо того, чтобы слушать. Уместно
  только если они ответят «да, снести всё после §3».
- Прямой вопрос «вы вообще не хотите, чтобы этот кейс публиковался?». Уместен после ответа на
  уточняющий вопрос, не раньше.

## 7. Первые шаги в новой сессии

1. **Уточнить Osnova vs Cogit** — одно юрлицо или разные. От этого зависит адресат.
2. **Найти и прочитать договор** с этим клиентом. Есть ли пункт о предварительном согласии на
   публикацию? У WireBee такой есть (Schedule A 8.8), и именно на нём построен их отказ.
3. **Проверить audit log** GitHub на смены видимости (общий вопрос с WireBee, ответ один).
4. **Проверить GitHub Insights → Traffic** — клоны и просмотры за июль–август. Хранится 14 дней,
   то есть данные за июль **уже утеряны**.
5. **Отправить черновик из §6.** Он закрывает признанную ошибку и задаёт один уточняющий вопрос.
6. **Решить судьбу материалов из §3**, которые не покрыты никаким согласием: именной мастер,
   адресный экспорт, три видеозаписи, и два кейса, живущих только в истории публичного репо.

## 8. Ограничения

- **Ничего не удалять** без решения по обоим клиентам сразу. По WireBee действует требование о
  сохранении доказательств; удаление в общих репозиториях может задеть и его.
- **Историю git не перезаписывать** ни в одном репозитории.
- **Не предлагать и не описывать ASRP как держателя клиентских материалов** — ни по NDA, ни как
  «расширенную версию», ни как «приватный инженерный справочник». Линтер это теперь ловит.
- **Не гадать о смысле третьего возражения.** Три раунда правок вслепую по WireBee закончились
  формальным требованием. Здесь стадия ещё рабочая — сохранить её, задавая вопросы.
- Не связывать просьбу о рекомендательном письме с вопросом о публикации: это разные разговоры, и
  их смешение читается как торг.

## 9. Общий вывод по обоим клиентам

Портфолио ASRP сейчас целиком зависит от согласий, которых нет ни по одному кейсу. Два клиента, оба
возражают, один перешёл к юридическим требованиям. Устойчивый выход, обсуждавшийся с пользователем и
не реализованный: **инженерные материалы, не привязанные к клиенту** — класс задач и подход ASRP,
без заказчика, без дат, без раздела «что было реализовано». Такой текст не требует ничьего согласия,
потому что не описывает ничью систему. По телефонии его всё равно стоит показать юристу до
публикации, поскольку WireBee заявила права на *комбинацию* приёмов.
