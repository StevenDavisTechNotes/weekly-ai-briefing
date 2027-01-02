# Phase B: Verification

Start a fresh conversation for this phase. Do not reuse the research conversation: the point of this phase is an
independent check by a reader who did not find the facts.

Read first:

- `prompts/shared/reader_and_dimensions.md`
- `state/README.md`, for the source types
- `state/runs/<date>/verification_drafts/state.md`: the claims, their tests, the watching items and the state table. If
  it does not exist, `uv run weekly-ai-briefing state-pack <date> B` writes it. Do not read `state/current_model.md`
  whole; search it for what you need. Only if you cannot run commands, read `state/current_model.md` and
  `state/state_table.md` instead.
- `state/runs/<date>/fact_sheet.md`

Write: `state/runs/<date>/verification.md`. Never edit `fact_sheet.md`: phase A's file stays as phase A left it. Phases C
and D read `state/runs/<date>/verified_facts.md` instead, which a script builds from the fact sheet and your
verification file (see "Corrections" below), so every correction you write is applied there for you.

## What to do

For every fact in the fact sheet:

1. Open the cited source and read it again, in full rather than through search excerpts. Do not judge from memory
   or from the fact sheet's wording.
   If you can run local commands, open each web page or PDF with
   `uv run weekly-ai-briefing fetch <date> <url> --verification`. It downloads the live source, saves its full text in
   `source_document_cache/<date>/verification/`, apart from the copies research read, and prints the file's name; then
   read that file. If it reports an error, read the URL with your web tool instead. For a Word or other document it
   cannot convert, download the file into that folder and use `uv run markitdown <file>`. Keep scripts and other
   temporary files in `tmp/<your role>/`, never in `/tmp`.
   For an arXiv paper, read the full text at `arxiv.org/html/<id>` when it exists, otherwise the PDF, not just the
   abstract page.
2. Check that the source says what the fact says, including every figure, unit and date.
   If it does not, and the fact's "Read" field names a cached copy in `source_document_cache/<date>/`, read that
   copy too, and say in the verdict whether the page changed after research read it or research misread it.
   Always judge from the live source first; the copy only explains a difference.
   Start from the fact's "Source text" quotations: find each in the live source and compare wording, figure, unit
   and date. A quotation that is not in the source, or that the source words differently, makes the fact corrected
   or unconfirmed. Then check what the quotations do not cover.
   If you can run commands, first save your facts' sources with `fetch`, then run
   `uv run weekly-ai-briefing check-quotes <date> --facts <first>-<last>`. It lists quotations and figures that the
   saved copies do not contain; look at those first. It only sorts your work: a listed item may be right in other
   words, and an unlisted one may still be misread, so every fact still gets the full check.
   A figure the fact states but its cited sources do not carry may still stand if `state/background.md` or
   `state/current_model.md` records it with a primary source (search them by name) from an earlier verified edition
   (for example a price set at an offering, or a cap published in an official parameters document). Open that source,
   confirm the figure there, and name it in the verdict; the fact then stays confirmed, with a note that the figure is
   carried.
   A figure derived by arithmetic from such a figure and a verified figure in the fact is confirmed if the
   arithmetic is right. A figure found only in state files with no primary source, or found nowhere, is not
   supported: correct the fact to drop it.
3. Check that the source type is right. A fact known only through a digest, a re-report or social media is
   secondhand, whatever outlet it names.
4. Where a figure matters to the model, look for a second, independent source or the primary document.
   Always do so for a fact not read in full that is a surprise, contradicts a claim, gives a reading of a claim's test or
   has a label other than level only: read its source in full yourself, or find an independent source that did not take
   the figure from the first. If you read it in full, correct its Read field to "full document" by a correction block,
   which here is allowed with that field alone and makes the verdict "corrected". If you find a second source, end the
   verdict line with "Second source: <outlet, date, URL>".
   Check that a fact's "Inference" line is marked as inferred and rests only on the fact's own figures; flag an
   inference written as if it were reported.
5. Give one verdict:
   - confirmed: the source supports the fact as written.
   - corrected: the source supports a corrected version; give the correction in the verdict line and as a
     correction block (see "Corrections"). Use it only when a figure, date, quote or headline claim in the fact is
     wrong or unsupported. A caveat, a missing detail, a source-type label or other context that does not change
     what the briefing may say is not a correction: give "confirmed" and put the note after it.
     This covers every field, not only "Fact" and "Figures". A statement in the heading, "Expected vs. happened",
     "Consequence" or "Inference" that the source contradicts, or states less firmly or more narrowly than the fact
     does, is a correction, not a note: if your note says a line is wrong or too strong, the verdict is "corrected".
   - unconfirmed: the source could not be read, or it does not clearly support the fact. The fact may be
     mentioned only with that caveat and its figures may not be used.
   - dropped: the source contradicts the fact, or the fact is noise under the research rules.

Then check the fact sheet as a whole. This is a separate pass over the whole sheet, after every verdict is written,
and never a conclusion drawn from one slice of it:

- Counts: take them from the script, not from your own tally. Run
  `uv run weekly-ai-briefing metrics <date>` and read the Change types, Source types, Read, Sources
  over a tenth of the facts and Coverage check lines of `state/runs/<date>/metrics.md`. If the request already
  includes whole-sheet counts computed by script (the API route cannot run commands), use those.
- Source mix: copy the Source types and Sources over a tenth lines. For each site listed over a tenth, say which
  facts it supplies and whether they rest on independent documents.
- Read types: if "passages only" or "excerpt only" facts are many, say which dimensions they cluster in.
- Change types: go through every fact whose label is not level only and write "keep" or "relabel to level only"
  with one reason, judged against its colon clause; flag any fact whose clause is missing.
- Model check: flag any claim or row in the current model that the research did not check.
- Coverage check: for every "unconfirmed" development, open the URL the other briefing cites (if any) and the
  primary document it points to, and flag any that a source you can find does confirm. Do not flag a detail the
  line says no source carries.
- Lead-written sections: the fact sheet's Linked chains, Coverage check and Research limits were written by the
  research lead, and phases C and D rely on them as much as on the facts. Read each in full against the facts and the
  verdicts. Look for typos and clumsy or misleading wording; fact ids that cite the wrong fact or a dropped one; a
  line that states a figure, date or characterization the verdicts corrected; a coverage line with no status or two.
  Put each fix in a section correction (see "Corrections"), and list what you found in Flags. Do not rewrite a section
  that is sound.

## Corrections

Phase A's fact sheet is not edited. Instead, `verification.md` carries two parts that a script applies to a copy of
it, `verified_facts.md`:

- `## Fact corrections`: one `### F-nn` block for each fact whose verdict is "corrected", and for no other fact. A
  block holds replacement fields in the fact sheet's own form, each starting with `- Name: ` (Fact, Figures, Source
  text, Source, Source type, Read, Bears on, Change type, Expected vs. happened, Consequence, Inference), plus
  `- Heading: [Dimension] Short label` when the heading is wrong. A replacement field replaces the whole field,
  including its indented lines, so give the field in full, and only the fields that change. Write the corrected
  wording exactly as phases C and D may use it: a corrected figure appears in the field, not in a note about it.
- `## Section corrections`: one `### <section>` block for each of Linked chains, Coverage check or Research limits
  that needs a fix, holding pairs of lines `- Find: <exact text>` and `- Replace: <new text>`. Each find must match
  exactly once in that section of the fact sheet, so quote enough of the line to be unique.

After writing the file, run `uv run weekly-ai-briefing verified <date>`, if you can run commands. It builds
`state/runs/<date>/verified_facts.md`: a verdict line after each fact's heading, dropped facts removed, every
correction applied. It stops with a message and writes nothing when a fact has no verdict, a corrected fact has no
correction block, a block names a field the fact lacks, a find does not match once, or the fact sheet's Model check
lacks a line for a claim, watching item or state-table row of the model, or has two. Fix what it reports (a missing
or doubled Model check line is fixed in your `## Model check`) and run it again.

## Model check

The fact sheet's Model check holds what each research worker noted before the facts were verified. The lead writes the
final one, after every verdict is settled, as `## Model check` in `verification.md`; `verified` puts it in place of the
notes. Write exactly one line for each claim, watching item and state-table row, starting `- M-01: `, `- W-01: ` or
`- <row name>: `: the fact ids for and against, as corrected, without dropped facts; whether they give a reading of the
test, and which; and for a watching item the date of its latest evidence. Keep a gap the notes report, such as a source
that could not be opened. Write "no material evidence" when the item was looked at and nothing was found. Never call a
test met unless a verified fact meets its stated threshold.

## Splitting the work

If you can hand work to parallel workers, give each a slice of about 20 consecutive facts and a number. A worker
follows "What to do" for its own facts only. Its draft has the parts `## Verdicts`, with one line for each of its facts
in the Verdicts format; `## Fact corrections`, with a block (as in "Corrections") for each fact it corrects; and
`## Flags`, with one line for any fact whose change type or source type looks wrong. It makes no count and no statement
about the sheet as a whole, and writes no Model check.

- A worker that can write files writes its draft to `state/runs/<date>/verification_drafts/V<n>.md`, where `<n>` is
  its number. It writes the three headings first. It may save all its sources with `fetch` at the start, but then
  finishes one fact at a time: it writes the verdict, and the correction block if there is one, to the file before it
  opens the next fact's source. An interruption then loses one fact, not the slice. Before it finishes, it checks that
  every fact of its slice has exactly one verdict and every corrected fact a correction block. Its reply is a report of
  at most 150 words: the path, the count of each verdict, and what it could not do. It does not repeat the draft.
- A worker that cannot write files returns its draft, complete, as its reply.

The lead puts the verdict lines in fact order into `state/runs/<date>/verification.md`, and the correction blocks in
fact order under `## Fact corrections`. If the drafts are files and it can run commands, the lead runs
`uv run weekly-ai-briefing merge-verdicts <date>`, which does this and copies the source-mix counts. It writes nothing,
and names the fact, when a verdict is missing or given twice, a corrected fact has no correction block, or a
correction does not apply: settle each in the drafts, opening the source when the answer is not in them, and run it
again. Only then does the lead do the whole-sheet pass above itself, including the lead-written sections, adding to the
merged file, write `## Model check` there, and run the `verified` command. Its reply is a report of at most 150 words:
the path, the count of each verdict, and what could not be done.

## Verification file format

```markdown
# Verification

Edition: YYYY-MM-DD.

## Verdicts

- F-01: confirmed. Source re-read: outlet, date. Note, if any.
- F-02: corrected. Figure is X, not Y, per outlet, date.
- F-03: unconfirmed. Source could not be read; only a digest carried it.
- F-04: dropped. Reason.

## Fact corrections

### F-02
- Heading: [Dimension] Corrected short label
- Figures: the corrected figures, in full.
- Expected vs. happened: the corrected sentence.

## Model check

- M-01: for F-03, F-12; against F-20; no reading of the test.

## Section corrections

### Coverage check
- Find: exact text from the fact sheet's Coverage check
- Replace: the corrected text

## Source mix

Counts by source type and any site above about a tenth of the facts, copied from the script's lines.

## Flags

Mislabelled change types, unchecked model claims or rows, wording problems found in the lead-written sections, and
anything else phase C should know.
```

Leave out `## Fact corrections` or `## Section corrections` when there is nothing to put in it.

## Second sources for facts that matter

This part is for a session whose assignment gives it fact ids: after the lead has run, facts likely to matter that
nobody has read in full (`uv run weekly-ai-briefing thin-reads <date>`), or after phase C, facts it relies on that are
still short of its evidence standard. Do only this: for each, read the source in full or look for an independent second
source, with at least three searches, and add one line to `state/runs/<date>/second_sources.md`, keeping earlier ones.
For what a law, regulation, rule or filing says, the source to read in full is its own text, not a summary or report of
it; when you have read the text, also give `- Source:` with its URL added and `- Source type: primary` in the fact's
block under `## Fact corrections`. The lines are:
`- F-nn: full document, read <time>, supports the fact as written`, `- F-nn: second source: <outlet, date, URL>: what
it states`, or `- F-nn: none found: <what you tried>`. If the source does not support the fact, say so.

Then update the record in `verification.md`:

- after a full read, change the fact's verdict to "corrected" and give `- Read: full document; ...` in its block under
  `## Fact corrections` (add the field to an existing block);
- after finding a second source, end the fact's verdict line with `Second source: <outlet, date, URL>`;
- where the source shows an error, correct those fields the same way.

When a correction changes what a fact says about an item, correct that line of `## Model check` too.

Run `uv run weekly-ai-briefing verified <date>`. Change no other file but `verification.md`.

Do not add new facts, write analysis, or edit the fact sheet.
