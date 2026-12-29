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

## Changing data

Open a pull request into `main` **in this repo**, with one commit per legislator.
Once merged, the "Validate and publish" workflow checks the data and publishes it to
<https://5calls.github.io/congress-legislators/legislators-current.json> and
`legislators-district-offices.json`. `version.txt` there shows the published commit.
Pages may cache files for about 10 minutes.

## Taking in upstream changes

Merge, never rebase or reset, so our corrections survive:

```sh
git fetch upstream && git switch -c sync-upstream origin/main && git merge upstream/main
```

Then open a pull request here and merge it with a merge commit, not a squash.

## Offering changes upstream

**Never automate this.** Pull requests to `unitedstates/` are only ever opened
deliberately, by a person. To prepare a branch, start from upstream and pick only data commits:

```sh
git fetch upstream && git switch -c upstream/<topic> --no-track upstream/main
git cherry-pick <data commits>
```
