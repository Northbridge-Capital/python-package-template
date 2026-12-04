---
orphan: true
---

# Plan: the template on the org code rules

> **Status: built in the two pull requests below.**

## Goal

Every package created from this template starts on the same code rules as the org's other public
packages (cli-interview-kit, graftkit, databricks-external-access), so nothing has to be
retrofitted after the first release. Where those packages already enforce a rule, the template
copies their implementation rather than inventing its own.

## Non-goals

- Changing how the template is instantiated: `scripts/init.sh` keeps its arguments and its
  rename; only its closing message names the new sample model.
- Brand assets: the template stays free of logos and brand files.
- Repository governance: branch protection, environments and Pages stay in Terraform.
- Enabling CodeQL for generated repositories automatically: the Terraform GitHub provider has no
  resource for code scanning's default setup, so it is a checklist step.

## Today, measured

| Rule | Today | Missing |
|---|---|---|
| Types: `mypy --strict` on src and tests | basedpyright, strict on `src` only | mypy strict with the named flags, on `tests` too |
| Docstring test | AST check of `src/*.py` only: sections, private one-liners | length limits, the tests, nested definitions, class `Parameters`/`Raises`, `Field(description=...)`, one-line comments |
| One-line comment per lint rule group | `select` without comments | a comment per group |
| Tests mirror the source | `test_greeting.py` mirrors; `test_package.py` covers `__init__.py` | `test_init.py`, and the rule written down |
| Full runs in parallel | `pytest` | `pytest -n 4` (pytest-xdist) |
| Pydantic for data, frozen, validated copies | no models, no pydantic | `FrozenModel` with `replaced()`, a sample model |
| Fields described once | n/a | `Field(description=...)`, rendered by `docs/conf.py` |
| CONTRIBUTING | lean, single source, docs with code | the five design requirements, code style, test layout, comments |
| CodeQL | not mentioned | a setup step |
| `## For agents` | not mentioned | a step for the generated README |

## Design

The checks come from cli-interview-kit, the closest sibling (a library with a Sphinx reference):

- **mypy** replaces basedpyright: `[tool.mypy]` with `strict = true` plus the flags the code rules
  name, over `src` and `tests`; `just lint` and CI run `uv run mypy`.
- **`tests/test_docstrings.py`** is the kit's test with the package name swapped: it checks the
  package and the tests, the length limits (description 3 lines, module 2, entries 2, private
  one line of at most 100 characters), class `Parameters` for an own `__init__`, `Raises` last,
  pydantic fields described in `Field(description=...)`, and one-line comments.
- **CONTRIBUTING** gets the kit's sections: the five design requirements, code style, test
  layout, and the docstring and comment rules, worded for any package.
- **Models:** `src/package_name/_model.py` holds `FrozenModel` (frozen, `extra="forbid"`) with
  `replaced(**changes)`, the same three lines as the kit's. The sample API gains one model so
  the base has a consumer and every convention has an example: `greet()` returns a `Greeting`
  (`name`, `shout`, and a `text` property). `docs/conf.py` gets the kit's hook that lists a
  model's fields from their `Field` descriptions. pydantic becomes the one runtime dependency
  (`>=2.7`, the kit's lower bound); a package that never holds data can delete the base.
- **Setup checklist** (README, "Using this template"): enable CodeQL default setup (Settings,
  Code security, or `gh api -X PATCH repos/<owner>/<repo>/code-scanning/default-setup -f
  state=configured`), and write the README with a `## For agents` section (Provides, Concepts,
  Entry points).

## Pull requests

| # | Theme | Contents |
|---|---|---|
| 1 | build: the code rules' checks | this plan; mypy strict; the kit's docstring test; commented rule groups; `pytest -n 4`; `test_init.py`; CONTRIBUTING; the CodeQL and `## For agents` steps |
| 2 | feat: a frozen model base | pydantic; `_model.py` with `replaced()`; the `Greeting` sample; the `docs/conf.py` field hook; tests; docs |

## Decisions

1. **mypy, not basedpyright:** the code rules and every sibling package use mypy strict; one
   checker across the org.
2. **pydantic as a default dependency:** the code rules make pydantic the way to hold data, so
   the template starts with it; deleting it is one line for a package that holds none.
3. **One sample model:** the base needs a consumer, and the sample shows a model's docstring,
   `Field` descriptions and `replaced()` in one place.
