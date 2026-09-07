---
title: "Investigations — index & circulation status"
title_ru: "Investigations — индекс и статус кровообращения"
type: moc
lang: ru
status: verified
updated: 2026-08-21
---

# investigations/ — индекс + статус ingest

Процессные снимки (map→adversarial-verify), **НЕ канон** (Trust Order: investigations > архив).
Колонка **Ingest** = дошли ли находки до канона. Это делает circulation-gap видимым (M1).

**Легенда:** ✅ ingested (в каноне) · 🟡 partial (часть в каноне) · ⏳ pending (ждёт решения/работы) ·
📋 active (живой рабочий док) · 🗄️ superseded (ценность снята/заменён).

## 2026-08-21 — Ecosystem access model (staff/admin unification)
| Файл | Тема | Ingest | Ключевое |
|---|---|---|---|
| [access-model-research](2026-08-21-access-model-research.md) | Единая логика внутренней панели сотрудников для школы/СМИ/журнала: ресёрч 5 продуктов по исходникам и продовым дампам | ✅ ingested | канон — [[ADR-0004-ecosystem-access-model]]; штата **ноль** (9 «сотрудников» журнала — синтетические сиды с именами должностей) → проектирование, не миграция · 4 модели авторизации, 5-я и 6-я прорастали · `permissions JSONB` в 4 схемах **не читает никто** → роли стали константами кода · **критическое: `redirect_uri` не валидируется** (`login.vue:353-363`) — открытый редиректор, отдающий 180-дневный токен, захват аккаунта во всех 5 продуктах · подписант **один**, верификаторов 5 → миграция на RS256 = 1→5 · `asrpId` не unique нигде кроме арканум · 4 первичных вывода отозваны после проверки (§6) |

## 2026-07-19 — CourseKit SDK concept
| Файл | Тема | Ingest | Ключевое |
|---|---|---|---|
| [course-kit-sdk-concept](2026-07-19-course-kit-sdk-concept.md) | Мысль owner'а: course-kit → SDK | ⏳ pending | не факт, не investigation в полном смысле — фиксация продуктовой мысли; открытые вопросы (внутренний vs публичный SDK, что становится API, naming/versioning) ждут owner-ruling |

## 2026-07-19 — Readiness audit (workflow) + Fable work-plan
| Файл | Тема | Ingest | Ключевое |
|---|---|---|---|
| [readiness-audit](2026-07-19-readiness-audit.md) | 3-параллельных-агента аудит (canon health / backlog / Phase-1 сиблинги) + Fable second-opinion | ✅ ingested | канон УЛУЧШИЛСЯ с 07-15 (broken links 27→19, orphans 31→26); подтверждён backlog всё ещё open (Inspira-X, Ф3, PII×4, BFS-ingest); Phase-1: git-history scrub НЕ выполнен на 2 репо (блокер). ⚠️ Stale по `arcanum12th-documents`: scrub выполнен + repo ушёл PUBLIC 2026-07-24, см. [[log.md]]; `asrp.corporate-records` всё ещё блокирован |
| [fable-workplan](2026-07-19-fable-workplan.md) | Секвенированный план работ от Fable | 🟡 partial | §1 agent-executable: title_ru×34 ✅, orphans 26→0 ✅ (lint-фикс — index.md уже покрывал, не понадобились новые MOC-файлы), BFS→commerce.md ✅ · §2 owner-батч из 4 решений — ждёт · §3 owner-only · §5 секвенирование |

## 2026-07-16 — Arcanum Landing Engine + BFS document analysis
| Файл | Тема | Ingest | Ключевое |
|---|---|---|---|
| [arcanum-landing-engine](2026-07-16-arcanum-landing-engine.md) | full-stack AI-система лендингов Arcanum (кейс-стади источник) | 🟡 partial | agent (FastAPI+OpenAI gpt-4o-mini) planner→composer→validator→repair; контракт `{sections:[{id,type,props}]}` реплицируется в 3 местах; **Arcanum ПРЕДШЕСТВУЕТ Osnova ~на месяц** (06-06 vs 07-07); ⚠️ AI LandingBuilder только в asrp-core-копии api; канонизирован в `education.md:27-30` (commit 06fd039) |
| [bfs-document-analysis](2026-07-16-bfs-document-analysis.md) | анализ 3 PDF `sources/commerce-hub` (v1.6/v1.8/Vision) | ✅ ingested | 5-модульная архитектура + именованные конкуренты (QuickResto/PosterPOS/iiko/mcstatus.ru/treegene.kz/XBODYBUILD) → `commerce.md` (2026-07-19); бюджет/SLA — шаблонные примеры, НЕ канонизированы |

## 2026-07-15 — hub pre-publication audit + full handoff
| Файл | Тема | Ingest | Ключевое |
|---|---|---|---|
| [2026-07-15-handoff](2026-07-15-handoff.md) | **START HERE** — полный ввод в контекст для нового dev/agent | 📋 active | заменяет 07-14 как точка входа; архитектура, метод, состояние, backlog, resume |

6 study-хабов проаудичены (PII/sensitivity/claim-verify) → по PR каждому → merged → история flatten'ута
в 1 коммит → gitlink-каскад (research-hub `283303e` → asrp.memory `55c48a1`); все репо PRIVATE, ждут
owner-flip. 1 blocker (group-2), студенческая биодата + fabricated-RG + seeded-метрики вырезаны из
истории. Детали — в handoff §9 + owner-checklist артефакт.

## 2026-07-14 — GLM+Sonnet research round + первая канонизация
| Файл | Тема | Ingest | Ключевое |
|---|---|---|---|
| [handoff](2026-07-14-handoff.md) | **точка передачи** (заменяет 07-13) | 📋 active | **START HERE** — состояние, decisions, resume |
| [session-report-fable](2026-07-14-session-report-fable.md) | финальный отчёт (Fable, EN) | 📋 report | executive: что сделано / как использовать / хабы / риски |
| [session-reflection-orchestrator](2026-07-14-session-reflection-orchestrator.md) | рефлексия оркестратора (EN) | 📋 report | метод, model-routing, PII-практика, что изменить |
| [research-backlog](2026-07-14-research-backlog.md) | мастер-план (T1-T24, M1-M6, роутинг, промпты) | 📋 active | единая точка входа research + memory-plan |
| [banchenko-biography](2026-07-14-banchenko-biography.md) | биография из прессы | ⏳ pending | placement отложен (entity regen-protected) |
| [education-backup-harvest](2026-07-14-education-backup-harvest.md) | Arcanum 12 Academy DB | 🟡 partial | seeded-метрики/fake-feedbacks (⏳ commerce), DOI-cross-check ✅ |
| [doi-resolution](2026-07-14-doi-resolution.md) | web-верификация 7 DOI | ✅ ingested | dead trbq5 + OSF-split → identifiers.md/rnd.md |
| [cortical-labs-verification](2026-07-14-cortical-labs-verification.md) | bilateral-проверка | ✅ ingested | commerce.md downgrade external-unverified |
| [presentations-docdump-harvest](2026-07-14-presentations-docdump-harvest.md) | деки + doc-dump + боты | 🟡 partial | GWA9E/BIN/patent-lineage ⏳, боты-негатив ✅ |
| [wave1-website-courses-doi](2026-07-14-wave1-website-courses-doi.md) | сайт + курсы + DOI | 🟡 partial | DOI ✅, patent-divergence ✅(caveat h), site-claims ⏳ |
| [contracts-commerce-groundtruth](2026-07-14-contracts-commerce-groundtruth.md) | реальные B2B-сделки | ✅ ingested | HFAS + 4 deals → commerce.md (sensitivity:internal) |
| [wave2-arcanum-axionetic](2026-07-14-wave2-arcanum-axionetic.md) | arcanum-deep + refs | 🟡 partial | 4/5 классик-DOI → identifiers.md ✅ (Crossref); Kaplan 2024 НЕ найден (⏳) |
| [moneyflow-geography](2026-07-14-moneyflow-geography.md) | MONEY_FLOW claim-audit + whitepaper geo | ✅ ingested | **claims-ledger СОЗДАН** (C4-C7); commerce evidence-caveat; Молдова 2-й источник (caveat g) |
| [m1-cheap-ingest-design](2026-07-14-m1-cheap-ingest-design.md) | M1 write-path дизайн (GLM judge-panel) | ✅ built | реализован (skill+lint f); панель поймала мисклассификацию «2 заявки» |
| [owner-decisions](2026-07-14-owner-decisions.md) | 2 оставшихся owner-decision + evidence | 📋 active | #1 patent-account · #2 PII-authors — вынесены на ruling с рекомендациями |
| _(patents-hub)_ cabinet-status-2026-07-14 | Kazpatent кабинет | ✅ ingested | статусы+номера → identifiers.md caveat (h) |
| [capitalization-asset-based](2026-07-14-capitalization-asset-based.md) | капитализация — asset-based синтез | 📋 report | сводка по IP/HFAS-pipeline/founder-cash-in с confidence-разметкой; нет ingest-целей (синтез существующего) |
| [person-candidates](2026-07-14-person-candidates.md) | person·external консолидация (P1) | ⏳ pending | 14 кандидатов (+Khimyak) + Blokhin-дизамбигуация; entity ждут Ф3 kumu-migration |
| [kumu-migration-readiness](2026-07-15-kumu-migration-readiness.md) | Ф3 diagnostic (R1, GLM-5) | 📋 active | 4 бага localized (upstream build_blueprint.py); title_ru×34 payoff; blockers = upstream-PR + CI selective-init + owner-аппрув |
| [f3-prep](2026-07-15-f3-prep.md) | Ф3 execution-план + upstream-diff'ы | 📋 active | ordered: Gate→upstream-fix(4 diff)→миграция→CI; НЕ исполнено (гейт upstream+аппрув) |
| [pii-author-dossier](2026-07-15-pii-author-dossier.md) | owner-decision #2 per-name (PII) | ⏳ pending | 6 имён (не 7), все = публичные контрибьюторы → рекоменд. PUBLIC; ждёт owner-confirm |

_Audit-раунды без снимков (applied-to-canon, записи в `log.md`): N1 self-consistency (9), N2 chronology (8),
N3 cross-link (11), N4 glossary (10), P1 media (13), P2 channels/P3 partnerships (12), Q1 docs-drift (15),
Q2 sci/consc + Q3 ID-sweep (14), R2 arcanum + R3 presentations (16), + Track B M1-M6 (6-7)._

## 2026-07-13 — ecosystem-relations harvest (waves 7-9) + handoff
| Файл | Ingest | Заметка |
|---|---|---|
| [handoff](2026-07-13-handoff.md) | 🗄️ superseded | заменён этой сессией + research-backlog |
| [kumu-migration-assessment](2026-07-13-kumu-migration-assessment.md) | 📋 active | блокирует ADR-0002 Phase-1 (4 upstream-бага) |
| [press-knowledge-drift-bilateral](2026-07-13-press-knowledge-drift-bilateral.md) | 🟡 partial | quad-pass; Cortical §D → ingested 07-14 |
| [uap-agricultural-ecosystem-relations](2026-07-13-uap-agricultural-ecosystem-relations.md) | 🟡 partial | harvest 7-й прогон |
| [media-documents-relations](2026-07-13-media-documents-relations.md) | 🟡 partial | harvest 9-й прогон |

## 2026-07-10..11 — фундамент (аудит + первый ingest)
| Файл | Ingest | Заметка |
|---|---|---|
| [liveness-audit](2026-07-10-liveness-audit.md) | 🗄️ superseded | → ADR-0002 (действие принято) |
| [fable-review](2026-07-10-fable-review.md) | 🗄️ superseded | second-opinion → ADR-0002 |
| [ecosystem-relations-mapping](2026-07-11-ecosystem-relations-mapping.md) | 🟡 partial | 5-hub серия |
| [hyperbolic-platform-ecosystem-relations](2026-07-11-hyperbolic-platform-ecosystem-relations.md) | 🟡 partial | platform harvest |

## Открытая ingest-очередь (⏳/🟡 → канон)
- 🔴 owner-decisions: patent-account (Inspira-X/BodyFood), PII-author ruling; **Молдова → evidence склоняет к
  «адрес, не юрисдикция»** (2 источника — copyright VAu + whitepaper:73 — но оба про человека/claimant; молд.
  реестрового entity нет). Для закрытия — web-проверка молд. бизнес-реестра.
- 🆕 MONEY_FLOW upstream stale (сообщить владельцу): source-файл несёт 3 уже-исправленных в каноне ошибки
  (8-patents / UK-reinstatement / «Forecasting»). Правка — на стороне ecosystem-map репо.
- identifiers.md: team-ORCID (Kapustin/Gromyko), 5 внешних-классик DOI (LaBerge/Voss/Penrose-Hameroff/Tononi/Kaplan).
- ✅ 2026/000010 + 2026/0347.1 = ПЕРЕНУМЕРАЦИЯ (owner-ruling 2026-07-14, caveat h) — НЕ новые entity, закрыто.
- entity/новое: Banchenko bio placement (HFAS glossary ✅ сделан).
- ✅ claims-ledger (M4) **СОЗДАН 2026-07-14**: C1 patent-divergence, C2 Cortical, C3 seeded-метрики, C4-C7 MONEY_FLOW founder-disclosed.

## Структура (предложение — см. research-backlog §13)
Пока flat + этот индекс. При росте >~30: подпапки по дате-сессии или `archive/` для 🗄️-superseded
(после подтверждения, что вся ценность снята). Не архивировать вслепую (Trust Order).
