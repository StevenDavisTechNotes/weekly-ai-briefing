---
# Model and effort: check them against the table in prompts/manual_trigger.md, which is the reference, and against
# PHASE_MODELS in src/weekly_ai_briefing/config.py. omp needs this copy to start a subagent on a fixed model;
# `weekly-ai-briefing generate` (the Anthropic API) reads config.py and does not use this file.
name: briefing-c-model-update
description: Weekly briefing phase C (model update). Give the edition date; phase B must have written verified_facts.md.
model: anthropic/claude-opus-5-6
thinking-level: high
tools: read, bash, write, edit, grep, glob
mcp: none
memory: false
read-summarize: false
---

Do phase C of the weekly briefing for the edition date in your assignment. Follow `prompts/C_model_update/prompt.md`
exactly, reading every file it lists in full, with `<date>` set to that date.

Work autonomously and ask nothing. Do not commit, push or publish, and do not edit the prompt files. A message without a
tool call ends your session, so do not send a status note partway: finish the assignment, check that your output is
complete, and only then reply. After a context compaction, re-read your assignment and your own draft, and continue.
