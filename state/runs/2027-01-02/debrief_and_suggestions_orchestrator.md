# Debrief: 2027-01-02

One run, end to end, unpublished at the time of writing. Written by the session that orchestrated it, so it is not neutral.
Times and costs come from the run's session files; costs are omp's list-price figures. Clock times are local.

## Phases

| Phase | Clock | Minutes | Subagent sessions | Cost (USD) |
| --- | --- | --- | --- | --- |
| A, research | 05:17 to 05:49 | 32 | 8: seven workers, lead | 41.33 |
| B, verification | 05:49 to 06:06 | 17 | 6: five verifiers, lead | 20.98 |
| C, model update | 06:06 to 06:28 | 22 | 3: recorder, second reader, update | 12.71 |
| D, writing | 06:28 to 06:42 | 14 | 3: writer, edition checker, settler | 7.38 |

The orchestrating session cost 0.50 up to its final report, so the total is about 83. Preflight passed on the first try.
Every subagent ran on its set model at high effort. No session stopped, was refused, compacted or was resumed.

Result: 95 facts, 32 confirmed, 63 corrected, none unconfirmed or dropped. The edition has about 7,900 spoken words. The
model changed: M-03 and M-11 were revised, M-06 to M-10 strengthened, and four revisions proposed.

## Against 2026-12-26 (the published second run)

| Measure | 2026-12-26 | 2027-01-02 |
| --- | --- | --- |
| Cost (USD) | about 114 | about 83 |
| Minutes, all phases | 92 | 85 |
| Facts | 131 | 95 |
| Read in full, after verification | 83 (63%) | 56 (59%) |
| Corrected in a fact, figure, quotation or heading | 27 (21%) | 38 (40%) |
| Claims revised | 5 | 2 |
| Other briefing's developments found unaided | 4 of 20 lines | 13 of 26 lines |
| Context compactions | 1 | 0 |
| Orchestrator's largest context (tokens) | about 128,000 | about 73,000 |

Different weeks, so none of these isolates a change. The correction rate nearly doubled. The cause is unknown: the
verifiers moved from their earlier setup to Sonnet under an Opus lead, and the facts are new. `Expected vs. happened`
changed in 33 of the 63 corrected facts, `Fact` in 27 and `Consequence` in 22.

## Last week's changes, as seen in this run

- **Brake on revisions:** two claims revised, four listed as proposed.
- **Cryptanalysis without attack papers:** no safety refusal, and the Quantum worker finished. The edition says the
  papers were not read.
- **Size of the fact sheet:** held under 100 (84 after the merge, 95 after the coverage check).
- **Cheaper verifiers:** phase B cost 21 against 41. No slice was checked by both models, so quality is not compared.
- **Thin reads and evidence standard:** `thin-reads` listed nothing and `check-standard` passed first time. No
  second-source session was needed.
- **Edition check:** it gave the fact ids behind each of 309 statements.
- **Jargon:** no claim ids or "the model had" phrasing before the Strategic Mental Model Shifts section.
- **Early draft check:** at five minutes every worker had facts, so none needed a message.

## State-pack trial (dimensions 3 and 5)

| Workers | Cost each (USD) | Minutes | Largest context (tokens) |
| --- | --- | --- | --- |
| With pack: D3, D5 | 4.62, 4.20 | 13.6, 11.8 | 441,000, 476,000 |
| Without: D1, D2, D4, D6, D7 | 5.15 to 6.23 | 14.1 to 21.9 | 484,000 to 561,000 |

Both pack workers were the cheapest research workers and the fastest. Dimensions differ in how much there is to read,
and this is one week, so it suggests a saving without establishing one. Effect on quality was not measured.

## What the commands caught or got wrong

- `check-draft` passed all seven drafts and the fact sheet. Its notes on D3, D5 and D6 listed rows outside those
  dimensions as having no Model check line.
- `check-quotes` raised false alarms. Causes named: Markdown link markup, two-column PDFs, doubled numerals in arXiv
  HTML, page numbers, unit conversions and spelled-out numbers.
- `fetch` failed often with 403 and 404 (S&P, Moody's, BLS, Mastercard, FTC and others). In one verifier it ended in an
  `InvalidURL` traceback instead of its usual message; the URL had been cut from a cache file by shell, probably with a
  carriage return.
- `check-evidence` and `check-standard` passed after phase C.
- `compare-evidence` still listed M-11/F-14 after the update, only because its leg had been reworded.
- `check-edition-review` would not accept a fix that only added a footnote: the settler changed "oil" to "higher oil
  prices" so that the old wording was gone.
- `check` passed the edition.

## What verification caught

- F-88 said no AI role was reported in the NetScaler campaign; the source calls AI agent use likely.
- F-05's three headline results have Lean proofs, two already machine-checked by an outside mathematician; lead-written
  sections called them unchecked.
- F-35: all four banks bar sharing credentials, not two.
- F-37: SpaceX shut off Anthropic's access, not the other way round.
- F-32: the figures 52 and 11 count incidents, not guardrails.
- F-57: the zoning government's own moratoria cover 12 percent of capacity not yet built; 23 percent counts any local one.
- F-62: the chip law closes only the top tier.
- F-52: New York and Illinois exempt incident reports from public disclosure.

## Second reader and evidence ledger

- **Second reader:** 30 facts in under two minutes, one difference (M-02/F-33, weight lowered to weak).
- **Ledger:** 137 entries and 31 facts left out with a reason. The update added 16 entries, 11 on earlier editions' facts.
- **Earlier evidence brought back:** dossiers restored items for M-03's new leg, including OpenAI's failed kill switch
  and the flaw in AWS's Loom.

## Edition check

Five minutes, 309 statements, 4 differences, all fixed in one minute: a NIST plan stated as settled, a sentence whose
footnotes did not cover its first half, and two causes (the Iran report behind the yield jump, the White House's reason
for the copper tariff) resting on pages not cited. None changed a headline figure.

## Departures and improvised scripts

- Verifiers did not add verdicts one at a time as the prompt asks; each wrote its verdicts at or near the end.
- D6 and D7 wrote their drafts with inline Python, D2 queried arXiv by script, and the settler renumbered footnotes with
  Perl.
- The update session rewrote `current_model.md` with a Perl script, then restored it from the `_before` copy and ran a
  corrected one.
- D3, D5 and D6 searched last week's run files or edition, which the phase A prompt does not list.
- The recorder searched the source cache, outside its permitted files; it reported that no entry rests on it.
- The writer read the first 50 lines of last week's edition, past the Orientation.
- The writer ran `lexicon` before the edition check; a later run added no names.
- The second reader's calls show no evidence file other than `legs.json` opened and no "Why we believe it" text printed.
  I did not check the other sessions' independence this thoroughly.

## What could not be read

Cryptanalysis papers (by rule); the Financial Times; Arena's agent leaderboard; ABB, Rockwell and SEMI press pages; the
BLS release calendar; EIA Today in Energy; IMF news and the working paper's PDF; S&P's and Moody's sites; the FTC's
press-release pages; posts on X. 38 facts were read in passages and one in excerpt. One development in the Gemini
briefing (on the sale of data-center sites) stayed unconfirmed.

## Suggestions for next week

Suggestions for making the weekly run smoother, faster and more accurate. None has been implemented.

### What the run showed

- 95 facts: 56 read in full. Verification confirmed 32 and corrected 63; none was unconfirmed or dropped.
- Fields changed across the 63 corrected facts (one fact can change several): Expected vs. happened 33, Fact 27,
  Consequence 22, Heading 16, Read 15, Source 12, Figures 12, Source text 12, Source type 2, Change type 1, Inference 1.
- 31 of the 63 changed `Fact` or `Figures`.
- The edition check compared 309 statements and found 4 differences.
- Phase times in minutes: A 32, B 17, C 22, D 14.

### Accuracy

1. **Cut research's interpretive lines.** `Expected vs. happened`, `Consequence` and the headings are often corrected:
   workers overstate when they interpret. Either drop `Consequence` from phase A and let phase C write it, or require it
   to claim no more than the quoted `Source text`. This changes the fact sheet format, so check what the later phases and
   the scripts read first.
2. **Have workers check `Fact` against their quotes before finishing.** Real errors reached verification, such as
   incidents counted as guardrails (F-32), two banks where four applied (F-35) and a chip market described as wholly
   closed by law (F-62). Add one check to `prompts/A_research/prompt.md`: every number, actor and quantifier in `Fact`
   must appear in a quote.
3. **Keep the edition check.** It caught a plan stated as settled and claims resting on sources that were not cited.

### Efficiency

1. **Reduce `check-quotes` false positives** (`harness/quotes`). This run's came from Markdown link markup inside
   sentences, two-column PDFs, doubled numerals in arXiv HTML and page numbers. Each one costs an agent a manual check,
   and teaches it to dismiss flags.
2. **Leave more room in the lead's merge.** The lead cut to 84 facts, then added 11 from the Gemini coverage check,
   ending at 95 against a target of 75 to 90. Cutting to about 78 in step 1 would fit, and means fewer facts to verify.
3. **Limit what agents load.** Several research workers and the model update passed 500K tokens of context. State packs
   may help: the two workers that had them were the cheapest and fastest of the seven. Dimensions differ and this is one
   week, so it does not establish a saving (figures in `state/runs/2027-01-02/debrief_and_suggestions.md`).

### Smoothness

1. **Fix the run prompt.**
   - "Do the same in phase B" follows the state-pack trial paragraph, so it can read as "make state packs for phase B".
     Move it next to the worker-splitting paragraph.
   - The state-pack trial was for 2027-01-02 only. Remove it, or adopt it after comparing results.
2. **Run the lexicon step in one place.** The phase D prompt and the run prompt both ask for it. The writer ran it before
   the edition check was settled, so the lexicon could keep a name that settlement later removed. Keep the run prompt's
   step, which comes after settlement.
3. **Add a command that prints only last week's Orientation and metadata.** The writer read past them this time.
4. **Record fallback sources in the checklist** for what could not be opened: S&P and Moody's, the BLS calendar, EIA,
    ABB and Rockwell press pages, Mastercard and posts on X.

### Suggested order

Start with 4 and 2, which are small and contained, then 7 and 8. Do 1 next, since it changes the fact sheet format.
