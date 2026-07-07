# Цель, идентичность ASRP, решения владельца

> Часть брифа ASRP Second Memory. Индекс: [context/README.md](README.md).

---

## 1. Цель

Собрать **вторую память** ASRP — единый репозиторий-агрегатор `asrp.memory`, который через
**git-субмодули** объединяет весь **контент и знание** организации (не операционный код).
Смысл: одно дерево, из которого человек или AI-агент может читать всё накопленное знание холдинга,
сохраняя при этом раздельную приватность каждого источника (субмодули = отдельные репо со своими правами).

Прецедент именования уже есть: в организации существует `wirebee-memory`.

---

## 1a. Официальная идентичность ASRP (для README памяти)

**ASRP (Advanced Scientific Research Projects)** — US-based исследовательская группа на стыке
исследований сознания и передовых технологий. Модульная экосистема: образование, наука, медиа,
R&D/deep-tech, технологии сознания, коммерция. Профиль лаборатории на ResearchGate:
`researchgate.net/lab/Advanced-Scientific-Research-Projects-Denis-Banchenko`.
Профиль основателя: Denis Banchenko. Публичный сайт: asrp.tech. Все публикации — CC BY-NC-ND 4.0.

**Направления (RG lab):** Quantum Computation & Energy Interfaces; Ancient Civilizations & Cryptoscience;
Education & Cognitive Frameworks; Reverse Engineering & Cybernetics; Full-Stack & Embedded Systems;
Artificial Intelligence & Robotics; Aerospace Systems & UAP; Science & Epistemology; Biomedical
Engineering; Cybersecurity.

**6 ключевых кластеров экосистемы** (из `ASRP_ecosystem_marketing`) — рекомендуемый верхнеуровневый
принцип организации памяти:
1. 🎓 **Education** — платформа Arcanum12th, Telegram-бот, курсы, сертификация.
2. 🔬 **Science** — рецензируемый журнал (asrp.science), исследовательские репозитории, портфель ИС
   (6 патентов KZ + 1 PCT + 1 US copyright).
3. 📰 **Media** — официальное СМИ (asrp.media).
4. ⚙️ **R&D / Deep Tech** — UAP reverse engineering, hyperbolic field studies, forecasting (GFS),
   нейроинтерфейсы, биомед, AI.
5. 🎨 **Consciousness Technology** — ASRP.art, ASRP.drift, Global Mental System (GMS), ASRP.dance.
6. 💱 **Commerce & Lifestyle** — ASRP.exchange, ASRP.fashion, Kapusta.money, Body Food System.

> Существует интерактивный граф экосистемы (147 сущностей, 245 связей): `asrp-graph.surge.sh/preview.html`,
> исходники в `ASRP_ecosystem_marketing/graph/` (`asrp_kumu.json`). Это готовая карта связей —
> кандидат на «оглавление» второй памяти.

---

## 2. Принятые решения (зафиксированы с владельцем)

1. **Охват:** «Контент + знание». Входит: редакционный контент, курсы, презентации, исследования,
   патенты, извлечённый контент сайтов. Договоры и сырые дампы БД — **включаем, но в изолированный
   приватный слой** `restricted/`.
2. **Чувствительные слои** (договоры, патенты, дампы БД): размещаются как **приватные субмодули
   внутри** дерева `asrp.memory`, в отдельной ветке `restricted/`. Дерево единое, доступ управляется
   на уровне каждого репо.
3. **Исследования — отдельный HUB.** Создаётся отдельный репозиторий-хаб под исследования
   (рабочее имя `asrp.research-hub`), куда владелец **вручную сгрузит исследования с ResearchGate**
   для последующего анализа. Существующие public research-репо организации подключаются в этот хаб.
   Хаб, в свою очередь, подключается к `asrp.memory` субмодулем под `research/`.
4. **Контент сайтов — отдельные репозитории.** Тексты/видео/медиа с сайтов извлекаются в **новые
   content-репозитории** (напр. `asrp.tech-website-content`) и подключаются субмодулями под
   `website-content/`. На этом этапе — только спроектировать структуру; извлечение может идти отдельной итерацией.
5. **Внешние форки исключаются.** Биоакустика/робототехника R&D — это зеркала чужого open-source,
   не собственная память ASRP. В `asrp.memory` не входят.

---
