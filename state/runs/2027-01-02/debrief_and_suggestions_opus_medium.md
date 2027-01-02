# Debrief: 2027-01-02

Sources: turn 1 of the orchestrator's transcript, the transcripts of its 20 subagents, and the run's files. Costs and
contexts are summed from omp's session files, at its list prices. I did not make the edition or read any other debrief of
this run.

## Debrief

### Phases

| Phase | Clock | Minutes | Sessions | Cost (USD) | Largest context (tokens) |
| --- | --- | --- | --- | --- | --- |
| A, research | 05:17 to 05:49 | 32 | 8: seven workers, lead | 41.34 | 561,000 (D7) |
| B, verification | 05:49 to 06:06 | 17 | 6: five verifiers, lead | 20.99 | 513,000 (Verify3) |
| C, model update | 06:06 to 06:27 | 22 | 3: recorder, second reader, update | 12.72 | 572,000 (update) |
| D, writing | 06:28 to 06:41 | 14 | 3: writer, edition check, settler | 7.38 | 375,000 (writer) |

The orchestrator cost 0.50 and reached 74,000 tokens, so the run cost about 83, against about 114 last week. About two
thirds of the saving is in phase B, where Sonnet verifiers under an Opus lead replaced Opus throughout (41 to 21) and there were 95
facts instead of 131. Preflight passed at once, and no session stopped, was resumed, was replaced or compacted its context.

### Result

- **Facts:** 95; 32 confirmed, 63 corrected, none unconfirmed or dropped. 56 were read in full, 48 of them before
  verification.
- **What the corrections were:** 38 changed a heading, fact or figure. 23 changed only the lines that interpret it, mainly
  "Expected vs. happened" and "Consequence", and 2 only the Read field. So "63 corrected" is not 63 wrong facts.
- **Model:** changed. M-03 and M-11 revised, M-06 to M-10 strengthened, five claims hold, four revisions proposed. W-03,
  W-12 and W-14 widened, B-09 retired, B-13 added. No regime changed.
- **Edition:** 7,907 spoken words and 149 footnotes.

### What the checks caught

- **Verification:**
  - OpenAI's headline proofs had Lean proofs, and an outsider's checks had already passed two of the three (F-05).
  - All four banks bar sharing credentials, not two (F-35).
  - SpaceX, not Anthropic, cut off the access (F-37).
  - The chip act closes only the top tier (F-62).
  - Employers cited AI for about 21 percent of announced job cuts, so "no AI effect" was wrong (F-70).
  - Cyber quota-share terms were mixed, not firmer (F-39), and a claims figure no cited source carried was dropped (F-40).
  - All four sections written by the research lead needed fixes, as last week.
- **Second reader:** one difference in 30. The update lowered that entry's weight.
- **Edition check:** 309 statements and 4 differences, all fixed: one plan stated as settled, and three sentences whose
  footnotes did not carry them. Last week it was 535 and 18.
- **Missed by every check:** see Accuracy 1, Insightfulness 1 and Readability 1.

### What the commands did

- `check-draft --progress` showed at least three facts in every draft after five minutes, so no message was needed.
- `check-draft` caught a "nothing new" line without a quotation (C-44) and unfinished sections in D2 and D5, each fixed by
  its worker.
- `thin-reads` listed nothing, although 39 facts were not read in full.
- `check-evidence` and `check-standard` passed without a second-source session.
- `check-quotes` lists 11 of the 95 facts. No session reported a real error from it; those opened were split columns, link
  markup, or rounded and converted figures.
- `search-facts` still fails on `P-256`, and on `fail-closed`.
- `check-edition-review` refuses a fix that changes only a footnote. The settler changed "oil" to "higher oil prices" to pass.
- `fetch` failed on sites including FRED, the IMF, Reuters, S&P and Rockwell; the web tool read some of them.

### Departures and workarounds

- **A state file was emptied.** The update session's script could not find its copy under `/tmp` and left
  `state/current_model.md` with 0 lines. It restored the file from `current_model_before.md` in its next call.
- All five verifiers wrote their whole draft in one call at the end, though the prompt says to add each verdict as it is
  reached.
- The research lead read all seven drafts whole; the prompt asks for the full text only of possible duplicates.
- Four workers (D1, D2, D4, D7) read last week's draft for their dimension, which no prompt lists.
- D6 and D7 edited their drafts with Python scripts.
- The recorder searched the source cache, outside its permitted files, and reported it. No entry rests on it.
- The writer read past the previous edition's Orientation into its AI Technology part, and reported it.

### What could not be read

Posts on X; the Financial Times; S&P's and Moody's sites; the IMF paper beyond its abstract; Arena's agent leaderboard; ABB
and Rockwell press pages; Ohio's enrolled bill; the researchers' declarations; the text of Korea's humanoid guide.
Cryptanalysis papers were left unread on purpose.

### The earlier debrief's merged suggestions

| # | Suggestion | In effect | What this run shows |
|---|---|---|---|
| 1 | Brake on revisions | yes | Two revised, four proposed, each with what would confirm it. |
| 2 | No model jargon in the briefing | yes | No claim names before the last part, but abstract "the view that" sentences remain. |
| 3 | Quote a named source found unchanged | yes | The four bank agreements were read again, and last week's "partial reading" of Wells Fargo was withdrawn. |
| 4 | No cryptanalysis papers | yes | No refusal. The quantum part rests on agencies and press, and says so. |
| 5 | Read likely signals in full | partly | `thin-reads` ran but found nothing to send back; see Accuracy 3. |
| 6 | At most 100 facts | yes | 84 after the merge, 95 after the coverage check. |
| 7 | Cheaper verifiers | yes, without the comparison | Phase B cost half as much and still found serious errors. What Opus would have found is unknown. |
| 8 | Close holes in the standard | partly | Context facts are now listed with reasons. A second source can still cover the wrong point. |
| 9 | Edition check shows its work | yes | Fact ids make it auditable. It still missed a date that was in the record. |
| 10 | Fix the tools | partly | `sources --check` now accepts drafts. `check-quotes` still gives false alarms. |
| 11 | Check drafts at five minutes | yes | All had facts, but no Model check line existed after ten minutes either. |
| 12 | Smaller state packs | tried for D3 and D5 | They were the two cheapest workers (4.62 and 4.20, the others 5.15 to 6.23), but read only 4 and 5 of 15 facts in full. One pair in different dimensions settles nothing. |
| 13 | Aim the second reader | yes | Two thirds of the recorded sample now go to test readings and strong entries. It found one difference in 30. |

## Suggestions

### Accuracy

1. **Have the edition check compare dates and conditions, not only figures.** The edition says all four banks' terms bar
   sharing credentials "as their terms read on January 2". F-35 records that the Bank of America text it cites takes effect on
   January 25, and allows an agent the bank expressly authorizes. The check listed the sentence and passed it. Ask for the
   effective date and any "unless" of every rule, law or agreement. File: `prompts/D_writing/edition_check.md`.
2. **Keep facts about the source apart from our expectations.** "Expected vs. happened" was corrected in 33 facts and
   "Consequence" in 22, more often than any field but "Fact" (27). Tell workers that these lines may claim nothing the source
   does not, and must keep its scope ("new", "may", "top tier only"). File: `prompts/A_research/prompt.md`.
3. **Widen `thin-reads`.** It lists only facts with a change label or a marked test reading. Two of 95 had a label. The
   phase B prompt also asks for full reads of surprises and contradictions, which nothing marks. Add a field or flag for them.
   Files: `src/weekly_ai_briefing/harness/standard.py`, `prompts/A_research/prompt.md`.
4. **Make a second source name what it supports.** Signal 2 is Virginia's declaration of December 31 as the fifth in the
   month. Its listed second source is an AP article of December 10, which cannot support either. The log admits that the count is
   CBS's alone, yet `check-standard` passed. The verifier had read the order in full, but the Read field covers all sources
   of a fact together. Ask for the claim supported, and allow a full read of one named source. Files:
   `prompts/C_model_update/prompt.md`, `src/weekly_ai_briefing/harness/standard.py`.
5. **Test the cheaper verifiers once.** Give one Sonnet slice to Opus as well and compare verdicts. Nothing in this run shows
   what Sonnet missed. File: `prompts/manual_trigger.md`.

### Insightfulness

1. **Ask why a verified fact was left out.** F-60 is the only fact the edition's text never uses. In the minutes, Federal
   Reserve participants name a reassessment of AI investment, including through data-center regulation or public concern, as a
   risk to activity and employment, and some firms as reconsidering marginal AI projects. For an investor in the build-out
   that is the other half of the inflation story, and the other briefing made it its second signal. Here it survives as half a
   table cell. Have the writer list each unused fact with a reason. Files: `prompts/D_writing/prompt.md`,
   `src/weekly_ai_briefing/harness/edition_review.py`.
2. **Cut facts by use to the reader, not only by use to the model.** The merge rule removes first the "level-only facts that
   read no test". It cut that Claude 5.6 can return a billed, successful response that fails its schema (D1-12), a direct
   instruction for a software architect. It also cut a court ruling on AI in layoffs (D5-08) and error rates of a medical AI
   scribe (D5-12), leaving Human and Machine Agency mostly a list of laws. The sheet stood at 84, below the 90 allowed. File:
   `prompts/A_research/prompt.md`, lead step 1.
3. **Keep evidence that complicates a claim.** D7 found that Truist's agreement, effective January 14, admits customers' agents
   by methods it approves. It went into a Model check line, not a fact, and is absent from the verified facts, ledger and
   edition. It bears directly on the proposed revision of M-06 and would have qualified the picture of banks simply refusing.
   Require a fact for any document that gives a counterexample. File: `prompts/A_research/prompt.md`.
4. **Read a major document for every dimension.** The same minutes name labor displacement by AI as an employment risk. No fact
   records it, and the edition says only that labor "showed little in the aggregates". For Fed minutes and similar
   documents, have the worker list every mention of AI before choosing. File: `prompts/A_research/prompt.md`.
5. **Connect incidents instead of listing them.** "The model supplier as a target" goes through Google, Anthropic, Mistral,
   LiteLLM, Claude Desktop and SpaceX, then gives general advice. It does not say which failure they share or which exposure
   matters most. Ask for one shared mechanism and one priority where a section holds three or more incidents. File:
   `prompts/D_writing/prompt.md`.

### Readability

1. **Introduce everything the listener is told to act on.** The finance part says to stress-test "the Ohio campus", which this
   edition never introduces; the only Ohio story in it is the new law. Last week's edition explained the campus. Add this to
   the edition check: a name used without an introduction in the same edition is a difference. File:
   `prompts/D_writing/edition_check.md`.
2. **Vary or drop the spoken cue.** "Extrapolating forward" opens 30 passages, eight in AI Technology alone. Many that follow
   are advice, not forecasts. Require the analysis, allow other openings, and let small findings share one. File:
   `prompts/D_writing/prompt.md`.
3. **Replace "the view that" with the view's content.** Examples: "This continues the existing picture rather than changing
   it" and "That reinforces two earlier views". They meet the jargon rule but tell a listener little. The prompt asks for the
   link to an earlier view at every finding; ask for it only where the view changes. File: `prompts/D_writing/prompt.md`.
4. **Limit sentence length in the dimension parts.** Twelve sentences there run over 40 words. The one on SpaceX and Anthropic
   has 58 and four turns. Let `check` list sentences over 40 words. File: `src/weekly_ai_briefing/edition/checks.py`.

### Operational smoothness

1. **Fix web search before the next run.** 182 of 283 searches hit the search provider's rate limit and fell back to an answer
   written by a small model, marked "not a result list; check claims". It affected every session that searched, and all
   searches of the research lead and verifiers. The tool's own message says an API key raises the limit. Set one, and let
   preflight report it. Files: the omp search settings, `src/weekly_ai_briefing/generation/preflight.py`.
2. **Protect the state files from scripts.** See the emptied model file above. Three more sessions (D2, recorder, edition check)
   lost files under `/tmp`, because the shell and the programs it starts resolve it differently [INFERENCE]; the recorder's
   failure left a stray file in the repository root. Name one scratch folder inside the repository, and say to write a new
   file, check it, then replace the old one. File: `state/README.md`.
3. **Repair the trigger's state-pack paragraph.** "Do the same in phase B" now follows the sentence on packs, so it reads as
   an order to give verifiers packs; it means splitting into slices. The trial was for this edition only, so remove the packs
   and restore the sentence. File: `prompts/manual_trigger.md`.
4. **Accept a footnote-only fix, and renumber by command.** The settler had to reword a correct sentence, and renumbered the
   footnotes by a hand-written formula. Files: `src/weekly_ai_briefing/harness/edition_review.py`, and a small renumbering
   command.
5. **Give the lexicon step one owner.** Phase D's prompt and the trigger both ask for it, and it ran twice, harmlessly. Files:
   `prompts/D_writing/prompt.md`, `prompts/manual_trigger.md`.
6. **Check verifiers' drafts midway.** Four of five had written nothing after seven minutes, so a stop would have lost
   everything. Use a progress check like phase A's. Files: `prompts/manual_trigger.md`,
   `src/weekly_ai_briefing/harness/verdicts.py`.
7. **Quote search terms with hyphens** inside `search-facts`. It failed on `P-256` last week too. File:
   `src/weekly_ai_briefing/history/facts.py`.

### Operational efficiency

1. **Cut what workers load.** Phase A is now half the cost, and contexts reached 441,000 to 561,000 tokens. Several workers read
   the model in overlapping ranges, and four added last week's draft. Tell them not to read earlier
   drafts. Repeat the pack trial on other dimensions before dropping it, and compare full reads as well as cost. Files:
   `prompts/A_research/prompt.md`, `prompts/manual_trigger.md`.
2. **Search for a chain's missing link only when a find would matter.** The lead wrote nine chains, searched for each and found
   no link. Limit it to the two or three that touch a likely signal or a proposed revision. File:
   `prompts/A_research/prompt.md`, lead step 3.
3. **Hold the lead to the index.** It read about 287,000 characters of drafts to find nine duplicates, and reached 504,000
   tokens. Let `merge-drafts` print the full text of named facts only. Files: `prompts/A_research/prompt.md`,
   `src/weekly_ai_briefing/harness/merging.py`.
4. **Give the writer only the parts of the last edition it may read.** A command that prints the Orientation and metadata
   saves tokens and prevents this week's departure. Files: `prompts/D_writing/prompt.md` and a small command.
5. **Stop `check-quotes` listing what it cannot judge:** text split across columns, and figures converted from another unit.
   File: `src/weekly_ai_briefing/harness/quotes.py`.
