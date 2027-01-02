# weekly-ai-briefing

Use Claude to generate a high information density weekly briefing

Read the briefings online: <https://stevendavistechnotes.github.io/weekly-ai-briefing/index.html> (GitHub Pages; the
[repository](https://github.com/StevenDavisTechNotes/weekly-ai-briefing) holds the source and the
[markdown editions](editions/markdown_format/)).

## Generating an edition

Each edition is produced in four phases (research, verification, model update, writing), each run in a fresh
conversation, by any agent harness or by `weekly-ai-briefing generate` through the Claude API. See [prompts/README.md](prompts/README.md) for
the weekly run, and [state/README.md](state/README.md) for the mental model and state table the phases maintain.

### Running the phases in omp

This section is only for the omp agent harness. `weekly-ai-briefing generate` calls the Anthropic API with the models in
`PHASE_MODELS` and needs none of it.

omp starts a subagent that has no agent name on the model of its `task` role, whatever the session's own model is. The
agents in `.omp/agents/` avoid that by fixing the model and effort of each phase: `briefing-a-research`,
`briefing-b-verifier` (phase B's slices),
`briefing-b-verification` (its lead), `briefing-c-model-update` and `briefing-d-writing`. They come with the repository; a new
machine also needs omp, an Anthropic login (`/login` in omp) and the settings below.

- Start omp from the repository root, so that it finds the agents and `.omp/config.yml`. That file sets
  `task.capEffortAtParent: false`; otherwise a subagent could not think harder than the session that started it.
- Run `uv run weekly-ai-briefing preflight` before a run; `prompts/manual_trigger.md` does so first. It fails when a
  user setting overrides or disables a phase agent, or when the files below disagree. Then it starts each agent with a
  one-word task and checks the model and effort it used, which costs a few small requests. Last, it runs one web search
  and warns, without failing, if Parallel did not answer it. Set `PARALLEL_API_KEY` in `.env` to avoid the rate limit
  of Parallel's keyless tier; `metrics.md` then shows which provider answered each of the run's searches.
- Name the agent for every subagent. One started without a name runs on the `task` role's model, which cannot be right
  for every phase.
- When a phase's model changes, change it in `prompts/manual_trigger.md`, `src/weekly_ai_briefing/config.py` and
  `.omp/agents/`. The preflight and `tests/test_preflight.py` fail if they differ.

omp's own settings are per machine, in `~/.omp/agent/config.yml` (on Windows `C:\Users\<you>\.omp\agent\config.yml`).
On a new machine, merge these keys into that file:

```yaml
modelRoles:
  task: anthropic/claude-sonnet-5-6:high # subagents started without an agent name
  default: anthropic/claude-sonnet-5-6
  slow: anthropic/claude-opus-5-6
  tiny: anthropic/claude-haiku-5-5:auto
  web: web/parallel # primary web_search provider
retry:
  fallbackChains:
    # Tried in order when Parallel fails, e.g. with HTTP 429 on its keyless tier. This list replaces omp's built-in
    # search fallbacks. It affects web_search only, not page fetches (`weekly-ai-briefing fetch` or reading a URL).
    web:
      - web/hosted # the active model's own web search; uses that provider's account
      - web/duckduckgo # last resort
defaultThinkingLevel: high
task:
  # Optional: lets a session choose a model for each subagent. The phase agents do not need it.
  perCallModel: "on"
  perCallModelAllow:
    - anthropic/claude-haiku-5-5
    - anthropic/claude-opus-5-6
    - anthropic/claude-sonnet-5-6
```

`perCallModelAllow` only narrows the choice: each model must also be the value of a role in that file. These settings
apply to every project on the machine. A repository's `.omp/config.yml` cannot turn `perCallModel` on.

## Kokoro model files

`weekly-ai-briefing voice` voices each section locally with [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx), so no
network or API key is needed for text-to-speech. The model files (about 190 MB) are not in git. Download them once
from the repository root:

```sh
mkdir models
curl -L -o models/kokoro-v1.0.fp16.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.fp16.onnx
curl -L -o models/voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin
```

The voice is set by `VOICE` in `src/weekly_ai_briefing/config.py`; any voice in `voices-v1.0.bin` works.

Each sentence is voiced on its own and, unless you pass `--no-check`, transcribed back with faster-whisper
(`large-v3` from the local Hugging Face cache). A word that sounds different from
the text (phoneme similarity under 0.85) gets its sentence voiced again, up to three times, keeping the best take.
Words still flagged are listed in `speech_check.md` beside the mp3 files; most are the transcriber's spelling, not the
voice, and none is changed automatically. Run voicing as `uv run weekly-ai-briefing voice`.

Names the engine would mispronounce are written in the briefing as `{Name|IPA}`. The web page and Blogger post show
the bare name, and the audio speaks the IPA at every mention of that name in the edition. A pronouncer whose
IPA holds a symbol the model doesn't know is skipped with a warning.

Other text-to-speech backends (OpenVINO GenAI on the Arc GPU and NPU, Qwen3-TTS) were benchmarked and did not beat
this CPU setup; see [documents/model_selection.md](documents/model_selection.md).

## Checking code quality

Run from the repository root. `pytest`, `ty`, `ruff` and `pre-commit` are in the `dev` dependency group. `ruff` is
configured in `pyproject.toml` (line length 120; rules E, F, I).

```sh
uv run pytest                      # tests (testpaths = tests)
uv run ty check                    # type check
uv run ruff format --check .       # formatting (drop --check to fix)
uv run ruff check .                # lint and import order (add --fix to fix)
```

Git runs `ruff format --check`, `ruff check`, `ty` and `pytest` before each commit through [pre-commit](https://pre-commit.com/) (`.pre-commit-config.yaml`).
After cloning, enable it once with `uv run pre-commit install`; run all hooks by hand with
`uv run pre-commit run --all-files`.

`cspell.json` holds the spelling dictionary for the briefing text and code; check with
`npx cspell "**/*.md" "src/**/*.py"` and add legitimate new names to its `words` list.

## Publishing

The mp3 files are too large to commit, so they are uploaded as assets of one GitHub release per edition
(tag `ai-outlook-briefing-<date>`). GitHub Pages serves `index.html` and `editions/html_format/`, whose pages play
the mp3s from those release assets. The weekly email is a single message linking to the edition's page, not the
audio. One-time setup: install the [GitHub CLI](https://cli.github.com/) (`winget install GitHub.cli`) and run
`gh auth login`. Each week, after the briefing text is generated:

```powershell
uv run --env-file .env weekly-ai-briefing release
```

`--env-file .env` loads `GMAIL_APP_PASSWORD` for the email step; the code does not read `.env` itself, so without it
`release` stops at the email.

`release` runs the tests, the edition rule check and, for an edition that has an `edition_check.md`,
`check-edition-review`, then voices, publishes, pushes, then waits for the edition page to return HTTP 200 before sending
the email (up to 10 minutes). It ends by transcribing the new audio to write `mispronunciations.md` beside the mp3 files
(see `mispronunciations --help`). If that
times out, rerun `uv run --env-file .env weekly-ai-briefing email` once the page is live.
`voice --section N` voices only some sections. `site --date YYYY-MM-DD` publishes an older edition;
`site --no-upload` only rebuilds the pages.
