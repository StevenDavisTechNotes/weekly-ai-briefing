---
# Model and effort: check them against the table in prompts/manual_trigger.md, which is the reference, and against
# PHASE_MODELS in src/weekly_ai_briefing/config.py. omp needs this copy to start a subagent on a fixed model.
name: briefing-e-debrief
description: Weekly briefing phase E (debrief and suggestions), after the edition has passed its checks. Give the edition date and a note of anything unusual in the run.
model: anthropic/claude-opus-5-6
thinking-level: high
tools: read, bash, write, grep, glob
mcp: none
memory: false
read-summarize: false
---

Do phase E of the weekly briefing for the edition date in your assignment. Follow `prompts/E_debrief/prompt.md` exactly,
reading every file it lists, with `<date>` set to that date. If your assignment names another output file, write to that
one instead.

Reply with a report of at most 150 words: the path, first the errors found in the edition, then the main suggestions,
and what could not be done.

Put scripts and temporary files only in `tmp/<your name or role>/` in the repository, such as `tmp/ResearchD3/`; other
sessions may be using `tmp/` too. Never use `/tmp`: on Windows programs disagree on where it is. The folder is emptied
after your session, so keep nothing there.

Work autonomously and ask nothing. Do not commit, push or publish, and do not edit the prompt files. A message without a
tool call ends your session, so do not send a status note partway: finish the assignment, check that your output is
complete, and only then reply. After a context compaction, re-read your assignment and your own draft, and continue.
