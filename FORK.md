# The 5 Calls fork

This fork is the source of federal legislator data for the 5 Calls API. `main` is
[unitedstates/congress-legislators](https://github.com/unitedstates/congress-legislators)
plus our own corrections. This file and `.github/` exist only here.

## Setup

```sh
git clone git@github.com:5calls/congress-legislators.git && cd congress-legislators
git remote add upstream https://github.com/unitedstates/congress-legislators.git
git remote set-url --push upstream DISABLED_never_push_to_unitedstates
gh repo set-default 5calls/congress-legislators
```

The last two lines matter: in a fork, `gh pr create` targets the parent repo by default.

## How `main` works

`main` is upstream's `main` with our commits stacked on top. The `upstream-base` tag marks
the upstream commit the stack starts from, so `git log upstream-base..main` lists
everything that is ours. Each sync rebases the stack and force-pushes `main`.

## Changing data

Open a pull request into `main` **in this repo**, with one commit per legislator. Merge it
by rebase (or squash, for a single legislator), never with a merge commit.

Every push to `main` runs the "Validate and publish" workflow, which checks the data and
publishes it to <https://5calls.github.io/congress-legislators/legislators-current.json> and
`legislators-district-offices.json`. `version.txt` there shows the published commit.
Pages may cache files for about 10 minutes.

## Taking in upstream changes

```sh
git fetch upstream && git fetch origin --tags --force
git switch main && git reset --hard origin/main   # discards local changes to main
git tag archive/<date> main                       # rollback point
git rebase --onto upstream/main upstream-base main
git tag -f upstream-base upstream/main

python test/are_files_linted.py && python test/validate.py
python .github/check_5calls_data.py               # phones and IDs the API needs

git push --force-with-lease origin main           # publishes
git push origin archive/<date>
git push --force origin upstream-base
```

- Always use `--onto` with `upstream-base`. If we built on an upstream branch that was later
  squashed or rewritten, a plain rebase could replay its old commits as if they were ours.
- Our commits that upstream has already taken become empty and drop out.
- To build on an unmerged upstream branch, use that branch in place of `upstream/main` in
  both commands. The next sync moves the stack back onto `upstream/main`.
- Start the subject of a stopgap commit with `TEMP:`. Drop it at the first sync where upstream has the real
  data (`git rebase -i`).
- Open pull requests need rebasing onto the new `main` after a sync.
- To roll back, force-push `main` to an `archive/` tag, and move `upstream-base` back to match.

## Offering changes upstream

**Never automate this.** Pull requests to `unitedstates/` are only ever opened
deliberately, by a person. To prepare a branch, start from upstream and pick only data commits:

```sh
git fetch upstream && git switch -c upstream/<topic> --no-track upstream/main
git cherry-pick <data commits>
```
