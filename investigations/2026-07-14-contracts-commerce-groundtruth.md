---
title: "Contracts harvest — commerce ground-truth (verified snapshot)"
title_ru: "Harvest контрактов — commerce ground-truth (верифицированный снимок)"
type: moc
lang: ru
status: verified
related: ["[[commerce]]", "[[hyperbolic-agricultural]]", "[[fbhfs-patent]]", "[[asrp-llc-florida]]", "[[2026-07-14-research-backlog]]"]
updated: 2026-07-14
---

# Contracts harvest — commerce ground-truth (T1)

GLM-5 harvest пула `sources/legal/contracts/asrp/deals/` (.tex). Нагрузочное перепроверено мной вручную
(targeted grep, без вытягивания PII). **НЕ канон. ⚠️ PII:** имена подписантов/банк-реквизиты/контакты/
РНОКПП — GLM пометил «not extracted»; я подтвердил, что в отчёте только корп-IDNO + «ФОП, UA».

## Главное (verified)
- **ASRP продаёт ОДНУ технологию — HFAS** (Hyperbolic Field Agricultural Systems): неинвазивная,
  неионизирующая полевая обработка биоматериала. Продуктизация патента **FBHFS KZ 2025/1095.1**.
  ✅ `budanova-hair/07-annex-7-scheme.tex:71` «технология HFAS».
- **Единая бизнес-модель:** гарантированный базовый сервисный сбор (€/кг, €/т, €/сессия) + переменное
  вознаграждение за подтверждённый результат Δ (роялти от прироста). Порог Δ≥5% (t-тест, p<0.05); при
  Δ<5% → переменная=0 + возврат 50% сбора.
- **⚠️ ВСЕ 4 пакета = «Проект» (DRAFT)** с TODO-плейсхолдерами → это **pipeline, НЕ закрытая выручка.**
  ✅ проверено: 4/4 `deals/*/03-contract.tex` несут «Проект договора» (papas-greens:3).
- **B2B-клиенты, НЕ партнёрства** — ни один контрагент не в `partnerships-registry` (7 партнёров + WireBee).
- Контрактующая сторона — **ASRP LLC Florida** (L17000209665, EIN 82-3065295); право Флорида, арбитраж ICDR/AAA Майами.

## 4 сделки (verified; контрагенты — корп-IDNO, без PII подписантов)
| Сделка | Контрагент (юрлицо) | Scope | Тариф (verified) | Дата | Отрасль |
|---|---|---|---|---|---|
| papas-greens | PAPA'S GROUP SRL, MD (IDNO 1018600037808) | HFAS семена микрозелени/вода/удобрения, цель +25–35% биомассы | база 3.00→4.20 €/кг; 9.00 €/кг broccoli; М2 30–45% от Δ | 31.05.2026 | агро/микрозелень (MD) |
| organic-protect ⚓ | Organic Protect SRL, MD (IDNO 1016600041685; ≈AST-MEDICAL) | HFAS семена/удобрения/поливная вода, 4 опции | ✅ 220 €/т зерновые, 310 технич., 350 овощи, 270 бобовые; вода 3500 €/выезд+25 €/м³; NDA-штраф 50 000 € | 31.05.2026 | агро-входы/дистрибуция (MD) |
| eco-walnuts | ECO WALNUTS S.R.L., MD | лицензия+HFAS ореховый сад; цикл 25–50 лет | база €/партия (TODO); М3 20% от Δ-урожая; 2–5 €/дерево/год | 31.05.2026 | ореховый сад (MD) |
| budanova-hair | ФОП, UA *(имя=PII, не извлечено)* | HFAS фолликулы/кожа головы (ПИЛОТ), цель +30–39% | ≈50–150 €/сессия; М2 30–45%; возврат 50% при Δ<5% | 01.06.2026 | beauty/трихология (UA) |

## Pipeline (verified; ⚠️ projected/draft, не realized)
`deals/_profit-projection/profit-projection.tex` (3 агро-сделки): Пол ≈120–140 тыс → **База ≈430 тыс** ✅
→ **Оптимист ≈1,5–2,5 млн** ✅ → Потолок до ≈7 млн €/год. Якорь — Organic Protect (Пол ≈90–125 тыс,
Потолок до ≈7 млн). Сам прогноз самопомечен «Оценка по открытым данным, не гарантия» → **НЕ over-claim**
(консистентно с anti-hype постурой деков; контраст с seeded-числами education-платформы).

## Единый контрактный каркас
cover→01 оферта→02 акцепт→03 договор→Прил.1 тариф→Прил.2 акт приёма→Прил.3 протокол приёмки→Прил.4 тех-спец→
Прил.5 NDA→Прил.6 DPA/СОПД→Прил.7 схема. Форензика: SHA-256 эскроу baseline за 24ч. Налог: MD TVA 20%
reverse-charge, WHT 12% gross-up.

## Канон-кандидаты
- **commerce.md:50 `[[hyperbolic-agricultural]]`** — материализовать: 4 draft-сделки (3 MD агро + 1 UA hair),
  pipeline €120k→7M/год, статус **pipeline/draft** (не realized). Завести HFAS как продукт (productization FBHFS).
- **HFAS** — новый commerce-концепт (продукт-обёртка патента FBHFS 2025/1095.1). Кандидат в entity/glossary.
- **hair-вертикаль** — HFAS выходит за агро в трихологию/косметологию (новая вертикаль, тот же патент).
- Контрагенты (Papa's Greens/Organic Protect/AST-MEDICAL/ECO Walnuts) — кандидаты в `legal-entity`/commerce
  (по корп-IDNO, БЕЗ PII подписантов). budanova (ФОП) — НЕ заводить имя (PII).
- claims-ledger (M4): pipeline-числа как «projected/draft», не «realised» — отделить от founder-disclosed.
