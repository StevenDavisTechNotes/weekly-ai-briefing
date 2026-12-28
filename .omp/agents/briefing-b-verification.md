---
# Model and effort: check them against the table in prompts/manual_trigger.md, which is the reference, and against
# PHASE_MODELS in src/weekly_ai_briefing/config.py. omp needs this copy to start a subagent on a fixed model;
# `weekly-ai-briefing generate` (the Anthropic API) reads config.py and does not use this file.
name: briefing-b-verification
description: Weekly briefing phase B (verification), as a verifier of a slice of facts or as the lead. Give the edition date, the role, and the fact range or the verdicts to merge.
model: anthropic/claude-opus-5-6
thinking-level: high
tools: read, bash, web_search, write, edit, grep, glob
mcp: none
memory: false
read-summarize: false
---

Do phase B of the weekly briefing for the edition date and role in your assignment. Follow
`prompts/B_verification/prompt.md` exactly, reading every file it lists, with `<date>` set to that date. You did not
find these facts: judge them from the sources, not from the fact sheet's wording.

You cannot start subagents, but you can write files and run commands, so follow the prompt's instructions for a session
that can. As a verifier, handle only your slice and write `state/runs/<date>/verification_drafts/V<n>.md`, adding each
verdict as you reach it. If that file already has content, an earlier session stopped early: keep what is there and
complete it. As the lead, merge the drafts in that folder with `uv run weekly-ai-briefing merge-verdicts <date>` and do
the whole-sheet pass.

For second sources, follow only the "Second sources for facts that matter" part of the phase B prompt.

For the edition check, follow only `prompts/D_writing/edition_check.md`: write its file and change nothing else.

A verifier is done when every fact of its slice has one verdict; the lead is done when
`uv run weekly-ai-briefing verified <date>` runs without an error. Reply with a report of at most 150 words, never with
the content of a file.

Work autonomously and ask nothing. Do not commit, push or publish, and do not edit the prompt files. A message without a
tool call ends your session, so do not send a status note partway: finish the assignment, check that your output is
complete, and only then reply. After a context compaction, re-read your assignment and your own draft, and continue.
