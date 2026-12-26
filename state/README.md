# Briefing state

This folder holds the mutable state of the weekly briefing: the reader's current mental model and the state
table it is measured against. Each phase prompt under `prompts/` says which of these files
it reads and writes. Git history of this folder is the history of the model.

| File | Written by | Purpose |
|---|---|---|
| `current_model.md` | bootstrap, then phase C each week | The mental model: a small set of claims, each with what would show it wrong, plus a watching list |
| `state_table.md` | bootstrap, then phase C each week | About 12 to 15 state variables with direction and regime, and the definition of each |
| `runs/<date>/fact_sheet.md` | phase A | The week's facts, one entry per fact, with source and source type |
| `runs/<date>/research_drafts/D<n>.md` | phase A, API route only | Each dimension worker's draft, before the lead merges them |
| `runs/<date>/verification.md` | phase B | A verdict on every fact, from re-reading its source, a correction block for each corrected fact, and fixes to the fact sheet's lead-written sections |
| `runs/<date>/verified_facts.md` | `weekly-ai-briefing verified`, after phase B | The fact sheet with each verdict added, dropped facts removed and every correction applied; phases C and D read it instead of the fact sheet, which is never edited after phase A |
| `runs/<date>/change_log.md` | phase C | What changed in the model and table this week, and why |
| `runs/<date>/current_model_before.md`, `runs/<date>/state_table_before.md` | phase C, on its first run | The model and table as they stood before this week's update; a rerun of phase C starts from them |
| `runs/<date>/metrics.md`, `runs/<date>/phase_usage.json` | `weekly-ai-briefing metrics`, after each phase | Counts of facts, verdicts, change types, source types, read types, site concentration and coverage lines, and minutes and model ID with effort suffix per phase |
| `background.md` | background seeding once, then phase C each week | The earlier stories the model rests on, so a new fact can be read as the next step of one |
| `pronouncers.md` | `weekly-ai-briefing lexicon`, after phase D | One IPA per name; phase D reads it so names sound the same every week |

Phase A also keeps a copy of each source it reads in `source_document_cache/<date>/` at the repository root. That
folder is not part of the state: git ignores it, and publishing deletes all but the two newest dates.

`<date>` is the publication date of the edition, in YYYY-MM-DD form. The briefing itself, written by phase D,
goes to `editions/markdown_format/<date>-claude.md` as before.

## `current_model.md` format

```markdown
# Current model

As of: YYYY-MM-DD

## Claims

### M-01 Three to eight word name

- Claim: one or two sentences stating what we believe and the mechanism behind it.
- Dimensions: the briefing dimensions it bears on.
- Introduced: YYYY-MM-DD. Last revised: YYYY-MM-DD, the edition date when the claim's wording, confidence or test
  last changed. Adding evidence to a claim that otherwise holds does not change it.
- Confidence: firm or provisional.
- Why we believe it: a bulleted list of evidence, one bullet per item, grouped by the claim's legs. Earlier
  evidence stays as one bullet per item with its figure, source and edition date; this week's evidence goes under
  an "In the week to <date>" bullet with nested bullets. Add counter-evidence under an "Against the claim" bullet.
  There is no length limit; keep every item that still bears on a leg of the claim, and keep the edition dates so
  the evidence can be traced back.
- Would be wrong if: an observable outcome, stated to the specification standard below.
- Check each week: the named pages, releases or series where a reading of that test would appear, so research can
  open each one directly.

## Watching

- W-01 Name. Lane: fast or slow. Rank: n. First seen YYYY-MM-DD. Last evidence YYYY-MM-DD. What surprised us, and what evidence would promote it to a claim or drop it.

## Test calendar

| Due | Item | What settles then |
|---|---|---|
| YYYY-MM-DD | M-xx or W-xx Name | the reading that settles its test, promotion or drop |

## Retired this quarter

- Name. Retired YYYY-MM-DD. One sentence on why: refuted, absorbed into another claim, or churn that never
  changed how we reason.
```

The test calendar lists every dated claim test and every watching item with a dated promotion or drop rule,
soonest first, with the due date taken from the item's own text. A claim or item with no date is not listed.

Keep at most 12 claims and at most 8 watching items. Claim ids are never reused. Clear "Retired this quarter" at
each quarterly review.

### Watching list discipline

The watching list is ranked and split into two lanes, so that it stays small without going stale.

- Rank: every item has a rank, 1 for the item most likely to change how the reader reasons, by surprise times
  consequence, as for claims. Rank runs across both lanes. Re-rank at every phase C run and list the items in rank order.
- Lanes: a fast-lane item has a dated test or a scheduled release that settles it within eight weeks of the current
  edition. A slow-lane item is structural: its test is more than eight weeks away or has no scheduled release.
  Research tests every fast-lane item each week and every slow-lane item in the first edition of each month, and any
  week a fact bears on one. At most five items may be in the fast lane.
- Staleness: "Last evidence" is the date of the latest verified fact that bore on the item. A fast-lane item with no
  evidence for four weeks is dropped, merged or moved to the slow lane. A slow-lane item with no evidence for twelve
  weeks is dropped or merged. An item whose test date passes is promoted or dropped, as for the calendar.
- Merge before discard: a new potential item is first tried against the existing items. When it shares an item's
  mechanism, actor or asset, widen that item instead, revise its test so that it still meets the specification
  standard, set its "Last evidence" to this week and re-rank it. Record the merge in the change log.
- Full list: a new item that cannot be merged enters only if it outranks the lowest-ranked item in its lane, which
  is then dropped or merged into another item. Otherwise record it in the change log as considered and not added,
  with its fact ids, so that the next run can reconsider it first.

## `state_table.md` format

```markdown
# State table

As of: YYYY-MM-DD

| Row | Latest shift | Major trend | Direction | Regime | Introduced | Takeaway |
|---|---|---|---|---|---|---|
| Short row name | what moved this week, or "none" | the trend over months, in a few words | accelerating, steady, decelerating or reversing | current level on the row's regime scale, or "n/a" | YYYY-MM-DD | one short sentence on what it means for the reader |

## Row definitions

### Short row name

- Measure: what is observed and where, precisely enough that two readers would agree on a reading.
- Regime scale: the ordered levels, each with written criteria, or "none" for a purely numeric row.
- Why it is in the table: the model claims it informs, by id.
- Last reading: the value or level, its date and its source.
```

Keep 12 to 15 rows that are as independent of one another as possible. Remove a row when it becomes too correlated
with another row or stops bearing on a briefing dimension, and record the removal in the change log.

## `background.md` format

```markdown
# Background

As of: YYYY-MM-DD

## B-01 Short story name

- Underlies: the claim ids, state-table rows and watching items that rest on it.
- Milestones:
  - YYYY-MM-DD: what happened, in one sentence. Source: outlet or author, title, date, URL.
  (three to six milestones, oldest first)
- Now: one or two sentences on where the story stands as of the "As of" date.
- Ends when: the observable outcome that would close the story, to the specification standard below.
```

A story belongs here only while it is still running, a current claim, row or watching item rests on it, and it began
before the research window. It goes back only as far as needed to explain a mechanism the model uses now. Keep at
most 12 stories, about 150 words each besides the sources. Story ids are never reused. The file is background: a
milestone is never cited as this week's evidence.

## Specification standard

Any checkable statement in these files (a claim's "would be wrong if", a row's measure, a regime's criteria) is
stated precisely enough that a prediction-market site could settle it: named actors or instruments, a threshold,
a date, and a resolution source.

## Source types

Every fact carries one of these source types:

- primary: filings, company releases, official statistics, regulator or central-bank documents, papers and
  preprints read directly.
- wire or trade: wire services, and established general, financial or trade press.
- analyst: sell-side, rating-agency or research-firm notes, read directly or as quoted.
- secondhand: any of the above known only through another outlet, a digest, or social media.

Digests and newsletters are for finding stories. Cite the original article they point to, or mark the fact
secondhand.

## Running the phases in an agent harness

- After each phase run `uv run weekly-ai-briefing metrics <date> --phase <letter> --minutes <m>`; it records the phase's model from `PHASE_MODELS` in `config.py`.
- Time a phase from its first subagent start to its output file being written; a restart after a rate limit or failure is not part of the phase time: subtract the wait.
- Subagent outputs read through `agent://` may begin with a byte-order mark: strip it (open with encoding `utf-8-sig`) before matching lines that start with "- F-".
- If a subagent fails with a rate-limit error (429), write to the same agent to restart it after the retry-after period rather than respawning, and say so in the run's notes.
- Models by phase are set in `PHASE_MODELS` in `src/weekly_ai_briefing/config.py` (and the table in `prompts/manual_trigger.md`). Start each phase's subagents with that model and effort. In omp, use the agents in `.omp/agents/` (`briefing-a-research` and so on), which fix both; `agent://<id>/model` accepts only agent kinds such as `task:high`, not a model ID. See "Running the phases in omp" in the root `README.md`. Haiku produced weaker phase C and D results in the 2026-12-05 run (see `state/runs/2026-12-05/phaseC_haiku` and `state/runs/2026-12-05/phaseD_run1_C_haiku_D_haiku`), so it is used only for A and B.
- After phase A, run `uv run weekly-ai-briefing sources --check <date>`; it lists Read fields without a valid status, named cache files that are missing, and two cache files for one URL.
- For phase B with parallel verifiers, give each a slice of about 20 consecutive facts for verdicts only; the lead runs the whole-sheet pass after merging (see the prompt).
