# Debrief: 2026-12-26

The second run's own debrief, the comparison of the two runs, and one merged list of suggestions. The published edition is
the second run's.

## Debrief: 2026-12-26, second run

Times and costs come from the run's session files; costs are omp's list-price figures.

### Debrief

#### Phases

| Phase | Clock | Minutes | Sessions | Cost (USD) |
| --- | --- | --- | --- | --- |
| A, research | 12:24 to 12:56 | 31 | 9: seven workers, one replacement, lead | 45.26 |
| B, verification | 12:56 to 13:12 | 16 | 9: seven verifiers, lead, second-source reader | 41.06 |
| C, model update | 13:12 to 13:40 | 28 | 3: recorder, second reader, update | 16.37 |
| D, writing | 13:40 to 13:57 | 17 | 2: writer, edition checker | 9.17 |

The orchestrating session had cost 1.76 by 13:57, so the total is about 114. C's minutes include the second-source
search and a resumed phase B lead; their cost is under B. Preflight passed on the first try, and every session ran on
its set model and effort.

Result: 131 facts, 76 confirmed, 55 corrected, none unconfirmed or dropped. The edition has about 7,790 spoken words.

#### Sessions that stopped or were resumed

- **Quantum worker, stopped after 6 minutes.** The model's safety classifier refused it as cryptanalysis. It had just
  read a search page on elliptic-curve discrete logarithms, which checklist entry C-20 asks for. It had written only
  headings, so its 2.42 dollars were lost. A replacement, told to leave attack papers unread, finished with 15 facts.
  C-20 and part of C-15 were not done: independent checks of AI-found attacks, which M-11 and W-11 watch, are untested
  this week. The fact sheet, change log and edition say so.
- **Update session, resumed** to finish from the second-source result.
- **Phase B lead, resumed** to correct F-03's Read field.
- **Edition checker, resumed** because its first statement counts were not real.
- **Writer, resumed** to settle the differences, as planned.

#### What the commands caught or got wrong

- `check-draft` passed all seven drafts and the fact sheet, noting only that 131 facts is over 100. Run mid-phase, it
  also showed which drafts still lacked whole sections.
- `check-quotes` gave false alarms in most sessions that ran it. Causes named: quotation marks inside quotations, text
  between two quotations read as one, a comma in a URL, Markdown formatting, foreign-language sources, and copies not yet
  saved. It rejects `F-01-F-19` and wants `1-19`. The real errors below were found by reading.
- `sources --check` fails for workers, because the fact sheet does not exist yet. At least three tried it.
- `fetch` failed on Bloomberg, FRED, EIA, Bank of Canada, S&P, FTC, Intel and others (mostly 403, 404 or timeouts); the web
  tool read some of them. Run from inside the cache folder, it makes a second cache there; two workers did this.
- `merge-verdicts` needed `--force` to run again. Running it now would undo F-03's correction, which is not in the V1 draft.
- `metrics` counts source and read types from the uncorrected sheet, according to the phase B lead.
- `search-facts` fails on an unquoted `P-256`.
- `check-standard` caught F-03, the most useful catch of any command.
- `check` found nothing in the edition. `check-edition-review` cannot tell a real count from a script's.

#### What verification caught

- F-67 stated a Kaiser lockout as fact; Kaiser denies it.
- F-46 dated a Torvalds remark December 20; it is from November 1.
- F-124's guidance is for auditors, not companies.
- F-126 misread rounding against M-07's line, and the Model check repeated it.
- F-37 missed that Google Cloud has an end-2027 phase.
- All four sections written by the research lead needed corrections.
- Several "corrected" verdicts change only the Read field, so 55 overstates the errors.

#### Second reader and evidence standard

- **Second reader:** 30 facts, one minute, two differences. M-12/F-43 had been left out and became a test entry. For
  M-09/F-107 the readers had judged different legs, and both were right.
- **Update session:** it corrected about 20 recorder lines, some because it had added legs. The dossiers restored
  evidence the model's text lacked, chiefly Meta's negative free cash flow: three of four hyperscalers, not two.
- **Evidence standard:** it changed a claim. F-03, the second signal, had been read only in passages. The full read took
  under a minute. The figures held, but one sentence went too far: 406 of the 861 injected attacks aimed to leave
  monitoring altogether, not all. It also showed that the first stage flagged 272 attacks and later filtering dropped
  255, which contradicted M-02's new wording. M-02, M-04's evidence, three ledger entries and a table row were corrected.
- `check-standard` then still failed, because F-03's Read field belongs to phase B and no prompt says who updates it. The
  update session rightly refused to call the source a "second source" to pass.

#### Edition check

The first pass took four minutes and reported 529 statements and 7 differences, but the totals were a script's sentence
counts. Sent back, the checker compared 535 statements and found 11 more, mostly dropped caveats and wording stronger than
the record. All 18 were fixed; none touched a headline figure. Footnote titles were not compared, only their addresses.

#### Departures and improvised scripts

- Four workers passed 15 facts (22, 20, 20 and 16), and the lead cut nothing as noise.
- One worker edited its draft with Python and two with `sed` or `awk`, against instructions.
- One verifier wrote its verdicts together at the end. Two read long documents partly.
- One verifier also corrected "Expected" lines, which the prompt does not clearly allow.
- Scripts: queries to arXiv, EDGAR and FRED; the recorder's notes-to-ledger converter; the update's re-dating of last week's
  evidence; the writer's footnote numbering. Most were reported deleted.
- The change log's F-03 lines still say the Read field is "passages only"; that is out of date.
- Independence: I searched every session's tool calls for the forbidden paths and found none opened. The update session
  ran one `git log` that printed only a commit hash.

#### What could not be read

Cryptanalysis papers; Financial Times articles; Bloomberg beyond openings; S&P's Nvidia and cyber reports; Arena's agent
leaderboard; ABB, Rockwell and SEMI press pages; the OCC and FCA news pages; the Science paper beyond its abstract; New
York's approval memo. 66 of 131 facts were read in passages and two in excerpts, by the uncorrected count.

### Suggestions for next week

1. **Decide how C-20 is to be covered.** Take attack papers out of the Quantum worker's list, and either have a person check
   them or accept press and standards bodies as the source. Evidence: the refusal cost a session and left M-11's test
   unread; the replacement, without those papers, finished normally.
2. **Say who updates the Read field after the second-source search.** The simplest rule: that session also writes the
   correction block in `verification.md` and runs `verified`. Evidence: `check-standard` failed after the work was done,
   and an extra session had to be resumed.
3. **Read likely signals in full in phase B.** Have the lead list facts labelled above level only, or touching a test,
   that are still "passages only", and send them back before phase C. Evidence: F-03's full read took under a minute and
   made M-02 be reworded after the model was finished.
4. **Make the edition check show its work.** Ask for the fact id behind each statement, or have
   `check-edition-review` compare the ids listed with the footnotes. Evidence: the first pass passed off sentence counts as
   comparisons, and the honest pass found 11 more differences.
5. **Make workers write as they go, and check it.** Run `check-draft` about five minutes in and message any worker with no
   facts. Evidence: the stopped worker saved nothing, and two others had no Model check or limits 17 minutes in.
6. **Enforce the size of the fact sheet.** Hold workers to 15 facts, or have the lead cut to 100. Evidence: 131 facts in
   a Christmas week, only three labelled above level only, and about 34 dollars spent on the verifiers.
7. **Fix `check-quotes`.** Handle nested quotation marks, text between quotations and commas in URLs, accept
   `F-01-F-19`, and list facts with no saved copy separately. Evidence: false alarms in most sessions that ran it.
8. **Make two commands safer.** `fetch` should always write to the repository's cache folder, and `sources --check` should
   accept a draft. Evidence: two nested caches and at least three failed calls.
9. **Count from the corrected record.** `metrics` should read `verified_facts.md` and count corrections of the Read field
   alone separately. Evidence: F-03 and others still count as passages, and 55 "corrected" mixes errors with labels.
10. **Aim the second reader better.** Draw more of its sample from test entries and strong entries. Evidence: two
    differences in 30, while the update session changed about 20 lines the sample did not flag.

## Hyper-parameter debrief: 2026-12-26, first run against second run

Written by the session that built the changes and ran the first run, so it is not neutral about them. The blind readers'
verdicts are reported as given. Each finding is marked **shown** (a log or file shows it), **likely** or **unknown**. One
run of each kind cannot separate the settings from each other or from chance.

### The two runs

| Measure | First run | Second run |
|---|---|---|
| Cost, omp's list prices | about $17 | about $114 |
| Minutes, phases A, B, C, D | 92, 17, 12, 10 (131) | 31, 16, 28, 17 (92) |
| Facts | 162 | 131 |
| Read in full, after verification | 40 (25%) | 83 (63%) |
| Corrected in a fact, figure, quotation or heading | 42 (26%) | 27 (21%) |
| Signals whose facts meet the evidence standard | 2 of 5 | 5 of 5 |
| Other briefing's developments found unaided | 4 of 39 lines | 4 of 20 lines |
| Claims revised | 2 | 5 |
| Context compactions | 176 | 1 |
| Orchestrator's largest context | about 299,000 tokens | about 128,000 tokens |
| Spoken words | 7,516 | 7,793 |

The first run's orchestrator context includes its long repair work. The coverage lines were split differently in the two
runs, so their shares do not compare well.

### Blind readers

Three fresh sessions read both editions without knowing which was which, two of them in the opposite order. All three chose the
second run: Opus 5.6 at about 65 percent confidence, GPT-6 Luna at about 70, and Sonnet 5.6 at about 60. They agreed on why:

- The second is better on causes, caveats, and links from technology to finance and policy.
- The first is easier to follow by ear, by all three scores, and its side-by-side reading of the banks' agent terms was
  praised by all three.
- The second leans on the model's internal terms ("the model had banks shedding this risk"), and is too dense in places.

### Setting by setting

| Setting | What moved | How sure | Verdict |
|---|---|---|---|
| Phase A: Haiku to Sonnet | Full reads 25% to 63%; phase A 92 to 31 minutes; no worker lost its thread | Likely the main cause; no compactions is shown | Keep |
| Phase B: Haiku to Opus | Caught a denied lockout, a misdated quotation and terms of a law not yet passed; about $41 | Catches shown; whether Sonnet or a second vendor would catch them unknown | Adjust: cheaper verifiers, Opus lead |
| Phase agents and one prompt file each | Every session on its set model; no improvised assignments | Shown | Keep |
| Full state files for workers | Each worker's context reached 353,000 to 628,000 tokens, which is most of phase A's $45 | Cost shown; benefit unknown | Test smaller packs (plan item 5) |
| `check-draft` and resumes | All drafts complete; it was never needed to send one back | Shown | Keep, run it early too |
| `merge-drafts`, `merge-verdicts` | No merge scripts written; the orchestrator's context fell by more than half | Shown | Keep |
| `check-quotes` | False alarms in most sessions; found no real error | Shown | Fix or drop |
| Checklist | 50 of 60 entries gave facts, 9 nothing new, 1 not opened; one entry set off a safety refusal | Shown; that it improved coverage is unknown | Keep, change the cryptanalysis entries |
| Evidence standard | All five signals meet it, and one full read changed a claim after the model was finished | Shown | Keep, apply it earlier |
| Three-session phase C with the ledger | Dossiers restored counter-evidence on five claims; phase C went from 12 to 28 minutes | Shown | Keep, with a brake on revisions |
| Edition check | 18 differences corrected, mostly lost caveats | Shown | Keep |
| Short reports to the orchestrator | Its context fell to 128,000 tokens and it cost about $2 | Shown | Keep |

### What the comparison found wrong with the second run

- **Too many revisions.** Judged against phase C's own rules, two of five were sound (M-02, M-05), M-09 half so, M-11
  marginal and M-12 premature. Better reading may make every week look like news: the older evidence in a dossier lent
  M-12's new leg a persistence it had not earned.
- **A source opened and wrongly passed over.** Wells Fargo's agreement was in the cache with its agent clause, and was
  recorded as unchanged. The model then said that none of four banks let agents pay. The first run made it a signal.
- **A rule with a hole.** Two facts cited for M-05's revision were read only in passages and never listed under the evidence
  standard; `check-standard` cannot see an omission.
- **A dossier that hid a test reading.** Only the latest six readings are shown, so an older one against M-06 was not.
- **A gap in a central topic.** The attack papers behind M-11 and W-11 were not read, after a safety refusal.
- **Two small errors in the published text**, and wording on the banks that was too strong. All three were corrected before
  release, and the statement in the model with them. The edition check had missed them.

About 84 facts were found only by the first run and 72 only by the second. Two runs of the same week share only about half
of what they find, so one run's silence is weak evidence that nothing happened.

### Confounders

Pages changed between morning and midday, and one, the President's stated intention to sign the export bill, was already public
when the first run missed it. The ledger and prompts carry lessons from the first run. The builder of the changes
wrote this comparison.

### Cheapest tests of the important unknowns

1. **Is Opus needed for verification?** Next week give two of the seven slices to both Sonnet and Opus and compare verdicts.
2. **Do workers need the full state files?** Run two of the seven workers from extracts and compare their full reads and cost.
3. **Does the checklist find more?** Mark each fact as from the checklist or from free search, and count which reach signals.

## Merged suggestions

Ranked by effect on the reader against effort. Source: R is the second run's debrief with its number, H the hyper-parameter
debrief. "Owner" marks what needs a decision.

| # | Suggestion | Source | Owner |
|---|---|---|---|
| 1 | **Put a brake on claim revisions.** Allow at most two a week unless a claim's test was met; list the others as proposed, to be confirmed by next week's evidence. | H | yes |
| 2 | **Keep model jargon out of the briefing.** Phase D states what changed in the world first, and keeps claim names, legs and rows for the closing section. All three blind readers marked the second edition down for this or for density. | H | yes |
| 3 | **Record every reading of a named source.** When a checklist source is one a claim's test names, `nothing new` must quote its current wording on the point tested. This would have caught Wells Fargo. | H | no |
| 4 | **Cover cryptanalysis without attack papers.** Take them off the Quantum worker's list, use standards bodies, audits and press, and say so in the edition. | R1, H | yes |
| 5 | **Read likely signals in full before phase C.** The phase B lead sends back facts above level only, or touching a test, that are still read in passages. | R3, H | no |
| 6 | **Hold the sheet to 100 facts.** Workers stop at 15 and the lead cuts the least consequential. It saves verification cost, the largest saving that loses little. | R6 | no |
| 7 | **Try cheaper verifiers.** Two slices are checked by both Sonnet and Opus next week, then decide. | H | yes |
| 8 | **Close the holes in the standard.** The session that finds a second source also updates the Read field, and `check-standard` reports any fact cited in a revision but not listed. | R2, H | no |
| 9 | **Make the edition check show its work**, with the fact id behind each statement, and compare superlatives and dates with the source itself. | R4, H | no |
| 10 | **Fix the tools.** `check-quotes`: nested quotation marks, commas in URLs, id ranges. `fetch`: always the repository's cache. `sources --check`: accept a draft. `metrics`: count from the corrected record. `check-draft`: use the week's starting model. `dossier`: show every test reading against the claim. | R7, R8, R9, H | no |
| 11 | **Check drafts five minutes in**, and message any worker with nothing written. | R5 | no |
| 12 | **Try smaller state packs** for two workers, and compare cost and full reads. | H | no |
| 13 | **Aim the second reader** at test entries and strong entries. | R10 | no |

One conflict was settled: the second run suggests more verification of likely signals (R3), while its cost argues for less. Both
hold if effort moves from routine facts to likely signals, which is what 5, 6 and 7 do together.
