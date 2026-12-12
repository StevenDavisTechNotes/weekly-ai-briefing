# weekly-ai-briefing

Use Claude to generate a high information density weekly briefing

Read the briefings online: <https://stevendavistechnotes.github.io/weekly-ai-briefing/index.html> (GitHub Pages; the
[repository](https://github.com/StevenDavisTechNotes/weekly-ai-briefing) holds the source and the
[markdown editions](editions/markdown_format/)).

## Generating an edition

Each edition is produced in four phases (research, verification, model update, writing), each run in a fresh
conversation, by any agent harness or by `generate_briefing_text.py` through the Claude API. See [src/weekly_ai_briefing/prompts/README.md](src/weekly_ai_briefing/prompts/README.md) for
the weekly run, and [state/README.md](state/README.md) for the mental model and state table the phases maintain.

## Kokoro model files

`email_briefing` voices each section locally with [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx), so no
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
voice, and none is changed automatically. Run voicing as `uv run python -m weekly_ai_briefing.email_briefing --voice`.

Names the engine would mispronounce are written in the briefing as `{Name|IPA}`. The web page and Blogger post show
the bare name, and the audio speaks the IPA at every mention of that name in the edition. A pronouncer whose
IPA holds a symbol the model doesn't know is skipped with a warning.

Other text-to-speech backends (OpenVINO GenAI on the Arc GPU and NPU, Qwen3-TTS) were benchmarked and did not beat
this CPU setup; see [documents/model_selection.md](documents/model_selection.md).

## Checking code quality

Run from the repository root. `pytest` and `ty` are in the `dev` dependency group; flake8 and isort are configured
(`setup.cfg`, `pyproject.toml`) but not locked, so run them through `uvx`.

```sh
uv run pytest                      # tests (testpaths = tests)
uv run ty check                    # type check
uvx flake8 src tests scripts       # lint: max line length 120, max complexity 10
uvx isort --check-only src tests scripts   # import order (drop --check-only to fix)
```

Git runs `ty` and `pytest` before each commit through [pre-commit](https://pre-commit.com/) (`.pre-commit-config.yaml`).
After cloning, enable it once with `uv run pre-commit install`; run all hooks by hand with
`uv run pre-commit run --all-files`. flake8 and isort are not hooked yet because the repository does not pass them.

`cspell.json` holds the spelling dictionary for the briefing text and code; check with
`npx cspell "**/*.md" "src/**/*.py"` and add legitimate new names to its `words` list.

## Publishing

The mp3 files are too large to commit, so they are uploaded as assets of one GitHub release per edition
(tag `ai-outlook-briefing-<date>`). GitHub Pages serves `index.html` and `editions/html_format/`, whose pages play
the mp3s from those release assets. The weekly email is a single message linking to the edition's page, not the
audio. One-time setup: install the [GitHub CLI](https://cli.github.com/) (`winget install GitHub.cli`) and run
`gh auth login`. Each week, after the briefing text is generated:

```powershell
uv run python scripts/publish_text.py
```

The script waits for the edition page to return HTTP 200 before sending the email (up to 10 minutes). If that
times out, rerun `uv run python -m weekly_ai_briefing.email_briefing --email` once the page is live.
`--voice --section N` voices only some sections. `publish --date YYYY-MM-DD` publishes an older edition;
`publish --no-upload` only rebuilds the pages.
