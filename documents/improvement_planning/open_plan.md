# Plan: a smoother, more informative and more certain weekly run

Written 2026-12-26, after that day's edition; completed items were removed on 2027-01-02, and the rest keep their
numbers. Updated 2027-01-02, after that day's edition and the changes its debrief led to. Items marked **decision**
change the model table or a phase prompt and need the owner's approval.

## Open items

### 5. Give each research worker only what it needs (decision)

- `state-pack` writes one dimension's extract. Trials: dimensions 3 and 5 in the 2027-01-02 run, and dimensions 2 and 7
  in the 2027-01-09 run.
- The first trial only hints at a saving: 4.62 and 4.20 dollars for the two workers, against 5.15 to 6.23 for the other
  five, but the dimensions differ.
- A pack may not be small enough, whatever the trial shows. On 2027-01-02, D2's was about 14,500 tokens and D7's about
  44,000 (estimated from character counts). D7 needs a shorter model (item 6) or a tighter pack.
- Left to do: judge both trials (see below), then change the phase A prompt so all workers read their extract and only
  the lead reads the full state files, or drop the packs. Decide together with item 6.
- Done when: each worker's starting material is under about 25,000 tokens and no claim is left unassigned.

### 6. Shorten the model file (decision, after the 2027-01-09 edition)

- Problem: `current_model.md` grew from about 6,100 words before the 2026-12-05 update to 31,900 after the 2027-01-02
  one, of which about 28,000 are in the claims, mostly evidence. Keeping only recent weeks would let a run of similar
  headlines push out evidence that matters months later. The evidence ledger now holds that evidence.
- Since 2027-01-02, phase B reads a state pack instead of the whole model. Research, the model update and writing still
  read it whole.
- Next: the owner decided on 2027-01-02 to run 2027-01-09 as things stand, and then to decide, using that run's costs and
  two editions of the ledger. The proposal: `current_model.md` keeps each claim, its test and its strongest evidence for
  and against each leg, at about 10,000 words in all; and a fresh session audits each claim against its whole ledger
  once a quarter.
- Counts of entries never set a claim's confidence: research looks for evidence on our own claims, so support is easier
  to collect than contradiction.
- Later, only if explicit links and word search miss relevant older facts: a small local embedding model, with its
  vectors in SQLite.
- Done when: the model file stays within budget for four editions, and an audit finds no important evidence missing.

### 8. Make verification more independent (parked)

- Parked on 2027-01-02: the models tested so far were no better. Kept open because a better one may appear during 2027.
- Phase B has an Opus lead and Sonnet slice verifiers in omp; `generate` still runs all of it on Opus. All are the same
  vendor's models, so they may share some of phase A's mistakes. The next step is another vendor's model.
  `openai-codex/gpt-5.6-terra` was considered, but OpenAI retired it from Codex on 2026-12-23, and omp did not offer its
  successor, GPT-6.1 Terra, on 2026-12-26 or 2027-01-02. Look again with `omp models openai-codex`.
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
- Not yet measured: what the Sonnet verifiers miss. Giving one slice to both Sonnet and Opus would show it.
- Done when: phase B runs on another vendor's model, or a run shows that Opus is independent enough.

## To confirm in a run

Built, but their effect is not yet shown:

- A worker that stops early is caught by `check-draft` and completed (item 3). No worker stopped early on 2027-01-02.
- A run completes all four phases on the right models with no improvised scripts (item 2). On 2027-01-02 the update
  session's own script emptied the model file; `start-update` now does that step.
- Phase B corrects fewer quotations and figures than the run before (item 7). It got worse on 2027-01-02: corrections to
  a fact's text, figures or quotation touched 31 of 95 facts, against 26 of 131 on 2026-12-26. Nothing changed since
  aims at this, so if 2027-01-09 is still near a third, make it an item.
- `check-quotes` raises few false alarms (item 7). It gave only false alarms on 2027-01-02; since fixed, and on that
  run's files it now lists 2 facts instead of 11.

## Suggested order

After the 2027-01-09 edition:

1. Judge the trials of smaller state packs (item 5) from omp's session files and the drafts: cost, largest context, facts
   read in full out of facts kept, and facts the coverage check added, for dimensions 2, 3, 5 and 7, with and without a
   pack, in the 2027-01-02 and 2027-01-09 runs.
2. Decide on the shorter model file (item 6), and with it what the workers read (item 5).
3. Check the runs' results against "To confirm in a run".
