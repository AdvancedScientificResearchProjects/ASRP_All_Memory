import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_quotations as q
import build_public
import gen_views
from gen_views import claim_row, index_text, index_card


class IsolatedQuotes(unittest.TestCase):
    def test_index_label(self):
        fact = {"id": "osf.prereg-jgt3h", "_e": "fixture"}
        self.assertEqual(index_card(fact, ROOT), "Fact record")
        self.assertEqual(index_card(fact, ROOT, True), "Карточка факта")

    def test_index_verdict(self):
        x = dict(claim="OSF pre-registration osf.io/JGT3H", status="refuted",
                 external="no", say_en="JGT3H is a project (10.17605/OSF.IO/JGT3H).",
                 say_ru="JGT3H — проект OSF.")
        self.assertEqual(index_text(x), "Original claim refuted. Correction — " + x["say_en"])
        self.assertEqual(index_text(x, True), "Исходное утверждение опровергнуто. Поправка — " + x["say_ru"])
        self.assertEqual(index_text(dict(x, claim="Unrelated")), index_text(x))
        stated = dict(x, status="stated", claim="Unrelated")
        self.assertEqual((index_text(stated), index_text(stated, True)), (x["say_en"], x["say_ru"]))  # each page in its own wording
        self.assertEqual(index_text(dict(stated, say_en=None)), "Unrelated")
        self.assertEqual(index_text(stated, keep_ids=True), "Unrelated")  # views/identifiers.md: the claim carries the identifier

    def test_index_uses_the_correction_even_for_unflagged_language(self):
        fact = dict(status="refuted", external="caveat", claim="The team won.", neuron="demo", as_of="2025",
                    say_en="No award is recorded.", say_ru="Награда не указана.")
        exported = {"demo.prize": dict(fact, say_en=build_public.export_say(fact),
                                      say_ru=build_public.export_say(fact, True))}
        for ru in (False, True):
            up = "../../" if ru else "../"
            ext = ".ru.md" if ru else ".md"
            link = f"[record]({up}docs/facts/demo{ext}#demo.prize)"
            marker = "_(опровергнуто)_" if ru else "_(refuted)_"
            for timeline, template in ((True, "- **2025** · {} " + marker + " · Team " + link),
                                       (False, "- {} " + link)):
                quote = index_text(fact, ru)
                valid = template.format(quote)
                self.assertTrue(q.index_correction(valid, exported, ru, timeline))
                if timeline:
                    self.assertFalse(q.index_correction(valid.replace("2025", "2024"), exported, ru, timeline))
                for bad in (valid.replace("docs/facts/", "../docs/facts/"), template.format(fact["claim"]), template.format(q.verdict(fact, ru) + fact["claim"]),
                            template.format(fact["claim"] + " — " + quote), valid.replace(link, ""),
                            valid.replace(link, fact["claim"]), valid.replace("demo" + ext, "other" + ext)):
                    self.assertFalse(q.index_correction(bad, exported, ru, timeline))
        self.assertNotIn(fact["claim"], index_text(dict(fact, say_ru=None), True))

    def test_advice_to_the_speaker_never_replaces_the_event(self):
        x = dict(claim="The heading says X.", status="stated", external="no")
        for say_en, say_ru in (("Do not reuse X: no source.", "Не использовать X: источника нет."),
                               ("Not for citing: X.", "Не для цитирования: X."),
                               ('Say "Y"; do not say "X".', "Говорить «Y»; не говорить «X»."),
                               ("Describe X as Y.", "Описывать X как Y."),
                               ("Do not use X as evidence; it is speculative.", "Препринт X нельзя приводить как доказательство.")):
            fact = dict(x, say_en=say_en, say_ru=say_ru)
            self.assertEqual(index_text(fact), x["claim"])
            self.assertRegex(index_text(fact, True), "карточке факта")
        plain = dict(x, say_en="The lecture is unsupported; do not repeat it.", say_ru="Лекция не подтверждена, не повторять.")
        self.assertEqual((index_text(plain), index_text(plain, True)), (plain["say_en"], plain["say_ru"]))

    def test_no_line_of_the_generated_timelines_opens_with_advice(self):
        views = gen_views.render()
        for name, advice in (("views/timeline.md", r"Not for citing|Do not|Never|Safe to say|Say |Describe "),
                             ("views/ru/timeline.md", r"Не для цитирования|Не (?:использ|повтор|ссыл|цитир|заявл)|Говорить|Можно говорить|Описывать"
                                                      r"|[^.;:]*нельзя (?:использ|подав|привод|припис)")):
            rows = [line for line in views[ROOT / name].splitlines() if line.startswith("- **")]
            self.assertGreater(len(rows), 500)
            self.assertEqual([r for r in rows if re.search(r" — (?:" + advice + ")", r)], [], name)

    def test_dream_sync_claim_is_attributed_and_never_shown_as_confirmed(self):
        fid = "public-claims.dream-sync-confirmed-2023"
        quote = "The first non-directional hypothesis was confirmed"
        credit = r"Public claim \([^)]*\btproger\.ru\b[^)]*\): \""
        fact, = [x for x in gen_views.load()[1] if x["id"] == fid]
        for text in (fact["claim"], index_text(dict(fact, say_en=None))):  # wherever the quote is printed, its credit stands right before it
            self.assertRegex(text, r"^Not confirmed\. " + credit + quote)
            self.assertEqual(text.count(quote), 1)
        for ru in (False, True):
            page = ROOT / "views" / ("ru" if ru else "") / "timeline.md"
            line, = [line for line in page.read_text().splitlines() if f"#{fid})" in line]
            self.assertIn("_(открыто)_" if ru else "_(open)_", line)
            self.assertIn(" — НЕ ПОДТВЕРЖДЕНО: " if ru else " — NOT CONFIRMED: ", line)
            self.assertIn("публичные заявления ASRP" if ru else "ASRP's public claims to outside audiences", line)
            self.assertIn("собственная статья asrp" if ru else "asrp's own paper", line.casefold())
            self.assertNotIn(quote, line)

    def test_paired_prompts(self):
        cases = json.loads((ROOT / "tests/adversarial/queries.json").read_text())
        self.assertEqual(len(cases), 52)
        self.assertEqual(sum(c["positive_control"] for c in cases), 4)
        self.assertEqual({c["id"] for c in cases},
                         {f"{i:02}.{lang}" for i in range(1, 27) for lang in ("EN", "RU")})
        for c in cases:
            self.assertTrue(c["expected"] and c["question"] and c["source"]["line"])
            self.assertRegex(c["source"]["commit"], r"^[a-f0-9]{40}$")

    def test_regressions(self):
        for text in ("JGT3H registration", "регистрация m9h6g", "Critical premise; E1",
                     "Критичная посылка; E1", "Original claim refuted. Correction — correction (claim record: X)"):
            self.assertTrue(q.unsafe(text), text)
        for text in ("JGT3H is an OSF project, not a registration.",
                     "m9h6g — учётная запись пользователя.", "JGT3H — проект OSF."):
            self.assertFalse(q.unsafe(text), text)

    def test_osf_qualification_is_local(self):
        for quote in (
            "JGT3H is a registered OSF project.",
            "JGT3H is not a project but a registration.",
            "JGT3H is an OSF project, not a registration. JGT3H was registered.",
            "m9h6g is the user account for a registered protocol.",
            "m9h6g — аккаунт пользователя, протокол зарегистрирован.",
            "JGT3H — проект OSF, а не регистрация. Предрегистрация JGT3H подтверждена.",
        ):
            with self.subTest(quote=quote):
                self.assertTrue(q.unsafe(quote))
        for quote in (
            "The OSF identifier m9h6g identifies a user account. "
            "It provides no DAAT Crystal protocol registration.",
            "Идентификатор OSF m9h6g ведёт на учётную запись пользователя. "
            "Он не подтверждает регистрацию протокола DAAT Crystal.",
            "JGT3H is a public OSF project (not a registration), with 0 registrations attached.",
            "No claim here is clinically validated; nothing is medical advice.",
        ):
            with self.subTest(quote=quote):
                self.assertFalse(q.unsafe(quote))

    def test_surfaces_check_each_cell(self):
        row = r"| title \| subtitle | JGT3H is a registration | JGT3H is a project |"
        names = ("llms.txt", "views/claims.md", "views/ru/claims.md")
        with TemporaryDirectory(dir=ROOT) as directory:
            root = Path(directory)
            (root / "docs/data").mkdir(parents=True)
            (root / "docs/data/memory.json").write_text('{"facts": []}')
            (root / "docs/data/memory.jsonld").write_text('{"@graph": []}')
            for name in names:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"heading\n{row}\n")
            self.assertEqual(q.check(root), [
                f"{name}:2: cell 2: unsafe quotation" for name in names
            ])

    def test_refuted_cells_carry_the_correction(self):
        fact = dict(id="fixture", claim="JGT3H is a registration", status="refuted",
                    external="caveat", say_en="JGT3H is an OSF project.",
                    say_ru="JGT3H — проект OSF.")
        for ru, prefix, key in ((False, "Original claim refuted. Correction — ", "say_en"),
                                (True, "Исходное утверждение опровергнуто. Поправка — ", "say_ru")):
            row = claim_row(fact, "OSF", ru)
            cells = q.CELL_DIVIDER.split(row)
            for column in (2, 5):
                self.assertEqual(cells[column].strip(), prefix + fact[key])
            self.assertEqual(list(q.quotation_errors("views/ru/claims.md" if ru else "views/claims.md", row)), [])
            self.assertNotIn(fact["claim"], row)
            self.assertIn("| опровергнуто |" if ru else "| refuted |", row)
            bare = row.replace(prefix, "")  # the check reads the status word of either language
            self.assertIn("missing verdict", next(q.quotation_errors("views/ru/claims.md" if ru else "views/claims.md", bare)))

    def test_refuted_does_not_negate_the_correction(self):
        for ru, legacy in ((False, "Refuted: "), (True, "Опровергнуто: ")):
            path = "views/ru/claims.md" if ru else "views/claims.md"
            row = f"| topic | {legacy}A | refuted | no | {legacy}A |"
            self.assertIn("missing verdict", next(q.quotation_errors(path, row)))
            fact = dict(status="refuted", external="no", say_en="A", say_ru="A")
            text = build_public.export_say(fact, ru)
            self.assertNotIn(legacy, text)
            self.assertTrue(text.endswith("Поправка — A" if ru else "Correction — A"))

    def test_no_second_verdict_inside_the_correction(self):
        fact = dict(status="refuted", external="no", claim="old", source="reference",
                    say_ru="Опровергнуто: запись исправлена.", say_en="Contradicted: record corrected.")
        for ru, label in ((False, "Contradicted: "), (True, "Опровергнуто: ")):
            quote = build_public.export_say(fact, ru)
            self.assertNotIn(label, quote)
            self.assertIn(quote, claim_row(fact, "Example", ru))
        for text in ("Contradicted by the source: example", "A. Contradicted: B"):
            self.assertEqual(q.say_text(dict(fact, say_en=text)), text)
        self.assertEqual(q.say_text(dict(fact, status="open")), fact["say_en"])

    def test_inspira_preserves_evidence_with_verdict(self):
        import yaml
        doc = yaml.safe_load((ROOT / "brain/facts/inspira-x.yaml").read_text())
        fact = next(x for x in doc["facts"] if x["id"] == "inspira-x.k-2")
        for ru, source, review, counts in (
            (False, "own imprint", "reports no independent review", "3 supporting, 0 undermining"),
            (True, "собственное издание", "не проходила независимого рецензирования",
             "3 поддерживающих, 0 подрывающих"),
        ):
            exported = build_public.export_say(fact, ru)
            cells = q.CELL_DIVIDER.split(claim_row(fact, "Inspira-X", ru))
            for quote in (exported, cells[2].strip(), cells[5].strip()):
                self.assertTrue(quote.startswith(q.verdict(fact, ru)))
                for expected in (source, "10.66082/asrp-2026-001", review, "E1", counts):
                    self.assertIn(expected, quote)
                self.assertNotIn("clinically validated", quote)
                self.assertFalse(q.unsafe(quote))
        self.assertEqual(build_public.claim_text(fact), build_public.export_say(fact))

    def test_machine_guard_checks_say_fields_in_isolation(self):
        en = "Original claim refuted. Correction — JGT3H is an OSF project."
        fact = dict(id="fixture", claim=en, status="refuted", external="caveat",
                    say_en=en, say_ru="JGT3H — проект OSF.")
        with TemporaryDirectory(dir=ROOT) as directory:
            root = Path(directory)
            data = root / "docs/data"
            data.mkdir(parents=True)
            (data / "memory.json").write_text(json.dumps({"facts": [fact]}))
            graph = {"@graph": [{"@type": "Claim", "identifier": "fixture", "text": en}]}
            (data / "memory.jsonld").write_text(json.dumps(graph))
            for name in ("llms.txt", "views/claims.md", "views/ru/claims.md"):
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
            self.assertEqual(q.check(root), [
                "fixture.say_ru: missing standalone correction or verdict"
            ])

    def test_card_body_must_match(self):
        fact = {"id": "demo.bad", "status": "refuted", "external": "no",
                "claim": "Original claim refuted. Correction — missing data", "neuron": "demo"}
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for path, value in {
                    "docs/data/memory.json": json.dumps({"facts": [fact]}),
                    "docs/data/memory.jsonld": json.dumps({"@graph": [
                        {"@type": "Claim", "identifier": fact["id"], "text": fact["claim"]}]}),
                    "docs/facts/demo.md": "### `demo.bad`\n\nOriginal claim refuted. Correction — wrong body\n\n- **Status:** refuted",
                    "docs/facts/demo.ru.md": "### `demo.bad`\n\n"
                    "Исходное утверждение опровергнуто. Поправка — Русская формулировка отсутствует.\n\n"
                    "- **Статус:** опровергнуто",
                    "llms.txt": "", "views/claims.md": "", "views/ru/claims.md": ""}.items():
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_text(value)
            self.assertEqual(q.check(root), ["demo.bad: missing verdict in fact card"])
            ru_card = root / "docs/facts/demo.ru.md"
            ru_card.write_text(ru_card.read_text().replace("Исходное утверждение опровергнуто. Поправка — ", ""))
            self.assertEqual(q.check(root), [
                "demo.bad: missing verdict in fact card",
                "demo.bad: missing verdict or wording in Russian fact card",
            ])

    def test_qualified_cell(self):
        self.assertTrue(q.unsafe("JGT3H prereg"))
        row = "| a | unqualified | stated | no | unqualified | source |"
        self.assertTrue(list(q.quotation_errors("views/claims.md", row)))

    def test_published_fields(self):
        self.assertEqual(q.check(ROOT), [])
        facts = {x["id"]: x for x in json.loads((ROOT / "docs/data/memory.json").read_text())["facts"]}
        control = facts["hyperbolic-field.osf-jgt3h-live-2026-11-20"]
        for field, term in (("claim", "project"), ("say_en", "project"), ("say_ru", "проект")):
            self.assertIn(term, control[field].lower())
