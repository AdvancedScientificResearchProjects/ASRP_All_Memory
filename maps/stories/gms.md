---
title: "Story — GMS (Global Mental System): architecture of consciousness-state tokenization, no implementation"
title_ru: "История — GMS (Global Mental System): архитектура токенизации состояний сознания, реализации нет"
type: moc
lang: ru
source: "sources/research-hub/studies/gms/README.md"
related: ["[[gms]]", "[[gms-patent]]", "[[pub-gms-gfs-whitepaper]]", "[[asrp-exchange]]", "[[kapusta-money]]", "[[quantum-resistant-ledger]]"]
status: draft
updated: 2026-11-19
---
# GMS: история и смысл

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/guide/FIGURES.md)

> Смысловой слой (draft, не канон). Досье: [studies/gms](../studies/gms.md). `S/` = `sources/research-hub/studies/gms/`.

## Зачем
GMS описан как «мета-кластер для синхронизации когнитивных процессов»: слой экосистемы, который объединяет научные, образовательные и творческие проекты через токенизацию состояний сознания («Mental Objects») (`S/archive/README_2026-11-19_pre-showcase.md:54`–`58`). Это идея-«крыша» whitepaper 2025 (`10.33140/JIBF.03.01.03`), в которой GFS назван подпроектом GMS, а ASRP.exchange — биржей прав на Mental Objects ([publication-lineage](../publication-lineage.md), строка 6). Репо — плоское чтение whitepaper и страницы продукта.

## Что доказано
- Кода, API, датасета GMS в репо нет: markdown, mmd, png (`S/archive/README_2026-11-19_pre-showcase.md:87`).
- Заголовок whitepaper записан дословно и сверен с PDF p.1 (`S/analysis/whitepaper-figures.md:29`).
- Fig. 4: при «хранении» процесс заканчивается, права передаются только на ветке «продажа» (PDF p.14); Fig. 5: ASRP.exchange инициирует передачу прав от создателя к покупателю (PDF p.15) (`S/analysis/whitepaper-figures.md:130`, `:160`).
- Репо не заявляет номер заявки Kazpatent для GMS: `patent.connected: false`, номер не подтверждён (`S/metadata.yaml:19`).
- Whitepaper p.13: «наша криптовалюта основана на QRL» — это противоречит утверждению ecosystem-relations репо, что ни один источник этого не говорит (`S/analysis/ecosystem-relations.md:198`); цитата — нарратив whitepaper, не код. Первичный источник: `sources/research-hub/studies/axionetic-art/docs/2025-J-Invest-Bank-Finance_Vol3_GMS-GFS-Right-Brain-Technologies-Banchenko-Market-EN_RU.pdf` p.13 (по досье [studies/gms](../studies/gms.md); PDF текстовым поиском не сверен).
- Кода GMS-дизайна (Mental Object, QRL, слой прав) не найдено поиском Трека 4 GFS по организации (абсентное утверждение, не доказательство отсутствия) (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/QA_REVIEW.md:92`).

## Что заявлено, но не доказано
- Общий правообладатель GMS и GFS — ТОО (`S/archive/README_2026-11-19_pre-showcase.md:61`): по реестру ТОО — адрес и плательщик, заявители — физлица; решение владельца — не писать, что патенты принадлежат компании.
- У GFS «версионируемый живой API» (`S/archive/README_2026-11-19_pre-showcase.md:88`) — сравнение, не проверено; живая проверка GFS говорит обратное ([GFS](global-forecasting-system.md); владелец: API не работает).
- Статус продукта «Active 2023–2026» (`S/analysis/MASTER_gms-ecosystem.md:115`) — по странице продукта; метаданные репо — «Preliminary», сайт — «Development» (три ярлыка, claims-ledger).
- Что Kapusta.money работает на QRL — whitepaper говорит «основана на QRL» (p.13), но кода нет (C25: unbacked; C14).

## Откуда и куда
- Whitepaper 2025 (цитирует работы 1–5) → GMS: ✅ документ и рисунки прочитаны; 🟡 «база ментальных структур» — архитектура.
- GMS → ASRP.exchange / Kapusta / QRL: 🟡 только whitepaper и реестры; ❌ кода биржи, кошелька, токенов нет (C14).
- GMS → патент: ❌ собственной заявки с номером нет (`S/metadata.yaml:24`); [[gms-patent]] в памяти — подлежит смягчению до unconfirmed (досье § Поправки).
- GFS ⊂ GMS: 🟡 whitepaper; общий номер заявки у них не подтверждён.
- Arcanum12th → GMS: 🟡 связь только графа памяти, потоков данных не показано (досье § Открытые вопросы); [сновидения](banchenko-dream-research.md).
- GMS → курс / продукт: ❌ ни одного звена в репо.

## Как честно говорить снаружи
GMS — архитектурная концепция (whitepaper), а не работающая система: кода, API, токенов и биржи нет. Собственного патентного номера у GMS не подтверждено. Утверждения о работе на QRL относятся к тексту whitepaper и не подкреплены реализацией.

## Слабые места и открытые вопросы
- Тождественны ли «Banchenko-Market» из статьи 2023 и из whitepaper 2025 или это два этапа одной концепции.
- Кто определяет автора/правообладателя Mental Object и что входит в «full rights» и «license» (`S/analysis/whitepaper-figures.md:97`–`110`).
- Память и репо расходятся по цепочке 327274 → KZ 2025/0592.1 + PCT: ни один источник её не связывает (досье § Поправки). Заявители по патентам — физлица (решение владельца 2026-11-19, `log.md`); статус цепочки не подтверждён.
- Тексты ecosystem-relations репо и gms-whitepaper-elements местами устарели (старые цепочки жизненного цикла остались над поправкой).

## Материалы
[studies/gms](../studies/gms.md) · [[pub-gms-gfs-whitepaper]] · `S/analysis/whitepaper-figures.md` · `S/analysis/ecosystem-relations.md` · `materials/claims-ledger.md` C14, C25 · `materials/harvest/deep/gms.json`
