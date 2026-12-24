**English | [Русский](COMMIT-IDENTITY.ru.md)**

[ASRP memory map](../../README.md) › [What goes where](PUBLISHING.md) › **Commit signatures**

# Commit signatures: only allowed addresses

Every commit stores two addresses, the author's and the committer's, and a pushed commit stays public.
`tools/commit_identity.py` compares both with the list of allowed addresses (`ALLOWED` in that file) and does not print
an address that is not in it. Only commits that `origin/main` does not have are checked; old history is not an error.

```sh
git config user.name "ASRP Triage Agent"     # this clone only, no --global
git config user.email info@asrp.tech
git fetch origin && python3 tools/commit_identity.py
```

**Hook.** [`hooks/pre-push`](hooks/pre-push) runs the same check on what is being pushed. Git does not install hooks from
a repository, so each clone needs it once.

```sh
h="$(git rev-parse --git-path hooks)/pre-push"
if [ -e "$h" ]; then echo "a pre-push hook exists: see below"; else cp docs/agents/hooks/pre-push "$h"; fi
```

If the clone already has a `pre-push` hook (Git LFS installs one), copy the example next to it as `pre-push-identity` and put
these lines at the top of the existing hook, after `#!`. Both hooks need the same input, and a failed check must stop the push:

```sh
refs=$(mktemp); cat > "$refs"
"$(git rev-parse --git-path hooks)/pre-push-identity" < "$refs" || exit 1
exec < "$refs"; rm "$refs"
```

**If it stops a push.** Set the name and address as above, then redo the commits that are not pushed yet:

```sh
git rebase -r <base> --exec "git commit --amend --no-edit --allow-empty --reset-author"
```

`<base>` is `origin/<branch>` if the branch is already pushed, otherwise `origin/main`. Every commit after `<base>` gets your
name as author, so use it only when all of them are yours.
Look first: `git log <base>..HEAD`; a merge of a newer `main` brings other people's commits into that range. Conflicts resolved in merges may have to be resolved again.
If the commit is already pushed, or is not yours, do not rewrite it: tell the owner.

**Limits**
- A merge made on GitHub (button, API, `gh pr merge`) never passes through the hook and is signed with the account's
  address. Merge locally with `git merge --no-ff`, then push.
- `git push --no-verify` skips the hook. CI does not run this check.
- The tagger of an annotated tag and addresses inside commit messages are not checked.
- A new address is added to `ALLOWED` by a pull request, and only if it may be public.
