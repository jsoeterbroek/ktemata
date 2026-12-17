# Release strategy — Gitflow

Ktemata ships in **hardware revisions** (R5, R6, R7), not semantic versions. A revision is a frozen
set of CAD, STLs, documentation and device-image sources that someone can print and build. Releases
are scheduled, not continuous, so the repository follows **Gitflow**, adapted to those revision
numbers. The model and its commands come from Atlassian's
[Gitflow workflow](https://www.atlassian.com/git/tutorials/comparing-workflows/gitflow-workflow);
Atlassian now treats Gitflow as a legacy workflow, which is a fair warning — it stays here because a
printed case is a release, not a deploy.

## Branches

| Branch | Lives | Purpose | Merges into |
|---|---|---|---|
| `main` | forever | Official release history: what shipped and, for hardware, what was printed | — |
| `develop` | forever | Integration branch for the next revision | `release/*` when frozen |
| `feature/<slug>` | until done | One change: a part, a doc set, a device-image feature | `develop` |
| `release/R<n>` | until tagged | Freeze and stabilise revision `n`: fixes, docs, exports only | `main` **and** `develop` |
| `hotfix/R<n>.<m>` | until tagged | Production fix for a released revision | `main` **and** `develop` (or the active release branch) |

`main` is always the latest released revision. `develop` may be ahead; it is never a release by
itself. Only `release/*` and `hotfix/*` branches merge into `main`.

```mermaid
flowchart LR
  F["feature/*"] --> D["develop"]
  D --> R["release/Rn"]
  R --> M["main + tag Rn"]
  R --> D
  M --> H["hotfix/Rn.m"]
  H --> M
  H --> D
```

### One-time adoption

The repository currently has `main` only (tags: `pre-simplified`, `R7`). Create the integration
branch once, then branch from it:

```bash
git checkout main
git pull --ff-only
git branch develop
git push -u origin develop
```

Until `develop` exists, `main` plays both roles; do not start a release branch from it.

## Version tags

Tags mark a shipped revision on `main`. A tag is created only when a release or hotfix is finished
and merged — never during development, and never for an ordinary commit. They are annotated,
immutable and pushed with the commit.

| Tag | When | Example |
|---|---|---|
| `R<n>` | After a `release/R<n>` merge into `main` | `R7` |
| `R<n>.<m>` | After a `hotfix/R<n>.<m>` merge into `main` | `R7.1` |
| `R<n>-rc<k>` | Optional test-print/build marker on `release/R<n>` | `R7-rc1` |

Rules:

- **Production tags (`R<n>`, `R<n>.<m>`) only on `main`.** Never tag `develop` or a feature branch.
  The only tag a release branch may carry is an optional `R<n>-rc<k>`; it is not a production tag.
- **A patch tag leaves the hardware alone.** `R7.1` is for installer, firmware, documentation or
  build fixes. Any change to printed geometry, the power path or the BOM that affects a build is a
  **new revision** (`R8`) through a release branch.
- **Never move or delete a pushed tag.** A mistake becomes a new patch tag; the history stays
  auditable.
- **Annotated only**, with the headline change in the message:
  ```bash
  git tag -a R7 -m "Ktemata R7: cassette tray 55 mm, lid closes on the Peli 1200"
  git push origin main --follow-tags
  ```
- The tag message names the one thing a builder must know. The details live in
  [`CHANGELOG.md`](../CHANGELOG.md) and the revision document (`docs/R<n>.md`, currently
  [`R7.md`](R7.md)).

## Workflows

### Feature

Branch from `develop`, merge back with `--no-ff` so the feature stays visible in history.

```bash
git checkout develop
git pull --ff-only
git checkout -b feature/deck-vent

# work, commit, verify

git checkout develop
git merge --no-ff feature/deck-vent
git branch -d feature/deck-vent
git push origin develop
```

A feature branch is never tagged and never merged into `main`. If a feature is not ready when the
release freezes, it stays on `develop` for the next revision.

### Release

When `develop` contains everything revision `n` needs, fork the release branch. From this point the
branch takes **fixes, documentation, exports and version bumps only** — no new features, no layout
changes.

```bash
git checkout develop
git pull --ff-only
git checkout -b release/R7

# stabilise: fix, re-export, update CHANGELOG/docs
git commit -am "..."

# finish
git checkout main
git pull --ff-only
git merge --no-ff release/R7
git tag -a R7 -m "Ktemata R7: <headline>"
git checkout develop
git merge --no-ff release/R7
git branch -d release/R7
git push origin main develop --follow-tags
```

The back-merge into `develop` is mandatory: a fix made while stabilising must not be lost to the
next revision. Delete the release branch after both merges.

### Hotfix

A released revision has a defect that blocks a build or a shipped device. Branch from **`main`**, not
`develop`.

```bash
git checkout main
git pull --ff-only
git checkout -b hotfix/R7.1

# fix, test, update CHANGELOG

git checkout main
git merge --no-ff hotfix/R7.1
git tag -a R7.1 -m "Ktemata R7.1: <headline>"
git checkout develop
git merge --no-ff hotfix/R7.1
git branch -d hotfix/R7.1
git push origin main develop --follow-tags
```

If a `release/*` branch is active, merge the hotfix there as well (or instead of `develop`). A hotfix
that changes printed geometry is **not** a hotfix; cut the next revision.

## Release checklist

Run this on `release/R<n>` before merging to `main`. It is the same gate the tag represents.

- [ ] **CAD exports** — `python3 cad/tools/export.py` writes every shipped part to `stl/r<n>/` and
      reports `bad edges: 0` for each. Commit the regenerated STLs.
- [ ] **Asserts** — OpenSCAD builds the touched parts for the supported hosts, e.g.
      `openscad -D 'HOST="1400"' -D 'PART="r7_tray"' cad/export.scad`.
- [ ] **Tests** — `python3 scripts/test_ktemata_admin.py`, `test_ktemata_ai.py`,
      `test_kiwixrag_query.py`; `bash -n scripts/*.sh`;
      `node --check scripts/ktemata-admin/app.js`.
- [ ] **Paint/stencils** — if the deck or lid changed:
      `python3 cad/tools/paint.py --rev r7 --stencils --stickers` and
      `python3 cad/tools/stencil_stl.py --rev r7`, then commit the outputs.
- [ ] **Documentation** — `docs/R<n>.md` matches the CAD, `README.md` names the new default
      revision, `docs/BOM.md` and `docs/POST_INSTALL.md` follow the parts and software, and
      `TODO.md` is current.
- [ ] **CHANGELOG** — `## [R<n>] — YYYY-MM-DD` with Added/Changed/Fixed. The tag message repeats its
      headline.
- [ ] **Clean tree** — `git status` shows nothing, and no generated file is left untracked.
- [ ] **Tag and push** — annotated tag on `main`, `git push origin main develop --follow-tags`.

## What never happens

- Direct commits to `main` outside a release or hotfix merge.
- A tag on a feature, release or `develop` branch with the production name.
- A moved, re-pointed or deleted release tag.
- A release branch deleted before it is merged into both `main` and `develop`.
- Force-pushing `main` or `develop`.
