#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""archive_sources — one record per outside source: address, date, hash, state (ADR-0020 D1–D4).

    python3 tools/archive_sources.py                      # offline: validate brain/source-archive.yaml, list what is missing
    python3 tools/archive_sources.py --new [URL…]         # network: record the addresses that have no record yet
    python3 tools/archive_sources.py --check [URL…]       # network: visit recorded addresses again, update the states
    python3 tools/archive_sources.py --confirm-gone URL…  # a person or agent looked: the source is really gone

`brain/source-archive.yaml` is written only by this tool. CI runs the offline part (check.py --schema) and never the network.
The state of a source says nothing about the status of a fact, and nothing here writes verdicts.
"""
import concurrent.futures as cf
import datetime as dt
import hashlib
import html.parser
import json
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.robotparser
from pathlib import Path
from urllib.parse import parse_qsl, quote, unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parent.parent
FILE = "brain/source-archive.yaml"
SITES = "rules/source-sites.yaml"
MEDIA = r"[\w.+-]+/[\w.+-]+"
REDIRECTS = (301, 302, 303, 307, 308)
ORG = "github.com/advancedscientificresearchprojects"
AGENT = "source-archive-check/1.0"
RECIPE = "t1"  # version of page_text(); a new rule needs a new name, hashes of different recipes are never compared
MIN_TEXT = 200  # a page with less text is an empty shell that a script fills: its hash would say nothing, so there is none
STATES = ("live", "changed", "moved", "not_checked", "refused", "gone_with_capture", "gone")
KEYS = {"url", "class", "state", "quote", "checked", "checks", "wayback", "via", "record", "pending"}
CHECK_KEYS = {"taken", "final_url", "http", "media_type", "bytes", "text_sha256", "text_recipe", "fields"}
HEAD = ("# Outside sources of the public memory: what was seen, when, and its hash (ADR-0020 D1). Written by tools/archive_sources.py.\n"
        "# A hash shows that a text changed; it does not prove what the site showed. `record` holds bibliographic fields of the\n"
        "# registry named in `via`. PubMed and PMC records: courtesy of the U.S. National Library of Medicine, may not reflect the\n"
        "# most current data available from NLM (https://www.ncbi.nlm.nih.gov/home/about/policies/).\n")
Loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

URL_RE = re.compile(r"https?://[^\s\"'<>`|]+")
SECRET_KEY = re.compile(r"(?i)^(.*token|.*secret|sess(ion)?(_?id)?|sid|sig(nature)?|auth|password|pwd|(.*[_-])?key|(api|access)key|view_only|ticket|(.*[_-])?(signature|credential)|x-amz-.*|x-goog-.*"
                        r"|(j|php|asp|aspx?)sess.*|email|phone|utm_\w+|fbclid|gclid)$")


def ld(p):
    return yaml.load(p.read_text(encoding="utf-8"), Loader) if p.exists() else None


# ---- which addresses -------------------------------------------------------------------------------------------------

def clean(u):
    """An address as cited in prose: without `#…` and without the punctuation that follows it."""
    u = u.split("#")[0]
    while u and (u[-1] in ".,;:*" or (u[-1] == ")" and u.count(")") > u.count("(")) or (u[-1] == "]" and u.count("]") > u.count("["))):
        u = u[:-1]
    return u


class Sites:
    def __init__(self, root=ROOT):
        d = ld(Path(root) / SITES) or {}
        self.own, self.no_fetch, self.open_only = d.get("own") or [], d.get("no_fetch") or [], d.get("open_only") or {}

    @staticmethod
    def _in(url, names):
        h = (urlsplit(url).hostname or "").lower().rstrip(".")
        return next((n for n in names if h == n or h.endswith("." + n)), None)

    def is_own(self, u):
        return bool(self._in(u, self.own)) or re.sub(r"^https?://(www\.)?", "", u.lower()).startswith(ORG)

    def mode(self, u):
        return "no_fetch" if self._in(u, self.no_fetch) else "open_only" if self._in(u, self.open_only) else "fetch"

    def pause(self, u):
        n = self._in(u, self.open_only)
        return self.open_only[n] if n else None


def addresses(root=ROOT):
    """Every outside address the public tree cites (ADR-0020 D1) -> the places that cite it. Never opens private/."""
    root, got, sites = Path(root), {}, Sites(root)

    def add(value, where):
        for m in URL_RE.findall(str(value or "")):
            u = clean(m)
            if urlsplit(u).hostname and "..." not in u and "…" not in u and not sites.is_own(u):  # `...`: an address shortened in prose
                got.setdefault(u, set()).add(where)
    for f in sorted((root / "brain/facts").glob("*.yaml")):
        for x in (ld(f) or {}).get("facts") or []:
            for k in ("source", "also", "claim", "say_en", "say_ru", "note"):
                for v in (x.get(k) if isinstance(x.get(k), list) else [x.get(k)]):
                    add(v, x.get("id"))
    for f in [root / "brain/entities.yaml", *sorted((root / "brain/links").glob("*.yaml")), *sorted((root / "pages").rglob("*.md"))]:
        if f.exists():
            add(f.read_text(encoding="utf-8"), f.relative_to(root).as_posix())
    return got


def bad_address(u):
    """Why an address may not be published (tokens, sessions, contacts), or None."""
    try:
        p = urlsplit(u)
        host = p.hostname or ""
    except ValueError:
        return "is malformed"
    if not re.fullmatch(r"[\w.-]+|[0-9a-f:.]+", host):  # curl would expand {a,b} and [1-9]
        return "has a malformed host"
    if p.username or p.password:
        return "holds a login"
    params = [(x.split("=")[0], "") for x in p.path.split(";")[1:]]  # /page;jsessionid=…
    for k, _ in parse_qsl(p.query.replace(";", "&"), keep_blank_values=True) + params:
        if SECRET_KEY.match(k):
            return f"holds the parameter {k!r}"
    return "holds an e-mail address" if re.search(r"[\w.+-]+@[\w-]+\.\w{2,}", unquote(u)) else None


def plain(u):
    """The address a redirect led to, without what the site added to it (sessions, signatures, tracking)."""
    p = urlsplit(u)
    query = "&".join(x for x in p.query.split("&") if x and not SECRET_KEY.match(unquote(x.split("=")[0])))
    out = f"{p.scheme}://{p.netloc.rsplit('@', 1)[-1]}{p.path.split(';')[0]}" + (f"?{query}" if query else "")
    return None if bad_address(out) else out


def route(u):
    """(class, registry, id): DOIs and registry pages are asked in the registry, not on the publisher's page (D3)."""
    p = urlsplit(u)
    h, path = (p.hostname or "").lower(), unquote(p.path)
    if p.query:  # a search or filter is its own answer, not the record of one id
        return "page", None, None
    if h in ("doi.org", "dx.doi.org"):
        return "doi", "doi", path.strip("/")
    for host, rx, reg in (("api.crossref.org", r"/works/(10\..+)", "crossref"), ("api.crossref.org", r"/prefixes/(10\.\d+)", "crossref-prefix"),
                          ("api.datacite.org", r"/dois/(10\..+)", "datacite"), ("pubmed.ncbi.nlm.nih.gov", r"/(\d+)/?", "pubmed"),
                          ("pmc.ncbi.nlm.nih.gov", r"/articles/PMC(\d+)/?", "pmc"), ("osf.io", r"/([a-z0-9]{5})/?", "osf"),
                          ("api.osf.io", r"/v2/(\w+/[a-z0-9]{5})/?", "osf"), ("ror.org", r"/(0\w{8})", "ror"),
                          ("api.ror.org", r"(?:/v\d)?/organizations/(0\w{8})", "ror"), ("api.openalex.org", r"/(.+)", "openalex"),
                          ("publicrecords.copyright.gov", r"/detailed-record/(\w+)", "copyright")):
        m = re.fullmatch(rx, path) if h == host else None
        if m:
            return "registry", reg, m.group(1)
    return "page", None, None


# ---- what is compared ------------------------------------------------------------------------------------------------

class _Text(html.parser.HTMLParser):
    SKIP = {"script", "style", "noscript", "template", "svg", "head", "nav", "footer", "aside", "form", "iframe"}
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.all, self.main, self.noarchive = [], [], [], False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta" and (a.get("name") or "").lower() in ("robots", "archive") and "noarchive" in (a.get("content") or "").lower():
            self.noarchive = True
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.stack:
            while self.stack.pop() != tag:
                pass

    def handle_data(self, data):
        if not self.SKIP & set(self.stack):
            self.all.append(data)
            if "main" in self.stack or "article" in self.stack:
                self.main.append(data)


def page_text(body):
    """Recipe t1: visible text of <main>/<article> if it has 200 characters or more, else of the page; no menus, scripts, forms
    or footers; NFKC; whitespace collapsed. Returns (text, noarchive)."""
    p = _Text()
    p.feed(body.decode("utf-8", "replace"))
    p.close()
    norm = lambda parts: " ".join(unicodedata.normalize("NFKC", " ".join(parts)).split())
    main = norm(p.main)
    return (main if len(main) >= MIN_TEXT else norm(p.all)), p.noarchive


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fields_hash(rec):
    return sha(json.dumps(rec, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())


def _plain(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", str(s or ""))).split()) or None


def _day(parts):
    return "-".join(f"{int(x):02d}" for x in parts if x) if parts else None


def _crossref(d):
    m = d["message"]
    if "title" not in m and "prefix" in m:
        return {"name": m.get("name"), "prefix": str(m["prefix"]).rsplit("/", 1)[-1]}
    # some publishers deposit job titles and employers as `name` entries next to the people: only names of people and groups are kept
    affiliation = lambda a: not a.get("family") and ("," in a.get("name", "") or len(a.get("name", "")) > 80)
    people = [a for a in m.get("author") or [] if not affiliation(a)]
    issued = ((m.get("issued") or {}).get("date-parts") or [[]])[0]
    return {"title": _plain((m.get("title") or [""])[0]),
            "authors": [_plain(a.get("name") or f"{a.get('given', '')} {a.get('family', '')}") for a in people],
            "published": _day(issued), "container": _plain((m.get("container-title") or [""])[0]), "publisher": _plain(m.get("publisher")),
            "type": m.get("type"), "doi": str(m.get("DOI", "")).lower(),
            "notices": sorted({f"{x.get('type')} {str(x.get('DOI', '')).lower()}".strip() for x in m.get("updated-by") or []})}


def _datacite(d):
    a = d["data"]["attributes"]
    pub = a.get("publisher")
    return {"title": _plain((a.get("titles") or [{}])[0].get("title")), "authors": [_plain(c.get("name")) for c in a.get("creators") or []],
            "published": str(a.get("publicationYear") or "") or None, "publisher": _plain(pub.get("name") if isinstance(pub, dict) else pub),
            "type": (a.get("types") or {}).get("resourceTypeGeneral"), "doi": str(a.get("doi", "")).lower()}


def _ncbi(d):
    r = d["result"]
    if not r.get("uids") or "error" in r[r["uids"][0]]:
        raise LookupError("no such record")
    x = r[r["uids"][0]]
    ids = {i["idtype"]: i["value"] for i in x.get("articleids") or []}
    types = x.get("pubtype") or []
    return {"title": _plain(x.get("title")), "authors": [a["name"] for a in x.get("authors") or []],
            "published": x.get("epubdate") or x.get("pubdate"), "container": x.get("fulljournalname") or x.get("source"),
            "type": ", ".join(types) or None, "doi": (ids.get("doi") or "").lower() or None,
            "notices": [t for t in types if re.search("(?i)retract|erratum|correct|concern", t)]}


def _osf(d):
    a = d["data"]["attributes"]
    if d["data"].get("type") == "users":  # a person's account: only that it exists
        return {"type": "users", "id": d["data"].get("id")}
    return {"title": _plain(a.get("title") or a.get("name")), "type": d["data"].get("type"), "id": d["data"].get("id"),
            "published": str(a.get("date_published") or a.get("date_registered") or a.get("date_created") or "")[:10] or None,
            "withdrawn": bool(a.get("withdrawn") or a.get("date_withdrawn"))}


def _ror(d):
    return {"id": d.get("id"), "names": sorted(n["value"] for n in d.get("names") or []), "status": d.get("status"), "types": d.get("types"),
            "established": d.get("established"),
            "locations": [", ".join(x for x in (l["geonames_details"].get("name"), l["geonames_details"].get("country_name")) if x)
                          for l in d.get("locations") or []]}


def _openalex(d):
    return {k: d.get(k) for k in ("id", "display_name", "type", "issn_l", "issn", "host_organization_name") if d.get(k) is not None}


def _copyright(ident):
    """copyright.gov search answers: number, title, date, claimant names. The answer also holds home addresses and birth years:
    they are not read, not stored and not part of the hash (ADR-0020 D2)."""
    def parse(d):
        for x in d["data"]:
            h = x["hit"]
            if str(h.get("control_number")) == ident:
                return {"number": h.get("registration_number"), "title": _plain(h.get("title_concatenated")), "date": h.get("registration_date"),
                        "claimants": sorted({_plain(c.get("claimant_full_name")).rstrip(" ,.") for c in h.get("claimants_list") or [] if c.get("claimant_full_name")})}
        raise LookupError("no such record")
    return parse


_q = lambda s: quote(s, safe="/:.()-_;")
CROSSREF = lambda i: ("crossref", "https://api.crossref.org/works/" + _q(i), _crossref)
DATACITE = lambda i: ("datacite", "https://api.datacite.org/dois/" + _q(i), _datacite)
NCBI = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?retmode=json&db="
REGISTRY = {
    "doi": lambda i: [CROSSREF(i), DATACITE(i)], "crossref": lambda i: [CROSSREF(i)], "datacite": lambda i: [DATACITE(i)],
    "crossref-prefix": lambda i: [("crossref", "https://api.crossref.org/prefixes/" + i, _crossref)],
    "pubmed": lambda i: [("pubmed", f"{NCBI}pubmed&id={i}", _ncbi)], "pmc": lambda i: [("pmc", f"{NCBI}pmc&id={i}", _ncbi)],
    "osf": lambda i: [("osf", f"https://api.osf.io/v2/{i if '/' in i else 'guids/' + i}/", _osf)],
    "ror": lambda i: [("ror", "https://api.ror.org/v2/organizations/" + i, _ror)],
    "copyright": lambda i: [("copyright", "https://api.publicrecords.copyright.gov/search_service_external/simple_search_dsl?page_number=1&query="
                             + i + "&field_type=keyword&records_per_page=10&sort_order=asc", _copyright(i))],
    "openalex": lambda i: [("openalex", "https://api.openalex.org/" + _q(i), _openalex)],
}


# ---- network ---------------------------------------------------------------------------------------------------------

class Net:
    """GET with a pause per host. `hop` makes one request and never follows a redirect; the callers decide about each next address."""
    PAUSE = 1.0
    FAST = {"api.crossref.org": 0.25, "api.datacite.org": 0.25, "eutils.ncbi.nlm.nih.gov": 0.5}

    def __init__(self, sites):
        self.sites, self.last, self.robots = sites, {}, {}

    def hop(self, url):
        """-> {http, next, media_type, robots_tag, body}; http None: no answer. `next`: where a redirect points."""
        host = urlsplit(url).hostname
        gap = self.sites.pause(url) or self.FAST.get(host, self.PAUSE)
        wait = self.last.get(host, -1e9) + gap - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        try:
            with tempfile.TemporaryDirectory() as d:
                p = subprocess.run(["curl", "-q", "-g", "-sS", "--compressed", "--proto", "=http,https", "-m", "40", "--max-filesize", "60000000", "-A", AGENT,
                                    "-D", f"{d}/h", "-o", f"{d}/b", "-w", "%{http_code}\n%{redirect_url}\n%{content_type}", "--url", url],
                                   capture_output=True, text=True, timeout=60)
                code, to, media = (p.stdout.split("\n") + [""] * 3)[:3]
                if p.returncode or not code.isdigit() or code == "000" or int(code) > 599:
                    return {"http": None}
                body = Path(f"{d}/b").read_bytes() if Path(f"{d}/b").exists() else b""
                head = Path(f"{d}/h").read_text(errors="replace") if Path(f"{d}/h").exists() else ""
                tag = ", ".join(re.findall(r"(?im)^x-robots-tag:\s*(.*?)\s*$", head))  # there can be several
                media = media.split(";")[0].strip().lower()
                return {"http": int(code), "next": to or None, "media_type": media if re.fullmatch(MEDIA, media) else None, "robots_tag": tag, "body": body}
        except (OSError, subprocess.TimeoutExpired):
            return {"http": None}
        finally:
            self.last[host] = time.monotonic()

    def api(self, url):
        """A registry's API: redirects are followed only inside the same host."""
        for _ in range(6):
            r = self.hop(url)
            if not (r["http"] in REDIRECTS and r["next"] and urlsplit(r["next"]).hostname == urlsplit(url).hostname):
                return r
            url = r["next"]
        return {"http": None}

    def allowed(self, url):
        """robots.txt of the site for our agent: True, False, or None when the site did not answer. A missing file (4xx) allows."""
        p = urlsplit(url)
        base = f"{p.scheme}://{p.netloc}"
        if base not in self.robots:
            at = base + "/robots.txt"
            for _ in range(6):
                r = self.hop(at)
                if r["http"] not in REDIRECTS or not r["next"] or self.sites.mode(r["next"]) == "no_fetch":
                    break
                at = r["next"]
            if r["http"] is None or r["http"] >= 500:
                return None
            rp = urllib.robotparser.RobotFileParser()
            rp.parse(r["body"].decode("utf-8", "replace").splitlines() if r["http"] == 200 and r["media_type"] != "text/html" else [])
            self.robots[base] = rp
        return self.robots[base].can_fetch(AGENT, url)

    def captures(self, url):
        """Timestamps of the newest Wayback captures, or None when the service did not answer."""
        r = self.api("https://web.archive.org/cdx/search/cdx?output=json&fl=timestamp&filter=statuscode:200&limit=-2&url=" + quote(url, safe=""))
        try:
            return [int(x[0]) for x in json.loads(r["body"] or b"[]")[1:]] if r["http"] == 200 else None
        except (ValueError, KeyError, IndexError):
            return None


# ---- one visit -------------------------------------------------------------------------------------------------------

def ask_registry(reg, ident, net, entry):
    """-> (outcome, extra). Fills the check entry."""
    outcome = "missing"
    for via, api, parse in REGISTRY[reg](ident):
        r = net.api(api)
        entry.update(final_url=api, http=r["http"], media_type=r.get("media_type"))
        if r["http"] == 200:
            try:
                rec = {k: v for k, v in parse(json.loads(r["body"])).items() if v not in (None, [], "")}
            except LookupError as e:
                if e.args == ("no such record",):
                    continue
                return "failed", {}
            except (ValueError, TypeError, AttributeError):
                return "failed", {}
            entry.update(text_sha256=fields_hash(rec), fields=sorted(rec))
            return "ok", {"via": via, "record": rec}
        if r["http"] not in (404, 410):
            return ("refused" if r["http"] in (401, 403, 429) else "failed"), {}
    if reg == "doi":  # neither Crossref nor DataCite has it: is it a DOI of another agency?
        r = net.api("https://doi.org/doiRA/" + _q(ident))
        try:
            answer = json.loads(r["body"])[0] if r["http"] == 200 else {}
        except (ValueError, KeyError, IndexError):
            answer = {}
        if answer.get("RA"):
            return ("failed" if answer["RA"] in ("Crossref", "DataCite") else "skipped"), {}
        outcome = "missing" if answer.get("status") else "failed"
    return outcome, {}


def visit(url, sites, net, now):
    """-> (outcome, check entry or None, extra record keys). outcome: ok | refused | missing | failed | skipped"""
    if sites.mode(url) == "no_fetch":
        return "skipped", None, {}
    entry = {"taken": now, "final_url": None, "http": None, "media_type": None, "bytes": None, "text_sha256": None, "text_recipe": None, "fields": None}
    _, reg, ident = route(url)
    if reg:
        outcome, extra = ask_registry(reg, ident, net, entry)
        return (outcome, None, {}) if outcome == "skipped" else (outcome, entry, extra)
    at, codes, hash_it = url, [], True
    for _ in range(9):  # the rules of every site on the way apply, not only those of the first
        why = bad_address(at)
        if why and why.startswith(("is malf", "has a malf")):
            return "failed", entry, {}
        if sites.mode(at) == "no_fetch":
            return "skipped", None, {}
        hash_it = hash_it and sites.mode(at) == "fetch"
        ok = net.allowed(at)
        if ok is None:
            return "failed", entry, {}
        if not ok:
            return "skipped", None, {}
        r = net.hop(at)
        if r["http"] not in REDIRECTS or not r["next"]:
            break
        codes.append(r["http"])
        at = r["next"]
    entry.update(http=r["http"], final_url=url if at == url else plain(at), media_type=r.get("media_type"))
    if r["http"] in (401, 403, 429):
        return "refused", entry, {}
    if r["http"] in (404, 410):
        return "missing", entry, {}
    if r["http"] != 200:
        return "failed", entry, {}
    if hash_it:
        entry["bytes"] = len(r["body"])
        if r["media_type"] in ("text/html", "application/xhtml+xml"):
            text = page_text(r["body"])[0]
            if len(text) >= MIN_TEXT:
                entry.update(text_sha256=sha(text.encode()), text_recipe=RECIPE)
        else:
            entry.update(text_sha256=sha(r["body"]), text_recipe="file")  # a PDF or data file: hash of the file itself
    return "ok", dict(entry, _permanent=bool(codes) and set(codes) <= {301, 308}), {}


def same_address(a, b):
    f = lambda u: re.sub(r"^https?://(www\.)?", "", u or "").rstrip("/").lower()
    return f(a) == f(b)


def failed_check(c):
    return c.get("http") not in (200, 401, 403, 429)


def apply(rec, outcome, entry, extra):
    """The new record after one visit (D3). One failure never means `gone`: it sets `pending`, and only confirm_gone() ends a source."""
    rec = {**rec, "checks": list(rec.get("checks") or [])}
    first_ok = next((c for c in rec["checks"] if c.get("text_sha256")), None)
    if outcome != "failed" and outcome != "missing":
        rec.pop("pending", None)
    if outcome == "skipped":
        rec.update(state="not_checked")
        return rec
    permanent = entry.pop("_permanent", False)
    before = rec["checks"][-1] if rec["checks"] else None
    rec["checked"] = entry["taken"][:10]
    if outcome == "ok":
        comparable = first_ok and entry["text_sha256"] and first_ok["text_recipe"] == entry["text_recipe"]
        if comparable and first_ok["text_sha256"] != entry["text_sha256"]:
            rec["state"] = "changed"
        elif permanent and entry["final_url"] and not same_address(entry["final_url"], rec["url"]):
            rec["state"] = "moved"
        else:
            rec["state"] = "live"
        rec.update(extra)
    elif outcome == "refused":
        rec["state"] = "refused"
    else:
        registry_says_no = rec["class"] != "page" and outcome == "missing"
        twice = rec["class"] == "page" and before is not None and failed_check(before) and before["taken"][:13] != entry["taken"][:13]
        rec["pending"] = "confirm_gone" if registry_says_no or twice else "retry"
    drop = ("taken", "bytes")  # the same answer again only moves the date of the last check; failures are always listed
    if outcome in ("ok", "refused") and len(rec["checks"]) > 1 and before and {k: v for k, v in before.items() if k not in drop} == {k: v for k, v in entry.items() if k not in drop}:
        rec["checks"][-1] = entry
    else:
        rec["checks"].append(entry)
    return rec


def confirm_gone(rec, captures=None):
    if rec.get("pending") != "confirm_gone":
        raise ValueError(f"{rec['url']}: not up for confirmation (a page needs two failed runs, a DOI a missing registry entry)")
    rec = {k: v for k, v in rec.items() if k != "pending"}
    rec["wayback"] = rec.get("wayback") or captures
    rec["state"] = "gone_with_capture" if rec.get("wayback") else "gone"
    return rec


def new_record(url):
    return {"url": url, "class": route(url)[0], "state": "not_checked", "quote": None, "checked": None, "checks": [], "wayback": None}


# ---- file ------------------------------------------------------------------------------------------------------------

def load(root=ROOT):
    return {r["url"]: r for r in ld(Path(root) / FILE) or []}


def save(recs, root=ROOT):
    order = ["url", "class", "state", "pending", "quote", "checked", "via", "record", "checks", "wayback"]
    rows = [{k: r[k] for k in order if k in r} for _, r in sorted(recs.items())]
    (Path(root) / FILE).write_text(HEAD + yaml.safe_dump(rows, allow_unicode=True, sort_keys=False, width=130), encoding="utf-8")


BIBLIO = {"title", "authors", "published", "container", "publisher", "type", "doi", "notices"}
RECORD_KEYS = {"crossref": BIBLIO | {"name", "prefix"}, "datacite": BIBLIO, "pubmed": BIBLIO, "pmc": BIBLIO, "copyright": {"number", "title", "date", "claimants"},
               "osf": {"title", "type", "id", "published", "withdrawn"}, "ror": {"id", "names", "status", "types", "established", "locations"},
               "openalex": {"id", "display_name", "type", "issn_l", "issn", "host_organization_name"}}
_str = lambda v: isinstance(v, str)
_int = lambda v: type(v) is int
CHECK_TYPES = {
    "taken": lambda v: _str(v) and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", v),
    "final_url": lambda v: v is None or _str(v) and re.match(r"https?://", v) and not bad_address(v),
    "http": lambda v: v is None or _int(v) and 100 <= v < 600,
    "media_type": lambda v: v is None or _str(v) and re.fullmatch(MEDIA, v),
    "bytes": lambda v: v is None or _int(v) and v >= 0,
    "text_sha256": lambda v: v is None or _str(v) and re.fullmatch(r"[0-9a-f]{64}", v),
    "text_recipe": lambda v: v in (None, RECIPE, "file"),
    "fields": lambda v: v is None or isinstance(v, list) and all(_str(x) and re.fullmatch(r"[a-z_]+", x) for x in v),
}


def record_errors(r, mode):
    """What is wrong with one record of the file, whoever wrote it."""
    out, u = [], r["url"]
    if set(r) - KEYS:
        out.append(f"unknown keys {sorted(map(str, set(r) - KEYS))}")
    if r.get("class") != route(u)[0]:
        out.append(f"class {r.get('class')!r}, expected {route(u)[0]!r}")
    state, checks, caps = r.get("state"), r.get("checks"), r.get("wayback")
    if state not in STATES:
        out.append(f"state must be one of {STATES}")
    if r.get("pending") not in (None, "retry", "confirm_gone"):
        out.append("pending must be retry or confirm_gone")
    if caps is not None and not (isinstance(caps, list) and all(_int(t) and re.fullmatch(r"\d{14}", str(t)) for t in caps)):
        out.append("`wayback` holds 14-digit capture times")
    if not isinstance(checks, list) or not all(isinstance(c, dict) and set(c) == CHECK_KEYS for c in checks):
        return out + [f"every check has exactly the keys {sorted(CHECK_KEYS)}"]
    wrong = sorted({k for c in checks for k, ok in CHECK_TYPES.items() if not ok(c[k])})
    if wrong:
        return out + [f"bad value in checks: {', '.join(wrong)}"]
    if r.get("checked") != (checks[-1]["taken"][:10] if checks else None):
        out.append("`checked` is not the date of the last check")
    if mode == "no_fetch" and (checks or state != "not_checked" or r.get("quote")):
        out.append("the site is on `no_fetch`: no checks, no quote, state not_checked")
    if mode == "open_only" and any(c["text_sha256"] or c["bytes"] for c in checks):
        out.append("the site is on `open_only`: no hash, no size")
    last = checks[-1]["http"] if checks else None
    if state in ("live", "changed", "moved") and last != 200 and not r.get("pending"):
        out.append(f"state {state}, but the last check did not open the source")
    if state == "refused" and last not in (401, 403, 429) and not r.get("pending"):
        out.append("state refused, but the last check was not refused")
    if str(state).startswith("gone") and (last == 200 or not checks):
        out.append(f"state {state} without a failed last check")
    if (state == "gone_with_capture" and not caps) or (state == "gone" and caps):
        out.append(f"state {state} does not fit `wayback`")
    rec, via = r.get("record"), r.get("via")
    if (rec is None) != (via is None) or not (via is None or _str(via)):
        out.append("`record` and `via` go together")
    elif rec is not None:
        plain_value = lambda v: isinstance(v, (str, int, bool)) or isinstance(v, list) and all(_str(x) for x in v)
        if via not in RECORD_KEYS or not isinstance(rec, dict) or not set(rec) <= RECORD_KEYS[via] or not all(map(plain_value, rec.values())):
            out.append("`record` holds a field that is not kept for this registry (ADR-0020 D2)")
        elif next((c["text_sha256"] for c in reversed(checks) if c["text_sha256"]), None) != fields_hash(rec):
            out.append("`record` does not match its hash: it was edited by hand")
    q = r.get("quote")
    if q is not None:
        if not (isinstance(q, dict) and set(q) == {"text", "author", "title", "accessed"} and all(_str(v) and v.strip() for v in q.values())):
            out.append("`quote` needs text, author (or 'author not named'), title, accessed")
        elif len(q["text"].split()) > 50 or len(re.findall(r"[.!?…](?=\s|$)", q["text"].strip())) > 2:
            out.append("a quote has at most 2 sentences and 50 words (ADR-0020 D2)")
    return out


CAPTURE = "https://web.archive.org/web/"


def reader_note(r, ru=False):
    """What a reader sees next to a source (ADR-0020 D3), or None when there is nothing to say."""
    day, state, caps = r.get("checked"), r["state"], r.get("wayback") or []
    if state == "changed":
        return f"Страница изменилась после проверки (последняя проверка {day})" if ru else f"the page changed after our check (last visit {day})"
    if state == "moved":
        destination = r["checks"][-1]["final_url"]
        return f"Материал перенесён на {destination} (проверено {day})" if ru else f"moved to {destination} (checked {day})"
    if state == "not_checked" and r.get("pending"):  # the first request failed; that says nothing yet
        return "Пока не проверено" if ru else "not yet checked"
    if state in ("not_checked", "refused"):
        label = "Автоматическая проверка не выполнена" if ru else "not checked automatically"
        visit = "последняя проверка" if ru else "last visit"
        return label + (f" ({visit} {day})" if day else "")
    if state in ("gone_with_capture", "gone"):
        note = f"Источник больше не открывается (проверено {day})" if ru else f"source no longer opens (checked {day})"
        if state == "gone_with_capture":
            t = str(max(caps))
            date = f"{t[:4]}-{t[4:6]}-{t[6:8]}"
            capture = ". Архивная копия от" if ru else "; archived capture of"
            return f"{note}{capture} {date}: {CAPTURE}{t}/{r['url']}"
        known = next((c["text_sha256"] for c in reversed(r["checks"]) if c["text_sha256"]), None)
        if known:
            if ru:
                kind = "текста" if r["class"] == "page" else "записи"
                return f"{note}. SHA-256 {kind} на момент проверки: {known}"
            kind = "text" if r["class"] == "page" else "record"
            return f"{note}; SHA-256 of the {kind} we saw: {known}"
        return note
    return None


def of_fact(fact, recs):
    """Records of the addresses in `source` and `also` of a fact, in that order."""
    urls = [clean(m) for v in [fact.get("source"), *(fact.get("also") or [])] for m in URL_RE.findall(str(v or ""))]
    return [recs[u] for u in dict.fromkeys(urls) if u in recs]


def check(root=ROOT):
    """Offline validation -> (errors, warnings)."""
    err, warn, sites = [], [], Sites(root)
    cited = addresses(root)
    for u in sorted(cited):
        why = bad_address(u)
        if why:
            err.append(f"{sorted(cited[u])[0]}: a cited address {why}: it may not be published")
    try:
        rows = ld(Path(root) / FILE) or []
    except yaml.YAMLError:
        return err + [f"{FILE}: not valid YAML"], warn
    if not isinstance(rows, list) or not all(isinstance(r, dict) and _str(r.get("url")) for r in rows):
        return err + [f"{FILE}: must be a list of records with `url`"], warn
    urls = [r["url"] for r in rows]
    if urls != sorted(set(urls)):
        err.append(f"{FILE}: addresses must be unique and sorted (written only by tools/archive_sources.py)")
    for n, r in enumerate(rows, 1):
        u, why = r["url"], bad_address(r["url"])
        if why:
            err.append(f"{FILE}: record {n}: address {why}")
            continue
        err += [f"{FILE}: {u}: {m}" for m in record_errors(r, sites.mode(u))]
        if u not in cited and not str(r.get("state")).startswith("gone"):
            warn.append(f"{u}: recorded, but no public record cites it")
        if r.get("pending") == "confirm_gone":
            warn.append(f"{u}: did not open twice, or its registry has no entry; look and run --confirm-gone")
    missing = sorted(set(cited) - set(urls))
    if missing:
        err.append(f"{FILE}: {len(missing)} cited addresses without a record: run python3 tools/archive_sources.py --new (network). First: {missing[0]}")
    return err, warn


def run(urls, recs, sites, net, now, lanes=4):
    """Visit `urls`: addresses of one host in turn, hosts side by side (at most `lanes` threads)."""
    groups = {}
    for u in urls:
        cls, reg, ident = route(u)
        host = urlsplit(REGISTRY[reg](ident)[0][1]).hostname if reg else urlsplit(u).hostname
        groups.setdefault(host, []).append(u)

    def lane(us):
        out = []
        for u in us:
            rec = apply(recs.get(u) or new_record(u), *visit(u, sites, net, now()))
            out.append(rec)
        return out
    with cf.ThreadPoolExecutor(lanes) as ex:
        for part in ex.map(lane, sorted(groups.values(), key=len, reverse=True)):
            for r in part:
                recs[r["url"]] = r
    for u in urls:  # one lane: a single service
        if recs[u]["class"] == "page" and sites.mode(u) == "fetch" and recs[u]["state"] != "gone" and not recs[u].get("wayback"):
            recs[u]["wayback"] = net.captures(u)
    return recs


def main(a):
    sites, now = Sites(), lambda: dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    cmd, urls = (a[0], a[1:]) if a else ("", [])
    recs = load()
    if cmd in ("--new", "--check"):
        cited = addresses()
        pool = [u for u in sorted(cited) if (u in recs) == (cmd == "--check") and not bad_address(u)]
        if set(urls) - set(pool):
            print("not in question:", *sorted(set(urls) - set(pool)))
            return 2
        urls = urls or pool
        run(urls, recs, sites, Net(sites), now)
        unused = [u for u in recs if u not in cited and not recs[u]["state"].startswith("gone")]
        save({u: r for u, r in recs.items() if u not in unused})
        for u in unused:
            print("  removed, no longer cited:", u)
        count = {}
        for u in urls:
            k = recs[u]["state"] + (f" ({recs[u]['pending']})" if recs[u].get("pending") else "")
            count[k] = count.get(k, 0) + 1
        print(f"visited {len(urls)}: {dict(sorted(count.items()))}")
        for u in urls:
            if recs[u]["state"] in ("changed", "moved") or recs[u].get("pending"):
                print(f"  {recs[u]['state']:<12} {recs[u].get('pending') or '':<13} {u}")
        return 0
    if cmd == "--confirm-gone" and urls:
        for u in urls:
            recs[u] = confirm_gone(recs[u], Net(sites).captures(u))
            print(recs[u]["state"], u)
        save(recs)
        return 0
    if cmd:
        print(__doc__)
        return 2
    err, warn = check()
    print(f"source archive: {len(recs)} records, {len(err)} errors, {len(warn)} warnings")
    for e in err:
        print("  ERROR", e)
    for w in warn:
        print("  warn ", w)
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
