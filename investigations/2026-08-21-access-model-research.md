---
title: "Ecosystem access model — grounded research (2026-08-21)"
title_ru: "Модель доступа экосистемы — грунтованный ресёрч (2026-08-21)"
type: moc
lang: ru
status: verified
related: ["[[ADR-0004-ecosystem-access-model]]", "[[memory-policy]]"]
updated: 2026-08-21
---

# Модель доступа экосистемы — ресёрч 2026-08-21

Investigation-слой (Trust Order: investigations > архив). Снимок состояния на дату; **НЕ канон** —
канон решения в `decisions/ADR-0004-ecosystem-access-model.md`.

Повод: владелец попросил вывести единую логику внутренней панели сотрудников для школы (Arcanum 12th),
СМИ (ASRP Media) и научного журнала (ASRP Science). Метод — чтение исходников и продовых дампов, не
документации; где документация расходилась с кодом, верен код (расхождения зафиксированы в §6).

**Артефакты этого ресёрча:**
- Канон решения — `decisions/ADR-0004-ecosystem-access-model.md` (18 инвариантов и порядок внедрения)
- Глоссарий — `asrp-core/CONTEXT.md` (9 терминов: Person, Capacity, Contributor, Employment, Grant,
  Permission, Role, Responsibility, Audit Entry)
- Разбор текущего состояния — `asrp-core/docs/proposals/unified-staff-panel/01-research-and-recommendation.md`
- Объяснение со схемами — `asrp-core/docs/proposals/unified-staff-panel/02-access-model-explained.md`,
  опубликовано артефактом: https://claude.ai/code/artifact/f8f51405-640e-4ae0-b301-c2049cd70499

## 1. Штата нет — есть леса (подтверждено владельцем)

`asrp.science-core/db_dump/staff_202608061642.json` — 9 строк, все девять **синтетические аккаунты,
названные в честь должностей**: `profiles.firstName/lastName` = «CHIEF HR MANAGER», «CHIEF EDITOR» и
т.д., `asrpId` последовательные (`4375790e`, `4775790e`, `4975790e`…). Живой профиль в дампе один —
владельца. `staff_roles` — 40 засеянных ролей, использовано 9.

Арканум-дамп: `cms_roles` — две реальные роли (`admin`, `superadmin`), продублированы,
`permissions = "{}"`; `cms_users` — 1 строка (`root@root.com`); `staff`/`staff_roles` — 0 строк;
все 17 `users` с ролью `student`.

**Владелец подтвердил: реальных пользователей внутренних панелей ноль.** Следствие — проектирование
с нуля, обратная совместимость не требуется.

## 2. Четыре модели авторизации, пятая и шестая прорастали

| Продукт | Механизм | Источник |
|---|---|---|
| media / science | `Staff` → `StaffRole`, `roleAccess: [имена ролей]` в 51 из 57 staff-резолверов | `applications/staff/graphDefinition/` |
| asrp.tech | `hasOneOfRoleMiddleware(CmsRole.name)` | `applications/admin/graphDefinition/middlewares.js:9` |
| arcanum (nest) | глобальный `AuthGuard` + ownership; `roleAccess: []` ≈ «просто авторизован» | `src/modules/auth/auth.guard.ts` |
| arcanum Phase F | не начат: 380 резолверов, кластер 1 = `Auth`/`CmsUser`/`CmsRole`/`CmsDepartment` | `docs/production-readiness-plan.md` §Phase F |
| science, ветка `glm/phase0-staff-flag-frontend` | булев `isStaff` + staff-middleware, 36 строк, не смёржена | 1 коммит `4d776ef` |

**`permissions JSONB` существует в четырёх схемах** (`arcanum.roles`, `arcanum.users`,
`asrp.tech.roles`, `media.staff_roles`, `science.staff_roles`) **и не читается ни одной строкой
кода.** Это не недоделка, а показание: механизм редактируемых в рантайме бандлов прав построили
четырежды, и ни разу он не дожил до использования — у него не было пользователя. Прямо повлияло на
инвариант 3 ADR-0004 (роли как константы в коде, а не строки в БД).

Клиентская авторизация media-панели отключена константой:
`asrp.media-staff-website/types/enums/roleaccess.ts:3` — `ACCESS_CONTROL_ENABLED = false`,
`hasAccess()` безусловно возвращает `true`. Плюс это вторая, рукописная копия матрицы роль→область
(9 ролей × 8 областей), ключуемая по `StaffRole.displayName` — работает лишь потому, что сидер ставит
`displayName === name`.

Таксономия — оргструктура, а не capability-модель: `asrp.media-api/src/constants/StaffRole.js`
определяет ~40 должностей (`recruiter`, `financial_analyst`, `legal_assistant`) на панель с 8
функциональными областями.

## 3. Аутентификация: четыре дефекта, один критический

**Открытый редиректор, отдающий токен.** `asrp-tech-core/website/prod/pages/auth/login.vue:353-363`:
`redirectUrl = new URL(redirect_uri)` — **никакой валидации**, ни allowlist, ни сверки хоста (искал,
пусто). Затем `redirectUrl.searchParams.set('token', token)`. Ссылка
`https://asrp.tech/{locale}/auth/login?redirect_uri=https://чужой-домен/` после входа уводит браузер
жертвы на `https://чужой-домен/auth-cb?token=<JWT>`. Захват аккаунта во всех пяти продуктах, XSS не
нужен. **Самая серьёзная находка ресёрча.**

**Токен в query string** — оседает в истории браузера, в `Referer`, в логах прокси и аналитике.

**Кука не `httpOnly`** — `STAFF_COOKIE_OPTIONS = {path:'/staff', secure, sameSite:'lax'}`; ставит
клиентский JS, значит `httpOnly` невозможен, значит любой XSS = кража токена.

**Refresh не существует** → `USER_SESSION_LIFETIME=180` (`.env.example:6`), токен живёт полгода.

Форма подписи и распределение ролей:
- **Продовый подписант один** — asrp.tech, `src/models/user.js`: `generateAuthToken()` (~169, payload
  несёт `email`, `birthDate`, `avatar`, `timezone`, **`balance`**) и `generateAutoGeneratedToken()`
  (~245, payload `{id}`). Оба с явным `algorithm: 'HS256'`.
- **Верификаторов пять**: asrp.tech (`user.js:228`), арканум (`auth.module.ts:53`), журнал
  (`jwt-verifier.service.ts:42`), СМИ (`appoloServerContext.js` public:29 / staff:19 +
  `models/staff.js:31`), GFS (`modules/auth/auth.module.ts`).
- **Больше не подписывает никто.** В арканум `jwt.sign` в `src/` отсутствует (только e2e); журнал
  заявляет прямым комментарием «Both apps are PASSIVE JWT consumers only (never issuers — no
  `jwt.sign` anywhere)»; СМИ и GFS только проверяют. Форма миграции — **1 → 5**, не N → N.
- **Общий симметричный `JWT_SECRET`** (`asrp-tech-core/api/src/config/env/env.js` ↔
  `arcanum12th-api-nest/.../auth.module.ts:53`). Ни один верификатор не пинит `algorithms`.
- **Отзыв работает у одного из пяти**: `getUserByToken` проверяет подпись **и**
  `Token.exists({token, lifetime>now, type:ACCESS})`; остальные четыре — только подпись. Отозванный
  на asrp.tech токен продолжает работать в четырёх продуктах до 180 дней.
- **RS256/JWKS не встречается нигде.** Второй секрет `PARTNER_JWT_SECRET` — **входящее** доверие:
  `applications/public/graphDefinition/resolvers/auth/login.js:31` принимает партнёрский токен и
  превращает в сессию asrp.tech (рядом `// todo maybe not the best name`).

**Ловушка миграции, найденная до того, как её реализовали.** Пока ключ — строка, `jsonwebtoken`
сводит проверку к HS\*. Раздать пяти сервисам **публичный** RSA-ключ, не задав `algorithms`, значит
открыть алгоритмическую подмену: подпись HS256 публичным ключом в роли HMAC-секрета. Поэтому пиннинг
алгоритма — предусловие RS256, а не его деталь (шаг 0 в плане).

## 4. Зеркало Person: пять форм одного понятия

| | asrp.tech | арканум | GFS | журнал | СМИ |
|---|---|---|---|---|---|
| таблица | `users` | `users` | `users` | `profiles` | `profiles` |
| колонки | camelCase | camelCase | **snake_case** | camelCase | camelCase |
| имя | `fullName`(50) | `fullName`(50) | `fullName?` | `firstName`+`lastName`(255) | те же |
| `asrpId` | — (источник) | `String? @unique` | `String?` без unique | `String`, **не unique в проде** | без unique |
| креды | password (по праву) | **password, email, phone** | email, phone | нет | нет |
| колонок | — | **39** | 15 | 6 | 6 |

**`asrpId` не уникален нигде, кроме арканум** — «один человек одно зеркало» не обеспечено; в журнале
два одновременных первых запроса создадут две строки. Процедура починки (поиск дублей, слияние 13
дочерних таблиц, `CREATE UNIQUE INDEX CONCURRENTLY` частичным индексом, обоснование advisory-lock)
уже написана: `asrp.science-api-nest/docs/asrpid-unique-index.md`. Не выполнена.

**`users` арканум — не Person**: 39 колонок = зеркало + креды + коммерция (`stripeId`, `payPalId`,
`partnerCode`, `partnerPercent`, `totalAffiliateAmount`, `saleId`) + CRM (`utm`, `zohoUserId`,
`privateManager`) + кеши (`cacheAccess`, `bannerCash`, `completedLessons`, `giftsReceived`). Схема
сама называет проблему: bcrypt-хеш ставят «legacy Mechanism-B resolvers» — регистрация в обход
asrp.tech, то есть второй склад личностей.

Попутные дефекты: `lastActiveDate` и `lastActivityTime` — две колонки об одном, причём названная
«Time» имеет тип `@db.Date`; `fullName VarChar(50)` против 255 в журнале (составная фамилия обрежется
молча); `permissions` JSONB здесь — третья копия мёртвого паттерна.

**Оговорка о доказательности.** Использование колонок мерялось по портированным author+public в
`arcanum12th-api-nest/src`. Легаси admin в чекауте отсутствует (`cores/broken-worktree-.../api` не
существует), поэтому «0 файлов» = «не используется портированной частью», **не** «мертво»:
`stripeId`, `payPalId`, `totalAffiliateAmount`, `giftsReceived`, `zohoUserId`, `privateManager`,
`firstPartnerPurchaseId`, `lastActiveDate` почти наверняка живут в 380 неportированных резолверах.

## 5. Аудит есть как таблица, отсутствует как практика

`asrp.media-api/src/models/activity.js` — верный по идее примитив (`type`, `medium`, `data`,
`dataPrev`, `staffId`), записывается **в одном** резолвере из 57
(`Translate/translateEntity.js`). Журнал ту же таблицу портировал
(`asrp.science-api-nest/prisma/schema.prisma:920`), **у арканум нет ни `Activity`, ни `AuditLog`**.
Форма документо-центрична (`documentId`/`authorId`/`staffId`/`profileId` отдельными nullable-полями)
и не обобщается на курсы, платежи и модерацию профилей.

## 6. Где документация расходилась с кодом

- `asrp-core/.asrp/context.md` описывает science-author-web как «empty repo, planned» — репозиторий
  полон и портирован на REST.
- Тот же файл описывает арканум-api как Apollo+Sequelize — есть `arcanum12th-api-nest` (NestJS +
  Prisma + Kysely), author+public портированы (308 эндпоинтов).
- Первичный вывод ресёрча «общий шелл панелей невозможен, журнал на GraphQL, арканум на REST» был
  **неверен**: измерялся `main` журнала без учёта `feat/rest-client-foundation`; хендофф 2026-08-11
  прямо говорит «Both frontends are fully off science GraphQL». Владелец поправил; вывод отозван.
- Первичная рекомендация «scope обязателен в слое авторизации» **отозвана** после чтения
  `threads_curators` (`arcanum12th-api-nest/prisma/schema.prisma:2615`) и `consultations_curators`:
  ответственность уже смоделирована отношением домена, обобщённый scope дублировал бы знание домена
  в authz.
- Первичная рекомендация «роли как редактируемые бандлы в `staff_roles.permissions`» **отозвана**
  после находки §2: этот механизм уже построен четырежды и не прочитан ни разу.

## 7. Как воспроизвести

```bash
# синтетический штат журнала
python3 -c "import json;d=json.load(open('cores/asrp.science-core/db_dump/profiles_202608061642.json'));[print(p['firstName'],p['lastName'],p['asrpId'][:8]) for p in d['profiles']]"

# мёртвая permissions JSONB
grep -rn "permissions" cores/*/api/src/models cores/*/app/api/prisma/schema.prisma | grep -v node_modules

# кто подписывает / кто проверяет
grep -rn -E "jwt\.sign|jwt\.verify|JwtModule" cores --include="*.js" --include="*.ts" | grep -v node_modules | grep -v "\.spec\." | grep -v "/test/"

# отсутствие валидации redirect_uri
grep -rn -iE "allowlist|whitelist|allowedOrigin|hostname" cores/asrp-tech-core/website/prod/pages/auth/login.vue
```

## 8. Что осталось за владельцем

Перечислено в §«Что не решено» документа `02-access-model-explained.md` и в §Последствия ADR-0004:
имя понятия (`profiles`/`users`/`Person`), уборка синтетических аккаунтов и 40 ролей, судьба ветки
`glm/phase0-staff-flag-frontend`, снятие `ACCESS_CONTROL_ENABLED` в СМИ до его Nest-миграции,
`PARTNER_JWT_SECRET` как отдельный трек.
