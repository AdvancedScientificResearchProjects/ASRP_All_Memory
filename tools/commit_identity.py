#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Author and committer addresses of new commits, checked against the list of allowed addresses.

  python3 tools/commit_identity.py                    # commits of HEAD that origin/main does not have
  python3 tools/commit_identity.py <rev> --base <ref> # the same for another revision and another base
  python3 tools/commit_identity.py --pre-push         # reads the lines git gives a pre-push hook on stdin

Commits the base already has are never checked: old history is not an error. An address that is not allowed is not
printed, only the commit and the field, so the output can be shown anywhere. Other addresses (tagger of an annotated
tag, trailers and text of the message) are not checked. Works on the repository of the current directory. Read-only, no
network: run `git fetch origin` first. Exit codes: 0 ok, 1 an address is not allowed, 2 bad call or no base.
"""
import argparse
import subprocess
import sys

# A list of what is allowed, never of what is forbidden: this file is public. `noreply@github.com` is left out on
# purpose: GitHub commits with it when a pull request is merged on its side, and such merges carry the account's address.
ALLOWED = frozenset({
    "info@asrp.tech",
    "github-actions[bot]@users.noreply.github.com",  # .github/workflows/regen.yml, bump-submodules.yml
})


class GitError(Exception):
    pass


def git(*args: str) -> str:
    r = subprocess.run(["git", "--no-replace-objects", *args], capture_output=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise GitError(f"git {args[0]}: {r.stderr.strip()}")
    return r.stdout


def commit_of(rev: str) -> str:
    return git("rev-parse", "--verify", "--quiet", "--end-of-options", rev + "^{commit}").strip()


def bad_signatures(rev: str, base: str) -> tuple:
    """(number of commits of `rev` that `base` does not have, [(commit, field)] with an address that is not allowed)."""
    # %ae and %ce are the addresses as stored; %aE and %cE would pass through .mailmap
    log = git("log", "--no-show-signature", "--format=%H%x00%ae%x00%ce", commit_of(rev), "--not", commit_of(base), "--")
    rows = [line.split("\0") for line in log.split("\n") if line]
    return len(rows), [(sha, field) for sha, author, committer in rows
                       for field, address in (("author", author), ("committer", committer)) if address not in ALLOWED]


def pushed(lines) -> list:
    """Local objects of `<local ref> <local sha> <remote ref> <remote sha>` lines; a deleted ref has a zero sha."""
    return [sha for sha in (line.split()[-3] for line in lines if line.strip()) if set(sha) != {"0"}]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("rev", nargs="?", default="HEAD")
    ap.add_argument("--base", default="refs/remotes/origin/main")
    ap.add_argument("--pre-push", action="store_true", help="check the refs listed on stdin instead of <rev>")
    a = ap.parse_args(argv)
    try:
        commit_of(a.base)
    except GitError:
        print(f"commit_identity: no commit {a.base}: run git fetch, or name the base with --base", file=sys.stderr)
        return 2
    total, bad = 0, {}
    try:
        for rev in pushed(sys.stdin) if a.pre_push else [a.rev]:
            n, found = bad_signatures(rev, a.base)
            total += n
            bad.update(dict.fromkeys(found))
    except GitError as e:
        print(f"commit_identity: {e}", file=sys.stderr)
        return 2
    for sha, field in bad:
        print(f"{sha[:12]}: {field} address is not in the allowed list")
    if bad:
        print("commit_identity: do not push. Set user.name and user.email in this clone, then redo these commits "
              "(docs/agents/COMMIT-IDENTITY.md)")
        return 1
    print(f"commit_identity: {total} new commit(s), all addresses allowed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
