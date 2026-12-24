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
a repository, so each clone needs it once. If the clone already has a `pre-push` hook, add the command to it instead.

```sh
cp -n docs/agents/hooks/pre-push "$(git rev-parse --git-path hooks)/pre-push"
```

**If it stops a push.** Set the name and address as above, then redo the commits of your own branch that are not pushed yet:
`git rebase -r origin/main --exec "git commit --amend --no-edit --reset-author"`. If they are already pushed, tell the owner.

**Limits**
- A merge made on GitHub (button, API, `gh pr merge`) never passes through the hook and is signed with the account's
  address. Merge locally with `git merge --no-ff`, then push.
- `git push --no-verify` skips the hook. CI does not run this check.
- The tagger of an annotated tag and addresses inside commit messages are not checked.
- A new address is added to `ALLOWED` by a pull request, and only if it may be public.
