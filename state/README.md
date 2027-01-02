# Briefing state

This folder holds the mutable state of the weekly briefing: the reader's current mental model and the state
table it is measured against. Each phase prompt under `prompts/` says which of these files
it reads and writes. Git history of this folder is the history of the model.

| File | Written by | Purpose |
|---|---|---|
| `current_model.md` | bootstrap, then phase C each week | The mental model: a small set of claims, each with what would show it wrong, plus a watching list |
| `state_table.md` | bootstrap, then phase C each week | About 12 to 15 state variables with direction and regime, and the definition of each |
| `runs/<date>/fact_sheet.md` | phase A | The week's facts, one entry per fact, with source and source type |
| `runs/<date>/checklist.md` | `weekly-ai-briefing checklist`, before phase A | The sources research must open, from `prompts/A_research/standing_sources.md`, the claims, the rows and the calendar |
| `runs/<date>/edition_check.md` | phase D's checker, then its writer | The statements compared with the record, the differences found, and how each was settled |
| `runs/<date>/research_drafts/D<n>.md` | phase A | Each dimension worker's draft, before the lead merges them |
| `runs/<date>/research_drafts/state_D<n>.md` | `weekly-ai-briefing state-pack`, before phase A | One worker's smaller copy of the model, state table and background, when the run gives it one |
| `runs/<date>/research_drafts/duplicates.json` | phase A's lead | The draft facts to leave out: each id with the id kept instead, or null for noise; `merge-drafts` reads it |
| `runs/<date>/research_drafts/unplaced_notes.md` | `weekly-ai-briefing merge-drafts` | Model-check lines of the drafts that are about no single claim, row or watching item |
| `runs/<date>/verification_drafts/state.md` | `weekly-ai-briefing state-pack <date> B`, before phase B | The claims, their tests, the watching items and the state table without the evidence, which phase B reads in place of the model |
| `runs/<date>/verification_drafts/V<n>.md` | phase B, with parallel verifiers | Each verifier's verdicts, corrections and flags for its slice, before `merge-verdicts` joins them |
| `runs/<date>/verification.md` | phase B | A verdict on every fact, from re-reading its source, a correction block for each corrected fact, and fixes to the fact sheet's lead-written sections |
| `runs/<date>/verified_facts.md` | `weekly-ai-briefing verified`, after phase B | The fact sheet with each verdict added, dropped facts removed and every correction applied; phases C and D read it instead of the fact sheet, which is never edited after phase A |
| `runs/<date>/second_sources.md` | phase B, after phase C, when needed | Second sources for facts phase C relies on that were not read in full |
| `runs/<date>/change_log.md` | phase C | What changed in the model and table this week, and why |
| `runs/<date>/debrief_and_suggestions.md` | phase E | How the run went, and suggestions for accuracy, insightfulness, readability, smoothness and efficiency |
| `runs/<date>/current_model_before.md`, `runs/<date>/state_table_before.md`, `runs/<date>/background_before.md` | `weekly-ai-briefing start-update`, on phase C's first run | The model, table and background as they stood before this week's update; a rerun of phase C starts from them |
| `runs/<date>/metrics.md`, `runs/<date>/phase_usage.json` | `weekly-ai-briefing metrics`, after each phase | Counts of facts, verdicts, change types, source types, read types, site concentration and coverage lines, web searches by answering provider (omp runs only), and minutes and model ID with effort suffix per phase |
| `evidence/<date>.jsonl`, `evidence/legs.json` | phase C, recorder and update | The evidence ledger: what each edition's facts say for and against each claim; see "Evidence ledger" below |
| `evidence/left_out/<date>.jsonl` | phase C, recorder and update | Facts that name a claim but are no evidence on it, each with the reason |
| `evidence/second_readings/<date>.jsonl` | phase C, second reader | A second, blind judgment of a sample of the edition's facts; the files named by claim are samples of the backfill of 2026-12-26 |
| `background.md` | background seeding once, then phase C each week | The earlier stories the model rests on, so a new fact can be read as the next step of one |
| `pronouncers.md` | `weekly-ai-briefing lexicon`, after phase D | One IPA per name; phase D reads it so names sound the same every week |

Phase A also keeps a copy of each source it reads in `source_document_cache/<date>/` at the repository root, and phase
B its own live copies in the `verification` folder inside it. That folder is not part of the state: git ignores it, and publishing deletes all but the two newest dates.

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

## Proposed revisions

- M-xx Name. Proposed YYYY-MM-DD. The change, in one or two sentences. Rests on: <date>/F-nn. Confirmed by: what a later week would have to show.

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

A fact id without a date, `F-12`, is a fact of the edition named in "As of"; an older one has its edition's date in
front, `2026-12-19/F-12`. `start-update` adds the dates each week.

The test calendar lists every dated claim test and every watching item with a dated promotion or drop rule,
soonest first, with the due date taken from the item's own text. A claim or item with no date is not listed.

"Proposed revisions" holds the changes phase C would make but has not adopted: at most two claims are revised in one
edition unless a claim's own test was met. A later week's fact or an independent source adopts an entry; an entry
lasts at most four weeks. Leave the part out when it is empty.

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

## Evidence ledger

It covers every claim, from the first edition on. `evidence/<edition date>.jsonl` holds one JSON object to a line. Lines
of earlier editions are never changed, only superseded; an edition's own lines may be corrected until they are
committed. A fact has one entry for each leg it is evidence on. The rules for judging are in
`prompts/C_model_update/evidence.md`. The fields:

- `claim`, and `leg`: a claim id, and one of the names `evidence/legs.json` gives the separate things it rests on, or `test`
  for a reading of the claim's own test.
- `ref`: `F-nn`, a fact of that date's run (an older run's fact has its date in front, `2026-12-05/F-37`), or `E-nn`, evidence taken from the text of an edition older than the runs.
- `stance`: `supports`, `contradicts` or `mixed`, judged against the claim's wording when the entry was written.
- `weight`: `strong`, `moderate` or `weak`: how much likelier the fact is if the leg is true than if it is false, and
  how good its source is. A fact that would be as likely either way is not evidence and gets no entry.
- `event`: the underlying event, contract, dataset or decision. Reports of one event share a name and count once.
- `text`: one sentence that makes sense years later without the fact. `source`: a URL, or the outlet's name.
- `supersedes`, optional: the ids (`<claim>/<date>/<ref>/<leg>`) of entries this one shows to have been wrong.
  A replacement for the same fact and leg names the old entry in the same file and gets the next id, `.../<leg>/2`.

The commands, each with `--help`:

- `dossier M-08` prints a claim's evidence at a readable length: every reading of its test that does not support it and
  the latest that do, then a selection with places reserved for evidence against it, for each leg and for each month.
- `search-facts "<query>" --outside M-08` finds facts of any run not yet linked to the claim.
- `check-evidence` checks the entries, that every claim has legs, that every fact naming a claim is recorded or left out
  with a reason, and that no committed line was changed.
- `sample-evidence <date>` and `compare-evidence <date>` serve the second reader.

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

- After each phase run `uv run weekly-ai-briefing metrics <date> --phase <letter> --minutes <m>`; it records the phase's model from `PHASE_MODELS` in `config.py`, and for phase B also the verifiers' from `OMP_HELPERS`.
- Time a phase from its first subagent start to its output file being written; a restart after a rate limit or failure is not part of the phase time: subtract the wait.
- Subagent outputs read through `agent://` may begin with a byte-order mark: strip it (open with encoding `utf-8-sig`) before matching lines that start with "- F-".
- If a subagent fails with a rate-limit error (429), write to the same agent to restart it after the retry-after period rather than respawning, and say so in the run's notes.
- Models by phase are set in `PHASE_MODELS` in `src/weekly_ai_briefing/config.py` (and the table in `prompts/manual_trigger.md`). Start each phase's subagents with that model and effort. In omp, use the agents in `.omp/agents/` (`briefing-a-research` and so on), which fix both; phase B's slice verifiers have their own, `briefing-b-verifier` on the model in `OMP_HELPERS`; `agent://<id>/model` accepts only agent kinds such as `task:high`, not a model ID. See "Running the phases in omp" in the root `README.md`. Haiku produced weaker phase C and D results in the 2026-12-05 run (see `state/runs/2026-12-05/phaseC_haiku` and `state/runs/2026-12-05/phaseD_run1_C_haiku_D_haiku`), and its small context left phase A's research incomplete in the 2026-12-26 run, so no phase uses it now.
- Sessions hand each other files, not text. Judge a session by its output file, never by its reply or exit code: a session can stop early and still look finished. "Checking what a subagent did" in `prompts/manual_trigger.md` says what to run and when.
- The mechanical steps are commands, each printing only counts and problems: `fetch` (save a source's full text), `check-draft` (gaps and format of the drafts or the fact sheet), `merge-drafts`, `check-quotes` (quotations and figures missing from the saved sources), `merge-verdicts`, `thin-reads` (facts likely to matter that nobody has read in full), `state-pack` (a smaller starting file for one research worker, or for phase B) and `check-draft --progress` (how much each worker has written). Do not write scripts for these in a run; if one falls short, say so in the run's report so that it can be fixed here.
- After phase A, run `uv run weekly-ai-briefing sources --check <date>`; it lists Read fields without a valid status, named cache files that are missing, and two cache files for one URL.
- For phase B with parallel verifiers, give each a number and a slice of about 20 consecutive facts for verdicts only; the lead merges them with `merge-verdicts` and then runs the whole-sheet pass (see the prompt).
