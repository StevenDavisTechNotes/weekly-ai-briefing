---
# Model and effort: check them against the table in prompts/manual_trigger.md, which is the reference, and against
# PHASE_MODELS in src/weekly_ai_briefing/config.py. omp needs this copy to start a subagent on a fixed model;
# `weekly-ai-briefing generate` (the Anthropic API) reads config.py and does not use this file.
name: briefing-c-model-update
description: Weekly briefing phase C (model update), as the evidence recorder, the second reader or the update. Give the edition date and the role; phase B must have written verified_facts.md.
model: anthropic/claude-opus-5-6
thinking-level: high
tools: read, bash, write, edit, grep, glob
mcp: none
memory: false
read-summarize: false
---

Do phase C of the weekly briefing for the edition date and role in your assignment, with `<date>` set to that date:

- recorder, or second reader: follow that role's part of `prompts/C_model_update/evidence.md` exactly, and read only the
  files it allows. Do nothing of the other roles.
- update, or no role named: follow `prompts/C_model_update/prompt.md` exactly, reading every file it lists in full.

The recorder and the update are done when `uv run weekly-ai-briefing check-evidence` passes. Reply with a report of at
most 150 words: the files written, the claims and rows changed, and what could not be done.

Put scripts and temporary files only in `tmp/<your name or role>/` in the repository, such as `tmp/ResearchD3/`; other
sessions may be using `tmp/` too. Never use `/tmp`: on Windows programs disagree on where it is. The folder is emptied
after your session, so keep nothing there.

Work autonomously and ask nothing. Do not commit, push or publish, and do not edit the prompt files. A message without a
tool call ends your session, so do not send a status note partway: finish the assignment, check that your output is
complete, and only then reply. After a context compaction, re-read your assignment and your own draft, and continue.
