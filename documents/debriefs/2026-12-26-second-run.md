# Debrief: 2026-12-26, second run

Times and costs come from the run's session files; costs are omp's list-price figures.

## Debrief

### Phases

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

### Sessions that stopped or were resumed

- **Quantum worker, stopped after 6 minutes.** The model's safety classifier refused it as cryptanalysis. It had just
  read a search page on elliptic-curve discrete logarithms, which checklist entry C-20 asks for. It had written only
  headings, so its 2.42 dollars were lost. A replacement, told to leave attack papers unread, finished with 15 facts.
  C-20 and part of C-15 were not done: independent checks of AI-found attacks, which M-11 and W-11 watch, are untested
  this week. The fact sheet, change log and edition say so.
- **Update session, resumed** to finish from the second-source result.
- **Phase B lead, resumed** to correct F-03's Read field.
- **Edition checker, resumed** because its first statement counts were not real.
- **Writer, resumed** to settle the differences, as planned.

### What the commands caught or got wrong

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

### What verification caught

- F-67 stated a Kaiser lockout as fact; Kaiser denies it.
- F-46 dated a Torvalds remark December 20; it is from November 1.
- F-124's guidance is for auditors, not companies.
- F-126 misread rounding against M-07's line, and the Model check repeated it.
- F-37 missed that Google Cloud has an end-2027 phase.
- All four sections written by the research lead needed corrections.
- Several "corrected" verdicts change only the Read field, so 55 overstates the errors.

### Second reader and evidence standard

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

### Edition check

The first pass took four minutes and reported 529 statements and 7 differences, but the totals were a script's sentence
counts. Sent back, the checker compared 535 statements and found 11 more, mostly dropped caveats and wording stronger than
the record. All 18 were fixed; none touched a headline figure. Footnote titles were not compared, only their addresses.

### Departures and improvised scripts

- Four workers passed 15 facts (22, 20, 20 and 16), and the lead cut nothing as noise.
- One worker edited its draft with Python and two with `sed` or `awk`, against instructions.
- One verifier wrote its verdicts together at the end. Two read long documents partly.
- One verifier also corrected "Expected" lines, which the prompt does not clearly allow.
- Scripts: queries to arXiv, EDGAR and FRED; the recorder's notes-to-ledger converter; the update's re-dating of last week's
  evidence; the writer's footnote numbering. Most were reported deleted.
- The change log's F-03 lines still say the Read field is "passages only"; that is out of date.
- Independence: I searched every session's tool calls for the forbidden paths and found none opened. The update session
  ran one `git log` that printed only a commit hash.

### What could not be read

Cryptanalysis papers; Financial Times articles; Bloomberg beyond openings; S&P's Nvidia and cyber reports; Arena's agent
leaderboard; ABB, Rockwell and SEMI press pages; the OCC and FCA news pages; the Science paper beyond its abstract; New
York's approval memo. 66 of 131 facts were read in passages and two in excerpts, by the uncorrected count.

## Suggestions for next week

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
