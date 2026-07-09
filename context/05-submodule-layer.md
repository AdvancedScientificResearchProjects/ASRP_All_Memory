# Слой материалов — структура субмодулей (sources/)

> Часть брифа ASRP Second Memory. Индекс: [README.md](README.md).

---

## 3. Слой материалов — структура субмодулей (`sources/`)

```
asrp.memory/
├── README.md                     # карта/индекс второй памяти + описание слоёв
├── .gitmodules                   # все субмодули
│
├── ecosystem-map/                → ASRP_ecosystem_marketing    # KEYSTONE: таксономия, портфель ИС,
│                                 #   список публикаций, граф экосистемы, монетизационный нарратив
│
├── knowledge/                    # редакционный контент платформ (public/private per repo)
│   ├── media-documents/          → asrp.media-documents
│   ├── arcanum12th-documents/    → arcanum12th-documents
│   ├── banchenko-workspace/      → DENIS_BANCHENKO_WORKSPACE   (Obsidian vault)
│   └── presentations/            → presentations               (.pptx деки + брендбук)
│
├── courses/                      # образовательные материалы (школа 12thArcanum + ASRP education)
│   ├── ai-agents/                → ai-agents-course
│   ├── artifacts/                → artifacts-course
│   ├── body-building/            → body-building-course
│   ├── breathing-practices/      → breathing-practices-course
│   ├── communication-protocols/  → communication-protocols-telemetry-course
│   ├── embedded-systems/         → embedded-systems-programming-course
│   ├── extrasensory/             → extrasensory-course
│   ├── finsler-geometry/         → finsler-geometry-course
│   ├── lucid-dreams/             → lucid-dreams-course
│   ├── microelectronics/         → microelectronics-course
│   ├── robotics/                 → robotics-course
│   ├── rtos-embedded-os/         → rtos-embedded-os-course
│   ├── security-ssh-debugging/   → security-ssh-debugging-course
│   ├── tarot/                    → tarot-course
│   ├── uap-reverse-engineering/  → uap-reverse-engineering-course
│   ├── tarot-reference/          → TARO                         (справочник по картам таро)
│   └── _catalog/                 → asrp-courses                 (агрегатор курсов; ПРОВЕРИТЬ: контент vs тулинг)
│
├── research/                     # ИССЛЕДОВАНИЯ — подключается отдельный хаб
│   └── hub/                      → asrp.research-hub            (НОВЫЙ репо, см. §5)
│
├── website-content/              # извлечённый контент сайтов (НОВЫЕ репо, см. §6)
│   ├── tech/                     → asrp.tech-website-content    (создать)
│   ├── science/                  → asrp.science-website-content (создать)
│   ├── media/                    → asrp.media-website-content   (создать)
│   └── arcanum12th/              → arcanum12th-website-content  (создать)
│
├── press/                        → asrp.press                  # НОВЫЙ репо: внешние СМИ + лог аутрича (§6a)
│                                 #   press-mentions/ (сторонние публикации о ASRP)
│                                 #   outreach-log/   (собственный аутрич: LinkedIn, кейсы контактов)
│
├── partnerships/                 # B2B-сотрудничество с компаниями (private submodules, §4a)
│   ├── wirebee/
│   │   ├── memory/               → wirebee-memory              # per-partner "вторая память" (ADR, investigations)
│   │   └── contract-docs/        → wirebee-contract-docs       # вклад ASRP, инженерия, контракты
│   └── osnova/
│       └── contract-docs/        → osnova-contract-docs        # contracts/governance/records/reference
│
└── legal/                         # юридический/ИС/корп.-архивный кластер (по ТЕМЕ, не по чувствительности —
                                   #   приватность = атрибут репо: права доступа + update=none, см. §2)
    ├── contracts/                 # собственные договоры ASRP (партнёрские — в partnerships/)
    │   ├── asrp/                 → asrp.contracts
    │   └── sub/                  → sub-contracts
    ├── patents/                   # см. §4b — основной IP-портфель живёт ВНЕ организации!
    │   ├── atlant/                → Atlant_Patents
    │   ├── reverse-engineering/   → patents-reverse-engineering
    │   └── kazpatent/             → 7 репо под ЛИЧНЫМ аккаунтом denisbanchenko (§4b)
    ├── corporate/                 → asrp.corporate-records      (НОВЫЙ репо, см. §6c: юрлица, копирайты, ROR)
    ├── grants/                    → asrp.grants                 (НОВЫЙ репо, см. §6c: заявки NCI/DARPA/AstanaHub/Tesla)
    └── data-dumps/                # сырые дампы БД / бэкапы
        ├── documents/             → documents
        └── education-backup/      → arcanum12th.education-backup
```

---
