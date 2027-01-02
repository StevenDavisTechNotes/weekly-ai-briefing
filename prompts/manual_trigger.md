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
A line starting "Warning:" is not a failure: carry on, and include it in the note you give phase E.

## Process

The briefing is produced in four phases, run in order. Each phase has a prompt file; read it and follow it exactly,
reading every file it lists, with `<date>` set to the edition date.

| Phase | Prompt | Writes |
| --- | --- | --- |
| A, research | `prompts/A_research/prompt.md` | `state/runs/<date>/fact_sheet.md` |
| B, verification | `prompts/B_verification/prompt.md` | `state/runs/<date>/verification.md`, then `uv run weekly-ai-briefing verified <date>` builds `state/runs/<date>/verified_facts.md`, which phases C and D read in place of the fact sheet |
| C, model update | `prompts/C_model_update/prompt.md` | `state/runs/<date>/change_log.md`, revised `state/current_model.md`, `state/state_table.md` and `state/background.md`, and on its first run the `_before.md` copies of all three in `state/runs/<date>/`; and this edition's files in `state/evidence/` |
| D, writing | `prompts/D_writing/prompt.md` | `editions/markdown_format/<date>-claude.md`; then `state/pronouncers.md` gains its new names by script |
| E, debrief | `prompts/E_debrief/prompt.md` | `state/runs/<date>/debrief_and_suggestions.md` |

Run each phase on the model and effort below; they are fixed, not yours to choose. Start every phase, and every
subagent a phase starts (including phase A's workers and lead), as its own subagent or session on that model. In omp,
name the phase's agent from the last column for every subagent, workers, verifiers and leads included: it fixes the
model and effort, and a subagent started without a name runs on another model.

| Phase | Model ID | Effort | omp agent |
| --- | --- | --- | --- |
| A, research | `claude-sonnet-5-6` | high | `briefing-a-research` |
| B, verification | `claude-opus-5-6` | high | `briefing-b-verification` |
| B verifiers, one per slice | `claude-sonnet-5-6` | high | `briefing-b-verifier` |
| C, model update | `claude-opus-5-6` | high | `briefing-c-model-update` |
| D, writing | `claude-sonnet-5-6` | high | `briefing-d-writing` |
| E, debrief | `claude-opus-5-6` | high | `briefing-e-debrief` |

Every phase also reads `prompts/shared/reader_and_dimensions.md`. Each phase's prompt says
"start a fresh conversation". If you can run each phase in its own subagent or fresh context, do so, passing it only
the phase prompt and the date, so that verification is independent of the research it checks. If you cannot, run the
phases one after another here, and in phase B re-open every source rather than relying on what you remember of phase A.

Before phase A, run `uv run weekly-ai-briefing checklist <date>`, which writes the sources each worker must open.

Phase A's prompt splits its research across seven dimension workers and a lead ("Splitting the work by
dimension"). If a subagent cannot start subagents of its own, start the seven workers yourself, in parallel, each
with the phase A prompt, the date and its dimension, and then start the lead with the prompt and the date; it finds the
drafts in `state/runs/<date>/research_drafts/`. Name the seven workers `ResearchD1` to `ResearchD7`.

A trial for the edition of 2027-01-09 only; in later editions, give no state pack. It repeats the 2027-01-02 trial,
which gave packs to dimensions 3 and 5, on two other dimensions. Before the workers start, run
`uv run weekly-ai-briefing state-pack <date> 2` and `uv run weekly-ai-briefing state-pack <date> 7`, and tell only the
workers of dimensions 2 and 7 to read their pack, `state/runs/<date>/research_drafts/state_D<n>.md`. In your note to
phase E, ask it to compare the workers of dimensions 2, 3, 5 and 7 between this run and 2027-01-02, with and without a
pack: cost, largest context, facts read in full out of facts kept, and facts the coverage check added to the dimension.

Before phase B, run `uv run weekly-ai-briefing state-pack <date> B`, which writes the state file its sessions read.
In phase B, likewise start one `briefing-b-verifier` for each slice of about 20 facts, with the slice and a number, and
then the lead, `briefing-b-verification`. The lead, the second sources and the edition check below all use
`briefing-b-verification`.

Run phase C as three subagents, one after another, each with the date and its role: the recorder, the second reader and
the update. The first two follow `prompts/C_model_update/evidence.md`, the last `prompts/C_model_update/prompt.md`.

### Checking what a subagent did

Subagents hand each other files, and reply to you only with a short report. A subagent can stop early and still look
finished, so judge its work by its output, never by its reply:

- Subagents keep temporary files in `tmp/`. Run `uv run weekly-ai-briefing clear-tmp` before each subagent or parallel
  group you start, but only when no other subagent is running: parallel ones share the folder.
- About five minutes after starting the phase A workers, run `uv run weekly-ai-briefing check-draft <date>
  --progress`, and tell any worker with no facts to write down what it has before reading on. Do the same once more five
  minutes later.
- After the phase A workers finish, run `uv run weekly-ai-briefing check-draft <date>`. For each draft with problems,
  send its worker the printed lines and have it finish; in omp, write them to `agent://<id>`. If it cannot be resumed,
  start a new worker on the same draft file. Do this at most twice for a draft, then go on and tell the lead what is
  missing. Notes need no action.
- After the phase A lead finishes, run `uv run weekly-ai-briefing check-draft <date>
  state/runs/<date>/fact_sheet.md`, and handle problems the same way.
- About five minutes after starting the verifiers, run `uv run weekly-ai-briefing merge-verdicts <date> --progress`,
  and tell any verifier without a verdict on file to write down those it has reached before going on. Do the same once
  more five minutes later.
- After the verifiers finish, start the lead. `merge-verdicts`, which the lead runs, names any fact without a verdict.
- After the phase B lead finishes, `uv run weekly-ai-briefing verified <date>` must run without an error.
- Then run `uv run weekly-ai-briefing thin-reads <date>`. If it lists facts, give those ids to a phase B subagent with
  the "Second sources for facts that matter" part of the phase B prompt, at most 20 to a subagent, one subagent after
  another since they share `verification.md`. Do this once, before phase C.
- After phase C's recorder and again after its update, `uv run weekly-ai-briefing check-evidence` must pass. After the
  second reader, `uv run weekly-ai-briefing compare-evidence <date>` must run; its differences are for the update to settle.
- After phase C's update, run `uv run weekly-ai-briefing check-standard <date>`. If it lists facts as short, start one
  phase B subagent with those fact ids and the "Second sources for facts that matter" part of the phase B prompt, then have the
  update session finish from `state/runs/<date>/second_sources.md` and the rebuilt `verified_facts.md`. Phase D starts only when `check-standard` passes.
- After phase D has written the edition, start a fresh phase B subagent for the edition check, with the date and
  `prompts/D_writing/edition_check.md`. Then have the phase D session, or a new one, settle the differences by the last part of that
  file. The edition is finished when `uv run weekly-ai-briefing check-edition-review <date>` and the `check` below pass.

Do not print drafts, the fact sheet or other long files into your own conversation, and do not repeat their content in
an assignment: name the path. Open a passage only when a check names it.

## Rules for the whole run

- Once any preflight has passed, run autonomously from start to finish. Do not pause to ask me to check, confirm or
  approve anything between phases or at the end, and do not ask questions. If something is ambiguous or a source cannot
  be read, make the most reasonable choice, record it in the place the phase prompt provides (research limits,
  verification flags, the change log, or the Source Notes), and keep going.
- Do not skip a phase or merge phases. Each phase must write its output file before the next begins.
- Do not edit the prompt files. Write only the files named above, phase E's debrief, the drafts in
  `state/runs/<date>/research_drafts/` and `state/runs/<date>/verification_drafts/`, and the source copies in
  `source_document_cache/<date>/` and temporary files in `tmp/`, both of which git ignores.
- Do not commit, push or publish. Only the markdown edition and the files under `state/` are produced.
- The final edition must meet the length, structure, citation, number and metadata-block rules in
  `D_writing/prompt.md`. Before finishing, check the edition file against them: the seven dimensions and other
  required `##` parts, five signals, footnotes all defined and all used, no URLs in running text, and the closing
  YAML block with exactly its five keys. Run `uv run weekly-ai-briefing check
  editions/markdown_format/<date>-claude.md` and fix everything it reports.

After the edition check is settled, run `uv run weekly-ai-briefing lexicon
editions/markdown_format/<date>-claude.md` to add the edition's new names to the pronouncer lexicon.
Then record how long each phase took with
`uv run weekly-ai-briefing metrics <date> --phase <letter> --minutes <m>` once for each of phases A to D. It also records the
phase's model from the table above and writes `state/runs/<date>/metrics.md`.

## Debrief and suggestions

Then start phase E in a `briefing-e-debrief` subagent, with the date and a short note of anything unusual you saw that
the transcripts and run files would not show, such as a manual workaround. Do not read its prompt yourself. It writes
`state/runs/<date>/debrief_and_suggestions.md` and changes nothing else. If you cannot start subagents, follow
`prompts/E_debrief/prompt.md` yourself.

## When finished

Reply with a short report only: the path of the edition file, its approximate word count, the number of facts
found and how many were confirmed, corrected, unconfirmed and dropped, whether the mental model changed, and the path
of the debrief. List the errors in the edition that the debrief's first section reports, so that they can be fixed before
release. Mention anything that could not be done.
