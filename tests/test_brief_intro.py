"""The "In short" list of the newcomer and media briefs (tools/brief_intro.json) follows the facts it cites."""
import json
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

DOC = json.loads((ROOT / "tools/brief_intro.json").read_text(encoding="utf-8"))
MONTHS = {name: n for names in (
    "January February March April May June July August September October November December",
    "января февраля марта апреля мая июня июля августа сентября октября ноября декабря",
    "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec") for n, name in enumerate(names.split(), 1)}
WORDS = {word: str(n) for names in (
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty",
    "ноль один два три четыре пять шесть семь восемь девять десять одиннадцать двенадцать тринадцать четырнадцать пятнадцать шестнадцать "
    "семнадцать восемнадцать девятнадцать двадцать",
    "нуля одного двух трёх четырёх пяти шести семи восьми девяти десяти одиннадцати двенадцати тринадцати четырнадцати пятнадцати шестнадцати "
    "семнадцати восемнадцати девятнадцати двадцати",
    "нулю одному двум трём четырём", "нулём одним двумя тремя четырьмя пятью шестью семью восемью девятью десятью") for n, word in enumerate(names.split())}
WORDS |= {"одна": "1", "одно": "1", "одну": "1", "одной": "1", "две": "2"}
WORDS |= {word: str(n) for names in ("thirty forty fifty sixty seventy eighty ninety hundred", "тридцать сорок пятьдесят шестьдесят семьдесят восемьдесят девяносто сто",
                                     "тридцати сорока пятидесяти шестидесяти семидесяти восьмидесяти девяноста ста")
          for n, word in zip(range(30, 101, 10), names.split())}
# A clause that names one of these takes its numbers from the facts of that neuron, not from any fact of the row.
TOPICS = {r"patent|патент": "kazpatent", r"arcanum12th": "arcanum12th-education", r"asrp\.media": "asrp-media", r"asrp\.science": "asrp-science"}


def numbers(text):
    """Dates as YYYY-MM-DD, then every other number, digits or a number word; "ни один" (none of) is not a number."""
    text = re.sub(r"\bни (?:один|одна|одно|одной|одного)\b", "", text, flags=re.I)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"\b(\d\d)\.(\d\d)\.(\d{4})\b", r"\3-\2-\1", text)
    text = re.sub(r"\b(\d{1,2}) (%s)\.? (\d{4})" % "|".join(MONTHS), lambda m: f"{m[3]}-{MONTHS[m[2]]:02d}-{int(m[1]):02d}", text)
    text = re.sub(r"[A-Za-zА-Яа-яё]+", lambda m: WORDS.get(m[0].lower(), m[0]), text)
    return set(re.findall(r"(?<![\w-])\d{4}-\d\d-\d\d(?![\w-])", text)) | set(re.findall(r"(?<![\w.\-−])[+−-]?\d+(?:[.,]\d+)?(?![\w-])", text))


class Intro(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.facts = {f["id"]: f for p in (ROOT / "brain/facts").glob("*.yaml") for f in yaml.safe_load(p.read_text(encoding="utf-8"))["facts"]}

    def test_every_cited_fact_may_be_said_outside_and_is_not_open_or_refuted(self):
        for key, row in DOC["rows"].items():
            for fid in row["facts"]:
                with self.subTest(row=key, fact=fid):
                    self.assertIn(self.facts[fid]["external"], ("ok", "caveat"))
                    self.assertIn(self.facts[fid]["status"], ("proven", "stated"))

    def test_numbers_keep_the_sign_and_the_fraction(self):
        self.assertEqual(numbers("-424242 0.027 0.999"), {"-424242", "0.027", "0.999"})

    def test_number_words_count_as_numbers(self):
        self.assertEqual(numbers("Eight papers, twelve tests; Восемь работ, из трёх одна, ни один"), {"8", "12", "3", "1"})

    def test_numbers_and_dates_come_from_the_cited_facts(self):
        for key, row in DOC["rows"].items():
            cited = [self.facts[i] for i in row["facts"]]
            for lang, say in (("en", "say_en"), ("ru", "say_ru")):
                known = numbers(" ".join(f"{f[say]} {f['claim']} {f['as_of']}" for f in cited))
                known |= {day[:4] for day in known if re.fullmatch(r"\d{4}-\d\d-\d\d", day)}
                with self.subTest(row=key, lang=lang):
                    self.assertLessEqual(numbers(row[lang][1]), known)
                for clause in re.split(r"[.;:!?](?:\s|$)", row[lang][1]):
                    own = [f for f in cited if any(re.search(t, clause, re.I) and f["id"].startswith(n + ".") for t, n in TOPICS.items())]
                    if own:
                        known = numbers(" ".join(f"{f[say]} {f['claim']} {f['as_of']}" for f in own))
                        known |= {day[:4] for day in known if re.fullmatch(r"\d{4}-\d\d-\d\d", day)}
                        with self.subTest(row=key, lang=lang, clause=clause):
                            self.assertLessEqual(numbers(clause), known)

    def test_both_languages_print_the_same_facts_first_on_the_page(self):
        self.assertEqual(set(DOC["rows"]), {k for keys in DOC["briefs"].values() for k in keys})
        for role, keys in DOC["briefs"].items():
            pages = [(ROOT / d / f"{role}.md").read_text(encoding="utf-8") for d in ("views/briefs", "views/ru/briefs")]
            tops = [page[:page.index(end)] for page, end in zip(pages, ("## All records", "## Все записи"))]
            links = [re.findall(r"\[\d+\]\([./]+docs/facts/[^#)]+#([^)]+)\)", top) for top in tops]
            self.assertEqual(links[0], [i for k in keys for i in DOC["rows"][k]["facts"]])
            self.assertEqual(links[0], links[1])

    def test_speech_rules(self):
        rules = yaml.safe_load((ROOT / "rules/speech.yaml").read_text(encoding="utf-8"))
        for key, row in DOC["rows"].items():
            for lang in ("en", "ru"):
                for sentence in re.split(r"(?<=[.!?])\s+", row[lang][1]):
                    broken = [r["id"] for r in rules if re.search(r["pattern"], sentence, re.I)
                              and not (r.get("unless") and re.search(r["unless"], sentence, re.I))]
                    self.assertEqual(broken, [], (key, lang, sentence))


if __name__ == "__main__":
    unittest.main()
