#!/usr/bin/env python3
"""Build one graph of all ASRP activity (memory + study graphs + campaigns).

    python3 graph/build_activity_graph.py            # writes graph/asrp-activity_kumu.json and graph/asrp-activity.html
    python3 graph/build_activity_graph.py --check    # build, then exit 1 if any invariant fails

Standard library only. Inputs (all read-only):
  * this memory: brain/entities.yaml, brain/links/strong.yaml + weak.yaml, brain/facts/*.yaml, pages/
  * study graphs (Kumu blueprint JSON) in the sibling study repositories (STUDY_GRAPHS below) and any other
    sources/research-hub/studies/*/graph/*_kumu.json (this worktree first, then the main asrp.memory checkout)
  * campaigns: ASRP_Crowdfunding_Research/campaigns/*/README.md and owner/SUBMISSION-BOARD.ru.md
A rerun picks up new neurons, links, facts, pages, study-graph nodes and campaign folders automatically.
Set ASRP_PROJECTS to the folder that holds the repositories if auto-detection fails.
"""
import hashlib
import json
import os
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent  # memory checkout or worktree


def find_projects():
    env = os.environ.get("ASRP_PROJECTS")
    if env:
        return Path(env)
    for p in [ROOT] + list(ROOT.parents):
        if (p / "asrp.memory").is_dir() and (p / "ASRP_Crowdfunding_Research").is_dir():
            return p
    return ROOT.parent


PROJECTS = find_projects()
CROWD = PROJECTS / "ASRP_Crowdfunding_Research"
MEMORY_SOURCE_ROOTS = [ROOT / "sources", PROJECTS / "asrp.memory" / "sources"]

# --------------------------------------------------------------------------------------------- config
TOPICS = {  # key: (EN, RU, colour)
    "uap": ("UAP", "НЛО / UAP", "#EF4444"),
    "dreams": ("Dreams", "Сновидения", "#8B5CF6"),
    "crystals-field": ("Crystals and field", "Кристаллы и поле", "#06B6D4"),
    "forecasting": ("Forecasting", "Прогнозирование", "#F59E0B"),
    "breathing": ("Breathing", "Дыхание", "#10B981"),
    "art": ("Art", "Искусство", "#EC4899"),
    "business": ("Business", "Бизнес", "#84CC16"),
    "school-media": ("School and media", "Школа и медиа", "#3B82F6"),
    "other": ("Other", "Другое", "#94A3B8"),
}
LAYERS = {  # key: (EN, RU, cytoscape shape)
    "memory": ("Memory neuron", "Нейрон памяти", "ellipse"),
    "study": ("Study", "Исследование", "hexagon"),
    "source": ("Source / paper", "Источник / статья", "rectangle"),
    "claim": ("Claim", "Утверждение", "diamond"),
    "campaign": ("Campaign", "Кампания", "star"),
    "media": ("Media", "Медиа", "round-triangle"),
    "school": ("School", "Школа", "round-tag"),
    "device": ("Device", "Устройство", "octagon"),
    "person-role": ("Person / role", "Человек / роль", "round-rectangle"),
}

LAYER_PLURAL = {"memory": "Memory neurons", "study": "Study parts", "source": "Sources and papers", "claim": "Claims",
                "campaign": "Campaigns", "media": "Media", "school": "School", "device": "Devices", "person-role": "People and roles"}

# Study graphs in the study repositories: (key, repo, files, root id, default topic, EN short label)
STUDY_GRAPHS = [
    ("daat", "ASRP_Hyperbolic_Field_DAAT_Crystal_Study", ["hyperbolic-daat-crystal_kumu.json"], "hyperbolic-daat-crystal", "crystals-field", "DAAT crystal study"),
    ("dreams", "Banchenko_Dream_Research_Study", ["banchenko-dream-research_kumu.json"], "banchenko-dream-research", "dreams", "Dream research study"),
    ("yeast", "ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study", ["hyperbolic-saccharomyces_kumu.json"], "hyperbolic-saccharomyces", "crystals-field", "Yeast study"),
    ("gfs", "Global_Forecasting_System_Study", ["global-forecasting-system-study_kumu.json"], "global-forecasting-system", "forecasting", "Forecasting study"),
    ("inspira", "Inspira-X_Study", ["inspira-x_kumu.json"], "inspira-x", "breathing", "Inspira-X study"),
    ("uap", "ASRP_UAP_Reverse_Engineering_Study", ["uap_kumu.json", "uap_references_kumu.json"], "pj-uap", "uap", "UAP study"),
]
# Graphs found only in asrp.memory/sources/research-hub/studies/<folder>/graph/: default topic per folder
MEMORY_STUDY_TOPICS = {"asrp-drift": "other", "hyperbolic-platform": "crystals-field",
                       "uap-reverse-engineering": "uap", "banchenko-dream-research": "dreams",
                       "global-forecasting-system": "forecasting"}

# Study-graph ids known to be the same thing as a memory neuron or campaign (beyond memory_id / same id / name).
ID_ALIASES = {
    "p-db": "denis-banchenko", "p-mk": "mykhailo-kapustin", "p-sav": "ivan-savelev", "p-vo": "valeria-ovseannicova",
    "p-kz": "kyryl-zmiienko", "p-lsh": "lev-shishkin", "p-tb": "tatyana-burilova", "p-omy": "olena-mutsalkhanova-yushchenko",
    "p-ib": "ilya-blokhin", "p-gromyko": "aleksandr-gromyko", "p-kryliuk": "andrii-kryliuk", "p-sepehri": "alireza-sepehri",
    "p-grivtsova": "irina-grivtsova", "p-bilovodenko": "vlada-bilovodenko", "p-aovs": "alexander-ovsyannikov",
    "p-nolan": "garry-nolan", "p-nolan-g": "garry-nolan", "p-lazar": "bob-lazar", "p-chernobrov": "vadim-chernobrov",
    "p-cardillo": "robert-cardillo", "p-banchenko-d": "denis-banchenko",
    "proj-gfs": "gfs", "proj-arcanum-bot": "arcanum12th-bot", "proj-arcanum-edu": "arcanum12th-education",
    "proj-arcanum-education": "arcanum12th-education", "proj-gms": "gms", "proj-asrp-exchange": "asrp-exchange",
    "proj-kapusta-money": "kapusta-money", "pj-uap": "uap-reverse-engineering", "pj-plasma": "hyperbolic-blood-plasma",
    "prod-daat-crystal": "daat-crystal", "proj-asrp-fashion": "asrp-fashion", "proj-agricultural": "hyperbolic-agricultural",
    "proj-blood-plasma": "hyperbolic-blood-plasma", "proj-saccharomyces": "hyperbolic-saccharomyces",
    "proj-daat-crystal-study": "hyperbolic-daat-crystal", "proj-emitter": "hyperbolic-emitter-generator",
    "proj-plants": "hyperbolic-plants", "proj-fish-caviar": "hyperbolic-fish-caviar", "le-asrp": "asrp",
    "fbhfs": "fbhfs-patent", "pat-fbhfs": "fbhfs-patent",
    # campaigns in study graphs -> campaign folders
    "campaign-yeast-result-that-flipped": "campaign-yeast-replication-study",
    "campaign-daat-crystals-kickstarter": "campaign-crystals",
    "campaign-gfs-sealed-log": "campaign-gfs", "inspira-x-crowdfunding": "campaign-inspira-x",
}

# Campaign folders: EN label and the memory / study ids each campaign draws on.
CAMPAIGNS = {
    "asrp-art": ("ASRP.art", ["asrp-art"]),
    "asrp-media": ("ASRP.media", ["asrp-media"]),
    "asrp-science": ("ASRP.science journal", ["asrp-science"]),
    "chocolate-honey": ("ASRP chocolate and honey", ["channel19-chocolate-study"]),
    "courses": ("Courses: bench cards", ["arcanum12th-education"]),
    "crystals": ("DAAT crystal series", ["hyperbolic-daat-crystal", "daat-crystal"]),
    "dream-shared-week": ("The Shared Week", ["banchenko-dream-research", "mnemonic-dream-synchronization"]),
    "dream-twins-bot": ("Same Night (dream diary bot)", ["banchenko-dream-research", "kapustin-dream-match-search"]),
    "gfs": ("GFS: Sealed Log", ["gfs", "global-forecasting-system"]),
    "inspira-x": ("Inspira-X breathing trainer", ["inspira-x", "inspira-x-crowdfunding"]),
    "lucid-dreams": ("Thirty Mornings (lucid dreams)", ["banchenko-dream-research", "banchenko-algorithm"]),
    "math-study-cards": ("Hypercomplex numbers study cards", ["hypercomplex-hyperbolic-math"]),
    "open-source-tools": ("ASRP open-source tools (NLnet grant)", ["study-toolchain"]),
    "sound-art-album": ("Sound album from the ASRP audio library", ["asrp-art"]),
    "tarot": ("Tarot: Look First", ["arcanum12th-education"]),
    "tech-anthology": ("ASRP technical anthology", ["asrp-tech"]),
    "uap-archive-book": ("UAP archive book", ["uap-reverse-engineering"]),
    "yeast-replication-study": ("Yeast: The Result That Flipped", ["hyperbolic-saccharomyces"]),
}
CAMPAIGN_TOPIC = {"asrp-art": "art", "sound-art-album": "art", "asrp-media": "school-media", "asrp-science": "school-media",
                  "courses": "school-media", "tarot": "school-media", "tech-anthology": "school-media",
                  "math-study-cards": "crystals-field", "open-source-tools": "other", "chocolate-honey": "dreams",
                  "crystals": "crystals-field", "yeast-replication-study": "crystals-field", "gfs": "forecasting",
                  "inspira-x": "breathing", "uap-archive-book": "uap", "lucid-dreams": "dreams",
                  "dream-shared-week": "dreams", "dream-twins-bot": "dreams"}
# Board sentences that name campaigns outside the summary table (owner/SUBMISSION-BOARD.ru.md)
BOARD_MENTIONS = {"asrp-art": "ASRP.art", "gfs": "GFS", "math-study-cards": "математические карты",
                  "asrp-science": "ASRP.science", "asrp-media": "ASRP.media", "inspira-x": "Inspira-X",
                  "chocolate-honey": "шоколад", "tech-anthology": "технический сборник", "courses": "bench cards"}

# Personal data: study-graph or memory ids of private individuals -> replaced by a role node.
# Keys are hid(original id) (sha256, 16 hex) because the original ids spell names; names are never stored here or
# written to the output: they are read at run time from the withheld node and scrubbed from the same graph's texts,
# ids, urls and paths.
WITHHELD = {
    # UAP study, ECP perception sessions: session participants
    "88aef0b4c40beaae": ("role-ecp-session-participant", "ECP session participant (name withheld)", "Участник сессии ECP (имя скрыто)"),
    "f14bed31b47b182c": ("role-ecp-session-participant", "ECP session participant (name withheld)", "Участник сессии ECP (имя скрыто)"),
    "9daf45a1cf3a382e": ("role-ecp-session-participant", "ECP session participant (name withheld)", "Участник сессии ECP (имя скрыто)"),
    # UAP study, Chernobrov archive: test subject of a 2001 trial
    "0ceaa2c2d6c4b209": ("role-lovondatr-test-subject", "Test subject of the 2001 Lovondatr-7 trial (name withheld)", "Испытуемый опыта Lovondatr-7, 2001 (имя скрыто)"),
    # UAP study, press cases of missing or dead specialists who are private employees
    "1cec47a6cc1ffb17": ("role-reported-case-1", "Reported case: aerospace materials engineer (name withheld)", "Случай из прессы: инженер (имя скрыто)"),
    "c41e257694218c42": ("role-reported-case-2", "Reported case: defence-plant contractor (name withheld)", "Случай из прессы: подрядчик (имя скрыто)"),
    "0e4b1e79ce0b6ace": ("role-reported-case-3", "Reported case: national-laboratory employee (name withheld)", "Случай из прессы: сотрудник лаборатории (имя скрыто)"),
    "3ba29d1cc01ab8e4": ("role-reported-case-4", "Reported case: retired national-laboratory employee (name withheld)", "Случай из прессы: бывший сотрудник лаборатории (имя скрыто)"),
    "948467b9575fcdc5": ("role-reported-case-5", "Reported case: university astrophysicist (name withheld)", "Случай из прессы: астрофизик (имя скрыто)"),
    "a916e2e08841dac7": ("role-reported-case-6", "Reported case: company employee (name withheld)", "Случай из прессы: сотрудник компании (имя скрыто)"),
    "11090efe927e99fa": ("role-reported-case-7", "Reported case: space-agency specialist (name withheld)", "Случай из прессы: специалист (имя скрыто)"),
    "0c6ad04143aa377c": ("role-reported-case-8", "Reported case: space-agency specialist (name withheld)", "Случай из прессы: специалист (имя скрыто)"),
    "0c71f45d2a284434": ("role-navy-engineer", "Navy-site engineer contacted by ASRP (name withheld)", "Инженер ВМС, контакт ASRP (имя скрыто)"),
    # memory: private contact named by first name
    "af35dbd4c294888e": ("role-cortical-labs-contact", "Cortical Labs contact (role)", "Контакт в Cortical Labs (роль)"),
}

FIRST_NAME_SCRUB = {"88aef0b4c40beaae", "f14bed31b47b182c", "9daf45a1cf3a382e", "0ceaa2c2d6c4b209"}  # also scrub first names
# Memory neurons whose name carries a private individual's surname: label shown instead
LABEL_OVERRIDE = {"nswc-ihd-outreach": ("NSWC IHD — LinkedIn engagement with an engineer (name withheld)",
                                        "NSWC IHD — контакт в LinkedIn с инженером (имя скрыто)")}

# Memory ids whose layer / topic the rules below would get wrong
DEVICE_IDS = {"hyperbolic-emitter-generator", "qtdsa", "spr-sensing-platform"}
TOPIC_OVERRIDE = {
    "asrp": "other", "arcanum12th-bot": "forecasting", "gms": "dreams", "asrp-drift": "other",
    "kapusta-money": "business", "asrp-exchange": "business", "quantum-resistant-ledger": "business",
    "banchenko-market": "forecasting", "temporal-desynchronization": "uap", "three-dimensional-time": "uap",
    "channel19-chocolate-study": "dreams", "denis-banchenko": "other", "mykhailo-kapustin": "other",
    "valeria-ovseannicova": "crystals-field", "channel-17": "crystals-field", "channel-19-21-taxonomy": "crystals-field",
    "spr-sensing-platform": "other", "mental-object": "other", "neurointerface": "other",
}
# Memory works whose id prefix names their parent project (used only to give orphans a home; edge origin "derived")
PREFIX_PARENTS = {"asrp-media-": "asrp-media", "asrpart-": "asrp-art"}
KEYWORDS = [  # order matters: first hit wins
    ("uap", r"\buap\b|ufo|нло|lazar|chernobrov|nolan|dubna|element.115|\becp\b|percipient|arecibo|aaro|cardillo|\bions\b|qtdsa|darpa"),
    ("breathing", r"inspira|breath|дыхан"),
    ("forecasting", r"\bgfs\b|forecast|прогноз|allosta|sealed.log|kapusta"),
    ("dreams", r"dream|lucid|сновид|снов|\bсны\b|channel19|chocolate"),
    ("crystals-field", r"hyperbolic|daat|crystal|кристал|emitter|fbhfs|h-field|hfas|plasma|yeast|saccharomyces|caviar|plants|agricult|гиперб"),
    ("art", r"asrp\.art|asrp-art|\bart\b|dance|fashion|axionetic|album|painting|искусств"),
    ("business", r"\bllc\b|legal|copyright|trademark|patent|grant|invest|commerce|shop|exchange|deck|affiliate|accelerator|funding|money|ip-record|bin\b|entity"),
    ("school-media", r"school|course|курс|arcanum|education|media|journal|science|tarot|таро|press|interview|podcast|youtube|telegram|channel|школ"),
]
DIRECTION_TOPIC = {"consciousness-dreams": "dreams", "hyperbolic-field": "crystals-field", "business-ip": "business",
                   "commerce": "business", "school-media-journal": "school-media", "education": "school-media",
                   "media": "school-media"}
VERDICTS = ("matches", "overstated", "misreported", "unsupported")

# ------------------------------------------------------------------------------------- tiny YAML reader
def _scalar(s):
    s = s.strip()
    if s == "" or s in ("null", "~"):
        return None
    if s[0] == "'" and s.endswith("'") and len(s) >= 2:
        return s[1:-1].replace("''", "'")
    if s[0] == '"' and s.endswith('"') and len(s) >= 2:
        try:
            return json.loads(s)
        except ValueError:
            return s[1:-1]
    if s[0] == "[" and s.endswith("]"):
        return [_scalar(x) for x in _split_flow(s[1:-1])]
    if s[0] == "{" and s.endswith("}"):
        out = {}
        for part in _split_flow(s[1:-1]):
            k, _, v = part.partition(":")
            out[_scalar(k)] = _scalar(v)
        return out
    if s in ("true", "false"):
        return s == "true"
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    if re.fullmatch(r"-?\d+\.\d+", s):
        return float(s)
    return s


def _split_flow(s):
    parts, buf, depth, q = [], "", 0, None
    for ch in s:
        if q:
            buf += ch
            if ch == q:
                q = None
            continue
        if ch in "'\"":
            q = ch
        elif ch in "[{":
            depth += 1
        elif ch in "]}":
            depth -= 1
        elif ch == "," and depth == 0:
            parts.append(buf)
            buf = ""
            continue
        buf += ch
    if buf.strip():
        parts.append(buf)
    return [p.strip() for p in parts]


def load_yaml_subset(text):
    """Reads the block YAML used in brain/ (lists of mappings, nested lists/maps, quoted and multi-line scalars)."""
    lines = []
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        lines.append((len(raw) - len(raw.lstrip(" ")), raw.strip()))
    pos = 0

    def cont_scalar(first, indent):
        nonlocal pos
        val = first
        quoted = first[:1] in ("'", '"')
        def unterminated(v):
            if not quoted:
                return False
            q = v[0]
            body = v[1:]
            if q == "'":
                body = body.replace("''", "")
            else:
                body = body.replace('\\"', "")
            return not body.endswith(q)
        while pos < len(lines) and lines[pos][0] > indent and (unterminated(val) or not quoted):
            ind, t = lines[pos]
            if not quoted and (t.startswith("- ") or re.match(r"^[\w.-]+:(\s|$)", t)):
                break
            val += " " + t
            pos += 1
        return _scalar(val)

    def parse_block(indent):
        nonlocal pos
        if pos >= len(lines):
            return None
        if lines[pos][1].startswith("- ") or lines[pos][1] == "-":
            return parse_seq(lines[pos][0])
        return parse_map(lines[pos][0])

    def parse_seq(indent):
        nonlocal pos
        out = []
        while pos < len(lines) and lines[pos][0] == indent and (lines[pos][1].startswith("- ") or lines[pos][1] == "-"):
            ind, t = lines[pos]
            rest = t[2:].strip() if t != "-" else ""
            if re.match(r"^[\w.-]+:(\s|$)", rest) and not rest.startswith(("'", '"')):
                # mapping item: rewrite the line as a key line at indent+2
                lines[pos] = (indent + 2, rest)
                out.append(parse_map(indent + 2))
            elif rest == "":
                pos += 1
                out.append(parse_block(indent + 1))
            else:
                pos += 1
                out.append(cont_scalar(rest, indent))
        return out

    def parse_map(indent):
        nonlocal pos
        out = {}
        while pos < len(lines) and lines[pos][0] == indent and not lines[pos][1].startswith("- "):
            ind, t = lines[pos]
            m = re.match(r"^([^:]+?):(\s+(.*))?$", t)
            if not m:
                pos += 1
                continue
            key, val = m.group(1).strip().strip("'\""), (m.group(3) or "").strip()
            pos += 1
            if val == "":
                if pos < len(lines) and (lines[pos][0] > indent or (lines[pos][0] == indent and lines[pos][1].startswith("- "))):
                    out[key] = parse_block(lines[pos][0])
                else:
                    out[key] = None
            else:
                out[key] = cont_scalar(val, indent)
        return out

    return parse_block(0)


def load_yaml(path):
    return load_yaml_subset(path.read_text(encoding="utf-8")) if path.exists() else None

# --------------------------------------------------------------------------------------------- helpers
def hid(x):
    return hashlib.sha256(str(x).encode("utf-8")).hexdigest()[:16]


def norm(s):
    if not s:
        return ""
    s = unicodedata.normalize("NFKC", str(s)).lower()
    s = re.sub(r"\([^)]*\)", " ", s)
    s = s.replace("_", " ").replace("ё", "е")
    s = re.sub(r"[^\w]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def rel(p):
    p = Path(p)
    for base, prefix in ((ROOT, ""), (PROJECTS, "")):
        try:
            return prefix + str(p.relative_to(base))
        except ValueError:
            pass
    return str(p)


def norm_verdict(v, status=None):
    s = (str(v) if v else "").lower()
    for k in VERDICTS:
        if s.startswith(k):
            return k
    if s.startswith("not supported") or (status and str(status).lower() in ("not supported", "refuted")):
        return "unsupported"
    if s:
        return "unchecked"
    return None


def topic_by_keywords(text):
    t = (text or "").lower()
    for key, rx in KEYWORDS:
        if re.search(rx, t):
            return key
    return None


class Graph:
    def __init__(self):
        self.nodes = {}
        self.edges = []
        self.edge_keys = set()
        self.input_dangling = Counter()

    def add_node(self, nid, **attrs):
        if nid in self.nodes:
            n = self.nodes[nid]
            for k, v in attrs.items():
                if k == "studies":
                    for s in v:
                        if s not in n["studies"]:
                            n["studies"].append(s)
                elif v not in (None, "", []) and n.get(k) in (None, "", []):
                    n[k] = v
            return n
        n = {"id": nid, "studies": []}
        n.update({k: v for k, v in attrs.items() if k != "studies"})
        n["studies"] = list(attrs.get("studies") or [])
        self.nodes[nid] = n
        return n

    def add_edge(self, a, b, typ, origin, **attrs):
        if a == b:
            return
        key = (a, b, typ)
        if key in self.edge_keys:
            return
        self.edge_keys.add(key)
        e = {"from": a, "to": b, "type": typ, "direction": "directed", "origin": origin}
        e.update({k: v for k, v in attrs.items() if v not in (None, "")})
        self.edges.append(e)

# ------------------------------------------------------------------------------------------ 1. memory
def memory_layer(e, study_root_ids):
    kind, eid, name = e.get("kind"), e["id"], (e.get("name") or "")
    if eid in DEVICE_IDS:
        return "device"
    if kind == "person":
        return "person-role"
    if kind == "study" or eid in study_root_ids or (kind == "project" and re.search(r"study", name, re.I)):
        return "study"
    if kind == "channel":
        return "school" if e.get("direction") == "education" else "media"
    if kind == "work":
        if eid.startswith("asrp-media") or re.search(r"interview|podcast|video|интервью|эфир", name, re.I) or e.get("direction") == "media":
            return "media"
        if e.get("direction") == "education" or re.search(r"course|курс|урок|школ", name, re.I):
            return "school"
        return "source"
    if e.get("direction") == "education" and kind in ("project", "method", "era"):
        return "school"
    return "memory"


def fact_items(text):
    """(id, status) per item of the top-level `facts:` list, by indentation (robust to block scalars)."""
    lines = text.splitlines()
    try:
        start = next(i for i, l in enumerate(lines) if re.match(r"^facts:\s*$", l))
    except StopIteration:
        return []
    items, indent = [], None
    for l in lines[start + 1:]:
        if not l.strip() or l.lstrip().startswith("#"):
            continue
        ind = len(l) - len(l.lstrip(" "))
        if indent is None:
            if not l.lstrip().startswith("-"):
                break
            indent = ind
        if ind < indent or (ind == 0 and not l.startswith("-")):
            break
        body = None
        if ind == indent and l.lstrip().startswith("- "):
            items.append([None, None])
            body = l.lstrip()[2:]
        elif ind == indent + 2 and items:
            body = l.strip()
        if body and items:
            m = re.match(r"^(id|status):\s*(.+)$", body)
            if m:
                v = m.group(2).strip().strip("'\"")
                items[-1][0 if m.group(1) == "id" else 1] = items[-1][0 if m.group(1) == "id" else 1] or v
    return [tuple(x) for x in items]


def load_memory(g, study_root_ids):
    ents = load_yaml(ROOT / "brain/entities.yaml") or []
    facts_dir = ROOT / "brain/facts"
    fact_counts, fact_status, fact_ids = Counter(), defaultdict(Counter), {}
    for f in sorted(facts_dir.glob("*.yaml")):
        text = f.read_text(encoding="utf-8")
        m = re.search(r"^entity:\s*(\S+)", text, re.M)
        ent = m.group(1).strip("'\"") if m else f.stem
        items = fact_items(text)
        fact_counts[ent] += len(items)
        for fid, st in items:
            if st:
                fact_status[ent][st] += 1
            if fid:
                fact_ids[fid] = ent
    pages = {}
    for p in (ROOT / "pages").rglob("*.md"):
        m = re.search(r"^id:\s*(\S+)", p.read_text(encoding="utf-8")[:600], re.M)
        if m:
            pages[m.group(1).strip("'\"")] = rel(p)
    for e in ents:
        eid = e["id"]
        desc = e.get("desc") or e.get("note") or ""
        g.add_node(eid, label=e.get("name") or eid, labelRu=e.get("name_ru") or e.get("name") or eid,
                   type=e.get("kind"), kind=e.get("kind"), layer=memory_layer(e, study_root_ids),
                   description=desc if isinstance(desc, str) else "", status=e.get("status"),
                   since=str(e["since"]) if e.get("since") is not None else None,
                   direction=e.get("direction"), aliases=e.get("aliases") or [],
                   facts=fact_counts.get(eid, 0), factStatus=dict(fact_status.get(eid, {})),
                   page=pages.get(eid) or e.get("home"),
                   source=pages.get(eid) or e.get("home") or "brain/entities.yaml",
                   factsFile=f"brain/facts/{eid}.yaml" if fact_counts.get(eid) else None,
                   memory_id=eid, origin="memory")
    known = {e["id"] for e in ents}

    def resolve(x):
        if x in known:
            return x
        if x in fact_ids:
            return fact_ids[x]
        if "." in x and x.split(".")[0] in known:
            return x.split(".")[0]
        return None

    for name, origin in (("strong", "memory-strong"), ("weak", "memory-weak")):
        for l in load_yaml(ROOT / "brain/links" / f"{name}.yaml") or []:
            a, b = resolve(str(l.get("from"))), resolve(str(l.get("to")))
            if not a or not b:
                g.input_dangling[f"memory {name}"] += 1
                continue
            ev = l.get("evidence")
            g.add_edge(a, b, l.get("type") or l.get("kind") or "related", origin,
                       status=l.get("status"), weight=l.get("weight"), note=l.get("note") or l.get("why"),
                       source=l.get("source") or (ev[0] if isinstance(ev, list) and ev else None))
    return ents, fact_counts, pages

# ----------------------------------------------------------------------------------- 2. study graphs
def study_graph_files():
    out, seen = [], set()
    for key, repo, files, root, topic, short in STUDY_GRAPHS:
        for fn in files:
            p = PROJECTS / repo / "graph" / fn
            if p.exists():
                out.append((key, p, root, topic, short))
                seen.add(fn)
    for base in MEMORY_SOURCE_ROOTS:
        for p in sorted(base.glob("research-hub/studies/*/graph/*_kumu.json")):
            if p.name in seen:
                continue
            seen.add(p.name)
            folder = p.parent.parent.name
            out.append(("mem-" + folder, p, folder, MEMORY_STUDY_TOPICS.get(folder, "other"),
                        folder.replace("-", " ").capitalize() + " study"))
    return out


def study_layer(t, nid, label, root):
    t = (t or "").lower()
    if t.startswith("person") or t == "role":
        return "person-role"
    if t == "campaign":
        return "campaign"
    if t in ("fact", "claim", "hypothesis"):
        return "claim"
    if t in ("source", "publication", "dataset", "theory-anchor"):
        return "source"
    if t == "device":
        return "device"
    if t == "project" and (nid == root or re.search(r"study", label or "", re.I)):
        return "study"
    if t == "cluster":
        return "study"
    return "memory"


def scrub(text, names):
    if not text or not names:
        return text
    for rx in names:
        text = re.sub(rx, "[name withheld]", text, flags=re.I)
    return re.sub(r"(\[name withheld\]\s*)+", "[name withheld] ", text).strip()


NB = r"(?<![^\W\d_])"  # not preceded by a letter (so 'first_last.md' paths match too)


def _stem(tok):
    return tok[:-2] if len(tok) >= 7 else tok


def withheld_id_tokens(el, public_names=frozenset()):
    """Lower-case name tokens of a withheld node, used to rename ids that spell the name (e.g. 'ev-<surname>-...')."""
    base = re.sub(r"\(.*?\)", "", el.get("label") or "")
    if norm(base) in public_names:
        return set()
    toks = [t.lower() for t in re.split(r"[\s,.'-]+", base) if len(t) > 3]
    if len(toks) < 2:
        return set()
    out = {(toks[-1], False)}
    if hid(el["id"]) in FIRST_NAME_SCRUB:
        out.add((toks[0], True))
    return out


def id_spells_name(oid, tokens):
    parts = oid.lower().split("-")[1:]
    # short parts ('tat', 'ek') count only against first names; longer parts against any name token
    return any(len(p) >= 2 and ((first and len(p) <= 4 and t.startswith(p)) or (len(p) > 4 and p.startswith(t[:5])))
               for p in parts for t, first in tokens)


def withheld_names(el, public_names=frozenset()):
    """Regexes for the name of a withheld node, built at run time from the node itself (names are never stored).
    Full name and surname with case endings (Russian forms too); first names only for FIRST_NAME_SCRUB ids."""
    out = set()
    base = norm(re.sub(r"\(.*?\)", "", el.get("label") or ""))
    if base in public_names:
        # same name as a public figure in the graph: scrub only where the private qualifier follows the surname
        qual = re.findall(r"\(([^)]+)\)", el.get("label") or "")
        toks = [t for t in base.split() if len(t) > 3]
        if qual and toks:
            out.add(NB + re.escape(_stem(toks[-1])) + r"\w*(?=[^.;·]{0,60}" + re.escape(qual[0].strip()) + ")")
        return sorted(out, key=len, reverse=True)
    for lab in (el.get("label"), el.get("labelRu")):
        if not lab:
            continue
        for part in re.split(r"[()]", lab):
            toks = [t for t in re.split(r"[\s,.]+", part.strip()) if len(t) > 3 and t[0].isupper()]
            if len(toks) < 2:
                continue
            out.add(NB + r"[\s_]+".join(re.escape(_stem(t)) + r"\w*" for t in toks))
            out.add(NB + re.escape(_stem(toks[-1])) + r"\w*")
            if hid(el["id"]) in FIRST_NAME_SCRUB:
                out.add(NB + re.escape(_stem(toks[0])) + r"\w*")
    return sorted(out, key=len, reverse=True)


def load_study_graphs(g, name_index, mem_ids, report):
    mapped = Counter()
    withheld_report = []
    local_by_key, root_by_key = defaultdict(dict), {}
    renamed = [0]
    for key, path, root, topic, short in study_graph_files():
        data = json.loads(path.read_text(encoding="utf-8"))
        els, cons = data.get("elements", []), data.get("connections", [])
        patches = data.get("patches") or {}
        names, id_tokens = [], set()
        public = frozenset(norm(re.sub(r"\(.*?\)", "", e.get("label") or "")) for e in els
                           if str(e.get("type", "")).startswith("person") and hid(e["id"]) not in WITHHELD)
        for el in els:
            if hid(el["id"]) in WITHHELD:
                names += withheld_names(el, public)
                id_tokens |= withheld_id_tokens(el, public)
                withheld_report.append(f"{rel(path)} :: node hid {hid(el['id'])}")
        # also scrub the names of withheld nodes from the base graph of a layer file
        if data.get("base"):
            base = path.parent / data["base"]
            if base.exists():
                bels = json.loads(base.read_text(encoding="utf-8")).get("elements", [])
                bpublic = frozenset(norm(re.sub(r"\(.*?\)", "", e.get("label") or "")) for e in bels
                                    if str(e.get("type", "")).startswith("person") and hid(e["id"]) not in WITHHELD)
                for el in bels:
                    if hid(el["id"]) in WITHHELD:
                        names += withheld_names(el, bpublic)
                        id_tokens |= withheld_id_tokens(el, bpublic)
        local = local_by_key[key]  # graph id -> output id, shared by the files of one study (base + layers)
        root_out = root_by_key.get(key)
        for el in els:
            oid = el["id"]
            el = dict(el)
            if oid in patches:
                el.update(patches[oid])
            if hid(oid) in WITHHELD:
                rid, en, ru = WITHHELD[hid(oid)]
                local[oid] = rid
                g.add_node(rid, label=en, labelRu=ru, type="role", layer="person-role", topic=topic,
                           description="Private individual; name withheld in this graph (personal-data rule).",
                           descriptionRu="Частное лицо; имя в этом графе скрыто (правило о персональных данных).",
                           source=rel(path), studies=[key], origin="study:" + key, hub=None)
                continue
            target = None
            for cand in (el.get("memory_id"), ID_ALIASES.get(oid), oid):
                if cand and (cand in mem_ids or cand in g.nodes and g.nodes[cand].get("origin") == "campaign"):
                    target = cand
                    break
            if not target:
                hits = set()
                for lab in (el.get("label"), el.get("labelRu")):
                    hits |= name_index.get(norm(lab), set())
                if len(hits) == 1:
                    target = hits.pop()
                    mapped["by name"] += 1
            else:
                mapped["by id"] += 1
            layer = study_layer(el.get("type"), oid, el.get("label"), root)
            if target:
                nid = target
            else:
                nid = oid
                if id_tokens and id_spells_name(oid, id_tokens):
                    nid = oid.split("-")[0] + "-withheld-" + hid(oid)[:8]  # the id itself spells a withheld name
                    renamed[0] += 1
                ex = g.nodes.get(nid)
                if ex is not None and (ex.get("origin") == "memory" or ex.get("layer") != layer):
                    nid = f"{key}:{oid}"  # same id, different thing -> namespace it
            local[oid] = nid
            verdict = norm_verdict(el.get("verdict"), el.get("status") if layer == "claim" else None)
            if layer == "claim" and not verdict and el.get("status"):
                st = str(el.get("status")).lower()
                verdict = {"proven": "matches", "refuted": "unsupported", "not supported": "unsupported"}.get(st, "unchecked")
            srcs = [rel(path)] + [scrub(str(el[k]), names) for k in ("source", "stated_in", "local_copy") if el.get(k)]
            url = el.get("url")
            if url and names and scrub(url, names) != url:
                url = "[url withheld: names a private individual; see the study graph]"
            g.add_node(nid, label=scrub(el.get("label"), names), labelRu=scrub(el.get("labelRu") or el.get("label"), names),
                       type=el.get("type"), layer=layer, description=scrub(el.get("description"), names),
                       descriptionRu=scrub(el.get("descriptionRu"), names), status=el.get("status"),
                       verdict=verdict, verdictText=el.get("verdict"), url=url, doi=el.get("doi"),
                       date=el.get("date"), source=" · ".join(srcs), studies=[key], origin="study:" + key,
                       studyHub=None)
            if oid == root or (target and target == root):
                root_out = nid
        if root_out is None and root in g.nodes:
            root_out = root
        if root_out is None:
            # graph without its own root element: attach the projects to the memory study neuron if there is one
            root_out = root if root in mem_ids else None
            if root_out:
                for el in els:
                    if el.get("type") == "project":
                        g.add_edge(root_out, local[el["id"]], "contains", "derived")
        root_by_key[key] = root_out
        if root_out:
            g.nodes[root_out]["layer"] = "study"
            g.nodes[root_out]["studyRoot"] = key
            g.nodes[root_out].setdefault("studyLabel", short)
        for el in els:
            n = g.nodes[local[el["id"]]]
            if not n.get("studyHub") and n.get("origin", "").startswith("study:"):
                n["studyHub"] = root_out
            n.setdefault("studyTopic", topic)
            if not n.get("topic") and n.get("origin", "").startswith("study:"):
                n["studyTopic"] = n.get("studyTopic") or topic
        for c in cons:
            a, b = local.get(c["from"]), local.get(c["to"])
            if a is None and c["from"] in g.nodes:
                a = c["from"]
            if b is None and c["to"] in g.nodes:
                b = c["to"]
            if a is None or b is None:
                g.input_dangling[f"study {key}"] += 1
                continue
            g.add_edge(a, b, c.get("type") or "related", "study:" + key,
                       verdict=norm_verdict(c.get("verdict")), verdictText=c.get("verdict"),
                       note=scrub(c.get("note") or c.get("description"), names), where=c.get("where"))
        report.append((key, rel(path), len(els), len(cons), root_out))
    mapped["ids renamed (spelled a withheld name)"] = renamed[0]
    return mapped, withheld_report

# ------------------------------------------------------------------------------------- 3. campaigns
def load_campaigns(g, mem_ids):
    board_p = CROWD / "owner/SUBMISSION-BOARD.ru.md"
    board = board_p.read_text(encoding="utf-8") if board_p.exists() else ""
    rows = [l for l in board.splitlines() if l.startswith("| **")]
    out = []
    for d in sorted((CROWD / "campaigns").glob("*/")):
        folder = d.name
        if folder.startswith("_") or not d.is_dir():
            continue
        readme = d / "README.md"
        title_ru = folder
        if readme.exists():
            m = re.search(r"^# (.+)$", readme.read_text(encoding="utf-8"), re.M)
            if m:
                title_ru = re.sub(r"\s+—\s+карточка статуса\s*$", "", m.group(1)).strip()
        en, links = CAMPAIGNS.get(folder, (title_ru, []))
        status, status_ru = "not on the submission board", "нет на доске подачи"
        row = next((r for r in rows if f"campaigns/{folder}/" in r), None)
        if row:
            cells = [c.strip() for c in row.strip("|").split("|")]
            status = "on the board (20 Nov 2026); main blocker: " + (cells[5] if len(cells) > 5 else "?")
            status_ru = "на доске (20 Nov 2026); главный блокер: " + (cells[5] if len(cells) > 5 else "?")
            if len(cells) > 3:
                status += "; film: " + cells[3]
        else:
            for line in board.splitlines():
                kw = BOARD_MENTIONS.get(folder)
                if kw and kw in line:
                    if line.startswith("Не трогали"):
                        status, status_ru = "second wave: not worked on 20 Nov 2026", "вторая волна: не трогали 20 Nov 2026"
                    elif line.startswith("Упираются"):
                        status, status_ru = "blocked by people's decisions, not by texts", "упирается в решения людей, а не в тексты"
                    break
        cid = "campaign-" + folder
        g.add_node(cid, label=en, labelRu=title_ru, type="campaign", layer="campaign",
                   topic=CAMPAIGN_TOPIC.get(folder, "other"), status=status, statusRu=status_ru,
                   description="Crowdfunding campaign folder. Nothing registered, submitted or paid (board, 20 Nov 2026).",
                   descriptionRu="Папка кампании краудфандинга. Ничего не зарегистрировано, не подано и не оплачено (доска, 20 Nov 2026).",
                   source=rel(readme if readme.exists() else d) + (" · " + rel(board_p) if row else ""),
                   origin="campaign", anchor=True)
        for t in links:
            if t in mem_ids:
                g.add_edge(cid, t, "draws_on", "campaign")
        out.append((folder, status))
    return out

# ------------------------------------------------------------------------- 4. topics, hubs, clusters
def assign_topics(g):
    for n in g.nodes.values():
        if n.get("topic"):
            continue
        nid = n["id"]
        if nid in TOPIC_OVERRIDE:
            n["topic"] = TOPIC_OVERRIDE[nid]
            continue
        if n.get("origin") == "memory" or n.get("memory_id"):
            text = " ".join([nid, n.get("label") or "", n.get("labelRu") or ""] + [str(a) for a in n.get("aliases") or []])
            st = n.get("studyTopic") if n.get("studies") and n.get("studyTopic") != "other" else None
            if n.get("layer") == "person-role" and not n.get("studies"):
                t = None
            elif n.get("layer") == "source" and st:
                t = st
            else:
                t = topic_by_keywords(text)
            if not t and n.get("studies"):
                t = n.get("studyTopic")
            if not t:
                t = DIRECTION_TOPIC.get(n.get("direction") or "")
            if not t and n.get("kind") == "direction":
                t = topic_by_keywords(text)
            n["topic"] = t
        else:
            st = n.get("studyTopic")
            n["topic"] = st if st and st != "other" else topic_by_keywords((n.get("label") or "") + " " + (n.get("description") or ""))
    # neighbour majority for the rest (two passes)
    adj = defaultdict(list)
    for e in g.edges:
        adj[e["from"]].append(e["to"])
        adj[e["to"]].append(e["from"])
    for _ in range(2):
        for n in g.nodes.values():
            if n.get("topic"):
                continue
            c = Counter(g.nodes[m]["topic"] for m in adj[n["id"]] if g.nodes[m].get("topic") and g.nodes[m]["topic"] != "other")
            if c:
                n["topic"] = c.most_common(1)[0][0]
    for n in g.nodes.values():
        n["topic"] = n.get("topic") or "other"


def add_hubs_and_clusters(g):
    # topic hub nodes and the company
    for t, (en, ru, _) in TOPICS.items():
        g.add_node("topic:" + t, label=en, labelRu=ru, type="topic", layer="memory", topic=t, origin="derived",
                   anchor=True, description=f"Topic hub: everything tagged '{en}'.", descriptionRu=f"Узел темы: всё с меткой «{ru}».",
                   source="graph/build_activity_graph.py (TOPICS)")
        if "asrp" in g.nodes:
            g.add_edge("asrp", "topic:" + t, "works_on", "derived")
    for n in list(g.nodes.values()):
        if n["id"].startswith("topic:"):
            continue
        if n.get("kind") in ("direction", "company", "era") or n.get("studyRoot") or n.get("layer") == "campaign" and n.get("origin") == "campaign":
            n["anchor"] = True
        if n.get("kind") == "direction" or n.get("studyRoot") or (n.get("layer") == "study" and n.get("origin") == "memory"):
            n["anchor"] = True
            g.add_edge("topic:" + n["topic"], n["id"], "covers", "derived")
        if n.get("layer") == "campaign" and n.get("origin") == "campaign":
            g.add_edge("topic:" + n["topic"], n["id"], "covers", "derived")
    # hub: where a non-anchor node is clustered
    for n in g.nodes.values():
        if n.get("anchor"):
            n["hub"] = None
            continue
        if n.get("studyHub") and n.get("origin", "").startswith("study:") and not n.get("memory_id"):
            n["hub"] = n["studyHub"]
        else:
            n["hub"] = "topic:" + n["topic"]
    groups = defaultdict(list)
    for n in g.nodes.values():
        if n.get("hub"):
            groups[(n["hub"], n["layer"])].append(n["id"])
    clusters = []
    for (hub, layer), members in sorted(groups.items()):
        if len(members) < 2:
            g.nodes[members[0]]["cluster"] = None
            continue
        cid = "cluster:" + hub + "|" + layer
        h = g.nodes[hub]
        hub_en = h.get("studyLabel") or h.get("label")
        hub_ru = h.get("labelRu") or hub_en
        for m in members:
            g.nodes[m]["cluster"] = cid
        topic = Counter(g.nodes[m]["topic"] for m in members).most_common(1)[0][0]
        clusters.append({"id": cid, "hub": hub, "layer": layer, "topic": topic, "count": len(members),
                         "label": f"{LAYER_PLURAL[layer]} · {hub_en} ({len(members)})",
                         "labelRu": f"{LAYERS[layer][1]} · {hub_ru} ({len(members)})"})
    return clusters

# --------------------------------------------------------------------------------------- 5. output
def build():
    g = Graph()
    study_root_ids = {s[3] for s in STUDY_GRAPHS} | {ID_ALIASES.get(s[3], s[3]) for s in STUDY_GRAPHS}
    ents, fact_counts, pages = load_memory(g, study_root_ids)
    withheld_mem = []
    for wid in [n for n in list(g.nodes) if hid(n) in WITHHELD]:
        rid, en, ru = WITHHELD[hid(wid)]
        if wid in g.nodes:  # memory neuron of a private individual
            old = g.nodes.pop(wid)
            g.add_node(rid, label=en, labelRu=ru, type="role", layer="person-role", kind="person",
                       description="Private individual; name withheld in this graph (personal-data rule).",
                       descriptionRu="Частное лицо; имя в этом графе скрыто.", source="brain/entities.yaml",
                       facts=old.get("facts", 0), origin="memory", memory_id=None)
            for e in g.edges:
                if e["from"] == wid:
                    e["from"] = rid
                if e["to"] == wid:
                    e["to"] = rid
            withheld_mem.append(f"brain/entities.yaml :: neuron hid {hid(wid)}")
    for nid, (en, ru) in LABEL_OVERRIDE.items():
        if nid in g.nodes:
            g.nodes[nid].update(label=en, labelRu=ru)
            g.nodes[nid].setdefault("note", "label replaced in the graph (personal-data rule)")
    mem_ids = {n for n, v in g.nodes.items() if v.get("origin") == "memory"}
    name_index = defaultdict(set)
    for e in ents:
        if e["id"] not in mem_ids:
            continue
        for s in [e.get("name"), e.get("name_ru")] + list(e.get("aliases") or []):
            k = norm(s)
            if len(k) >= 4:
                name_index[k].add(e["id"])
    for nid in sorted(mem_ids):
        for pre, parent in PREFIX_PARENTS.items():
            if nid.startswith(pre) and parent in g.nodes:
                g.add_edge(nid, parent, "part_of", "derived", note="derived from the id prefix, not a memory link")
    campaigns = load_campaigns(g, mem_ids)
    report = []
    mapped, withheld_study = load_study_graphs(g, name_index, mem_ids, report)
    # a study graph may point a campaign alias at a campaign folder node that does not exist
    assign_topics(g)
    clusters = add_hubs_and_clusters(g)

    # invariants
    ids = set(g.nodes)
    dangling = [e for e in g.edges if e["from"] not in ids or e["to"] not in ids]
    deg = Counter()
    for e in g.edges:
        deg[e["from"]] += 1
        deg[e["to"]] += 1
    orphans = sorted(n for n in ids if deg[n] == 0)
    no_style = [n for n, v in g.nodes.items() if v.get("layer") not in LAYERS or v.get("topic") not in TOPICS]
    for n in g.nodes.values():
        n["degree"] = deg[n["id"]]
        for k in [k for k, v in n.items() if v in (None, "", [], {})]:
            del n[k]

    meta = {
        "title": "ASRP activity graph", "built_by": "graph/build_activity_graph.py",
        "inputs": {"memory": "brain/entities.yaml, brain/links/*.yaml, brain/facts/*.yaml, pages/",
                   "study_graphs": [r[1] for r in report],
                   "campaigns": "ASRP_Crowdfunding_Research/campaigns/*/README.md, owner/SUBMISSION-BOARD.ru.md"},
        "topics": {k: {"en": v[0], "ru": v[1], "color": v[2]} for k, v in TOPICS.items()},
        "layers": {k: {"en": v[0], "ru": v[1], "shape": v[2]} for k, v in LAYERS.items()},
        "clusters": clusters,
        "counts": {
            "nodes": len(g.nodes), "edges": len(g.edges),
            "nodes_by_layer": dict(Counter(n["layer"] for n in g.nodes.values()).most_common()),
            "nodes_by_topic": dict(Counter(n["topic"] for n in g.nodes.values()).most_common()),
            "edges_by_origin": dict(Counter(e["origin"].split(":")[0] for e in g.edges).most_common()),
            "memory_facts": sum(fact_counts.values()),
        },
        "invariants": {"dangling": len(dangling), "orphans": len(orphans), "unstyled": len(no_style),
                       "input_edges_dropped_unknown_endpoint": dict(g.input_dangling)},
        "personal_data_withheld": {"study_graph_nodes": withheld_study, "memory_neurons": withheld_mem},
    }
    # edges by layer pair (from-layer) and topic of the from-node
    ebl, ebt = Counter(), Counter()
    for e in g.edges:
        if e["from"] in g.nodes and e["to"] in g.nodes:
            ebl[g.nodes[e["from"]]["layer"]] += 1
            ebt[g.nodes[e["from"]]["topic"]] += 1
    meta["counts"]["edges_by_from_layer"] = dict(ebl.most_common())
    meta["counts"]["edges_by_from_topic"] = dict(ebt.most_common())
    out = {"meta": meta, "elements": sorted(g.nodes.values(), key=lambda n: n["id"]), "connections": g.edges}
    return out, report, mapped, orphans, dangling, no_style, campaigns


def write_html(data, path):
    tpl = (HERE / "viewer_template.html").read_text(encoding="utf-8")
    libs = ""
    for name in ("cytoscape.min.js", "layout-base.js", "cose-base.js", "cytoscape-fcose.js", "cytoscape-cose-bilkent.js"):
        js = (HERE / "libs" / name).read_text(encoding="utf-8")
        js = js.replace("</script", "<\\/script")
        libs += "<script>/* " + name + " (MIT) */\n" + js + "\n</script>\n"
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = tpl.replace("<!--__LIBS__-->", libs).replace("__DATA_JSON__", payload)
    path.write_text(html, encoding="utf-8")
    return len(html.encode("utf-8"))


def main():
    data, report, mapped, orphans, dangling, no_style, campaigns = build()
    jpath = HERE / "asrp-activity_kumu.json"
    jpath.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    size = write_html(data, HERE / "asrp-activity.html")
    c, inv = data["meta"]["counts"], data["meta"]["invariants"]
    print(f"projects folder: {PROJECTS}")
    for key, p, ne, nc, root in report:
        print(f"  study graph {key:22s} {ne:5d} el {nc:5d} conn  root={root}  ({p})")
    print(f"  campaigns: {len(campaigns)}; study ids mapped onto memory/campaign ids: {dict(mapped)}")
    print(f"nodes {c['nodes']}  edges {c['edges']}  memory facts counted {c['memory_facts']}")
    print("nodes by layer:", c["nodes_by_layer"])
    print("nodes by topic:", c["nodes_by_topic"])
    print("edges by origin:", c["edges_by_origin"])
    print(f"clusters: {len(data['meta']['clusters'])}")
    print(f"dangling: {inv['dangling']}  orphans: {inv['orphans']}  unstyled: {inv['unstyled']}")
    print("input edges dropped (endpoint not in its graph):", inv["input_edges_dropped_unknown_endpoint"])
    if orphans:
        print("orphans:", ", ".join(orphans[:40]) + (" ..." if len(orphans) > 40 else ""))
    print("withheld (personal data):", len(data["meta"]["personal_data_withheld"]["study_graph_nodes"]),
          "study-graph nodes,", len(data["meta"]["personal_data_withheld"]["memory_neurons"]), "memory neurons")
    print(f"wrote {rel(jpath)} and {rel(HERE / 'asrp-activity.html')} ({size/1e6:.2f} MB)")
    if "--check" in sys.argv and (dangling or no_style):
        sys.exit(1)


if __name__ == "__main__":
    main()
