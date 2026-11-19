---
title: "Слой материалов — структура субмодулей (sources/)"
type: moc
lang: ru
status: draft
updated: 2026-11-19
---

# Слой материалов — структура субмодулей (sources/)

> ⚠️ **Исторический проектный бриф (НЕ канон).** Актуальный протокол — [`AGENTS.md`](../AGENTS.md), вход — [`index.md`](../index.md).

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
│   │                             # (banchenko-workspace/ → DENIS_BANCHENKO_WORKSPACE — УДАЛЁН
│   │                             #   из sources/ по решению владельца, 2026-07-09)
│   └── presentations/            → presentations               (.pptx деки + брендбук)
│
├── courses-hub/                  → asrp.courses-hub             # ХАБ: 15 course-репо как submodules
│                                 #   ВНУТРИ хаба (ai-agents, artifacts, body-building, breathing-practices,
│                                 #   communication-protocols, embedded-systems, extrasensory, finsler-geometry,
│                                 #   lucid-dreams, microelectronics, robotics, rtos-embedded-os,
│                                 #   security-ssh-debugging, tarot, uap-reverse-engineering) — по образцу
│                                 #   research-hub, один субмодуль вместо 15 записей в asrp.memory
│                                 # (courses/tarot-reference → TARO и courses/_catalog → asrp-courses —
│                                 #   вся папка courses/ УДАЛЕНА из sources/ по решению владельца, 2026-07-09)
│
├── research-hub/                 → asrp.research-hub            # ХАБ: 8 study-репо как submodules внутри
│                                 #   (без вложенности research/hub/ — путь сокращён)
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
├── partnerships-hub/              → asrp.partnerships-hub        # ХАБ: wirebee×2 + osnova как submodules
│                                 #   внутри хаба (по образцу research-hub/courses-hub; папка
│                                 #   partnerships/ с отдельными записями УДАЛЕНА, 2026-07-09)
│
└── legal/                         # юридический/ИС/корп.-архивный кластер (по ТЕМЕ, не по чувствительности —
                                   #   приватность = атрибут репо: права доступа + update=none, см. §2)
    ├── contracts/                 # собственные договоры ASRP (партнёрские — в partnerships-hub/)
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
