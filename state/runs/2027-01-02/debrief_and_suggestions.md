# Debrief: 2027-01-02

Sources: the orchestrator's transcript for the run (turn 1), the 20 subagent transcripts, the run's files and the finished
edition. Costs and context sizes are summed from omp's session files, at its list prices. I did not reopen the week's
sources, except the saved copies on the Ohio law. Inferences are marked.

**Fix before release:** the edition misstates Ohio's law in its third signal. See Accuracy, item 1.

*Added afterwards:* fixed, together with a second error this debrief did not find: Bank of America's ban on sharing
credentials with AI agents was presented as in force, and starts on January 25.

## Debrief

### Phases

| Phase | Clock | Minutes | Sessions | Cost (USD) | Largest context |
| --- | --- | --- | --- | --- | --- |
| A, research | 05:16 to 05:49 | 32 | 8: seven workers, lead | 41.33 | 561K (D7) |
| B, verification | 05:49 to 06:06 | 17 | 6: five verifiers, lead | 20.98 | 513K (Verify3) |
| C, model update | 06:06 to 06:27 | 22 | 3: recorder, second reader, update | 12.71 | 572K (update) |
| D, writing | 06:28 to 06:41 | 14 | 3: writer, edition check, settling | 7.38 | 375K (writer) |

The orchestrator cost 0.50 and peaked at 74K. The total is about 83 dollars and 85 minutes, against about 114 dollars and
92 minutes last week. Most of the saving is phase B, which fell from 41 to 21 dollars with Sonnet verifiers and five slices
instead of seven.

### Result

- **Facts:** 95, of which 32 confirmed, 63 corrected, none unconfirmed or dropped. 56 were read in full after verification.
- **Coverage check:** of 26 lines on the Gemini briefing, 13 were already found, 12 were added (11 facts) and 1 stayed
  unconfirmed. Last week 4 were found and 15 added.
- **Mental model:** changed. M-03 and M-11 were revised, M-06 to M-10 strengthened, and four revisions proposed. No regime
  changed.
- **Edition:** about 7,907 spoken words and 149 footnotes.

### Sessions and commands

No session stopped, was refused, compacted or had to be resumed. Every draft passed `check-draft` when its worker finished.

- **Near loss in phase C.** The update session's script copied the model to `/tmp`, which did not resolve, and left
  `state/current_model.md` with 0 lines. It restored the file from `current_model_before.md`. The recorder and the edition
  checker also failed on `/tmp` paths, without damage.
- **Web search was degraded.** 182 of 283 searches fell back to a synthesized answer from another model, because the search
  provider was rate-limited (HTTP 429). That includes every search by the research lead and by phase B.
- **`check-quotes` gave only false alarms,** by the workers' own accounts. It listed nothing in the slices of Verify1 and
  Verify5, where reading then corrected 13 and 10 facts.
- **`search-facts` failed on hyphens** in 5 of the update session's 32 queries (`P-256`, `post-quantum`, `fail-closed`,
  `high-risk`, `quantum-resistant`), and 19 others matched nothing.
- **`fetch` was refused** (403 or 404) by FTC, BLS, EIA, IMF, FERC, SEMI, S&P, Axios and others. The web tool read some.
- **`check-draft`** caught two checklist results that claimed no change without a quotation. **`check-edition-review`**
  caught two slips made while settling. `thin-reads` listed nothing, and `check-standard` passed the first time.

### What verification caught

- **Reversed or wrong:** F-88 said no AI role was reported where the source calls one likely. F-35 had two banks barring
  shared credentials; all four do. F-37 did not show that SpaceX itself shut off access. F-52's consequence was contradicted by
  the two states' disclosure exemptions.
- **Too strong:** F-05 called claimed proofs unchecked when outside machine checks had passed. F-62 said the chip law closes
  Chinese demand; it covers the top tier only. F-57 put a quarter of capacity behind local pauses, which counts any pause in
  the county.
- **By kind:** 31 of the 63 corrections touch a fact, figure or quotation. 30 touch only the heading, "Expected vs.
  happened", "Consequence" or "Inference", and 2 only the Read field.
- **By origin:** 6 of the 11 facts the research lead added were corrected. So were all four sections it wrote, with 26
  replacements in the Model check alone.

### What the edition check caught

It compared 309 statements, opened saved sources, and found 4 differences: one plan stated as settled and three footnotes
that did not carry their sentence. All were fixed in one minute. It missed the Ohio wording.

### Departures, and what could not be read

- All five verifiers wrote their verdicts at the end, not as they reached them. Verify3 did not run `check-quotes`.
- At ten minutes, five of seven workers had no checklist result on file, though the prompt says to open the checklist first
  and record as they go.
- D1, D2, D4 and D7 read last week's drafts, which their file list does not include.
- The recorder searched the source cache, outside its permitted files. The writer read past the previous edition's
  Orientation. Both reported it.
- The orchestrator passed one verifier's finding (F-05) to the phase B lead in its assignment.
- **Not read:** cryptanalysis papers, by rule; the enacted Ohio bill; the IMF paper beyond its abstract; the Financial
  Times; posts on X; Arena's agent leaderboard; Korea's humanoid guide itself; the researchers' declarations.
- **Shallow:** Enterprise (11 of 15) and Physical AI (10 of 12) facts were mostly read in passages. Last week Physical AI
  had 11 of 15 in full.

### Last week's suggestions

| # | Suggestion | In effect | What this run shows |
| --- | --- | --- | --- |
| 1 | Brake on revisions | Yes | Two revised and four proposed, against five revised last week. |
| 2 | No model jargon | Yes | No claim names before the closing part, but "supports the view that" has replaced them. |
| 3 | Record every named source | Yes | All four bank agreements were opened and quoted; two were still misread, and phase B corrected them. |
| 4 | No attack papers | Yes | No refusal, and the edition says so. |
| 5 | Full reads before phase C | Yes | `thin-reads` listed nothing, so the step cost nothing. |
| 6 | At most 100 facts | Yes | 95. |
| 7 | Cheaper verifiers | Adopted | Half the cost, and serious errors caught. The planned side-by-side with Opus was not run, so misses are unknown. |
| 8 | Close holes in the standard | Yes | No extra session was needed. One hole remains (Accuracy, item 1). |
| 9 | Edition check shows its work | Yes | Every statement has its fact ids. |
| 10 | Fix the tools | Partly | Id ranges, the cache folder and draft checks work; `check-quotes` still misfires. |
| 11 | Early draft checks | Yes | All seven had facts at five minutes; nobody needed a message. |
| 12 | Smaller state packs | Trial, D3 and D5 | 4.62 and 4.20 dollars, against 5.15 to 6.23 for the others. The dimensions differ, so this is a hint. |
| 13 | Aim the second reader | Yes | 30 facts, one difference, 0.52 dollars. |

## Suggestions

### Accuracy

1. **A full read of a summary is not a full read of the law.** Signal 3 passed the evidence standard as "full document", but
   the document was a law firm's alert. The governor's page in the cache links to the bill, and no session tried it. The edition says
   new data centers of 100 megawatts or more must "bring their own power generation". The alert says they must supply or
   procure power to offset their use, and that the threshold is 500 megawatts on brownfield, former mine or vacant sites. F-68 and
   M-09 have both points.
   - Now: correct the Orientation, the economic section and the power row of the state table.
   - Next: for a law, rule or filing, require the text itself or a second source.
     Change `prompts/C_model_update/prompt.md` (Evidence standard) and `src/weekly_ai_briefing/harness/standard.py`.
2. **Have the edition check look for lost conditions.** Its list covers figures, caveats and causes, but not a dropped
   threshold, exception or scope. Evidence: the Ohio sentence is listed as compared with F-68 and passed.
   Change `prompts/D_writing/edition_check.md`.
3. **Hold "Expected vs. happened" and "Consequence" to the source.** They were replaced in 33 and 22 facts, and 30
   corrections touched no fact, figure or quotation. Ask workers to write them no wider than the quoted text, and to reread
   them against it before finishing. Change `prompts/A_research/prompt.md`.
4. **Test the cheaper verifiers once.** Give one slice to both Sonnet and Opus. Nothing now shows what Sonnet misses.
   Change `prompts/manual_trigger.md`.

### Insightfulness

1. **Say when a signal is late news, and close the gap that made it late.** Signal 2 is the fifth state emergency in
   December. AP reported attacks on 17 states' unemployment systems on December 10, and no earlier edition or fact sheet
   mentions them. The edition presents a new trend without saying that it is catching up.
   Add state emergency orders and national coverage of attacks on public services to
   `prompts/A_research/standing_sources.md`, and a one-sentence "we had not reported this" rule to
   `prompts/D_writing/prompt.md`.
2. **Choose, rather than include everything.** 94 of the 95 facts are used before the closing part. The one left out, F-60,
   matters to a reader who finances data centers: Fed minutes say financing costs and investor scrutiny have led firms to
   reconsider some marginal AI projects. It appears only in the state table, which is not voiced. Have the change log mark
   each fact as lead, support or omit, and have the writer follow it.
   Change `prompts/C_model_update/prompt.md` and `prompts/D_writing/prompt.md`.
3. **Use the linked chains.** Research recorded nine and the edition uses them unevenly. Ohio's power duty, the Texas minimum
   bill, the copper tariff and the yield jump all raise the cost of a new campus, but the edition never adds them up for an
   investor (my reading). Ask for one or two paragraphs that each follow a chain to a decision.
   Change `prompts/D_writing/prompt.md`.
4. **Tell the reader what is coming.** The change log lists the dated events of the next four weeks. The edition omits
   December inflation data (January 13), the end of China's rare-earth pause (January 10), Coinbase's migration (January 19)
   and the Amazon v. Perplexity hearing (January 22). Add a short "Next four weeks" list to the closing part.
   Change `prompts/D_writing/prompt.md`.

### Readability

1. **Vary the forecast cue.** "Extrapolating forward" opens 30 paragraphs, six of them in AI Technology. Allow several cues,
   and drop the paragraph where it only repeats the finding. Change `prompts/D_writing/prompt.md`.
2. **Ask for the consequence, not the verdict on an old view.** "That reinforces two earlier views" and "This continues the
   existing picture rather than changing it" give a listener nothing to act on. The prompt requires such a line for every finding;
   require it only when a view changes. Change `prompts/D_writing/prompt.md`.
3. **Cover fewer items, more fully.** The seven dimensions give about 68 words to each fact (6,420 words, 94 facts).
   Enterprise cites 29 sources in 1,070 words. Insightfulness, item 2 would fix most of this.
4. **Flag long sentences.** Thirty run past 35 words. The one on the SpaceX and Anthropic dispute has 58 and four linked
   claims, which is hard to follow by ear. Report them in `src/weekly_ai_briefing/edition/checks.py`.

### Operational smoothness

1. **Protect the model file.** Give scripts one scratch folder that works on Windows, name it in the prompts, and forbid
   writing a state file straight from a script's output. Evidence: the emptied `current_model.md`, and `/tmp` failures in
   three sessions. Change `prompts/C_model_update/prompt.md` and `CLAUDE.md`.
2. **Restore real search results.** Configure the search provider's key, and have `preflight` run one search and warn when it
   falls back. Evidence: 182 of 283 searches. Change the omp configuration and
   `src/weekly_ai_briefing/generation/preflight.py`.
3. **Make verifiers save as they go.** Run a progress check in phase B as in phase A. Verify3 had spent 4.68 dollars with
   nothing on file. Change `prompts/manual_trigger.md`, and add the check to `src/weekly_ai_briefing/harness/verdicts.py`.
4. **Fix `check-quotes`, or stop asking for it.** It reads the day in "12-24" as a figure, and fails on two-column PDFs, link
   markup and derived values. Change `src/weekly_ai_briefing/harness/quotes.py`.
5. **Quote hyphenated words in `search-facts`.** This failed last week too.
   Change `src/weekly_ai_briefing/history/facts.py`.
6. **Remove two unclear instructions.** The phase D prompt and the trigger both assign the lexicon step, and both ran it. In
   the trigger, "Do the same in phase B" now follows the state-pack trial, so it seems to refer to that. Change
   `prompts/manual_trigger.md`.
7. **Print the allowed part of the previous edition.** A command that shows only its Orientation and metadata would stop the
   writer from reading on. Change `src/weekly_ai_briefing/__main__.py` and `prompts/D_writing/prompt.md`.

### Operational efficiency

1. **Stop every session from reading the whole model.** `current_model.md` grew from 122 to 171 to 207 kilobytes in two
   editions, and most research and verification sessions load it. Give verifiers only the claims, tests and table rows.
   Change `prompts/B_verification/prompt.md` and `src/weekly_ai_briefing/harness/state_pack.py`.
2. **Repeat the state-pack trial with the dimensions swapped.** Use D2 and D7, among the costliest this week, and compare cost,
   full reads and coverage misses. The trigger now ends the trial after one confounded week.
   Change `prompts/manual_trigger.md`.
3. **Write the Model check after the verdicts.** The research lead writes it from unverified facts, and the phase B lead then
   replaced 26 passages. Let phase B write it once, and keep only readings and gaps in phase A.
   Change `prompts/A_research/prompt.md` and `prompts/B_verification/prompt.md`.
4. **Make the weekly re-dating of evidence a command.** The update session, the run's costliest at 8.41 dollars, wrote its
   own script to give last week's fact ids their date. That script emptied the model file.
   Change `src/weekly_ai_briefing/harness/` and `prompts/C_model_update/prompt.md`.
