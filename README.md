# asrp.memory

Вторая память ASRP — агрегатор знания холдинга: двухслойный репозиторий (курируемый «мозг» +
субмодули контента в `sources/`). Курируемый слой (Фаза 1) и слой материалов (Фаза 2, субмодули)
собраны. Репозиторий также содержит **контекст-бриф**, из которого обе фазы построены.

## Что здесь

| Путь | Что это |
|---|---|
| [`context/`](context/) | Контекст-бриф (разбит на файлы). Точка входа — [`context/README.md`](context/README.md): TL;DR + оглавление. |
| [`ECOSYSTEM_GRAPH_SEED.md`](ECOSYSTEM_GRAPH_SEED.md) | Онтология-seed из `asrp_kumu.json`: 147 сущностей + 256 связей — исходник для `maps/entities/`. |
| **Курируемый слой (Фаза 1)** | Добавлен «мозг»: [`AGENTS.md`](AGENTS.md)/[`CLAUDE.md`](CLAUDE.md), [`memory-policy.md`](memory-policy.md), [`_taxonomy.md`](_taxonomy.md), [`decisions/`](decisions/), [`materials/`](materials/), [`maps/`](maps/) (точка входа — [`maps/home.md`](maps/home.md)), [`log.md`](log.md). |
| [`sources/`](sources/) | **Слой материалов (Фаза 2)** — субмодули, «холодное хранилище». См. секцию ниже. `maps/entities/` — следующая фаза. |

## Субмодули Фазы 2 подключены (2026-07-09)

Дерево `sources/` из `context/05-submodule-layer.md` подключено как git submodules. Итог: **40 записей**
в `.gitmodules`.

- **1 обычный субмодуль** (публичный, лёгкий): `sources/ecosystem-map` → `ASRP_ecosystem_marketing`
  (2.3 MB, public) — клонирован полностью, обновляется штатно (`git submodule update`).
- **39 gitlink-записей с `update = none`** (без клонирования байт — только `.gitmodules` + gitlink
  в индексе на HEAD-коммит репо на момент подключения): все они оказались **приватными** репозиториями
  организации (`isPrivate: true`), что по правилу подключения автоматически требует gitlink-техники
  независимо от размера. Среди них по размеру выделяются: `sources/legal/data-dumps/education-backup`
  (`arcanum12th.education-backup`, ~556 MB), `sources/courses/_catalog` (`asrp-courses`, ~270 MB),
  `sources/courses/extrasensory` (`extrasensory-course`, ~284 MB), `sources/partnerships/osnova/contract-docs`
  (`osnova-contract-docs`, ~137 MB) — остальные 35 записей заметно легче (килобайты–десятки МБ), но
  подключены тем же способом из-за приватности. Полный список — в `.gitmodules`.
- **Пропущено, не подключено:**
  - `sources/legal/contracts/sub` (`sub-contracts`) — репо существует, но пусто (нет `defaultBranchRef`,
    0 коммитов). Каталог не создан.
  - `sources/legal/patents/reverse-engineering` (`patents-reverse-engineering`) — тоже пусто (0 коммитов).
    Каталог не создан. (Не путать с `sources/legal/patents/atlant` → `Atlant_Patents`, который подключён.)
  - `sources/legal/patents/kazpatent/` — **намеренно не субмодуль.** Вместо gitlink — только
    `sources/legal/patents/kazpatent/README.md` с пометкой: 7 патентных репо (Kazpatent-портфель)
    находятся под личным аккаунтом `denisbanchenko`, вне организации; относительный URL `../repo.git`
    не резолвится на чужого владельца, а кросс-аккаунтный субмодуль на критичный IP-портфель хрупок.
    Ждут переноса/зеркалирования в организацию (governance-решение владельца, см.
    `context/06-inventory.md` §4b и caveat (b) в `materials/identifiers.md`); после переноса — подключить
    штатно.
- Все URL в `.gitmodules` — относительные (`../<repo>.git`), наследуют auth от родителя.

## Как читать

- **Быстро понять замысел** → [`context/README.md`](context/README.md) (TL;DR).
- **Целиком одним файлом** → `cat context/*.md`.
- **Следующий шаг** → бриф передаётся модели Fable, которая генерирует исполняемый промпт для Sonnet;
  та физически собирает память из git-субмодулей (см. `context/09-build-plan.md`).

> Статус: проектирование. Открытые решения владельца — в `context/09-build-plan.md` §8.
