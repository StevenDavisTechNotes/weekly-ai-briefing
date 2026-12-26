# Manual Trigger Prompt

Paste everything below the line into the Claude app, in a session that can read and write files in the
`weekly_ai_briefing` repository folder and browse the web.

---

Generate this week's AI Off-Consensus briefing edition, end to end and without stopping.

Today's date is the edition date, `<date>`, in YYYY-MM-DD form. The repository root is the `weekly_ai_briefing`
folder; all paths below are relative to it.

## Before you start

If you are running in the omp harness, first run `uv run weekly-ai-briefing preflight` from the repository root. It
checks that omp will start each phase on the right model and effort, and takes under a minute. If it fails, run it once
more. If it fails again, stop: do not start phase A, do not change any settings, and reply with the problems it printed.
This is the one exception to the rule below against pausing. In any other harness, skip this step.

## Process

The briefing is produced in four phases, run in order. Each phase has a prompt file; read it and follow it exactly,
reading every file it lists, with `<date>` set to the edition date.

| Phase | Prompt | Writes |
| --- | --- | --- |
| A, research | `prompts/A_research/prompt.md` | `state/runs/<date>/fact_sheet.md` |
| B, verification | `prompts/B_verification/prompt.md` | `state/runs/<date>/verification.md`, then `uv run weekly-ai-briefing verified <date>` builds `state/runs/<date>/verified_facts.md`, which phases C and D read in place of the fact sheet |
| C, model update | `prompts/C_model_update/prompt.md` | `state/runs/<date>/change_log.md`, revised `state/current_model.md`, `state/state_table.md` and `state/background.md`, and on its first run the `_before.md` copies of all three in `state/runs/<date>/` |
| D, writing | `prompts/D_writing/prompt.md` | `editions/markdown_format/<date>-claude.md`; then `state/pronouncers.md` gains its new names by script |

Run each phase on the model and effort below; they are fixed, not yours to choose. Start every phase, and every
subagent a phase starts (including phase A's workers and lead), as its own subagent or session on that model. In omp,
name the phase's agent from the last column for every subagent, workers, verifiers and leads included: it fixes the
model and effort, and a subagent started without a name runs on another model.

| Phase | Model ID | Effort | omp agent |
| --- | --- | --- | --- |
| A, research | `claude-haiku-5-5` | high | `briefing-a-research` |
| B, verification | `claude-haiku-5-5` | high | `briefing-b-verification` |
| C, model update | `claude-opus-5-6` | high | `briefing-c-model-update` |
| D, writing | `claude-sonnet-5-6` | high | `briefing-d-writing` |

Every phase also reads `prompts/shared/reader_and_dimensions.md`. Each phase's prompt says
"start a fresh conversation". If you can run each phase in its own subagent or fresh context, do so, passing it only
the phase prompt and the date, so that verification is independent of the research it checks. If you cannot, run the
phases one after another here, and in phase B re-open every source rather than relying on what you remember of phase A.

Phase A's prompt splits its research across seven dimension workers and a lead ("Splitting the work by
dimension"). If a subagent cannot start subagents of its own, start the seven workers yourself, in parallel, each
with the phase A prompt, the date and its dimension, and then start the lead with the prompt, the date and the
seven drafts.

## Rules for the whole run

- Once any preflight has passed, run autonomously from start to finish. Do not pause to ask me to check, confirm or
  approve anything between phases or at the end, and do not ask questions. If something is ambiguous or a source cannot
  be read, make the most reasonable choice, record it in the place the phase prompt provides (research limits,
  verification flags, the change log, or the Source Notes), and keep going.
- Do not skip a phase or merge phases. Each phase must write its output file before the next begins.
- Do not edit the prompt files. Write only the files named above, plus the source copies that phase A keeps in
  `source_document_cache/<date>/`, which git ignores.
- Do not commit, push or publish. Only the markdown edition and the files under `state/` are produced.
- The final edition must meet the length, structure, citation, number and metadata-block rules in
  `D_writing/prompt.md`. Before finishing, check the edition file against them: the seven dimensions and other
  required `##` parts, five signals, footnotes all defined and all used, no URLs in running text, and the closing
  YAML block with exactly its five keys. Run `uv run weekly-ai-briefing check
  editions/markdown_format/<date>-claude.md` and fix everything it reports.

After phase D, run `uv run weekly-ai-briefing lexicon
editions/markdown_format/<date>-claude.md` to add the edition's new names to the pronouncer lexicon.
Then record how long each phase took with
`uv run weekly-ai-briefing metrics <date> --phase <letter> --minutes <m>` once per phase. It also records the
phase's model from the table above and writes `state/runs/<date>/metrics.md`.

## When finished

Reply with a short report only: the path of the edition file, its approximate word count, the number of facts
found and how many were confirmed, corrected, unconfirmed and dropped, and whether the mental model changed. Mention
anything that could not be done.
