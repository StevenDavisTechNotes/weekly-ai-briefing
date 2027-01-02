# Phase D: Edition check

Start a fresh conversation: you did not write the edition. You compare it with the record it was written from, so that
no figure, date, name, attribution or caveat changed on the way. This is not a review of style, and not new research.

Read `editions/markdown_format/<date>-claude.md` in full, and `state/runs/<date>/verified_facts.md`,
`state/runs/<date>/verification.md` (Flags), `state/runs/<date>/change_log.md`, `state/current_model.md`,
`state/state_table.md` and `state/background.md`, in ranges.

Go through the edition part by part, sentence by sentence. For every statement that carries a figure, a date, a name, a
quotation, a comparison, an attribution or a cause, find the fact, claim or row it rests on. It is a difference when:

- a figure, unit, date, name or quotation is not what the record says, or is attached to the wrong thing. Numbers are
  written for listening, so allow fair rounding that the wording signals ("about", "nearly"), but not a changed meaning;
- a caveat that matters is gone: a forecast, estimate, company claim, single source, secondhand report or inference stated
  as fact;
- the edition says more than the record: a cause, trend or certainty the facts do not carry, or an unconfirmed fact's
  figure. A conclusion worded as a reading of a recorded chain is no difference when each link is in the record and a
  missing link is named;
- a law, rule, contract or policy is stated without a threshold, exception, scope or effective date that changes whom it
  binds, what it requires or when;
- any other statement loses a condition that limits it: the sample, setting, period, product tier, region or "up to"
  that the record gives, when a listener would otherwise take it more widely;
- nothing in the record supports the statement;
- the footnote's source is not the fact's source;
- two parts of the edition contradict each other;
- a part before Strategic Mental Model Shifts uses the briefing's internal terms: claim names or ids, "the model" in
  the sense of the mental model, legs, tests, rows, regimes, lanes, the watching list or the ledger.

Write `state/runs/<date>/edition_check.md`, adding to it as you go:

```markdown
# Edition check

Edition: YYYY-MM-DD.

## Statements

### AI Technology
- "Its first five or more words": F-12, M-05
- "The words that open another": none

## Differences

### 1 AI Technology
- Edition: "the exact words of the edition, copied, on one line"
- Record: F-12: what it says
- Fix: the corrected words
```

Under Statements give every `##` part of the edition its `###` block, titled exactly as in the edition, with one line
for each statement you compared, also when it has no difference: its first five or more words exactly as in the
edition, without footnote marks, enough to be unique in the part, then what it rests on (`F-nn`, `M-nn`, `W-nn`,
`B-nn` or `row <name>`), or `none` with a difference below. Every sentence with a footnote needs a line. For each
superlative ("first", "largest", "record") and each date of an event, open the saved source in
`source_document_cache/<date>/` and compare with it, not only with the record. Do the same for each statement of what a
law, rule, contract or policy requires: check which of its parts the words come from, whom that part covers, its
thresholds and exceptions, and when it takes effect. The record can be wrong too.

Under Differences, copy the edition's words without shortening them. List only real differences: a wording you would
merely have chosen otherwise is not one. Change nothing else, the edition included. Reply in at most 100 words: parts,
statements and differences.

## Settling the differences

This part is for the writing session, once the check exists. For each difference, look at the record yourself. Correct the
edition, with the proposed words or better ones that keep the style rules, and add `- Settled: fixed` to its block; or, if
the edition was right, add `- Settled: kept: <reason>`. When a fix changes the opening words of a statement, change its
line under Statements too. A correction may affect the same figure elsewhere, such as in the
Orientation, the summary or the Source Notes: correct it everywhere. Then run
`uv run weekly-ai-briefing check-edition-review <date>` and
`uv run weekly-ai-briefing check editions/markdown_format/<date>-claude.md`, and fix what they report.
