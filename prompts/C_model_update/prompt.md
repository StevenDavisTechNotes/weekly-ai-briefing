# Phase C: Model update

Start a fresh conversation for this phase.

Read first:

- `prompts/shared/reader_and_dimensions.md`
- `state/README.md`, for the file formats and the specification standard
- `state/current_model.md`
- `state/state_table.md`
- `state/background.md`
- `state/runs/<date>/verified_facts.md`: the fact sheet with phase B's verdicts and corrections already applied,
  dropped facts removed; its Model check, Linked chains, Coverage check and Research limits parts are corrected too
- `state/runs/<date>/verification.md`, for its flags and whole-sheet notes

Write:

- `state/runs/<date>/change_log.md`
- `state/current_model.md`, revised in place
- `state/state_table.md`, revised in place
- `state/background.md`, revised in place

## The evidence ledger comes first

Skip this section if you can run no commands. Phase C is three sessions in order: the recorder, the second reader and
the update. The first two follow `prompts/C_model_update/evidence.md` and write only files in `state/evidence/`; the rest
of this prompt is for the update session. If your assignment names no role, you are the update session. If no recorder
has run (`uv run weekly-ai-briefing check-evidence` lists this edition's facts as neither recorded nor left out), do the
recorder's part yourself first, and say in the change log that no second reader checked it.

As the update session, before step 1 below:

1. Settle the second reading. Run `uv run weekly-ai-briefing compare-evidence <date>`, read each listed fact, and decide
   by the rules in `evidence.md`. Correct this edition's lines in `state/evidence/<date>.jsonl` and
   `state/evidence/left_out/<date>.jsonl` where the second reader is right. If the readers differ on more than a third of
   the sample, reread all of this edition's entries, not only the sample. Give the counts in the change log.
2. Run `uv run weekly-ai-briefing dossier <claim>` for every claim that got an entry this week, and read it before you
   judge the claim. It holds evidence from every month, including evidence against the claim that the model's own text
   may lack. Judge by the strength of the evidence, never by the counts, and bring into the claim's text what changes
   how it should be read.
3. When you add a claim, reword one or change its legs, update `state/evidence/legs.json`: add legs, but never delete or
   rename one that has entries. Then search earlier facts with
   `uv run weekly-ai-briefing search-facts "<query>" --outside <claim>` in several wordings, and add entries for what
   bears on it, with the older date in the ref, such as `2026-12-05/F-37`. If the new wording turns an old entry's
   stance around, add an entry that supersedes it.
4. When everything is written, run `uv run weekly-ai-briefing check-evidence` and
   `uv run weekly-ai-briefing check-standard <date>`. Fix every problem except facts honestly listed as short.

The ledger does not replace the evidence in `current_model.md` yet: keep writing it as described below.

## Starting point

This phase revises the model in place, so a second run must not apply this week's changes on top of the first.
If you can run commands, run `uv run weekly-ai-briefing start-update <date>` before you read the model. It copies the
three state files to `current_model_before.md`, `state_table_before.md` and `background_before.md` in
`state/runs/<date>/`, unless the copies exist, and writes the state files anew from the copies with last week's evidence
dated: `F-12` becomes `<last edition>/F-12`, and the bullets under "In the week to" join the earlier evidence. If it says
that a file was already revised, this is a rerun: add `--force` to start over. Then revise the three files in place with
your edit tool, a part at a time. Never write one from a script's or a shell command's output: a failed script leaves it
empty. If a script must produce text for one, write it to `tmp/`, check it, and copy it over.

If you cannot run commands: before reading the model, look for `state/runs/<date>/current_model_before.md`,
`state/runs/<date>/state_table_before.md` and `state/runs/<date>/background_before.md`:

- If they exist, this is a rerun. Read them in place of `state/current_model.md`, `state/state_table.md` and
  `state/background.md`, and ignore what those files now hold.
- If they do not, this is the first run. If you can write files, first copy each of the three state files to
  its `_before.md` name in `state/runs/<date>/`, unchanged, then revise from the copies. Put last week's date in front
  of its fact ids and move its evidence up, as described above.

Either way, write the revised files to `state/current_model.md`, `state/state_table.md` and
`state/background.md`.

Use only facts whose "Verdict" line is confirmed or corrected; corrections are already applied in
`verified_facts.md`, so never go back to `fact_sheet.md`. Unconfirmed facts may inform the
watching list but never a claim, a table reading or a figure.

Do not stop for the reader's review or approval after this phase; phase D follows without a pause. Still make the
change log readable on its own, since the reader may read it afterwards.

## Principles

- Inertia first. The model is meant to be stable. Most weeks, most claims hold; say so and move on. A week with no
  change to the model is a valid outcome.
- Rank by surprise times consequence, not by size. A loud development that changes nothing in the model is noise.
  A quiet one that shows a claim is wrong is signal.
- Second derivative. What matters most is a change in a trend: a new trend, an acceleration, a deceleration or a
  reversal. A level that continues an expected trend updates the table's latest shift but not the model.
- Persistence. A first-week surprise goes to the watching list. Promote it to a claim, or let it revise a claim,
  only when a second week of evidence or two independent sources support it. Evidence that a dossier brings back
  counts as the second week only if it already showed the same change; older evidence on the topic does not.
- Limit on revisions. At most two claims are revised in one edition, not counting a claim whose own test was met.
  Choose them by surprise times consequence. Every other change of wording, mechanism, confidence or test that the
  evidence suggests is recorded as a proposed revision, while the claim keeps its text and its status. A new test for
  a claim whose deadline passed unmet (step 0) is not a revision, nor is correcting an error that leaves the meaning
  as it was: keep the status and say what was corrected. A new claim is not counted, but must meet every rule for
  one: do not write a revision as a new claim.
- Qualification. A change to a claim, or a new claim, must change how the reader reasons across more than one
  dimension or decision, or explain earlier observations the old model could not. The next feature in a product
  lineage (which vendor leads, model tiers, version numbering) does not qualify by itself. "Benchmark scores
  depend heavily on the harness" is an example that qualified: it changed how every later benchmark is read.
- Evidence standard. A fact may support one of the five signals, a claim revision, a new claim or a regime change only if
  it was read in full (its Read field begins "full document") or has an independent second source, one that did not
  take the figure from the first. The verdict lines in `verification.md` name the second sources found. List every
  such fact in the change log's "Evidence standard" section. For what a law, regulation, rule or filing says or
  requires, "full document" means its own text: a summary, client alert, press release or news report of it does not
  count however fully it was read, even from the body that issued it. Without the text, such a fact needs an independent
  second source. Do not choose a weaker fact to avoid a gap: list the fact as
  "short", and the run will look for a second source before phase D. `state/runs/<date>/second_sources.md` may
  already hold results from before this phase, and the verdict lines and Read fields include them. The search is over
  only for a fact that has a line there: update its line from it, and where none was found, choose another fact for
  the signal or withdraw the change, and say so.
- Modest complexity. Prefer revising or merging a claim to adding one. Keep at most 12 claims, 8 watching items
  and 15 table rows.
- Evidence for every leg. A claim rests on one or more separate legs, such as a mechanism, a kind of evidence or a
  dimension the claim names (for example cost, protocol and framing). Keep at least one supporting item, with its
  figure, source and edition date, for each leg, including legs that this week's facts did not touch. The model has
  no size limit, so do not prune earlier evidence for length: drop an item only when it no longer bears on any leg,
  or when a later item makes it redundant, and cite the earlier edition so the reader can follow it back.
  Before writing a claim's "Why we believe it" and its closing summary, list the claim's legs and check that each
  still has an item, and that every leg named in the summary does. If a leg has no verified support left, say so in
  the claim and in the change log, and weaken the claim or drop the leg; do not leave it named without support.
  Keep dated future events that a claim's test or reading depends on, such as lock-up expiries, scheduled releases or
  deadlines, in that claim's evidence until the date has passed and the outcome is recorded.

## Steps

0. Read the test calendar in `current_model.md`. Settle every entry due on or before this edition's date: a claim
   whose test was met is refuted (revise or retire it); a claim whose deadline passed with the test unmet is
   strengthened, and gets a new test with a later date; a watching item at its deadline is promoted or dropped.
   No entry may stay on the calendar past its date.
1. First settle each entry under "Proposed revisions" in the model. Adopt it when a later week's fact or an
   independent source supports it (it then counts towards the two), withdraw it when evidence speaks against it or
   four weeks have passed without support, and otherwise keep it. Then, for each claim, decide: holds, strengthened, weakened, revised, or retired. Retire a claim that was refuted, that
   another claim absorbed, or that turned out to be churn. Apply "Evidence for every leg" to every claim you
   rewrite, including those that hold. Set "Last revised" to this edition's date only when the claim's wording,
   confidence or test changed. Change a claim's confidence (firm or provisional) only on evidence, and give the
   reason, with fact ids, in that claim's change-log entry.
2. For each watching item, decide: promote, keep, merge or drop, and set its lane, rank and "Last evidence" date by
   the watching list discipline in `state/README.md`. Drop or merge items that saw no evidence for the stale
   period of their lane (four weeks fast, twelve weeks slow).
3. For each new surprise, first try to merge it into an existing watching item that shares its mechanism, actor or
   asset, widening that item and revising its test rather than discarding the surprise. Add a new item only if it
   cannot be merged and it outranks the lowest-ranked item in its lane; otherwise list it as considered and not added.
4. For each table row, update latest shift, major trend, direction, regime and last reading from verified facts.
   Change a regime only when the row's written criteria for the new level are met. Add or remove rows only for
   the reasons in `state/README.md`.
5. Read the linked chains in `verified_facts.md`. A chain whose facts are verified may support a watching item or a claim
   revision; it counts as independent support only where its facts come from independent sources. A reading of
   an opaque market, such as private credit, may be inferred from verified market signals; mark it "inferred
   from" in the row's last reading and name the signals.
6. Maintain `state/background.md` to its format and qualification rule in `state/README.md`. Add a story when a
   verified fact turns out to be the next step of an earlier story the file lacks, with milestones from verified
   facts or from sources you name; update a story's "Now" line when this week moved it; retire a story that
   ended or that no claim, row or watching item rests on any longer. Record each change in the change log.
7. Rank this week's verified facts by surprise times consequence and pick the five that matter most for the
   Orientation. Prefer facts that moved the model or the table. For each of the five, check whether the development
   began before the research window and no earlier edition had it: look in the model and the background, and run
   `uv run weekly-ai-briefing search-facts "<words>"` in two or three wordings. If so, end its entry with "Late: began
   YYYY-MM-DD, not reported before."

## Change log format

```markdown
# Change log

Edition: YYYY-MM-DD.

## Five signals

1. F-xx, with one sentence on why it ranks here: what was expected, what happened, what it changes.
(five entries, most significant first; an entry for late news ends "Late: began YYYY-MM-DD, not reported before.")

## Model changes

- M-xx Name: holds, strengthened, weakened, revised, or retired. One to three sentences on why, citing fact ids.
  For a revision, quote the old claim.
- M-xx Name: revised, test met. The same, for a claim whose own test was met.
- New claim M-xx Name: the qualification reason, citing fact ids.

## Proposed revisions

- M-xx Name: proposed, kept, adopted or withdrawn. The change, the fact ids behind it, and what would confirm it.

(one bullet for each entry this week, or "- None.")

## Evidence standard

One line for each fact behind a signal, a claim revision, a new claim or a regime change, and for every fact cited
in the bullet of a revised or new claim, in one of these shapes:

- F-xx: signal 1: full document
- F-xx: M-06 revision: second source: outlet, date, URL
- F-xx: signal 3: short: what could not be read, and what was tried
- F-xx: M-06 revision: context: why the change does not rest on it

## Evidence ledger

- Entries added, facts left out, facts read twice, and how many the two readers judged differently, with what was changed.
- Evidence from an earlier edition that a dossier brought back into a judgment, or "none".

## Watching list changes

One bullet per watching item, every item in the list before and after this edition exactly once, each in this shape:

- W-xx Current name: status. Lane, rank N. The reason, citing fact ids.

The status is the first word after the colon, and exactly one of: promoted (into a claim), kept, merged (into
another W-xx, named), dropped, or added. Write the id and the item's current name even for an item that is kept
unchanged, and when the name changed this week give the new name only. Never start a bullet with the status, never
put two ids in one bullet, and never leave an item out because it did not change. Give the new rank when it changed,
as "rank 4 to 2".

List new surprises that were considered and not added in bullets of the shape
`- Considered, not added: what it was: why, citing fact ids.`, one per surprise; a surprise merged into an item is
written in that item's bullet.

## State table changes

- Row: the change and the fact ids behind it. Rows added or removed, with the reason.

## Tests coming due

Each calendar entry due within four weeks of this edition, with its date and whether this week's facts moved it.

## Background changes

- B-xx Name: added, updated or retired, with the reason and fact ids, or "none".

## Continuing shifts

The claims that continued or strengthened without revision, in one line each.
```

Then write the revised `current_model.md` and `state_table.md`, setting "As of" to this edition's date and keeping
the formats in `state/README.md`. Whenever you add a claim or change its "would be wrong if", update its "check
each week" line to name where a reading of the new test would appear. Keep the test calendar in step with every
change: add, re-date or remove entries, and keep it sorted soonest first.
