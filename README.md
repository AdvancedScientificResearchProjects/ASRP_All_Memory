# asrp.memory

Вторая память ASRP — агрегатор знания холдинга (планируется как двухслойный репозиторий:
курируемый «мозг» + субмодули контента). Сейчас репозиторий содержит **контекст-бриф** для его
построения — фаза проектирования, сама память ещё не собрана.

## Что здесь

| Путь | Что это |
|---|---|
| [`context/`](context/) | Контекст-бриф (разбит на файлы). Точка входа — [`context/README.md`](context/README.md): TL;DR + оглавление. |
| [`ECOSYSTEM_GRAPH_SEED.md`](ECOSYSTEM_GRAPH_SEED.md) | Онтология-seed из `asrp_kumu.json`: 147 сущностей + 256 связей — исходник для `maps/entities/`. |
| **Курируемый слой (Фаза 1)** | Добавлен «мозг»: [`AGENTS.md`](AGENTS.md)/[`CLAUDE.md`](CLAUDE.md), [`memory-policy.md`](memory-policy.md), [`_taxonomy.md`](_taxonomy.md), [`decisions/`](decisions/), [`materials/`](materials/), [`maps/`](maps/) (точка входа — [`maps/home.md`](maps/home.md)), [`log.md`](log.md). Субмодули `sources/` и `maps/entities/` — следующие фазы. |

## Как читать

- **Быстро понять замысел** → [`context/README.md`](context/README.md) (TL;DR).
- **Целиком одним файлом** → `cat context/*.md`.
- **Следующий шаг** → бриф передаётся модели Fable, которая генерирует исполняемый промпт для Sonnet;
  та физически собирает память из git-субмодулей (см. `context/09-build-plan.md`).

> Статус: проектирование. Открытые решения владельца — в `context/09-build-plan.md` §8.
