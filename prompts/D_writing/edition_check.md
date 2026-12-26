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
- the edition says more than the record: a cause, trend or certainty the facts do not carry, or an unconfirmed fact's figure;
- nothing in the record supports the statement;
- the footnote's source is not the fact's source;
- two parts of the edition contradict each other.

Write `state/runs/<date>/edition_check.md`, adding to it as you go:

```markdown
# Edition check

Edition: YYYY-MM-DD.

## Parts

- AI Technology: 41 statements compared

## Differences

### 1 AI Technology
- Edition: "the exact words of the edition, copied, on one line"
- Record: F-12: what it says
- Fix: the corrected words
```

Give every `##` part of the edition its line under Parts, titled exactly as in the edition, with the number of statements you
really compared, also when it has no difference. Copy the edition's words without shortening them. List only real
differences: a wording you would merely have chosen otherwise is not one. Change nothing else, the edition included.
Reply in at most 100 words: parts, statements and differences.

## Settling the differences

This part is for the writing session, once the check exists. For each difference, look at the record yourself. Correct the
edition, with the proposed words or better ones that keep the style rules, and add `- Settled: fixed` to its block; or, if
the edition was right, add `- Settled: kept: <reason>`. A correction may affect the same figure elsewhere, such as in the
Orientation, the summary or the Source Notes: correct it everywhere. Then run
`uv run weekly-ai-briefing check-edition-review <date>` and
`uv run weekly-ai-briefing check editions/markdown_format/<date>-claude.md`, and fix what they report.
