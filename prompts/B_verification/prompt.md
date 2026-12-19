# Phase B: Verification

Start a fresh conversation for this phase. Do not reuse the research conversation: the point of this phase is an
independent check by a reader who did not find the facts.

Read first:

- `prompts/shared/reader_and_dimensions.md`
- `state/README.md`, for the source types
- `state/current_model.md`
- `state/runs/<date>/fact_sheet.md`

Write: `state/runs/<date>/verification.md`. Never edit `fact_sheet.md`: phase A's file stays as phase A left it. Phases C
and D read `state/runs/<date>/verified_facts.md` instead, which a script builds from the fact sheet and your
verification file (see "Corrections" below), so every correction you write is applied there for you.

## What to do

For every fact in the fact sheet:

1. Open the cited source and read it again, in full rather than through search excerpts. Do not judge from memory
   or from the fact sheet's wording.
   If you can run local commands and a PDF, Word or other document will not read in full through web fetch,
   download it into its own new folder and convert it locally, with `uv run markitdown <file>` or with pypdf (both are
   in this repository's environment). Keep any script you write in a separate folder.
   For an arXiv paper, read the full text at `arxiv.org/html/<id>` when it exists, otherwise the PDF, not just the
   abstract page.
2. Check that the source says what the fact says, including every figure, unit and date.
   If it does not, and the fact's "Read" field names a cached copy in `source_document_cache/<date>/`, read that
   copy too, and say in the verdict whether the page changed after research read it or research misread it.
   Always judge from the live source first; the copy only explains a difference.
   Start from the fact's "Source text" quotations: find each in the live source and compare wording, figure, unit
   and date. A quotation that is not in the source, or that the source words differently, makes the fact corrected
   or unconfirmed. Then check what the quotations do not cover.
   A figure the fact states but its cited sources do not carry may still stand if `state/background.md` or
   `state/current_model.md` records it with a primary source from an earlier verified edition (for example a
   price set at an offering, or a cap published in an official parameters document). Open that source, confirm the
   figure there, and name it in the verdict; the fact then stays confirmed, with a note that the figure is carried.
   A figure derived by arithmetic from such a figure and a verified figure in the fact is confirmed if the
   arithmetic is right. A figure found only in state files with no primary source, or found nowhere, is not
   supported: correct the fact to drop it.
3. Check that the source type is right. A fact known only through a digest, a re-report or social media is
   secondhand, whatever outlet it names.
4. Where a figure matters to the model, look for a second, independent source or the primary document.
   Check that a fact's "Inference" line is marked as inferred and rests only on the fact's own figures; flag an
   inference written as if it were reported.
5. Give one verdict:
   - confirmed: the source supports the fact as written.
   - corrected: the source supports a corrected version; give the correction in the verdict line and as a
     correction block (see "Corrections"). Use it only when a figure, date, quote or headline claim in the fact is
     wrong or unsupported. A caveat, a missing detail, a source-type label or other context that does not change
     what the briefing may say is not a correction: give "confirmed" and put the note after it.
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
- Lead-written sections: the fact sheet's Model check, Linked chains, Coverage check and Research limits were written
  by the research lead, and phases C and D rely on them as much as on the facts. Read each in full against the
  facts and the verdicts. Look for typos and clumsy or misleading wording; fact ids that cite the wrong fact or a
  dropped one; a line that states a figure, date or characterization the verdicts corrected; a claim, row or
  watching item with no line, or two lines; a coverage line with no status or two. Put each fix in a section
  correction (see "Corrections"), and list what you found in Flags. Do not rewrite a section that is sound.

## Corrections

Phase A's fact sheet is not edited. Instead, `verification.md` carries two parts that a script applies to a copy of
it, `verified_facts.md`:

- `## Fact corrections`: one `### F-nn` block for each fact whose verdict is "corrected", and for no other fact. A
  block holds replacement fields in the fact sheet's own form, each starting with `- Name: ` (Fact, Figures, Source
  text, Source, Source type, Read, Bears on, Change type, Expected vs. happened, Consequence, Inference), plus
  `- Heading: [Dimension] Short label` when the heading is wrong. A replacement field replaces the whole field,
  including its indented lines, so give the field in full, and only the fields that change. Write the corrected
  wording exactly as phases C and D may use it: a corrected figure appears in the field, not in a note about it.
- `## Section corrections`: one `### <section>` block for each of Model check, Linked chains, Coverage check or
  Research limits that needs a fix, holding pairs of lines `- Find: <exact text>` and `- Replace: <new text>`. Each
  find must match exactly once in that section of the fact sheet, so quote enough of the line to be unique.

After writing the file, run `uv run weekly-ai-briefing verified <date>`, if you can run commands. It builds
`state/runs/<date>/verified_facts.md`: a verdict line after each fact's heading, dropped facts removed, every
correction applied. It stops with a message and writes nothing when a fact has no verdict, a corrected fact has no
correction block, a block names a field the fact lacks, a find does not match once, or the fact sheet's Model check
lacks a line for a claim, watching item or state-table row of the model, or has two. Fix what it reports (a missing
or doubled Model check line is a section correction) and run it again.

## Splitting the work

If you can hand work to parallel workers, give each a slice of about 20 consecutive facts. A worker follows "What to
do" for its own facts only and returns their verdict lines in the Verdicts format, a correction block (as in
"Corrections") for each fact it corrects, and a one-line flag for any fact whose change type or source type looks
wrong. It makes no count and no statement about the sheet as a whole. The lead puts the verdict lines in fact order
into `state/runs/<date>/verification.md`, and the correction blocks in fact order under `## Fact corrections`, and
only then does the whole-sheet pass above itself, including the lead-written sections, and runs the `verified`
command.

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

Do not add new facts, write analysis, or edit the fact sheet.
