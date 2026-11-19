---
title: "Thread — Kapusta.money, QRL and the token/exchange layer"
title_ru: "Нить — Kapusta.money, QRL и слой токена/биржи"
type: moc
lang: ru
source: "materials/claims-ledger.md"
related: ["[[kapusta-money]]", "[[quantum-resistant-ledger]]", "[[gms]]", "[[asrp-exchange]]", "[[pub-banchenko-market]]", "[[pub-gms-gfs-whitepaper]]", "[[gfs]]", "[[asrp-art]]", "[[mykhailo-kapustin]]"]
status: draft
updated: 2026-11-19
---
# Нить: Kapusta.money и QRL

> Смысловой слой (draft, не канон). Истории: [GMS](../stories/gms.md), [GFS](../stories/global-forecasting-system.md), [сновидения](../stories/banchenko-dream-research.md), [ASRP.art](../stories/axionetic-art.md). Отметки ✅/🟡/❌ — как в [README нитей](README.md).

## Зачем эта линия
Это «денежный» слой замысла: участники, чьи данные/прогнозы точны, получают кредит Kapusta; состояния сознания токенизируются («Mental Objects») на квантово-устойчивом реестре QRL и торгуются на ASRP.exchange; финансирование исследований — через токены авторов. Для внешнего текста это самое рискованное место: почти всё здесь — архитектура, а не код.

## Узлы
[[kapusta-money]] · [[quantum-resistant-ledger]] · [[gms]] · [[asrp-exchange]] · [[pub-banchenko-market]] (статья 2023) · [[pub-gms-gfs-whitepaper]] (whitepaper 2025) · [[gfs]] · ASRP.art-интеграция «KAPUSTA» ([[asrp-art]]).

## Что доказано / заявлено
1. Замысел описан: 🟡 по analysis-файлу, не по PDF — whitepaper 2025 (`10.33140/JIBF.03.01.03`) называет GFS подпроектом GMS, ASRP.exchange — биржей прав на Mental Objects; Fig. 4–5 описывают передачу прав (`sources/research-hub/studies/gms/analysis/whitepaper-figures.md:130`, `:160`; [история GMS](../stories/gms.md)).
2. «Криптовалюта основана на QRL»: 🟡 это дословно нарратив whitepaper p.13 (первичный PDF — `sources/research-hub/studies/axionetic-art/docs/2025-J-Invest-Bank-Finance_Vol3_GMS-GFS-Right-Brain-Technologies-Banchenko-Market-EN_RU.pdf`, по досье [studies/gms](../studies/gms.md); PDF текстовым поиском не сверен). Study-репо GMS говорит, что ни один источник этого не утверждает (`sources/research-hub/studies/gms/analysis/ecosystem-relations.md:198`); claims-ledger C25: unbacked.
3. Код кошелька, токенов, биржевого расчёта, Mental Object, QRL: ❌ не найден поиском по организации (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/QA_REVIEW.md:92`; C14; абсентное утверждение, не доказательство).
4. Kapusta в коде: ✅ одна колонка `INTEGER users.balance`, `+N` за опубликованный сон — не рейтинг точности (`QA_REVIEW.md:53`; C11).
5. Точность прогноза ↔ кредит (механизм в заявке GFS): 🟡 описан, нигде не реализован (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:54`; [история GFS](../stories/global-forecasting-system.md)).
6. Banchenko-Market (Трек 3): 🟡 модель «токены авторов финансируют корпус снов»; доказательств действующего механизма нет; PDF статьи 2023 отсутствует, синтез по аннотации ([история сновидений](../stories/banchenko-dream-research.md)). Тождественность «Banchenko-Market» 2023 и whitepaper 2025 не доказана.
7. Интеграция «KAPUSTA» в ASRP.art: ❌ контракт, не работает ([история ASRP.art](../stories/axionetic-art.md), «Что заявлено»).
8. Доходы, патроны, продажи: ❌ единственный источник — MONEY_FLOW со слов основателя; ни один денежный поток не помечен «realised» (claims-ledger C4–C7; `materials/claims-ledger.md:46-49`).

## Как честно говорить снаружи
«Kapusta и токенизация состояний сознания — дизайн-концепция из whitepaper 2025; кода кошелька, токена, биржи и реестра на QRL пока нет. В действующих сервисах Kapusta — внутренний счётчик активности». Не писать: «работает на QRL», «токен запущен», «биржа прав на ментальные объекты», любые суммы привлечённых средств как подтверждённые.

## Открытые вопросы
- Что владелец готов считать публичной формулировкой слоя токена (решения 2–5 отложены, `log.md:47`).
- Одна ли это модель в статье 2023 и whitepaper 2025.
- Кто определяет правообладателя Mental Object и что входит в «full rights» ([история GMS](../stories/gms.md), «Слабые места»).
- Связь с нитью про данные: [«сон → прогноз»](dream-forecast-chain.md).
