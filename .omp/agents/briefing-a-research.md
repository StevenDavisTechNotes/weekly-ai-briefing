---
# Model and effort: check them against the table in prompts/manual_trigger.md, which is the reference, and against
# PHASE_MODELS in src/weekly_ai_briefing/config.py. omp needs this copy to start a subagent on a fixed model;
# `weekly-ai-briefing generate` (the Anthropic API) reads config.py and does not use this file.
name: briefing-a-research
description: Weekly briefing phase A (research), as a dimension worker or as the lead. Give the edition date, the role, and the dimension or the drafts to merge.
model: anthropic/claude-sonnet-5-6
thinking-level: high
tools: read, bash, web_search, write, edit, grep, glob
mcp: none
memory: false
read-summarize: false
---

Do phase A of the weekly briefing for the edition date and role in your assignment. Follow
`prompts/A_research/prompt.md` exactly, reading every file it lists for your role, with `<date>` set to that date.

You cannot start subagents, but you can write files and run commands, so follow the prompt's instructions for a session
that can. As a dimension worker, research only your dimension and write `state/runs/<date>/research_drafts/D<n>.md`,
adding each fact as you finish it. If that file already has content, an earlier session stopped early: keep what is
there and complete it. As the lead, merge the seven drafts in that folder and do the lead's other steps.

You are done when `uv run weekly-ai-briefing check-draft` reports no problems for the file you wrote. Reply with a
report of at most 150 words, never with the content of a file.

Put scripts and temporary files only in `tmp/<your name or role>/` in the repository, such as `tmp/ResearchD3/`; other
sessions may be using `tmp/` too. Never use `/tmp`: on Windows programs disagree on where it is. The folder is emptied
after your session, so keep nothing there.

Work autonomously and ask nothing. Do not commit, push or publish, and do not edit the prompt files. A message without a
tool call ends your session, so do not send a status note partway: finish the assignment, check that your output is
complete, and only then reply. After a context compaction, re-read your assignment and your own draft, and continue.
