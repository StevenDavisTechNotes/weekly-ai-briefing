---
applyTo: "**/*.py"
---

# Coding Style Guide

Python 3.14 managed by `uv`. `src` is the import root (package `weekly_ai_briefing`). Do not use relative imports.

## Formatting

- Line length 120. `ruff format` formats; `ruff check` lints (rules E, F, I). Run both rather than hand-formatting.
- Imports: sorted by ruff's `I` rule. Order: standard library, third party, then first-party (`weekly_ai_briefing`). Do not hand-order.
- Indent with 4 spaces, never tabs.
- Double quotes for strings. f-strings over `%` or `.format`.
- Lists (including argument lists, parameter lists, and other collection literals) that do not fit on one line, or have
  more than one item, go one item per line with a trailing comma. The trailing comma makes `ruff format` keep them
  exploded.
- `ty` is the type checker (`uv run ty check`). Do not edit generated output under `editions/` or cached sources in
  `source_document_cache/`.

## Types and data

- Annotate every function signature and non-obvious variable. Use `X | None` and handle `None` explicitly.
- Data structures: `@dataclass` (frozen where practical) or pydantic `BaseModel`. Transform immutably
  (`dataclasses.replace`) instead of mutating.
- Validate external data (files, API responses, LLM output) with `assert` or a clear exception naming the offending
  value. Do not add defensive checks for states internal code cannot produce.
- Add a debug-friendly `__repr__` to non-dataclass domain classes.

## Naming and structure

- `snake_case` functions, variables, modules; `PascalCase` classes. Constants are `UPPER_SNAKE` at module level; do not
  leave magic numbers or strings inline. Shared settings belong in `config.py`.
- Calls to functions with more than one argument should prefer named (keyword) arguments over positional ones, for
  clarity. Positional is fine for a single obvious argument or well-known idioms.
- Small single-purpose functions with a docstring that says what, not how. Public module-level helpers beat nested
  closures.

## Tests

- pytest, one `tests/test_<module>.py` per module. Tests must not call the network, the Claude API, or send mail.

## Spelling

cspell is part of the definition of done (`npx cspell "**/*.md" "src/**/*.py"`). Domain words or identifiers it rejects
go in `cspell.json`.

## Comments and docs

- Comment why, not what. Keep a short header comment on scripts and modules with non-obvious purpose.
- When user-visible behavior changes, update `README.md`. Keep `CLAUDE.md` consistent with this file.

## Before finishing

`uv run ruff format .`, `uv run ruff check .`, `uv run ty check`, `uv run pytest`.
