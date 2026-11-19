# asrp.memory — the ASRP company brain

The memory of **ASRP (Advanced Scientific Research Projects)**: four years of research, school, media, journal,
patents and business as **neurons** (things), **facts** (checkable statements with sources) and **synapses**
(curated links + weighted hypotheses). Built for agents first; generated views for people.

**Start here → [`START.md`](START.md)** (how to answer, map, truth rules). The whole picture: [`company.md`](company.md).

| for | open |
|---|---|
| a quick answer about the company | `python3 tools/recall.py "<question>"` |
| the honest public wording | [`views/claims.md`](views/claims.md) · role briefs in [`views/briefs/`](views/briefs/) |
| Russian versions | [`views/ru/`](views/ru/) (generated) |
| what happened when | [`views/timeline.md`](views/timeline.md) |
| what is still open | [`views/open-questions.md`](views/open-questions.md) |
| format / rules | [`schema/README.md`](schema/README.md) · [`AGENTS.md`](AGENTS.md) · [`memory-policy.md`](memory-policy.md) |
| why it is built this way | [`decisions/ADR-0005-memory-v2-brain.md`](decisions/ADR-0005-memory-v2-brain.md) |
| the previous memory (v1) | [`archive/v1/`](archive/v1/) · old path → new home: [`REDIRECTS.md`](REDIRECTS.md) |

Checks: `python3 tools/check.py --schema` · `python3 tools/check.py <text-file>` · `python3 tools/losscheck.py`.
Primary sources are git submodules in `sources/` (private; fetched on demand).
