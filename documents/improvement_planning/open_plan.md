# Plan: a smoother, more informative and more certain weekly run

Written 2026-12-26, after that day's edition; completed items were removed on 2027-01-02, and the rest keep their
numbers. Items marked **decision** change the model table or a phase prompt and need the owner's approval.

## Open items

### 5. Give each research worker only what it needs (decision)

- `state-pack` writes one dimension's extract. It is a trial for dimensions 3 and 5 in the 2027-01-02 run only.
- Left to do: judge the trial (see below), then change the phase A prompt so all workers read their extract and only the
  lead reads the full state files, or drop the packs.
- Done when: each worker's starting material is under about 25,000 tokens and no claim is left unassigned.

### 6. Shorten the model file (decision, later)

- Problem: `current_model.md` grew from about 18,600 to 24,500 words in one week, and about 72 percent of it is evidence.
  Keeping only recent weeks would let a run of similar headlines push out evidence that matters months later. The
  evidence ledger now holds that evidence.
- Next, after one or two editions with the ledger: `current_model.md` keeps each claim, its test and its strongest
  evidence for and against each leg, at about 10,000 words in all; and a fresh session audits each claim against its
  whole ledger once a quarter.
- Counts of entries never set a claim's confidence: research looks for evidence on our own claims, so support is easier
  to collect than contradiction.
- Later, only if explicit links and word search miss relevant older facts: a small local embedding model, with its
  vectors in SQLite.
- Done when: the model file stays within budget for four editions, and an audit finds no important evidence missing.

### 8. Make verification more independent

- Phase B has an Opus lead and Sonnet slice verifiers in omp; `generate` still runs all of it on Opus. All are the same
  vendor's models, so they may share some of phase A's mistakes. The next step is another vendor's model.
  `openai-codex/gpt-5.6-terra` was considered, but OpenAI retired it from Codex on 2026-12-23, and omp did not offer its
  successor, GPT-6.1 Terra, on 2026-12-26. Look again with `omp models openai-codex`.
- That step needs a change first: the preflight and its test assume Anthropic models. Choose any fallback model at the
  start of a run, not in the middle, and record which one ran.
- Tried 2026-12-27 and 28, outside omp, with `agy` at high effort, on the rerun's fact sheet in a scratch copy
  without Opus's verdicts. Phase B stayed on Anthropic.
  - `gemini-4-neon-high`: 17 minutes. It corrected 12 of 131 facts against Opus's 55, all among Opus's. Of the 43 it
    passed that Opus corrected, 6 changed only the Read field; two fresh Sonnet sessions judged the other 37: 14 real
    errors, 21 harmless fixes, 2 where Opus was wrong. One run used about 87 percent of the five-hour quota and 23
    percent of the weekly one.
  - `gemini-4-carbon-high`: quality untested. It used the whole five-hour quota and 28 percent of the weekly one in 6
    minutes and wrote no verdict. Stopped as too expensive.
  - Untested idea: Neon checks every fact and Opus rechecks only signals, claim tests and facts labelled above
    "level only". A serious error in an ordinary fact would still get through.
- Done when: phase B runs on another vendor's model, or a run shows that Opus is independent enough.

## To confirm in a run

Built, but their effect is not yet shown:

- A worker that stops early is caught by `check-draft` and completed (item 3).
- A run completes all four phases on the right models with no improvised scripts (item 2).
- Phase B corrects fewer quotations and figures than the run before, and `check-quotes` raises few false alarms (item 7).
- The share of the other briefing's developments already found rises above the 14 of 61 of 2026-12-19 (item 10).
- The merged fact sheet is within 100 facts, and no dimension was padded to reach its floor (item 11).

## Suggested order

1. Run the 2027-01-02 edition, and compare its cost, full reads and revisions with the table in
   `state/runs/2026-12-26/debrief_and_suggestions.md`.
2. Judge the trial of smaller state packs (item 5) from omp's session files and the two drafts: cost, largest context
   and full reads of `ResearchD3` and `ResearchD5` against 2026-12-26 (D3 about $4.95 and 523,000 tokens; D5 about $6.69
   and 561,000 tokens), and against that week's change in the other five workers.
3. Compare phase B's cost with Sonnet verifiers (about $25 expected, against $41 all on Opus), and count the errors that
   the edition check or a reader finds (item 8).
