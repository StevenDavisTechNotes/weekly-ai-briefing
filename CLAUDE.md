# CLAUDE.md

Weekly AI briefing generator: a four-phase LLM pipeline produces a markdown edition, which is then rendered to HTML,
voiced locally (Kokoro TTS + Whisper check), published to GitHub Pages/Releases, and emailed. Python >=3.14, managed
with `uv`.

## Commands (run from repo root)

```sh
uv run pytest                  # tests (tests/)
uv run ty check                # type check
uv run ruff format --check .   # formatting (drop --check to fix)
uv run ruff check .            # lint: E, F, I; line length 120
uv run pre-commit run --all-files   # all four of the above, as the commit hook runs them
npx cspell "**/*.md" "src/**/*.py"  # spelling; add legit new words to cspell.json
```

Before finishing a change, run ruff format/check, ty and pytest; the pre-commit hook enforces them.

Pipeline entry points:
- `uv run weekly-ai-briefing <command>` (same as `uv run python -m weekly_ai_briefing <command>`) is the only command
  line; `weekly_ai_briefing/__main__.py` only parses arguments and calls the library. Commands: `preflight` (before a run
  in the omp harness: each phase agent gets its model and effort), `generate` (phases A–D
  via the Claude API), `check`, `voice [--section N] [--no-check]`, `email`, `blogger`, `site`, `release`, `metrics`, `verified`,
  `sources`, `lexicon`, `mispronunciations`, the harness-run commands `fetch`, `check-draft`, `merge-drafts`,
  `check-quotes`, `merge-verdicts`, `checklist`, `thin-reads`, `state-pack`, `check-standard` and `check-edition-review` (used by phase A to D sessions, as their prompts say), and the history commands
  `reindex` (rebuild `state/history.sqlite` from every edition), `search "<FTS5 query>"` and `trend [row] [--watching]` (week-by-week state table rows and watching
  list) and `claims [id or name]` (status of each claim, watching item and story across runs' change logs), and the
  evidence ledger's `dossier <claim>`, `search-facts "<FTS5 query>"`, `check-evidence`, `sample-evidence` and
  `compare-evidence` (used by phase C), `start-update` (saves the state files and dates last week's evidence, used by
  phase C), `previous-edition` (the part of the previous edition phase D may read) and `clear-tmp` (empties `tmp/`);
  `--help` lists each one's options.
- `uv run weekly-ai-briefing release` — full publish flow, in order: pytest, edition rule check, edition check (if the run has one), voice generation
  (mp3s), Blogger conversion, `site` (upload mp3s as release assets, rebuild pages),
  git add/commit/push, wait for GitHub Pages (up to 10 min), email, history index update for the new edition,
  `mispronunciations` audit of the new audio, source-cache prune. It commits and pushes.

## Layout

- `src/weekly_ai_briefing/` — package; `__main__.py` is the command line, `config.py` the constants. Packages inside it,
  each importing only the ones listed before it: `pronunciation/` (`{Name|IPA}` markup, lexicon); `edition/` (file
  names, sections, bottom matter, rule checks); `audio/` (speech text, Kokoro, ffmpeg, Whisper, speech check,
  voicing, mispronunciation report); `rendering/` (markdown to HTML, Jinja2 `html_templates/`); `generation/` (the
  phase driver `phases`, `preflight`, `run_metrics`, `search_counts`, `source_cache`, `verified_facts`); `harness/`
  (mechanical steps for runs in an agent harness: `fetching`, `drafts`, `merging`, `quotes`, `verdicts`, `standard`,
  `checklist`, `state_pack`, `edition_review`); `history/` (SQLite full-text `index` of the editions,
  `facts` of the runs, the `evidence` ledger, its `second_reading` and
  `trend` timelines; derived, rebuildable); `publishing/` (Pages `site`, GitHub `releases`, `blogger`, `mail`, the
  `pipeline` behind `release`).
- `prompts/` — phase prompts (`A_research`, `B_verification`, `C_model_update`, `D_writing`,
  `bootstrap`, `background_seed`, `shared`). Its `README.md` describes the weekly run. Prompts are product code:
  edit deliberately.
- `state/` — mutable pipeline state (mental model, state table, background, pronouncers, `runs/<date>/`). Git history
  is the model's history. See `state/README.md` for file formats and which phase writes what; do not hand-edit
  files a phase owns unless asked.
- `editions/` — generated output per format (`markdown_format`, `html_format`, `blogger_format`, `mp3_format`, plus
  `gemini_version`, `extra_markdown`). `index.html` at root is the Pages index.
- `source_document_cache/` — gitignored cache of sources read by phase A.
- `state/history.sqlite` — gitignored search index built by `reindex`; never the source of truth.
- `models/` — Kokoro model files, not in git (see README for download).
- `tests/` — pytest, one `test_<module>.py` per module; those of `harness/` are in `tests/harness/`. `documents/` — design notes (`model_selection.md`).

## Conventions and gotchas

- `.env` holds `ANTHROPIC_API_KEY` and `GMAIL_APP_PASSWORD`. Never print, commit or copy its contents. Tests must
  not call the network, the Claude API, or send mail.
- Temporary files and scripts go in `tmp/` (gitignored, emptied by `clear-tmp`), never `/tmp`. Never write a file in
  `state/` straight from a script's output: write to `tmp/`, check it, then copy it.
- Edition dates are `YYYY-MM-DD` (publication date); filenames are `<date>-claude.md`; release tags are
  `ai-outlook-briefing-<date>`.
- mp3 files are too large for git; they live in GitHub release assets. Don't commit them.
- Pronunciation markup `{Name|IPA}` in briefing text: web/Blogger show the bare name, audio speaks the IPA.
- Publishing, releasing and emailing have external side effects: don't run them without being asked.
- Phase prompts and state files are consumed by LLMs run in fresh conversations; keep them self-contained.
- Match existing style: type-annotated, ruff-formatted, imports sorted, 120-column lines. The full Python style guide
  is `.github/instructions/coding-style.instructions.md` (`applyTo: "**/*.py"`, picked up automatically by GitHub
  Copilot); keep it consistent with this file.
- Dev environment may be WSL; the README's publish snippets use PowerShell/winget for the Windows side.
