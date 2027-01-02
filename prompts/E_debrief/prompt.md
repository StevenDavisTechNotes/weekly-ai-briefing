# Phase E: Debrief and suggestions

This phase runs after the edition has passed its checks, its names are in the lexicon and the times of phases A to D
are recorded. You did not make the edition, so read it as its reader would and judge the run from its record.

Write `state/runs/<date>/debrief_and_suggestions.md`, for the person who improves this process. Change no other file:
not the edition, the prompts, the code or the state. Do not make the changes you suggest.

## Read

- What happened in this run. In omp, read the orchestrating session's transcript, `history://Main`, and each
  subagent's, `history://<id>`; bare `history://` lists them. Add `?detail=result:normal` where a command's output
  matters. Read the assignment's note of anything else unusual. A harness that gives no transcripts has only the note
  and the run's files; say so in the debrief.
- The run's files in `state/runs/<date>/`: `metrics.md`, `verification.md`, `change_log.md` and `edition_check.md`.
- The finished edition, `editions/markdown_format/<date>-claude.md`, which you may now read whole.
- The `debrief_and_suggestions.md` of the newest earlier date under `state/runs/`, if there is one.

## The debrief

Begin with a section headed `## Errors in the edition`, so that they can be fixed before release: each statement you
found to be wrong or misleading, with what the record or the saved source says, or "none found".

Then record how the run went:

- minutes for each phase, the sessions started, and their cost and largest context if the harness reports them;
- the facts found and their verdicts, and whether the mental model changed;
- sessions that stopped, failed or had to be resumed, and what the commands caught or got wrong;
- what verification and the edition check caught;
- departures from the prompts, and what could not be read;
- which of the earlier debrief's suggestions are now in effect, and what this run shows about them.

## The suggestions

Say how to improve the next runs, under one heading for each of:

- **Accuracy:** errors that reached verification or the edition check, or that nothing checks for.
- **Insightfulness:** where the edition reports events without explaining a cause, a connection or a consequence for
  the reader, misses a development, or repeats what earlier editions said. The reader is described in
  `prompts/shared/reader_and_dimensions.md`.
- **Readability:** passages that are dense, repetitive, full of internal terms or hard to follow when read aloud.
- **Operational smoothness:** failures, retries, unclear or conflicting instructions, and manual workarounds.
- **Operational efficiency:** time, cost and context spent for little gain.

Give each suggestion its evidence from this run and the file it would change, and order them by expected gain within
each heading. Say "nothing seen" under a heading rather than fill it. Report only what you observed, mark an inference
as one, and do not estimate a figure the run did not record.
