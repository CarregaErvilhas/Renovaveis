# AGENTS.md

renovaveis.net: the renewables site of the O Carro Elétrico group, for people, built from Voltaria's skills (`voltaria/`, a git submodule of `CarregaErvilhas/voltaria`). Voltaria writes for assistants; this site rewrites the same knowledge for homeowners, condominiums, landowners, neighbours and councils, in pt-PT and English. It started as a copy of `CarregaErvilhas/OCarroEletrico`, which does the same for drivers.

## How it fits together

- `content/<lang>/<skill>.md`: one page per skill this site publishes, written by an agent following `agent/SYSTEM.md` and `agent/TOM.md`. Checked in, reviewed in a PR.
- `scripts/build.py`: renders `content/` with `site/base.html` and `site/strings.json` into `_site/`. Amounts and dates of grants and taxes come from `voltaria/knowledge/incentives.json` through `{{factos ...}}` markers, as of the build date. Each page's "Fontes" comes from the skill.
- `/instalar/` (`/en/install/`): how to install Voltaria's skills in an assistant. The commands are `COMMANDS` in `build.py`, the text is `inst.*` in `strings.json`. Voltaria's own site and README say the same: when the way of installing changes there, change it here. The page and the home page also link to ohmigo (`OHMIGO_URL` in `core.py`), the group's MCP server, which serves the same skills; its install steps live only on its own page.
- `scripts/check.py`: what keeps the agent honest. Every diploma, article, number with a unit and (pt) date in a page must be in the skill; no money in the prose; glossary; no assistant voice; pages current with their SKILL.md (`sourceSha`). Tone problems are warnings.
- `scripts/core.py`: shared code. `GROUPS` (the skills this site publishes, by home page group), `SKIP` (the ones it doesn't, and why), `GRUPO` (the group's sites on `/grupo/`, read from `brand/group.json`).
- `brand/grupo/renovaveis.svg`: the mascot, a white weathercock with solar panels for a tail, a battery and flowing water. It lives in Brand, like every site's: change it there. `site/static/icon.svg` is the same weathercock simplified for small sizes: eyes and beak, no cheeks, wattles or wing. After either changes, run `scripts/make_images.py` and commit the PNG and ICO.
- `brand/`: the group's kit (a git submodule of `CarregaErvilhas/Brand`, pinned to a release tag; Dependabot bumps it weekly). The build copies `grupo/`, `fonts/` and `vizinho.*` into `_site/`, and `checks.yml` runs `brand/check.py` on the result. A new site in the kit needs its colour in `site/base.html` (`.m-<id>`).
- `pages.yml` builds and publishes on every push to `main` and every Monday, so grants that open and close follow the calendar without a new commit. `dco.yml` and the `indexnow` job call workflows in `CarregaErvilhas/.github`, pinned by SHA (its `README.md`).

Stdlib Python only, except `make_images.py`. No CI step calls a model.

## Colours

Leaf green `#4d7c0f` is the site's colour (from the battery on the white weathercock); it meets 4.5:1 on light backgrounds and lifts to `#a3e635` on dark. Blue (`--go`, from the solar panels) is for the install buttons and the "O essencial" box; terracotta (`--sun-*`) only for the "Atenção" box. Leaf green and solar blue stay apart in the common kinds of colour blindness, so there is no separate palette for it.

## Rewriting after Voltaria changes (by hand, locally)

When Voltaria has significant changes, or Dependabot opens a `voltaria` bump:

- A bump PR fails `scripts/check.py` when a published skill changed. That failure is the alert: on its branch, `scripts/rewrite.py` lists the stale pages.
- Don't push the rewrite to Dependabot's branch: `dco.yml` would then run and reject Dependabot's commit. Use your own signed-off branch; Dependabot closes its PR once `main` has the new pointer.

1. `git -C voltaria fetch --tags origin && git -C voltaria checkout vX.Y.Z` (the submodule pointer moves; commit it with the pages).
2. `scripts/rewrite.py`: which pages are stale or missing, and which skills are new in Voltaria. Add each new one to `GROUPS` (it then needs its pt and en pages) or to `SKIP`. `scripts/rewrite.py diff <skill>`: what changed in that SKILL.md since its page was written.
3. For each stale or missing skill: read `agent/SYSTEM.md`, `agent/TOM.md`, the SKILL.md, the glossary and the current page. Write `content/pt/<skill>.md`, then `content/en/<skill>.md` from the pt page. A rewrite changes only what the skill changed.
4. `scripts/rewrite.py stamp <skill>...`. Then `scripts/check.py` until there are no errors.
5. Read each changed page next to its skill: no rule lost, none invented. `voltaria/docs/por-verificar.md` and `contradicoes.md` say what is still open: the page must show the doubt too.
6. One PR. Merge is the maintainer's.

Changing the voice means changing `agent/TOM.md` first, then the pages, never a page alone.

## Commands

```sh
git submodule update --init      # voltaria/ and brand/
scripts/build.py                 # _site/, facts as of today (--today YYYY-MM-DD to test dates)
scripts/check.py                 # what CI runs; --partial while pages are still being written
scripts/rewrite.py               # page status against the submodule
scripts/check_links.py --site _site --no-external
python3 -m http.server -d _site 8000   # preview (links are root-relative)
```

## Rules

- Never edit `voltaria/` or `brand/` here. Fixes to the knowledge go to Voltaria and fixes to the group's text or art go to Brand, by PR; this repo only moves the submodule pointers.
- Never write a price, amount or grant deadline in `content/`. Use `{{factos}}`, always with an `id` or a `series`.
- No recommended brands or installers, no affiliate links.
- Content is CC-BY-4.0 (derived from Voltaria). The credit line in the footer is required by the licence: don't remove it.
- The mascot, the name and the icons are the site's brand, outside the licences.
- Every commit is signed off (`git commit -s`, DCO; `dco.yml` checks PRs). No CLA. Content fixes go to Voltaria, not here (CONTRIBUTING.md).
- Public repo: no IPs, resource IDs, personal emails, cloud account names or people's names (except `.github/CODEOWNERS`).
