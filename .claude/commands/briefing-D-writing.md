---
description: Weekly briefing phase D (writing). Argument: the edition date, YYYY-MM-DD (defaults to today).
---

Run phase D of the weekly briefing for the edition dated $ARGUMENTS (if no date is given, use today's date).
Follow `prompts/D_writing/prompt.md` exactly, reading every file it lists, with `<date>` set to
that edition date.
When the edition passes its check, run `uv run weekly-ai-briefing lexicon editions/markdown_format/<date>-claude.md`.
