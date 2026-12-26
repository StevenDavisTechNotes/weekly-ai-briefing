# Plan: a smoother, more informative and more certain weekly run

Written 2026-12-26, after that day's edition. Only the omp phase agents and their preflight check are implemented so
far. Items marked **decision** change the model table or a phase prompt and need the owner's approval.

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
- **Prompt not followed to the letter.** To fit the context, later research sessions got extracts of the state files,
  not every listed file. Phase A also overshot its target of 75 to 100 facts.
- **Model pinning.** Subagents started without an agent name took the model of omp's `task` role
  (`github-copilot/mai-code-2-flash`), and omp does not accept a model ID for a running subagent. Each session was
  launched as a separate `omp -p --model ...` process instead. Fixed since: `.omp/agents/` now holds one agent per
  phase with its model and effort (see "Running the phases in omp" in `README.md`).

## Priority 1: before the next run

### 1. Move phase A to a model with room to work (decision)

- Change phase A in `PHASE_MODELS` (`src/weekly_ai_briefing/config.py`), in the matching table in
  `prompts/manual_trigger.md` and in `.omp/agents/briefing-a-research.md`. Suggested: `claude-sonnet-5-6`, high.
- Cost: the harness priced the whole 2026-12-26 run at about $17, with Haiku under $6 of it. Expect phase A to cost
  more on Sonnet; the amount has not been estimated.
- Done when: a run's `metrics.md` shows at least 60 percent of facts read in full and phase A takes under an hour.

### 2. Settle on one way to run the phases

- Try `uv run weekly-ai-briefing generate` first. It takes its models from `PHASE_MODELS`, so pinning is not a problem,
  and it already runs seven parallel workers and keeps their drafts.
- Test phase A alone on a scratch copy of the repository, since it writes run files. It uses the paid API.
- If its research is weaker than the interactive route, keep the interactive route and move this run's launcher,
  fetch, lint and merge scripts from the temp folder into the package, with tests.
- Done when: one documented command or prompt runs all four phases on the right models with no improvised scripts.

### 3. Judge completion by the output, not the exit code

- Add a check for worker drafts: required sections present, every fact field filled, fact count within range, and a
  model-check line for every assigned claim, row and watching item.
- When a draft fails, resume the worker with the list of what is missing. Stop after two resumes and report the gap.
- Done when: a deliberately truncated draft is caught and resumed in a test, without calling the API.

### 4. Demand stronger evidence for what matters most (decision)

- In the phase A and B prompts, require a full read or an independent second source for any fact that supports one of
  the five signals, a claim revision or a regime change.
- Phase C chooses the signals after phase B, so also have phase C list any choice that falls short. Verify those facts
  before phase D starts.
- Done when: every signal's fact is marked as fully read or carries a second source.

## Priority 2: over the next few editions

### 5. Give each research worker only what it needs (decision)

- Add a command that extracts the claims, rows, watching items and background stories for one dimension.
- Change the phase A prompt so workers read their extract and only the lead reads the full state files.
- Done when: each worker's starting material is under about 25,000 tokens and no claim is left unassigned.

### 6. Trim the state files (decision)

- `current_model.md` grew from about 18,600 to 24,500 words in one week.
- Set a word budget in `state/README.md`. Phase C would keep the evidence that defines each claim plus about the last
  four weeks, and cut the rest. Git history and `state/history.sqlite` keep the older text.
- Done when: the file stays within budget for four editions and no claim loses its test or its founding evidence.

### 7. Check quotations and figures by script before phase B

- For each fact, look for its quotations and figures in the saved source, and give verifiers the mismatches first.
- Treat this as triage only. It cannot judge meaning, and derived figures need a separate mark.
- Done when: the mismatch list is produced automatically for every fact sheet.

### 8. Make verification more independent (decision)

- Run phase B on a stronger model than phase A, or at least a different one. On 2026-12-26 Haiku checked Haiku.
- Done when: the model table shows different models for A and B.

### 9. Check the finished edition against the verified facts

- After phase D, a fresh session compares every figure, date, attribution and caveat in the edition with
  `verified_facts.md` and the flags in `verification.md`, and lists differences for correction.
- The 2026-12-26 edition got a read-through by the orchestrator and a script that only tested whether each number
  appears somewhere in the verified facts or the model.
- Done when: the check runs before every release and its findings are kept in the run folder.

## Priority 3: better coverage

### 10. Start research from a fixed checklist

- Generate it each week from the claims' "check each week" lines, the test calendar, scheduled data releases, and the
  major labs' system-card and safety pages.
- Every entry ends as read, nothing new, or could not be opened.
- Done when: the share of the other briefing's developments already found rises above the 14 of 61 of 2026-12-19.

### 11. Hold the fact target

- Keep to 75 to 100 facts, fewer in quiet weeks, and spend the time saved on full reads. The prompt already says this;
  the draft check in item 3 should enforce it.
- Done when: the merged sheet is within the target and no dimension was padded to reach its floor.

## Suggested order

1. Approve or reject the decisions in items 1 and 4.
2. Test `generate` for phase A (item 2).
3. Build the draft check (item 3).
4. Run the next edition and compare its `metrics.md` with the table above.
5. Choose the Priority 2 work from what that run shows. If a larger-context model fixes the reading problem, item 5
   matters less.

## Open questions

- Does `generate` detect and retry a phase A worker that returns an incomplete draft?
- Would `extendedContext: true` lift the limit of about 100,000 tokens on Haiku? The user's omp config has it `false`,
  which keeps models on their default or standard-price windows. That probably explains the limit but is not confirmed.
  Test it on one Haiku session; it may cost more per token, but could be cheaper than item 1.
