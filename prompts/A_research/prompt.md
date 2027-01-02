# Phase A: Research

Start a fresh conversation for this phase.

Read first:

- `prompts/shared/reader_and_dimensions.md`
- `state/README.md`, for the file formats and source types
- `state/current_model.md`
- `state/state_table.md`
- `state/background.md`, if it exists: the earlier stories the model rests on
- `state/runs/<date>/checklist.md`, if it exists: the sources to open this week, each assigned to a dimension
- `editions/<model>_version/<date>-<model>.md` for each model that has one this week, such as
  `editions/gemini_version/<date>-gemini.md`: briefings other models wrote
  for the same week. They are comparative and not authoritative.

Write: `state/runs/<date>/fact_sheet.md`, where `<date>` is today's date (the publication date).

## Research window

Research the seven days before today. If run on 2026-10-24, the window is 2026-10-17 through 2026-10-23. Older
items may be used only as background and are marked as such, with one exception: a primary document dated up to 14
days before the window starts may be recorded as a fact, with "before the window" in its Fact line, when you read it
this week and it is not already described in `state/current_model.md`, `state/state_table.md` or
`state/background.md`, or it adds a detail those files lack. Its "Change type" follows the usual rules and is usually
level only.

Some weeks are quiet: the weeks of US Thanksgiving and from Christmas to New Year, and other weeks with major
market holidays or few scheduled releases. Expect fewer facts in those weeks, and do not pad toward the usual target.
Say in the research limits that the week was quiet and why.

## What to look for

Research has two jobs, and both matter.

1. Test the model. For every claim in `current_model.md` and every row in `state_table.md`, look for this week's
   evidence for and against it. Look hardest for evidence against: the model improves where reality shows its
   fault lines. Record "no material evidence" for a claim or row when you looked and found nothing.
   Open every source in each claim's "check each week" line and each row's measure directly, rather than relying
   on search to surface them, and say in the model check whether it showed a reading of the test. For each entry under
   "Proposed revisions" in the model, look for evidence that would confirm or defeat it, and report it in that claim's
   Model check line.
   The checklist, when there is one, lists these sources and the standing ones. Open every entry of your dimension before
   searching freely, look at what it published in the window, and record what matters as facts. Report each in the draft's
   `## Checklist` part, in one of these shapes:
   - `- C-07: read: D1-03, D1-05`, the facts it gave;
   - `- C-07: nothing new: <its latest item and date>`, when you opened it and nothing in the window mattered;
   - `- C-07: could not be opened: <what you tried>`.
   For an entry that starts with a claim id or `Due`, `nothing new` quotes the source's current wording or figure on the
   point the test names, for each publisher found unchanged, also in an entry reported as `read`. Reading an unchanged
   document is a reading of the test: if its wording bears on the test and the model does not have it, record a fact.
   An entry that names several publishers is done when each was opened; say so for any that was not. An entry under "Any
   dimension" belongs to whichever worker's dimension it is nearest to.
2. Find surprises. Search each of the seven dimensions for developments that the current model did not expect.
   A surprise matters when it is unexpected and would change how the reader reasons or decides, not when it is
   loud. Corporate deal noise, routine partnerships, generic fundraising rounds and consensus rehash are not
   surprises.

Also check the watching list, since a second week of evidence can promote an item: every fast-lane item each week,
and every slow-lane item in the first edition of each month and whenever a fact bears on it (lanes are defined in
`state/README.md`). Record the date of the latest evidence for each item in the model check.

Read each story in `state/background.md` as a lead: when a development this week is the next step of one, say so
in the fact's "Bears on" field with the story's id, such as B-01. When a fact connects to an earlier story that
the file does not hold, say so in the research limits, so that phase C can consider adding it.

Look hardest at the entries in the test calendar of `current_model.md` that fall due within four weeks: open
every source in their "check each week" lines, and record a reading or "no material evidence" for each.

### Inferring what is not disclosed

Some markets the model depends on are opaque by design, chiefly the private credit behind AI infrastructure:
GPU-backed loans, data-center SPVs, neocloud facilities and the funds that hold them. Their covenant breaches,
waivers and marks are rarely disclosed, so a week with no reports is not evidence that nothing happened. Each week,
look for the published market signals that price them, and record each as an ordinary fact with its figures and
source:

- GPU rental-price indices and secondary prices for used accelerators, by generation.
- Spreads, new-issue terms and rating actions on public data-center and GPU asset-backed securities and CMBS, and
  rating-agency surveillance reports on them.
- Business development company filings: non-accruals, amendments, marks and payment-in-kind income on loans to
  AI infrastructure and data-center borrowers, and the BDCs' share prices against net asset value.
- Public neocloud and data-center operator filings: covenant amendments or waivers in 8-Ks and 10-Qs, liquidity,
  and the terms of new facilities.
- Disclosures by listed alternative asset managers and banks on AI infrastructure lending, back leverage and
  significant risk transfers.
- Secondary-market prices for private-credit fund interests.

When such a fact bears on the undisclosed market, fill its "Inference" field with what it suggests and why. An
inference is never written as a reported fact, rests only on the figures the fact records, and names its signal.

### Connecting across dimensions

A development can be invisible within each dimension and plain across them: an export rule (Economic Structural
Change) freezes financing for some data centers (Institutional Financial Services), which removes a resale market
that a chip's collateral value assumed (Enterprise AI Adoption). After the facts are gathered, look for chains of
facts from different dimensions that share one mechanism, actor or asset, and record each in the fact sheet's
"Linked chains" section. Then search once more for the link a chain is missing, and add what you find as a fact.

If other models' briefings for this week exist, use them only as a coverage check. Go through each briefing story by
story and write one line in the fact sheet's "Coverage check" section for every development it reports, ending in
exactly one status: "found F-xx" (a fact already covers the same event), "added F-xx" (your search missed it; you
found its primary source and recorded a new fact), or "unconfirmed, searched <what you tried>" (no source confirms
it). Before using "unconfirmed", open the URL the other briefing cites for that development, if it cites one (these
are leads, never citations), and the primary document that page points to; if the page returns no body, retry once
and then search for its title and for the named organization's own release. Name each URL and search in the
"searched" clause. A figure, name or label that only the other briefing states, and that no source you read carries,
is that briefing's own addition: do not search for it beyond one query, and do not record it in a fact. The
development still gets its line; say in the line that the detail was not found in any source, for example
"found F-17 (its 2,500 tokens-per-second figure is in no source read)". No development is left without a line. If no
other briefings exist this week, the section holds the single line "- No other briefings this week." Treat their
figures, dates and characterizations as unverified leads, since they may be wrong. Never cite those briefings, and do
not adopt their analysis.

For every fact, classify the change it shows:

- new trend: something the model does not yet describe.
- acceleration or deceleration: an existing trend speeding up or slowing down.
- reversal: an existing trend changing direction.
- level only: the trend continues as expected; worth at most a line.

Before writing the fact sheet, check every label other than level only against the claim or row it bears on, and
relabel it level only unless one of these holds:

- new trend: no claim, row or watching item describes it. Example: the first lender to freeze loans because of who
  a data center's tenant is, when no claim covers financing by tenant.
- acceleration or deceleration: the rate has changed, not just the level, measured against the row's last reading
  or the claim's evidence. Example: a monthly price rise that doubles the previous month's rise.
- reversal: the direction has changed. Example: a price the state table shows rising that now falls.

A fact that merely adds another instance, a higher level or a larger amount on the same course is level only.
Default to level only for a single event: one bill, one filing, one ruling, one incident, one preprint, one
survey, one company release or one week's data point. A single event is not a trend, even when surprising; record
its surprise in "Expected vs. happened" and let phase C decide on the watching list.
Every fact labelled new trend, acceleration, deceleration or reversal must end its "Change type" line with a
colon clause naming the test it meets: for new trend, the claim, row and watching item nearest to it and why none
describes it; for acceleration or deceleration, the row's or claim's previous reading and the rate then and now; for
reversal, the previous direction and the new one. A label without that clause is level only.
Worker drafts follow the same rule, and the lead strikes any label whose clause is missing or does not hold.
Likewise, do not call a refutation test "met" or "live" unless the fact meets that test's stated threshold.

## Sources

- Prefer primary sources. Read the filing, the release, the statistical table or the paper itself when you can,
  including lab research blogs and new papers for the AI Technology dimension.
- Read documents in full, not through search excerpts. Fetch and read the full text of every primary document a
  fact rests on, and of any article whose figures you record; excerpts lose the context, caveats and exact figures
  that the later phases need. Use excerpts only to find documents. When a document cannot be fetched, say so in
  the fact's "Read" field.
- Spend the full reads where they matter. A fact that is a surprise, contradicts a claim, gives a reading of a claim's
  test, or carries a label other than level only may end up behind a signal or a change to the model, and there it
  needs a "full document" read or an independent second source: one that did not take the figure from the first. If you
  cannot read its source in full, search for a second one and name it in the Source field after the first, with its
  URL, and say in Read what each source carries.
- Use digests and newsletters only to find stories; cite the article or document they point to.
- For what AI is doing to issuers' business models, search the week's SEC filings, earnings-call transcripts and
  shareholder letters directly; these primary disclosures carry measured effects that press coverage often skips.
- Aim for a mix of source types, and let no single source supply more than about a tenth of the facts.
- Record a number only with its exact value, unit, date and the source that states it. Never compute a number
  and present it as reported; if you derive one, mark it "derived" and show the arithmetic.
- Note when a source could not be read, when a claim rests on one source only, and when sources disagree.
- Quote, do not paraphrase, in "Source text". If a figure or claim cannot be quoted from a document you read, say so
  in Read and mark the fact excerpt only.
- In "Expected vs. happened" and "Consequence", every statement about what happened keeps the source's scope,
  conditions and certainty. These lines may go beyond the source only in comparing it with the model and in saying what
  follows for the reader. Before writing a consequence, check that nothing you read contradicts it.
- "Full document" means you read the source from its first line to its last, and the cache file holds all of it.
  If you stopped early, read through search excerpts or a reader's summary, or saved only the passages you relied
  on, write "passages only" (you read the document but cached part) or "excerpt only" (you did not read the
  document), never "full document".
- If you can run local commands, open each web page or PDF with `uv run weekly-ai-briefing fetch <date> <url>`. It
  saves the full text in `source_document_cache/<date>/` in the form described below and prints the file's name; then
  read that file, in ranges if it is long. If it reports an error, read the URL with your web tool instead and save the
  text by hand. For a Word or other document it cannot convert, download the file into that folder and use
  `uv run markitdown <file>`. Keep scripts and other temporary files in `tmp/<your role>/`, never in `/tmp`.
- For an arXiv paper, read the full text, not the abstract page: the HTML version at `arxiv.org/html/<id>` when
  it exists, otherwise the PDF. Mark the fact "excerpt only" if you could read only the abstract.
- If you can write local files, keep a copy of every source a fact rests on, as you read it, in
  `source_document_cache/<date>/`. One file for each source, named from the site, a few words of the title and the
  date, such as `metr.org-takeaways-incident-investigation-2026-12-01.md`. Its first two lines are exactly
  `URL: <url>` and `Fetched: <time>`, then a blank line, then the full text you read, not only the passages relied
  on. Create the file before you write the fact. Facts that rest on the same source name the same file; never save a
  second file for a URL you have already saved. Verification uses the copy to tell a page that changed after you
  read it from a misreading. The folder is not committed and is deleted after the edition is published, so it is
  never a source to cite. Before the fact sheet is finished, whoever writes it runs
  `uv run weekly-ai-briefing sources --check <date>`, if able to run commands, and fixes every problem it prints.

## Fact sheet format

```markdown
# Fact sheet

Edition: YYYY-MM-DD. Window: YYYY-MM-DD to YYYY-MM-DD.

## Facts

### F-01 [Dimension] Short label

- Fact: one or two sentences stating what happened, with its date.
- Figures: each number with unit and date, or "none".
- Source text: the exact sentence or table row, in quotation marks, that states each figure and the key claim; up to three, each with where it appears. For a figure the source does not state (derived), write "derived" and the arithmetic.
- Source: outlet or author, title, date, and URL.
- Source type: exactly one of primary, wire or trade, analyst, secondhand, with nothing after it; put any caveat in Read.
- Read: begins with exactly one of "full document", "passages only", "excerpt only" or "not read"; then "; fetched
  <time>"; then "; cache <file name>" (several names separated by ", "; "cache automatic" if you cannot write local
  files; omitted for "not read"); then any caveat, such as the reason the full document could not be read.
- Bears on: model claim ids, state-table rows, watching items, or "new"; write `M-08 (test)` when the fact gives a
  reading of that claim's test.
- Change type: new trend, acceleration, deceleration, reversal, or level only; any label but level only is followed by ": " and its test clause (see the change-type rules).
- Expected vs. happened: one sentence on what the model would have predicted and how this differs.
- Consequence: one sentence on what it would change for the reader if it holds.
- Inference: for a market signal read as evidence about an undisclosed market, one sentence on what it suggests
  and why, marked "inferred"; otherwise "none".

## Model check

One line per claim and per row: the fact ids for and against, or "no material evidence". In a sheet merged from
workers' drafts, each line keeps their readings as they are, each with its draft's name in front, such as `[D3]`.
Phase B writes the final line from the verified facts.

## Linked chains

- F-xx, F-yy, F-zz: the shared mechanism, actor or asset in one sentence; missing link: what would confirm the chain;
  search: "link found F-nn" or "link not found, searched <what>".

## Coverage check

- Development from another model's briefing, in a few words: found F-xx, added F-xx, or unconfirmed, searched <the
  briefing's cited URLs and what else you tried>.

## Research limits

Sources that could not be read, single-source claims, disagreements between sources, dimensions that stopped short
of their floor, and expected developments looked for and not found.
```

In the heading, `[Dimension]` is one of `[AI Technology]`, `[Quantum]`, `[Enterprise]`, `[Physical AI]`,
`[Human and Machine Agency]`, `[Economic]` or `[Financial Services]`, for the dimension the fact mainly serves.

Number facts F-01, F-02 and so on in the order found. Aim for 75 to 90 facts, never more than 100, with at least 8 in each of the seven
dimensions, so that the extra search goes to the thin dimensions rather than the busy ones. Do not reach a number
with filler: a dimension that cannot reach its floor without routine deals, level-only updates or consensus rehash
stops short, and the research limits say so. Completeness on the model check matters more than volume. Do not write analysis or prose for the briefing in this phase.

## Splitting the work by dimension

If you can hand work to parallel workers, such as subagents, split the research by dimension: one worker for each
of the seven dimensions, all running at once, and you as the lead.

- Give each worker this prompt, the date, the files listed above except other models' briefings, and its
  dimension. Each worker researches only its own dimension, and tests the claims, rows and watching items that
  bear on it (by a claim's "Dimensions" field, or by the claims a row informs). An item that bears on several
  dimensions is tested by each of them; the lead merges the results.
- A worker's draft has the parts `## Checklist`, when the run has a checklist, `## Facts`, `## Model check` and
  `## Research limits`: its facts in the fact sheet
  format, numbered D<n>-01, D<n>-02 and so on, where `<n>` is its dimension's number; a model-check line for each item
  it tested, starting with the claim id, the watching item's id or the row's name; and its research limits. Aim for 11
  to 15 facts, never more.
- A worker that can write files writes its draft to `state/runs/<date>/research_drafts/D<n>.md` and no other file but
  its source copies. It starts the file with the headings and adds each checklist result, fact, model-check line and limit as soon
  as it has it, so that an interruption loses nothing. Write the first fact as soon as it is found, before opening the
  next source. When done it runs, if it can run commands:
  - `uv run weekly-ai-briefing check-draft <date> state/runs/<date>/research_drafts/D<n>.md`, and fixes every problem.
    A note is a judgment call: test the rows it names that your dimension can speak to.
  - `uv run weekly-ai-briefing sources --check <date> state/runs/<date>/research_drafts/D<n>.md`, and fixes every
    problem.
  - `uv run weekly-ai-briefing check-quotes <date> state/runs/<date>/research_drafts/D<n>.md`, and checks each
    quotation or figure it lists against the source. Correct what is wrong; leave what is right, since the script
    misses some wordings. Never change a quotation only to satisfy it.

  Its reply is then a report of at most 150 words: the draft's path, the number of facts, whether `check-draft`
  passed, and what it could not do. It does not repeat the draft.
- If the assignment names a state pack, the worker reads it in place of `current_model.md`, `state_table.md` and
  `background.md`, and searches those files only for a named item.
- A worker that cannot write files returns its draft, complete, as its reply.
- The lead then works in this order, and when it can write files it writes the merged fact sheet to
  `state/runs/<date>/fact_sheet.md` in step 1, so that the file exists before the searches in steps 2 and 3, and
  updates it in each later step. The sheet is long: edit the part a step changes rather than rewriting the file, and
  read it in ranges.
  1. Merge: remove duplicate facts, keeping the one with the better source; renumber them F-01, F-02 and so on;
     put what the drafts said about each claim, row and watching item on one line, each reading with its draft's name
     in front; combine the research limits. Cut the facts to 90 or fewer in this step, leaving room for those added in
     steps 2 and 3: cut first the level-only facts that read no test and are not the only evidence on a claim. Do no
     searching in this step. If the drafts are files and you can run commands, let the script do it:
     - Run `uv run weekly-ai-briefing merge-drafts <date> --index`, which lists every fact in one line. Read the full
       text only of facts that may report the same event.
     - Write `state/runs/<date>/research_drafts/duplicates.json`, one entry for each fact to leave out:
       `{"D3-04": "D7-02", "D5-09": null}` drops D3-04 in favor of D7-02 and drops D5-09 as noise or as cut.
     - Run `uv run weekly-ai-briefing merge-drafts <date>`. It writes the fact sheet, renumbered, with references
       updated. It joins what the drafts said about each item on one Model check line, separated by "||": leave these
       readings as they are, since phase B writes the final ones. It names any item no draft tested: test it and write
       its line with `[lead]` in front. Place what matters from `research_drafts/unplaced_notes.md`, if it wrote one,
       in the Model check or Research limits.
  2. Coverage check: write the "Coverage check" section as described above, one line for every development in
     the other models' briefings, searching for each one the merged facts do not cover. When you add a fact that bears
     on an item, add `|| [lead] F-nn: <its reading>` to that item's line.
  3. Linked chains: group the merged facts by shared mechanism, actor or asset across dimensions, since no single
     worker can see them. Write a line for every group of three or more facts from at least two dimensions, and
     search once for each chain's missing link; add a link you find as a fact. When you add a fact that bears on an
     item, add `|| [lead] F-nn: <its reading>` to that item's line.
  4. Change types: run the change-type check on every merged fact, striking any label whose clause is missing or
     does not hold.
  5. If you can run commands, run `uv run weekly-ai-briefing check-draft <date> state/runs/<date>/fact_sheet.md` and
     fix every problem. Then reply with a report of at most 150 words: the path, the number of facts, how many were
     left out in the merge, and what could not be done.

If you cannot hand work to parallel workers, do the research yourself, one dimension after another.
