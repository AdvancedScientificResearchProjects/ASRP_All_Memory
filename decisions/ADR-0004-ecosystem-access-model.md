---
title: "ADR-0004 — Ecosystem access model: one Person, product-local Grants, permissions in code"
title_ru: "ADR-0004 — Модель доступа экосистемы: один Person, гранты в продуктах, права в коде"
type: moc
lang: ru
status: accepted
related: ["[[ADR-0002-canonical-writable-layer]]", "[[ADR-0003-research-method]]"]
updated: 2026-08-21
---

# ADR-0004 — Модель доступа экосистемы

**Статус:** принято 2026-08-21 владельцем, по итогам grilling-сессии над пятью продуктами
(Arcanum 12th, ASRP Media, ASRP Science, asrp.tech, GFS). Глоссарий терминов — `asrp-core/CONTEXT.md`;
разбор текущего состояния — `asrp-core/docs/proposals/unified-staff-panel/`.

Решение принимается **до** появления первого живого сотрудника, а не после — это его главное
обстоятельство и главная возможность.

## Контекст

### Штата нет — есть леса

Проверено по дампам, не по документации:

- `asrp.science-core/db_dump/staff_202608061642.json` — 9 строк. Все девять — **синтетические
  аккаунты, названные в честь должностей**: `profiles.firstName/lastName` = «CHIEF HR MANAGER»,
  «CHIEF EDITOR» и т.д., `asrpId` последовательные (`4375790e`, `4775790e`, `4975790e`…).
  Живой профиль в дампе один — владелец.
- `staff_roles` там же — 40 засеянных ролей, использовано 9.
- Арканум-дамп: `cms_roles` — две реальные роли (`admin`, `superadmin`), продублированы,
  `permissions = "{}"`; `cms_users` — 1 строка (`root@root.com`); `staff`/`staff_roles` — 0 строк.
- Владелец подтвердил: **реальных пользователей внутренних панелей ноль**.

Следствие: это не миграция, а проектирование с нуля. Обратная совместимость не требуется.

### Четыре несовместимые модели авторизации, пятая начала прорастать

| Продукт | Механизм |
|---|---|
| media / science | `Staff` → `StaffRole`; `roleAccess: ['sales_manager', …]` + `hasOneOfRoleMiddleware` в 51 из 57 staff-резолверов |
| asrp.tech | `hasOneOfRoleMiddleware(CmsRole.name)` (`applications/admin/graphDefinition/middlewares.js:9`) |
| arcanum (nest) | глобальный `AuthGuard` + ownership; `roleAccess: []` ≈ «просто авторизован» |
| arcanum admin (Phase F) | не начат: 380 резолверов, кластер 1 = `Auth`/`CmsUser`/`CmsRole`/`CmsDepartment` |
| science, ветка `glm/phase0-staff-flag-frontend` | булев `isStaff` + staff-middleware, 36 строк, не смёржена |

Колонка `permissions JSONB` существует в четырёх схемах (`arcanum.roles`, `asrp.tech.roles`,
`media.staff_roles`, `science.staff_roles`) и **не читается ни одной строкой кода**. Это не
недоделка, а показание: механизм редактируемых в рантайме бандлов прав был построен четыре раза и
ни разу не дожил до использования, потому что у него не было пользователя.

Клиентская авторизация media-панели отключена константой:
`asrp.media-staff-website/types/enums/roleaccess.ts:3` — `ACCESS_CONTROL_ENABLED = false`,
`hasAccess()` безусловно возвращает `true`. Плюс это вторая, рукописная копия матрицы роль→область.

Таксономия ролей — оргструктура, а не capability-модель: `asrp.media-api/src/constants/StaffRole.js`
определяет ~40 должностей (`recruiter`, `financial_analyst`, `legal_assistant`) на панель с 8
функциональными областями.

### Подпись токенов симметричная и общая

`asrp-tech-core/api/src/config/env/env.js` экспортирует `JWT_SECRET`;
`arcanum12th-api-nest/src/modules/auth/auth.module.ts:53` читает тот же `JWT_SECRET`. Свойство
симметричной подписи с общим секретом: любой продукт технически может выпустить токен, который
примут все остальные.

### Аудит есть как таблица и отсутствует как практика

`asrp.media-api/src/models/activity.js` — правильный по идее примитив (`type`, `medium`, `data`,
`dataPrev`, `staffId`). Записывается **в одном** резолвере из 57 (`Translate/translateEntity.js`).
Science ту же таблицу портировал (`asrp.science-api-nest/prisma/schema.prisma:920`), у арканум нет
ни `Activity`, ни `AuditLog`.

## Решение

### Инвариант 1: один Person, много Capacity

`Person` = `users` в asrp.tech, ключ `asrpId` — единственный ответ на «кто это». Способы участия
(staff, author, student, curator, reviewer, partner) — это Capacity в конкретном продукте, а не
отдельные люди. `Contributor` (подпись под материалом) отделён от субъекта прав и ссылку на Person
иметь не обязан: восемь авторов журнала без `profileId` — норма, а не аномалия.

Термины `User`, `Profile`, `Account`, `Staff` в значении «человек» выведены из употребления —
сегодня они обозначают четыре разные вещи. Полный глоссарий — `asrp-core/CONTEXT.md`.

### Инвариант 2: гранты в продуктах, занятость в центре

Продукт владеет своими `Grant` — только он знает свой словарь прав. asrp.tech владеет **одним**
центральным фактом помимо личности: `Employment` (новая таблица `employments` с `endedAt`, чтобы
знать задним числом). Гард каждого продукта спрашивает занятость перед своими грантами, поэтому
увольнение — одно действие, гасящее доступ везде.

Управление занятостью на старте не строится: только эндпоинт чтения
(`GET /rest/identity/persons/:asrpId`). Экран появляется на третьем сотруднике — раньше это тот же
капкан, что редактируемые бандлы прав.

Цена, принятая сознательно: «что этот человек может во всей экосистеме» — N запросов, не один.

### Инвариант 3: эндпоинт объявляет право, никогда роль

`@RequirePermission('media:document:publish')`. Грамматика `<product>:<resource>:<action>`, реестр
строк — в коде продукта. Все списки `roleAccess: [...]` удаляются.

Роль — **константа в коде**, не строка в БД. `staff_roles` и её `permissions JSONB` удаляются из
всех схем: пятую попытку того же механизма не предпринимаем. В БД остаётся только «этот Person
имеет эту роль». Новый сотрудник = строка в БД; новая роль = деплой. Переход к рантайм-ролям
позже — миграция данных, а не переписывание кода, потому что эндпоинты уже говорят правами.

Каждая роль объявляет, штатная ли она. `Employment` проверяется **только для штатных** — иначе
увольнение выкинуло бы студента из оплаченного курса.

Один `Grant` покрывает все Capacity: одна таблица вместо `staff` и `users.roleId`.

`staff_departments` удаляется из продуктов, `staff_tokens` тоже (только SSO). Департамент и
должность — HR-метаданные, на доступ не влияют. «Админ» — имя одной роли, а не вид человека.

### Инвариант 4: скоупа в авторизации нет

Право плоское и никогда не называет объекты. «Какие именно объекты под ответственностью» —
отношение предметной области, как уже сделано в `arcanum12th-api-nest`: `threads_curators`
(`schema.prisma:2615`), `consultations_curators`. Обобщённый `scope: all | id[]` затащил бы знание
домена в authz-слой и заставил три продукта выражать разные вещи (категория / раздел / поток) одной
формой; гард всё равно не решит этот вопрос, не загрузив данные домена.

**Принятый риск:** проверка распадается на два слоя. Забытая на списке падает закрыто (ничего не
покажет), забытая на мутации по прямому id — **открыто**. Это осознанная цена, а не недосмотр.

### Инвариант 5: default-deny плюс двухуровневая проверка

**Уровень 1 (маршрут).** Роут без явного `@RequirePermission` или `@Public` отдаёт 403. Забыл значит закрыто. Паттерн уже
живёт в арканум (`src/modules/auth/auth.guard.ts` + `public.decorator.ts`) и копируется в остальные
репозитории.

**Уровень 2 (БД).** Мутация по неизвестному `targetId` (забытая на списке выборки) отдаёт 403
даже если маршрут открыт. Это принятый риск: забыл на маршруте → `ACCESS_DENIED` (закрыто безопасно);
забыл на мутации → потенциальная утечка (open, но фактически защищено проверкой в CI).

CI проверяет: все строки прав есть в реестре (иначе `media:document:publish` и
`media:documents:publish` разъедутся молча), каждый `@Public` осознан, каждая мутация имеет целевую
проверку (report 02 audit-gate).

Это прямой ответ на `ACCESS_CONTROL_ENABLED = false`: механизм, который нельзя выключить одной
константой, потому что выключение означает отказ, а не разрешение.

### Инвариант 6: аудит едет тем же interceptor'ом

`{actor, permission, targetType, targetId, before, after}`, новая append-only таблица. Существующая
`activities` остаётся доменным фидом (что случилось с документом), а не отчётом о том, кто это
сделал — её документо-центричная форма (`documentId`/`authorId`/`staffId`/`profileId` отдельными
nullable-полями) не обобщается на курсы, платежи и модерацию профилей.

Пишет тот же код, что проверяет право. Отдельным заходом «добавить аудит ко всем мутациям» аудит не
приезжает никогда — один вызов из 57 это доказал.

### Инвариант 7: подпись асимметричная с зафиксированными временами жизни

RS256 + JWKS на asrp.tech. Подписывает только asrp.tech, остальные проверяют по публичному ключу.
Общий `JWT_SECRET` уходит; переходный период — приём двух алгоритмов.

**Access token:** 15 минут, RS256, `alg` зафиксирован в заголовке, `iss=https://asrp.tech`, `aud=<product segment>`, `sub=asrpId`.

**Refresh token:** 30 дней, непрозрачный или JWT, ротируется при каждом использовании; обнаружение переиспользования отзывает сессию целиком.

**Revocation:** проверка Employment/account-статуса при обновлении; сессионный kill при немедленном отзыве.

**Легасные токены:** HS256-токены с общим секретом принимаются только внутри документированного окна dual-verify per сервис (report 08); окно закрывается per-сервис с гейтом.

### Инвариант 8: общий механический слой `@asrp/panel-kit` (с ограничениями)

**Исключение (гранулярно):** допускается единый **механический слой** `@asrp/panel-kit` для всех панелей экосистемы, со следующими ограничениями:

**Разрешено в kit:**
1. Design system primitives (`app/components/ui` parity layer — сегодня byte-identical форки через 3 панели).
2. BFF seam: Nitro server-route contract, сессионные cookie-хелперы, token-vault-клиент.
3. Access primitives: `useMe`/`can`, permission-driven nav-резолвер (static + codegen + runtime), default-deny маршрут middleware.
4. Cross-cutting infra: i18n конфиг, адаптеры (pagination/media/content-sources), REST-клиент с единой точкой auth-хедера.
5. **Panel generator/blueprint:** scaffold CLI + template (`create-panel <name> --segment <s> --host <h>`) поднимает рабочий скелет панели — config-driven wiring (навигация из permission-реестра, маршрут→право-карта, BFF-прокси, i18n-скелет) плюс **screen archetypes** (list, wizard-edit, preview, dashboard, moderation-queue) как параметризованные шаблоны. Новые панели **поднимаются из blueprint, не пишутся с нуля**; сгенерированный код становится product-owned в момент генерации; domain-виджеты остаются product-local.

**Запрещено в kit:**
- Любые domain entities/workflows (документы, states модерации, курсы, commerce).
- Product permission-реестры и их seeds.
- Product navigation-данные (kit предоставляет resolver, products предоставляют nav-модель).

**Hard constraints:**
- Consumers **зафиксировывают exact версии** (`@asrp/panel-kit@X.Y.Z`); без floating ranges, без `latest`.
- Kit не знает о продуктах в рантайме; product-идентичность входит только как данные.
- Kit-релизы additive-first; breaking changes требуют migration-note и scheduled consumer-bump PR.
- Остальные инварианты ADR-0004 (default-deny, product-local Grants, BFF-токены server-side only) не затрагиваются и bind kit сам.

Подход интегрируется в каждый репозиторий; отдельных монолитных kit-пакетов кроме `@asrp/panel-kit` не создаётся. Держится инвариантом 5 (механика) и версионированием пакета.

## Порядок внедрения

1. **arcanum12th-api-nest — отдельным шагом ДО Phase F**, на уже портированных author+public
   (308 эндпоинтов). Арканум первым не только из-за дедлайна: он единственный, где default-deny
   уже есть.

   Почему до, а не внутри: план Phase F предписывает своему кластеру 1 «ground FIRST» легаси-модель
   `CmsRole`/`CmsDepartment` (`docs/production-readiness-plan.md` §Phase F) — ровно то, что этот ADR
   выбрасывает. Grounding-дисциплина, на которой держится весь порт, затащила бы `CmsRole` обратно.
   Сделав модель раньше, кластер 1 превращается из «grounding CmsRole» в «`cms_users` → grants».

2. asrp.tech: `employments` + эндпоинт чтения + RS256/JWKS.
3. Дальше — по решению владельца (журнал / GFS / media); media не трогаем до его Nest-миграции,
   вкладываться в умирающие Sequelize-резолверы смысла нет.

## Последствия

**Что становится проще.** Один ответ на «кто это». Увольнение — одно действие. Ответ на «кто может
публиковать» — grep по реестру прав, а не по резолверам. Новый продукт получает модель как правило,
а не как археологию.

**Что удаляется.** `staff_roles` (вместе с 40 засеянными должностями и мёртвой `permissions JSONB`),
`staff_departments`, `staff_tokens`, все списки `roleAccess`, клиентская ACL-карта media и её
`ACCESS_CONTROL_ENABLED`, `roles` в asrp.tech.

**Что остаётся нерешённым.** Уборка 9 синтетических staff-аккаунтов и 40 ролей в science; судьба
ветки `glm/phase0-staff-flag-frontend` (закрыть или переработать под `Grant`); снимать ли
`ACCESS_CONTROL_ENABLED` в media до его миграции; порядок после арканума.

**Чем это решение опровергается.** Если появится сотрудник, работающий в двух продуктах ежедневно,
инвариант 2 (гранты в продуктах) начнёт стоить дороже центрального реестра — тогда пересматривать
надо его, а не остальные. Если ролей в одном продукте станет больше ~15 и они начнут меняться чаще
раза в месяц, инвариант 3 (роли как константы) стоит переоткрыть — переход дешёвый по построению.

## Поправка 2026-09 (D3, D4, D5 — Unified Staff Panel program)

**Статус:** добавлено 2026-09-07 в рамках Lane D3 (W0-G), реализация ADR-0004 amendment-draft.
**Решение log:** `docs/plans/unified-staff-panel/00-decision-log.md` (D3 panel-kit exception, D4 token values, D5 partner track).

### Инвариант 5 — дополнение: двухуровневая проверка

Добавлен уровень 2 (БД): мутация по неизвестному `targetId` отдаёт 403, даже если маршрут открыт. Это принятый риск на цену защиты: забыл на маршруте → safe close, забыл на мутации → potential leak (но защищено CI-гейтом report 02).

### Инвариант 7 — дополнение: конкретные временные значения

- **Access token:** 15 минут, RS256 (JWKS), `alg` зафиксирован в хедере, `iss=https://asrp.tech`, `aud=<product segment>`, `sub=asrpId`.
- **Refresh token:** 30 дней, опаквая или JWT, ротируется при каждом использовании; обнаружение переиспользования отзывает сессию целиком.
- **Revocation:** проверка Employment/account-статуса при обновлении; session kill при немедленном отзыве.
- **Legacy tokens:** HS256-токены с общим секретом принимаются только в документированном окне dual-verify per сервис (report 08); окно закрывается per-сервис с гейтом.

### Инвариант 8 — исключение: общий механический слой

Исключение к исходному инварианту 8 («общего кода нет»): допускается единственный общий пакет **`@asrp/panel-kit`** как механический слой (design system, BFF seam, access primitives, infra), с жёсткими ограничениями:
- **Разрешено:** design system primitives, BFF-контракт + token helpers, access primitives (`useMe`/`can`, nav-resolver, default-deny middleware), i18n и адаптеры, panel generator/blueprint (scaffold CLI + screen archetypes).
- **Запрещено:** domain logic, product-specific entities/workflows, product permission-реестры, product navigation-данные.
- **Constraints:** exact version-пиннинг у потребителей, kit без runtime-знания о продуктах, additive-first релизы, другие инварианты ADR-0004 не трогаются.

### Partner JWT track (`PARTNER_JWT_SECRET`) — статус

Объявлено legacy inbound trust для отставки: frozen (нет новых интеграций), обёрнуто в asrp.tech exchange во время миграции, удалено при cutover-complete. Нет отдельного ADR (решение D5).

### asrp.tech feature flow: api-nest целевая точка

Все ADR-0004 identity/token features для asrp.tech (Person read API, Employment, service tokens, JWKS, RS256) приземляются в `asrp-tech-core/api-nest`, не в legacy `api`. api-nest **не в продакшене** сегодня; его production-cutover управляется preserved shadow-and-cutover runbook, не этой программой. Пока api-nest pre-production, lanes, таргетирующие его, могут быть **merged автоматически координатором** после полного цикла (PR → critic review → post-fix verify, CI green). Production-deployment, production-DDL, и сам api-nest → production cutover остаются human-operated owner gates.
