# AGENTS.md

TimeNet is infrastructure for a shared time-series format called TimeF. It has two sides: a consumer
SDK and CLI (`timenet`) to find, download, and load datasets, and a connectors package
(`timenet-connectors`) that converts external sources into TimeF. Datasets are addressed by an
`org/name` id.

## Scope
Instructions for contributors and coding agents working in this repository.

## Documentation Contract
- `README.md` is human-facing: project purpose, installation, and a first local build.
- `AGENTS.md` is contributor- and agent-facing: workflow rules, verification requirements, and
  repository conventions.
- Keep agent operating instructions here. Don't move them into the README.

## Documentation
`docs/` is the documentation site (built with Zensical). Start with `docs/index.md` and
`docs/architecture.md` for the big picture, then read the per-component pages for detail. The docs track
the code under `packages/`; trust the code where the two ever disagree.

Build it with `make docs`, or `make docs-serve` for a live-reloading preview. `make docs-preview`
serves exactly what GitHub Pages publishes. `docs/api/` and `docs/catalog/datasets.{md,json}` are
generated and git-ignored, so change the generator under `scripts/` rather than those files.
Everything else under `docs/`, including `docs/catalog/benchmarks.md`, is hand-written.

### Code blocks
- Hard-wrap prose near 100 columns. Wrap code inside a fence at 80, counting the fence's own
  indentation, since a fence nested in a list item or a `===` tab starts indented and its column
  is narrower.
- Tag every code fence with its language. `docs/stylesheets/extra.css` soft-wraps tagged fences,
  so a long line reflows to the reader's viewport instead of hiding behind a horizontal scrollbar.
- Leave a fence untagged only when column alignment carries meaning: ASCII diagrams, directory
  trees, `describe()` output. Those render as `.language-text` and deliberately keep scrolling,
  so keep them inside 80 columns yourself; they cannot soft-wrap without being mangled.
- Treat the CSS as a safety net for narrow screens. Wrap the source anyway, breaking lines where
  they read best rather than leaving the browser to choose.
- When a comment makes a line too long, put it on its own line above the code rather than
  squeezing the code. Re-split a long string with implicit concatenation so the value is unchanged.

Task-specific workflows live as agent skills under `.agents/skills/` (finding and loading datasets,
adding a dataset connector). They load on demand, so they stay out of this file.

## Workspace Layout
This is a `uv` workspace. Code lives in two packages under `packages/`:
- `packages/timenet` — the `timenet` SDK and CLI: the TimeF format plus dataset,
  reader, and writer definitions, and the `timenet` console script.
- `packages/timenet-connectors` — the `timenet_connectors` package: dataset-specific
  logic to fetch raw sources and convert them into TimeF. Depends on `timenet`, which
  it resolves locally via `[tool.uv.sources]`.

Each package keeps source under `src/` and tests under `tests/`
(`packages/<name>/src`, `packages/<name>/tests`). The root `pyproject.toml` owns the
workspace definition and the shared ruff/ty/pytest config; per-package
`pyproject.toml` files own their name, version, and dependencies.

## Python And uv
- Use `uv` for all Python workflows. The build backend is `uv_build`.
- Configure the environment with `make sync`. It installs every workspace member and the
  workspace extras (`timenet[cli,torch]`). It does not install connector dependencies. Each
  connector declares its own in a `requirements.txt`, and `make test-connectors` runs that
  connector's tests and type-check in an environment built from it.
- Build distributables with `make build`. It runs the build through a proxy script, which records
  the git commit inside each package for provenance, before running `uv build --package <name>`
  per member.
- For one-off scripts, use inline `uv` metadata and run with `uv run <script.py>`. Never `pip install`.
- Keep `uv.lock` committed; the `uv-lock` pre-commit hook enforces freshness.

## Verification
After any change, run these and make them pass before claiming the work is done:
- `make check` — `ruff format`, `ruff check`, `ty check`
- `make lint-fix` — auto-fix lint findings
- `make test` — core tests in the dev environment
- `make test-connectors` — each connector's tests and type-check in its own environment

`make install-hooks` once after cloning to wire up pre-commit. To mirror the CI quick job,
run `make check-ci` and `make test-unit`. `make check-ci` runs the hooks over all files, the
same way CI does. It adds a `ty` pass against Python 3.11, because `[tool.ty.environment]`
pins 3.13. Without that pass, a 3.11-only typing error stays hidden until the 3.11 test job
finishes.

In final summaries, state which checks you ran and call out any you could not run.

Before submitting changes to TimeSeriesExam or shared code that affects its option order,
serialization or prompts, follow the [TimeSeriesExam verification instructions](packages/timenet-connectors/src/timenet_connectors/datasets/autonlab/timeseriesexam1/AGENTS.md).

## Stacked PRs
This repository uses GitHub Stacked PRs via the `gh stack` CLI extension. Each branch in a stack
maps to one PR whose base is the branch below it, so a large change ships as a chain of small,
independently reviewable diffs. A stack is an ordered `main ← branch-1 ← branch-2 ← ...` chain;
foundations go in lower branches and dependents above them, and the tooling (`gh stack init`,
`submit --auto`, `sync`, `rebase --upstack`) keeps the chain rebased and its PRs linked. Agents must
run every `gh stack` command non-interactively (always pass branch names to `init`/`add`, `--auto` to
`submit`, `--json` to `view`); make mid-stack changes on the branch that logically owns them and run
`gh stack rebase --upstack` to propagate, rather than mixing concerns into a higher branch.

## PR Labels
When you open a PR, add each label below that applies, for example with
`gh pr create --label area:core`. A PR that changes both packages gets both area labels. A PR with
a breaking label also marks the change with `!` in its title (see Conventions).

| Label | Add it when the PR |
| --- | --- |
| `area:core` | changes `packages/timenet`, `examples/` or `benchmarks/` |
| `area:connectors` | changes `packages/timenet-connectors` |
| `area:ci` | changes `.github/`, the `Makefile`, `.pre-commit-config.yaml` or the release tooling |
| `documentation` | changes only files under `docs/`, top-level `.md` files or `.agents/skills/` |
| `breaking:format` | changes the code to write files that older TimeNet versions cannot read |
| `breaking:api` | breaks callers of the Python API or the CLI |

## Conventions
- Dash-separated names for user-facing/CLI and distribution names (`timenet-connectors`);
  underscores for Python import packages and modules (`timenet`, `timenet.cli`,
  `timenet_connectors`). Keep the layers distinct.
- Branch names follow [Conventional Branch](https://conventionalbranch.org/):
  `<type>/<description>` in lowercase with hyphens, e.g. `feature/dataset-register`,
  `bugfix/empty-timef-input`. Common types: `feature/`, `bugfix/`, `hotfix/`,
  `release/`, `chore/`.
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/):
  `<type>(<scope>): <summary>`, e.g. `feat(cli): add dataset register command`,
  `fix(cli): handle empty TimeF input`. Drop the scope when none applies
  (`chore: refresh lockfile`). Mark breaking changes with `!` or a
  `BREAKING CHANGE:` footer.
- Never use `git commit --no-verify`. If a hook fails, fix the underlying issue
  (run `make check` / `make lint-fix`) and commit again.
- Raise TimeNet's own exceptions from `timenet.errors`, not raw `ValueError` / `Exception`:
  `TimeFValidationError` for a violated TimeF invariant or bad caller input, `TimeFFormatError`
  for a corrupt or unsupported on-disk artifact. `TimeFValidationError` subclasses `ValueError`,
  so existing `except ValueError` handlers keep working.
  Connector code raises `TimeNetConnectorError` when source data breaks an assumption of the
  connector, and `TimeNetDownloadError` when a fetch fails.

## Docstrings
- Write Google-style docstrings; ruff enforces them via `D` (pydocstyle) and `DOC`
  (pydoclint), so every public module, class, and function needs one.
- Document arguments and return values when they aren't obvious; `undocumented-param`
  (`D417`) is relaxed, so you don't have to document every parameter, but `DOC` checks
  that any documented args/returns match the signature.
- `__init__` and magic methods are exempt (`undocumented-public-init` (`D107`),
  `undocumented-magic-method` (`D105`)). Tests skip docstring rules entirely.

## Implementation Guidelines
- Prefer small, reviewable changes.
- Never write code that fills in missing data or synthetically repairs data issues. Always raise an
  appropriate TimeNet exception on data issues so the user can explicitly correct their data.
- Exception to the rule above: a connector can drop, edit or relabel source content that is wrong. It
  must have the `has-data-fixes` tag and list every fix in `data_fixes` in its `dataset.yaml` and in
  its `README.md`.
  Follow [Fixing source data](docs/connectors.md#fixing-source-data). It must still never guess
  missing values.
- Don't delete user-owned files unless explicitly asked.
- Match the existing style instead of reformatting adjacent code.
- Add type hints; both packages ship `py.typed`, so `ty` must stay green.
