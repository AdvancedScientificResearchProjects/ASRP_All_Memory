**English | [Русский](VERIFY.ru.md)**

[ASRP memory map](../README.md) › **How to verify a release**

# How to verify a release

From release `2026.12.1` on, every release of this memory has a list of hashes, and GitHub locks its tag and files
([ADR-0020](../decisions/ADR-0020-source-archive-releases.md)). You can check a whole release or one file.

**"Verified" means unchanged since the release. It does not mean true.** Whether a claim holds is a question for its
source and status, not for a hash.

## Steps

You need [GitHub CLI](https://cli.github.com/) and `git`. On Linux use `sha256sum` instead of `shasum -a 256`. In order: GitHub's statement on tag, commit and files; the
list of hashes; proof that the list belongs to the release; the files; all files; a single file.

```sh
R=AdvancedScientificResearchProjects/ASRP_All_Memory; T=memory-2026.12.1
gh release verify $T -R $R
gh release download $T -R $R -p SHA256SUMS
gh release verify-asset $T SHA256SUMS -R $R
git clone --branch $T https://github.com/$R && cd ASRP_All_Memory
shasum -a 256 -c --ignore-missing ../SHA256SUMS
grep ' docs/data/memory.json$' ../SHA256SUMS | shasum -a 256 -c
```

The last but one command checks every listed file that is present. `python3 tools/release.py verify 2026.12.1` does all of this
and also reports files that are missing from the release or from the list.

## Files of a release

| File | What is in it |
|---|---|
| `SHA256SUMS` | The hash of every tracked file and of the two files below |
| `RELEASE.json` | Version, tag, commit, tree, previous release, result of the reader test, visibility check |
| `fact-versions.jsonl` | When each version of each public fact was recorded |

Submodules (`sources/…`) are other repositories: the commit fixes their exact version, and their files are not in the list.

## What this proves, and what it does not

| Question | Answer |
|---|---|
| Does this file belong to release X? | Yes: list of hashes |
| Can the files of X be replaced after publication? | No: GitHub does not allow it, and its statement can be checked |
| Was X deleted? | It can be seen: the number is missing and can never be used again. `RELEASE.json` of the next release names its predecessor |
| **Who** pressed "Publish"? | Only the GitHub account. It does not prove which person |
| **When** was it published? | GitHub shows a date. A release is not offered as proof that something was written before an event |
| Is the content true? | No release proves that |

**Source support verdicts.** A random 60 of the 2630 `supports` verdicts in `brain/vnext-edge-events.jsonl` that were given on an excerpt (seed 20261224) were re-checked against the full source text: 3 cover only part of the thesis (5 %, 95 % interval about 1–14 %); the judges and the check are language models, not people.

**The limit of the approval.** Agents prepare a release as a draft; the owner reads it and publishes it. This is an agreement,
not a technical barrier: the agents work with the same GitHub access, so the release itself does not prove that the owner
approved it.

## How to cite

Fact id and release number, for example `asrp.ror-id`, ASRP memory 2026.12.1. An error in a release is corrected in the next
number; the old release stays, with a notice in its description. Only a release that held something closed, or that a court
decision concerns, is withdrawn; the feed then says so.
