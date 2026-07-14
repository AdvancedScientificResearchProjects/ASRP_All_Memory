---
title: "MONEY_FLOW claim-audit + whitepaper geography (T14/T24 + T16)"
title_ru: "MONEY_FLOW claim-audit + география whitepaper (T14/T24 + T16)"
type: moc
lang: ru
status: verified
related: ["[[claims-ledger]]", "[[commerce]]", "[[identifiers]]", "[[2026-07-14-handoff]]", "[[2026-07-14-research-backlog]]"]
updated: 2026-07-14
---

# Investigation 2026-07-14 — MONEY_FLOW claim-audit + whitepaper geography

Раунд GLM-flota, отобранный по принципу «research только с готовым домом в каноне» (не плодить backlog).
Флот: **GLM-5** (T14/T24, MONEY_FLOW) ‖ **GLM-4.7** (T16, whitepaper geo). Оба verified мной (file:line).

## T16 — whitepaper geography (GLM-4.7 → verified)
Пул: `sources/ecosystem-map/whitepaper/README.md` (author-table, lines 71-79).
- **Молдова подтверждена ВТОРЫМ независимым источником:** `README.md:73` — «Valeria A. Ovseannicova …
  **Kishenev, Moldova**», роль Co-Founder & CBE. Первый источник — copyright VAu001586295 (claimant-адрес Кишинёв).
- ⚠️ **Adversarial-поправка к выводу GLM:** GLM назвал это «4-й подтверждённой юрисдикцией». Неверно — оба
  источника про **человека/claimant-адрес**, зарегистрированного молд. entity (аналог Sunbiz/BIN) НЕ найдено.
  Честно: 4-я точка **присутствия людей**, не 4-я юрисдикция регистрации. → `identifiers.md` caveat (g) обновлён
  (leaning «address, not jurisdiction»).
- Прочая geo (verified `README.md:74-79`): Kapustin/Bilovodenko — Берлин; Savelev/Grivtsova — РФ (Томск);
  Sepehri — Иран; Banchenko — Байконур. Персональных ORCID/RG в таблице нет (только lab-профиль RG, line 60).
- Site-divergence (`README.md:66`): whitepaper сам предупреждает, что состав команды на живом сайте
  asrp.tech/ru/team отличается → reconciliation в upstream QUESTIONS.md.

## T14/T24 — MONEY_FLOW claim-audit (GLM-5 → verified)
Пул: `sources/ecosystem-map/graph/MONEY_FLOW.md` (22KB).
- **Посылка промпта опровергнута (поймано GLM-5, verified):** «commerce.md не знает MONEY_FLOW» — неверно.
  `commerce.md:35` прямо цитирует файл, `:38` копирует `MONEY_FLOW:22` дословно. **Диагноз меняется:** не
  «канон vs файл», а **single-sourced founder-claims, размноженные в обе стороны** — канон унаследовал цифры
  без независимой верификации.
- **Строгих `realised` (с third-party/контрактом/чеком): 0.** Все денежные цифры файла — founder-disclosed:
  - `MF:22` ≈$165k «confirmed» + $100k lead (Ovsyannikov) → C4/C5 (унаследовано в commerce.md:38).
  - `MF:24` DAAT → bank top-mgmt + Forbes-list, стрим «✅ realised», но файл САМ помечает `(founder-disclosed)` → C6 (внутр. противоречие).
  - `MF:68` affiliate-продажа «proof-of-mechanism» — без суммы/commission-statement → C7 (не проходит bar realised).
  - `MF:82` само-признание: «Numbers without explicit anchors are deliberately omitted» → marketing one-pager, не финотчёт.
- **MONEY_FLOW (upstream, read-only) устарел vs канон на 3 пунктах** (НЕ правим источник, фиксируем divergence):
  `MF:14` «8 patents» (канон: 7+1, double-count fix); `MF:15` «UK reinstatement» (канон: DISSOLVED 2019);
  `MF:59` «Forecasting» (офиц. copyright title «Foresight»).
- Patent-cross-ref (§4 файла, 9 IP-строк): 6 с номером, 3 без (gfs/gms/banchenko-tech); gms+banchenko-tech
  вообще не в identifiers (caveat c — возможно неверная типизация `type:patent`).

## Ingest (сделано этой сессией)
- ✅ **`materials/claims-ledger.md` СОЗДАН** (M4/S2) — третий тип истины получил дом. Жильцы: C1 patent-divergence,
  C2 Cortical, C3 seeded-метрики, **C4-C7 MONEY_FLOW founder-disclosed деньги**.
- ✅ `maps/clusters/commerce.md` — evidence-caveat под income-streams (цифры 1-3 = founder-disclosed → ledger).
- ✅ `materials/identifiers.md` caveat (g) — Молдова: 2 источника, но «address, not jurisdiction» (owner-decision leaning).

## Открытые owner-decisions, затронутые этим раундом
- **Молдова** (блокер #3): evidence склоняет к «адрес claimant/локация участника», НЕ отдельная юрисдикция.
  Для закрытия — проверить молдавский бизнес-реестр на предмет ASRP-entity (web, offline недоступно).
- **MONEY_FLOW upstream stale** — сообщить владельцу: source-файл несёт 3 уже-исправленных в каноне ошибки
  (8-patents / UK-reinstatement / Forecasting). Правка — на стороне upstream (ecosystem-map репо).
