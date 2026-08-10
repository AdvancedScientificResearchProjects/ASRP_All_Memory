# Рекомендательные письма — редакция от 10 августа 2026

Статус: черновик к отправке. Заменяет `2026-07-project-based-drafts.md` из wirebee-contract-docs.

## Что изменено против июльской редакции и почему

**Boruz включён по вашему решению, но в отдельной редакции.** Он подписант ICA № 113 со стороны WireBee и автор претензии. Июльское письмо просило его засвидетельствовать подписью ровно тот технический материал, который он объявил производным от их закрытого кода — этого в новой редакции нет вовсе.

Его письма намеренно короче остальных и не содержат ни одной технической детали, ни описания подсистем, ни оценок архитектуры: только характер работы и отношение к сотрудничеству. Подписать такой текст можно, не входя в противоречие с собственной претензией, — и в этом весь смысл правки. Если он откажет, отказ не тянет за собой остальные два подписанта.

**Техническая конкретика убрана.** До претензии она делала письма правдоподобными. Сейчас каждая деталь — повод вычеркнуть, поспорить или отказать целиком. Ушли: Redis и распределённая блокировка, четыре канала, reaper, ring-all, корреляция звонков, история «выпустили — откатили — перестроили». Осталось то, что письмо и должно свидетельствовать: качество, надёжность, самостоятельность, характер сотрудничества.

**Отрасль убрана.** «Freight logistics» вычищено из портфолио — странно возвращать её через подписанный ими документ.

**Даты приведены к договору.** Было «December 2025 – July 2026». Договор вступил в силу 4 ноября 2025. Дата окончания 10 июля 2026 сохранена намеренно: от окончания engagement считается двухлетний Restricted Period по §8, и подпись под этой датой фиксирует точку отсчёта.

**Добавлено разрешение показывать третьим лицам.** Без него рекомендация бесполезна.

**Добавлена строка о непротивлении упоминанию** — открыто, отдельным абзацем, не спрятанная в текст. Спрятанная, будучи замеченной, разрушит доверие ко всему пакету.

**Сторона названа как в договоре** — «Kapustin Mykhailo dba Advanced Scientific Research Projects Ltd.». Договор заключён с физическим лицом под этим именем, а не с компанией.

## Подписанты

| Подписант | Должность | Письма |
|---|---|---|
| Andre Temnorod | Co-founder & CEO | B2B-референс + персональное |
| Evgeniy Vatamanuk | Product Owner | B2B-референс + персональное |
| Alexandru Boruz | Co-founder & CTO | B2B-референс + персональное, сокращённая редакция |

Голоса намеренно разные — бизнес, продукт и техника, — чтобы набор читался как независимые точки зрения, а не как один шаблон. Каждое письмо самостоятельно: отказ одного подписанта не обесценивает остальные. В сопроводительном письме сказано, что черновики написаны для правки, а не для принятия как есть: это снижает сопротивление подписи.

---

# 1. Andre Temnorod — Co-founder & CEO

## 1a. B2B cooperation reference

To whom it may concern,

I am Andre Temnorod, Co-founder and CEO of WireBee Inc., which operates a cloud telephony platform. I am pleased to provide this reference for Kapustin Mykhailo dba Advanced Scientific Research Projects Ltd. ("ASRP"), which worked with WireBee as an external engineering and AI partner under a business agreement from November 2025 until the cooperation concluded on 10 July 2026. My contact throughout was Mykhailo Kapustin, ASRP's technical lead.

Over that period I trusted ASRP with three initiatives that mattered to our business: modernising how our platform handles inbound calls, bringing a routing capability in-house so that behaviour our customers depend on was ours to control, and integrating an external phone system so that customers already committed to it could work entirely from our platform.

What I valued most as CEO was genuine ownership. I could describe an outcome in business terms and rely on ASRP to translate it into a working system, resolve the ambiguity themselves, and come back with something dependable. They worked with minimal oversight and delivered consistently. In our business a dropped or misrouted call is a lost customer, so reliability mattered as much as features, and that is exactly where they were disciplined.

ASRP combines research-grade technical thinking with production engineering discipline, and they are straightforward to work with commercially. My bar for a partner is simple: did they move the business forward, and would I work with them again. On both counts the answer is yes.

WireBee has no objection to ASRP stating that it worked with us during the period described above. This letter may be shown to third parties, including prospective clients, partners, and investors.

I recommend ASRP to organisations building modern communication platforms and AI-enabled products.

Sincerely,
Andre Temnorod
Co-founder & CEO, WireBee Inc.

## 1b. Letter of recommendation — Mykhailo Kapustin

To whom it may concern,

I am Andre Temnorod, Co-founder and CEO of WireBee Inc., a cloud telephony platform. I worked closely with Mykhailo Kapustin from November 2025 until July 2026, when he served as technical lead for the engineering work delivered for our platform, and he was my primary technical counterpart throughout.

I engaged Mykhailo to lead work that was core to our business: modernising inbound call handling, replacing a capability we had been renting from an external provider, and integrating an external phone system into our platform. In each case I set a business objective and he returned a working system, together with the edge cases and operational realities I had not thought to specify.

He operates with a high degree of ownership and sound engineering judgement, and he is comfortable with problems that are ambiguous at the outset. He required little supervision, communicated clearly — including in business terms when I needed him to — and was reliable in a domain where reliability is the whole product.

This letter may be shown to third parties.

I recommend Mykhailo highly for senior engineering and technical-leadership roles. He would be a strong addition to any team building technically demanding software and AI-enabled products.

Sincerely,
Andre Temnorod
Co-founder & CEO, WireBee Inc.

---

# 2. Evgeniy Vatamanuk — Product Owner

## 2a. B2B cooperation reference

To whom it may concern,

I am Evgeniy Vatamanuk, Product Owner at WireBee Inc., a cloud telephony platform. I defined and prioritised much of the product work that Kapustin Mykhailo dba Advanced Scientific Research Projects Ltd. ("ASRP") delivered for us from November 2025 until the cooperation concluded on 10 July 2026, and I worked with them day to day through delivery. My main point of contact was Mykhailo Kapustin, ASRP's technical lead.

From a product standpoint, what stood out was their ability to turn ambiguous, evolving requirements into shipped features. I would describe a need and they would come back not only with a working implementation but with the edge cases and operational questions I had not specified. That saved a great deal of back-and-forth.

They worked in a tight iteration loop, were responsive when priorities or scope shifted, and surfaced tradeoffs rather than quietly guessing when a requirement was underspecified. Their documentation of how the system actually behaved let the whole product team reason about it with confidence. They delivered predictably against our roadmap and were low-friction to collaborate with.

WireBee has no objection to ASRP stating that it worked with us during the period described above. This letter may be shown to third parties, including prospective clients, partners, and investors.

I recommend ASRP to any organisation that needs an engineering partner able to take real product ownership and reliably ship product-driven work.

Sincerely,
Evgeniy Vatamanuk
Product Owner, WireBee Inc.

## 2b. Letter of recommendation — Mykhailo Kapustin

To whom it may concern,

I am Evgeniy Vatamanuk, Product Owner at WireBee Inc. From November 2025 until July 2026 I worked directly with Mykhailo Kapustin on the product I own, defining requirements and prioritising the work he delivered for our telephony platform.

Mykhailo has a rare ability to translate product intent into engineering reality. I could hand him a loosely defined need and trust him to return a working feature along with the questions and edge cases I had missed. He communicated clearly, pushed back constructively when something did not make product sense, and kept delivery predictable even as priorities moved.

He was consistently a pleasure to work with, and he made my job as product owner easier by closing the gap between what I described and what actually shipped.

This letter may be shown to third parties.

I recommend Mykhailo highly for roles at the intersection of product and engineering, where turning ambiguous requirements into reliable, shipped software is the core of the job.

Sincerely,
Evgeniy Vatamanuk
Product Owner, WireBee Inc.

---

# 3. Alexandru Boruz — Co-founder & CTO

Сокращённая редакция. Ни одной технической детали: он автор претензии по техническому содержанию, и любое описание систем в письме за его подписью создаёт противоречие с его собственной позицией. Здесь только то, что он может подтвердить, не отступая от неё.

## 3a. B2B cooperation reference

To whom it may concern,

I am Alexandru Boruz, Co-founder and CTO of WireBee Inc., which operates a cloud telephony platform. Kapustin Mykhailo dba Advanced Scientific Research Projects Ltd. ("ASRP") worked with WireBee as an external engineering partner from November 2025 until the cooperation concluded on 10 July 2026. I was the technical counterpart on our side, and my contact throughout was Mykhailo Kapustin, ASRP's technical lead.

ASRP took on work that was technically demanding and, at the outset, not fully specified. They operated with real autonomy, needed little direction, and were disciplined about reliability in a domain where reliability is what the customer actually buys. Where they judged an approach to be wrong, they said so and changed it rather than defending it — which I value more in an engineering partner than being right the first time. They documented how systems behaved more thoroughly than most teams do.

This letter may be shown to third parties, including prospective clients, partners, and investors.

I recommend ASRP for technically demanding engineering work.

Sincerely,
Alexandru Boruz
Co-founder & CTO, WireBee Inc.

## 3b. Letter of recommendation — Mykhailo Kapustin

To whom it may concern,

I am Alexandru Boruz, Co-founder and CTO of WireBee Inc. I was the technical counterpart to Mykhailo Kapustin from November 2025 until July 2026, and I reviewed the work delivered for our platform.

Mykhailo is a strong systems thinker. He took on ambiguous, high-stakes problems, made sound tradeoffs, and owned them end to end. He had the discipline to discard an implementation he judged unsound and rebuild it properly rather than defend it. He communicated clearly, required minimal supervision, and documented his work unusually well.

This letter may be shown to third parties.

I recommend Mykhailo for senior, staff, or technical-lead engineering roles.

Sincerely,
Alexandru Boruz
Co-founder & CTO, WireBee Inc.
