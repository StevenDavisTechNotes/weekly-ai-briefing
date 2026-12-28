# Plan: a smoother, more informative and more certain weekly run

Written 2026-12-26, after that day's edition. Items marked **decision** change the model table or a phase prompt and
need the owner's approval.

Done so far: the omp phase agents and their preflight check, and five commands that replace the scripts improvised
during that run (`fetch`, `check-draft`, `merge-drafts`, `check-quotes`, `merge-verdicts`, in
`src/weekly_ai_briefing/harness/`). The phase A and B prompts, the agents and `prompts/manual_trigger.md` use them. They
have been tried on that week's drafts, not yet in a full run.

## Rerun of the 2026-12-26 edition

**Done 2026-12-26.** The rerun took 94 minutes and about $114, against about $17 for the first run. Three blind readers preferred it, and
it is the published edition. Results and the merged suggestions are in `documents/debriefs/2026-12-26.md`; the next work is
chosen from that list, not from the priorities below. The text that follows is kept as the record of how it was done.

Too much has changed since the first run to leave its edition as the starting point for next week: models for phases A
and B, the harness commands, the evidence standard and the ledger. The edition was never released, so it can be
replaced. Three parts, each started by one paste and then unattended. Approving the start of part 1 also approves the
two commits it makes; nothing is pushed or released.

### Part 1. Set the first run aside and reset

Commit all current work first. `uv run pytest`, `uv run weekly-ai-briefing check-evidence` and
`uv run weekly-ai-briefing preflight` must pass. Then run the script below in bash from the repository root. Run it from this
file, with the Windows line endings removed; it stops at the first error:

`awk '/^### Part 1/{f=1} f&&/^```sh/{p=1;next} /^```/{if(p)exit} p' plan.md | tr -d '\r' | bash`

`6f97b5b` is the commit of the first run, so `6f97b5b^` is the state before it.

```sh
set -e
D=2026-12-26
BEFORE=6f97b5b^
AFTER=$(git rev-parse HEAD)
ASIDE=archive/$D-first-run
TEMP_COPY="$(cygpath -m "$TEMP")/briefing-$D-first-run"
STATE="state/current_model.md state/state_table.md state/background.md state/pronouncers.md"
test -z "$(git status --porcelain)"
test ! -e "$TEMP_COPY"
mkdir -p "$TEMP_COPY" $ASIDE/evidence/second_readings
cp -r state "$TEMP_COPY/state_after_first_run"
git diff $BEFORE $AFTER -- $STATE > "$TEMP_COPY/state_changes.diff"
if [ -d source_document_cache/$D ]; then cp -r source_document_cache/$D "$TEMP_COPY/source_cache"; fi
rm -rf source_document_cache/$D
test ! -e source_document_cache/$D
git mv editions/markdown_format/$D-claude.md $ASIDE/edition.md
git mv state/runs/$D $ASIDE/run
git mv state/evidence/$D.jsonl $ASIDE/evidence/entries.jsonl
git mv state/evidence/left_out/$D.jsonl $ASIDE/evidence/left_out.jsonl
git mv state/evidence/second_readings/M-*.jsonl $ASIDE/evidence/second_readings/
git checkout $BEFORE -- $STATE
test -f editions/gemini_version/$D-gemini.md
uv run weekly-ai-briefing reindex > /dev/null
git commit -q -m "Set the first $D run aside and reset the state for a rerun"
uv run weekly-ai-briefing check-evidence
```

The Gemini edition stays where it is: neither run changes it, and both use it for the same coverage check.

### Part 2. Run the edition again, in a new session

Start omp from the repository root in a new session on `anthropic/claude-opus-5-6` and paste this, followed by everything below
the line in `prompts/manual_trigger.md`:

> This is a rerun. The edition date is 2026-12-26 whatever today's date is, and the research window is 2026-12-19 to
> 2026-12-25: use no source published after 2026-12-26, and where a page has changed since, say so in Read. An earlier
> run of this edition was set aside. To keep this one independent, no session may open `archive/`, `plan.md`,
> `documents/debriefs/`, the temp folder `briefing-2026-12-26-first-run`, git history after commit `886822f`, or past sessions or
> memory about that run; tell every subagent so. The ledger holds judgments of older facts made against wordings of M-02
> and M-06, and tests of M-02, M-06, M-11 and M-12, that this reset has undone: judge by the wording now in
> `state/current_model.md`.
>
> When the edition is finished, also write `documents/debriefs/2026-12-26-second-run.md`, at most 1,500 words, with two
> parts. "Debrief": minutes, sessions and cost of each phase; sessions that stopped early or were resumed; what each command
> caught or got wrong; where a session departed from its prompt or improvised a script; how the second reader and the
> evidence standard changed anything; what could not be read. "Suggestions for next week": numbered, each with the
> evidence for it from this run. Record problems in it as they happen, not from memory at the end.

If the run stops, resume that session. Start over only if phase A never produced a fact sheet.

### Part 3. Compare the two runs, in a third session

Paste this into a new session once part 2's edition passes `check` and its debrief exists:

> Carry out part 3 of "Rerun of the 2026-12-26 edition" in `plan.md` without stopping. Do not commit, push or release.

1. Commit nothing; the second run's files may be uncommitted. The first run is in `archive/2026-12-26-first-run/`, its later state in the temp folder and in git (`git show a4f6d32:state/current_model.md`).
2. Compare by measure: facts, full reads, corrections, coverage lines found without help, change types, source mix, minutes,
   cost, sessions, orchestrator context, spoken words, and signals meeting the evidence standard. Apply
   `check-draft`, `check-quotes` and the standard's rule to the first run's facts too, where they can be.
3. Compare by content: the five signals; facts only one run found, and for the ten most consequential of them, whether
   the other run missed them or left them out; figures on which the runs disagree, settled from the source; every claim's
   status, wording and confidence; state rows and watching items; ledger entries for facts both runs have.
4. Have two fresh subagents, on different models, read the two editions as "A" and "B" in opposite order, with no word on which
   is which, and say which serves the reader in `prompts/shared/reader_and_dimensions.md` better, and why.
5. Write `documents/debriefs/2026-12-26-hyperparameters.md`: treat each change below as a setting, and say what moved, how sure
   it is that the setting caused it, and whether to keep, adjust or revert it. One run of each kind cannot separate the
   settings from each other or from chance, so mark each finding as shown directly by a log or file, likely, or unknown,
   and name the cheapest test that would settle an important unknown.

| Setting | First run | Second run |
|---|---|---|
| Phase A model | Haiku 5.5 | Sonnet 5.6 |
| Phase B model | Haiku 5.5 | Opus 5.6 |
| How sessions run | separate `omp -p` processes, improvised prompts | phase agents, one prompt file each |
| State files given to workers | extracts, in later sessions | full files |
| Drafts | checked by hand | `check-draft`, at most two resumes |
| Merging | improvised scripts | `merge-drafts`, `merge-verdicts` |
| Quotations and figures | verifiers only | `check-quotes` first |
| Sources to open | left to each worker | generated checklist, enforced |
| Finished edition | read by the orchestrator | compared with the record by a fresh Opus session |
| Evidence for signals and revisions | no rule | full read or independent second source |
| Phase C | one session | recorder, second reader, update, with dossiers |
| Orchestrator | printed drafts and files | reads reports of at most 150 words |

Confounders to weigh: pages have changed or gone since; the state table, ledger and prompts carry lessons from the
first run; and the ledger's older entries were judged after it.

6. Write `documents/debriefs/2026-12-26.md`: the second run's debrief and the hyper-parameter debrief one after the other,
   unchanged, then one merged list of suggestions, duplicates joined, conflicts settled with the reason, ranked by effect
   on the reader against effort, each marked with where it came from and whether it needs the owner's decision.
7. Update this plan: mark what the rerun proved or disproved, and add the accepted kind of suggestion as items.
8. Reply with the comparison in one table, the blind readers' choice, the top five suggestions, and a recommendation on which
   edition to publish. Publishing stays the owner's decision.

## What went wrong on 2026-12-26

| Measure | 2026-12-19 | 2026-12-26 |
|---|---|---|
| Model for phases A and B | Sonnet 5.5, high | Haiku 5.5, high |
| Phase A minutes | 45 | 92 |
| Phase B minutes | 10 | 17 |
| Facts read in full | 91 of 144 | 41 of 162 |
| Facts corrected in phase B | 22 | 53 |
| Other briefing's developments already found | 14 of 61 | 4 of 39 |

This is not a clean model comparison: Christmas week was quiet, and the orchestration was improvised.

- **Context too small.** `current_model.md`, `state_table.md` and `background.md` come to about 65,000 tokens, and the
  Haiku sessions had about 100,000 in the `omp` harness. The 56 Haiku sessions compacted their context 176 times; the
  phase C and D sessions never did.
- **Silent early stops.** After compaction, some sessions replied with a status note instead of continuing. That ends
  an `omp -p` session with exit code 0, so an unfinished draft looked like success.
- **The orchestrator read too much.** Its context reached about 299,000 tokens. About 47,000 were four printouts of
  drafts and fact lists, and roughly 35,000 were files its launch commands printed although they were already on disk.
- **Prompt not followed to the letter.** To fit the context, later research sessions got extracts of the state files,
  not every listed file. Phase A also overshot its target of 75 to 100 facts.
- **Model pinning.** Subagents started without an agent name took the model of omp's `task` role
  (`github-copilot/mai-code-2-flash`), and omp does not accept a model ID for a running subagent. Each session was
  launched as a separate `omp -p --model ...` process instead. Fixed since: `.omp/agents/` now holds one agent per
  phase with its model and effort (see "Running the phases in omp" in `README.md`).

## Priority 1: before the next run

### 1. Move phase A to a model with room to work (done; the rerun read 63 percent of facts in full in 31 minutes)

- Phase A now runs on `claude-sonnet-5-6`, high, in `PHASE_MODELS`, `prompts/manual_trigger.md` and
  `.omp/agents/briefing-a-research.md`.
- Cost: the harness priced the whole 2026-12-26 run at about $17, with Haiku under $6 of it. Expect phase A to cost
  more on Sonnet; the amount has not been estimated.
- Done when: a run's `metrics.md` shows at least 60 percent of facts read in full and phase A takes under an hour.

### 2. Settle on one way to run the phases (decided 2026-12-26: omp)

- The weekly run uses omp with `prompts/manual_trigger.md`, the phase agents, the preflight and the commands in
  `src/weekly_ai_briefing/harness/`.
- Done when: a run completes all four phases on the right models with no improvised scripts.

### 3. Judge completion by the output, not the exit code (built, not yet used in a run)

- `check-draft` finds missing sections, badly formed facts, missing source copies and untested claims in a draft, and
  items no draft tested. A fact count under the floor is a note.
- `prompts/manual_trigger.md` has the session resume a worker with the printed problems, at most twice.
- Left to do: confirm in the next run that a worker that stops early is caught and completed.
- Done when: a run finishes phase A with every draft passing and no improvised assignments.

### 4. Demand stronger evidence for what matters most (approved and built 2026-12-26, not yet used in a run)

- A fact may support a signal, a claim revision, a new claim or a regime change only if it was read in full or has an
  independent second source. Phase A spends its full reads there, phase B looks for the second source, and phase C
  lists each such fact in its change log.
- `check-standard` compares that list with the facts. A shortfall sends a phase B session to look for a second source
  before phase D starts.
- Of the five signals of the first 2026-12-26 run, one (S&P's cut of Nvidia) had been read only as an excerpt and three in passages.
- Done when: every signal's fact is marked as fully read or carries a second source.

## Priority 2: over the next few editions

### 5. Give each research worker only what it needs (decision)

- Add a command that extracts the claims, rows, watching items and background stories for one dimension.
- Change the phase A prompt so workers read their extract and only the lead reads the full state files.
- Done when: each worker's starting material is under about 25,000 tokens and no claim is left unassigned.

### 6. Keep the evidence in a ledger (built) and shorten the model file (decision, later)

- Problem: `current_model.md` grew from about 18,600 to 24,500 words in one week, and about 72 percent of it is evidence.
  Keeping only recent weeks would let a run of similar headlines push out evidence that matters months later.
- Record: `state/evidence/<edition date>.jsonl`, text in git, added to and never rewritten. Each entry says which leg of
  a claim a fact bears on, for or against, how telling it is, and which event it reports. See `state/README.md`.
- Index: SQLite tables in `state/history.sqlite`, rebuilt from the text, including a full-text index of every run's facts
  so that a fact linked to no claim can be found when a claim is added or revised.
- Reading: the `dossier` command shows a claim's evidence at a fixed length. Reports of one event count once, a third of
  the places go to evidence against the claim, each leg keeps its best support, and the months take turns.
- Trial, 2026-12-26: M-06 and M-08, 158 entries from all fourteen editions, classified by Opus sessions that did not see
  the model's own evidence. At 40 items a dossier is about 1,700 to 1,800 words.
  - It found contradictions the model lacks. For M-06, a court let Amazon's anti-hacking claim proceed against
    Perplexity's server-run agent, which the model lists as support, and California questioned whether banks can pass
    agent losses to customers. For M-08, Workday, Salesforce and Alphabet's search business kept growing, against the leg
    that AI erodes incumbents' cash; SpaceX's $44 billion financing drew outside investors; and Fed Chair Warsh called
    financing conditions "pretty good" outside a small part of the sector.
  - It missed evidence the model has. The M-08 session left out ten facts of 2026-12-26 that the model cites, among them
    S&P's cut of Nvidia, the calm in credit spreads after it, and Anthropic's share price, which the claim's test uses.
- Adopted 2026-12-26 with three rules the checker enforces: every reading of a claim's test is recorded; every fact that
  names a claim is recorded or left out with a reason; and a second reader judges a blind sample each week.
- Extended the same day to all 12 claims: 1172 entries and 201 facts left out. A second model judged 288 of the facts
  blind and differed on 26 (9 percent); seven entries were changed as a result.
- Phase C now adds each week's entries and reads dossiers for the claims the week's facts touch.
- Next, after one or two editions with it: `current_model.md` keeps each claim, its test and its strongest evidence for and against each leg, at about 10,000
  words in all; and a fresh session audits each claim against its whole ledger once a quarter.
- Counts of entries never set a claim's confidence: research looks for evidence on our own claims, so support is easier
  to collect than contradiction.
- Later, only if explicit links and word search miss relevant older facts: a small local embedding model, with its
  vectors in SQLite.
- Done when: the model file stays within budget for four editions, and an audit finds no important evidence missing.

### 7. Check quotations and figures by script before phase B (built, not yet used in a run)

- `check-quotes` lists the quotations and figures that a fact's saved source does not contain. Workers run it on their
  own drafts, and verifiers run it on their slice.
- It is a weak filter. On the 2026-12-26 facts it listed 28 of 162, of which 15 were among the 53 that verification
  corrected; the other 38 corrections were about meaning, attribution or context. It never replaces reading the source.
- Done when: a run shows fewer corrections of quotations and figures in phase B than the run before.

### 8. Make verification more independent (first step done 2026-12-26, not yet used in a run)

- Phase B now runs on `claude-opus-5-6`, high, a stronger model than phase A's Sonnet. On 2026-12-26 Haiku checked
  Haiku. The added cost has not been estimated; compare it after the next run.
- Opus is still the same vendor's model, so it may share some of Sonnet's mistakes. The next step is another vendor's
  model. `openai-codex/gpt-5.6-terra` was considered, but OpenAI retired it from Codex on 2026-12-23, and omp did not
  offer its successor, GPT-6.1 Terra, on 2026-12-26. Look again with `omp models openai-codex`.
- That step needs a change first: the preflight and its test assume Anthropic models. Choose any fallback model at the
  start of a run, not in the middle, and record which one ran.
- Tried 2026-12-27 and 28, outside omp, with `agy` at high effort, on the rerun's fact sheet in a scratch copy
  without Opus's verdicts. Phase B stays on Opus.
  - `gemini-4-neon-high`: 17 minutes. It corrected 12 of 131 facts against Opus's 55, all among Opus's. Of the 43 it
    passed that Opus corrected, 6 changed only the Read field; two fresh Sonnet sessions judged the other 37: 14 real
    errors, 21 harmless fixes, 2 where Opus was wrong. One run used about 87 percent of the five-hour quota and 23
    percent of the weekly one.
  - `gemini-4-carbon-high`: quality untested. It used the whole five-hour quota and 28 percent of the weekly one in 6
    minutes and wrote no verdict. Stopped as too expensive.
  - Untested idea: Neon checks every fact and Opus rechecks only signals, claim tests and facts labelled above
    "level only". A serious error in an ordinary fact would still get through.
- Tried 2026-12-28: Sonnet on two slices (F-58 to F-76 and F-96 to F-114) of the same sheet, chosen as hard ones,
  holding 9 of the errors found above.

  | | Sonnet | Sonnet, new sentence | Opus |
  |---|---|---|---|
  | Of the 9 errors, corrected | 3 | 9 | 9 |
  | Cost of the two slices | $4.60 | $7.25 | not measured |

  The sentence says that an analysis line that is wrong or too strong is a correction. With it Sonnet also made nine
  corrections Opus had not; an Opus session judged them 2 real errors, 6 harmless fixes and 1 wrong. Sonnet also caught
  that Buffalo's halt covers only 20 MW or more, which Opus had missed; the edition was corrected. One run, and Opus
  never had the sentence.
- Adopted 2026-12-28: the sentence is in the phase B prompt, the slice verifiers are `briefing-b-verifier` on
  `claude-sonnet-5-6`, high (`OMP_HELPERS` in `config.py`), and the lead stays on Opus. Seven slices would cost about
  $25, against about $41 for phase B all on Opus; the saving is not yet measured. `generate` still runs all of phase B
  on Opus. To compare after 2027-01-02: phase B's cost, and errors that the edition check or a reader finds.
- Done when: phase B runs on another vendor's model, or a run shows that Opus is independent enough.

### 9. Check the finished edition against the verified facts (used in the rerun: 18 differences corrected)

- After phase D, a fresh Opus session compares every statement with a figure, date, name, attribution or cause with the
  record (`prompts/D_writing/edition_check.md`), and the writer settles each difference.
- `check-edition-review` finds parts nobody compared and differences left open; the findings stay in the run folder.
- Done when: a run ends with it passing. To do after that: make `release` require it.

## Priority 3: better coverage

### 10. Start research from a fixed checklist (used in the rerun; its effect on coverage is not shown)

- `checklist` writes the week's sources from `prompts/A_research/standing_sources.md`, the claims' "check each week"
  lines, the rows' measures and tests due within four weeks, each assigned to one worker.
- `check-draft` fails a draft that does not report each of its entries as read, nothing new, or could not be opened.
- Done when: the share of the other briefing's developments already found rises above the 14 of 61 of 2026-12-19.

### 11. Hold the fact target

- Keep to 75 to 100 facts, fewer in quiet weeks, and spend the time saved on full reads. The prompt already says this;
  `check-draft` notes a sheet over the target.
- Done when: the merged sheet is within the target and no dimension was padded to reach its floor.

## Small gap in the ledger

An entry can be superseded only by one with another id (claim, date, fact and leg), so a wrong entry cannot be replaced
for the same week's fact. On 2026-12-28 the Buffalo entry (M-09, F-74) was edited in place instead. To fix: give a
replacement entry its own id.

## Suggested order

Suggestions 1 to 6 and 8 to 13 of `documents/debriefs/2026-12-26.md` were built on 2026-12-27 and have not yet been used
in a run. Suggestion 7 was tried and adopted on 2026-12-28 (item 8).

1. Run the 2027-01-02 edition, and compare its cost, full reads and revisions with the table in the debrief.
2. Judge the trial of smaller state packs (suggestion 12) from omp's session files and the two drafts: cost, largest
   context and full reads of `ResearchD3` and `ResearchD5` against 2026-12-26 (D3 about $4.95 and 523,000 tokens; D5
   about $6.69 and 561,000 tokens), and against that week's change in the other five workers.
