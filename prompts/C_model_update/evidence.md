# Phase C: Evidence ledger

The ledger in `state/evidence/` keeps what each week's facts say for and against every claim, so that evidence from one
month can be weighed against evidence from another. `state/README.md` ("Evidence ledger") defines the files. This file
has the rules for two of phase C's sessions: the recorder and the second reader. All commands run from the repository
root.

## Rules of judgment

- Judge each fact against the claim as now worded and its legs, listed in `state/evidence/legs.json`. A fact is
  evidence only if it is more likely when the leg is true than when it is false, or the reverse. A fact that would be as
  likely either way only touches the topic: leave it out.
- stance: `supports`, `contradicts`, or `mixed` when one fact holds substantial evidence both ways. Look for what would
  embarrass the claim, and do not soften a contradiction to mixed.
- weight: how much likelier the fact is on one side, and how good its source is. `strong`: hard to explain otherwise,
  measured or from a primary document; expect few. `moderate`: clearly favors one side. `weak`: slight, forecast,
  anonymous, secondhand, or one small sample.
- One fact may bear on several legs, each with its own entry, stance, weight and text. Do not split a fact merely to add
  support.
- The claim's test: record every fact that gives a reading of the claim's "Would be wrong if" outcome, or of an
  instrument, price, series or document it names, under the leg `test`, whatever its weight. There, `supports` means the
  reading is away from the outcome that would refute the claim, and `contradicts` that it is toward it. The same fact
  may also have an entry on an ordinary leg.
- Leaving out: every fact whose "Bears on" field names a claim gets an entry on that claim or a line in the left-out
  file with a reason specific to that fact. "Not evidence" is not a reason; say why it would be as likely either way.
  Do not leave out an important fact because it is well known or already in the model.

## Fields

An entry is one JSON object on one line of `state/evidence/<date>.jsonl`:

`{"claim": "M-06", "ref": "F-49", "leg": "banks", "stance": "supports", "weight": "moderate", "event": "pnc-agreement-dec-2026", "text": "...", "source": "https://..."}`

- ref: `F-nn`, a fact of this edition; for an older edition's fact, its date first: `2026-12-05/F-37`.
- event: a short name for the underlying event, contract, dataset or decision, in lowercase words joined by hyphens.
  Reports of one event share one name across weeks, so reuse the name an earlier entry gave it; a new reading of a
  repeated series gets its own name.
- text: one self-contained sentence of at most 45 words with the actor, the key figure and its date, that makes sense
  years later. State what happened, not what it proves.
- source: the URL, or the outlet's name when there is none.
- supersedes: only when needed, a list of ids, `<claim>/<edition date>/<ref>/<leg>`, of earlier entries this one shows
  to have been wrong, not merely out of date. To replace a committed entry for the same fact and leg, add the new line
  after it in the same file and name the old id here; the new entry's id ends in `/2`.

A left-out fact is one line of `state/evidence/left_out/<date>.jsonl`: `{"claim": "M-06", "ref": "F-50", "reason": "..."}`.

## Recorder

Read `state/evidence/legs.json`, `state/runs/<date>/verified_facts.md`, and in `state/current_model.md` each claim's
"Claim" and "Would be wrong if" lines. Do not read its "Why we believe it" parts: the ledger is meant to be a reading
independent of them. Use only facts whose verdict is confirmed or corrected.

1. For each fact that names a claim, write its entries or its left-out line.
2. Go through the facts that name no claim, and those that name only other claims, for evidence they hold on a claim
   they do not name. Write entries for it.
3. Before naming an event, look for an earlier name with `grep` in `state/evidence/`.
4. Run `uv run weekly-ai-briefing check-evidence` and fix everything it reports for this edition.

If the two files already hold lines for this edition, a session stopped early or this is a rerun: complete and correct
them rather than adding a second set. Lines of earlier editions are never changed; a mistake there is corrected by a new
entry that supersedes the old one, or, if the fact was no evidence at all, by a left-out line with `supersedes`.

## Second reader

You check the recorder's judgment without seeing it. Do not open the files in `state/evidence/` except `legs.json`, nor
the "Why we believe it" parts of the model.

1. Run `uv run weekly-ai-briefing sample-evidence <date>`. It prints up to 30 facts with the claim each is to be judged
   against. Some were recorded as evidence and some left out; it does not say which.
2. Judge each by the rules above, on the leg it bears on most, or the test. Write one line for each to
   `state/evidence/second_readings/<date>.jsonl`:
   `{"claim": "M-06", "fact": "2026-12-26/F-49", "stance": "supports", "weight": "moderate", "reason": "..."}`, with the
   stance `none` and an empty weight for a fact that is no evidence, and one sentence of reason.
3. Run `uv run weekly-ai-briefing compare-evidence <date>` to see that every line can be read. Do not change your
   judgments after seeing the differences; the update session settles them.
