# Phase D: Writing

<!-- cspell:ignore ɹɪdʒˈɛti Subodh Kulkarni suːbˈoʊd kʊlkˈɑːɹni espeak -->

Start a fresh conversation for this phase.

Read first:

- `prompts/shared/reader_and_dimensions.md`
- `state/current_model.md` and `state/state_table.md`, as revised by phase C this week
- `state/runs/<date>/change_log.md`
- `state/runs/<date>/verified_facts.md`: the fact sheet with phase B's verdicts and corrections already applied
- `state/runs/<date>/verification.md`, for its flags and whole-sheet notes
- `state/pronouncers.md`, the pronouncer lexicon
- `state/background.md`, the earlier stories the model rests on
- From the previous edition, only its Orientation part and its closing metadata block: run
  `uv run weekly-ai-briefing previous-edition <date>`, which prints just those. Without commands, read only those two
  parts of the latest file in `editions/markdown_format/` dated before `<date>`. Do not open the rest of it or any
  older edition.

Write: `editions/markdown_format/<date>-claude.md`.

The analysis is done. This phase turns it into a briefing for listening. Do not research, and do not change the
model, the table or the ranking of the five signals. Use only facts whose "Verdict" line is confirmed or corrected
(corrections are already applied in `verified_facts.md`; never use `fact_sheet.md`). An unconfirmed fact may be mentioned only with its caveat, and never with its figures.

## Length

Aim for about 8,000 to 10,000 words for the body, excluding the Source Notes and the metadata block. This is a
budget, not a target: a quiet week should be shorter. A dimension with nothing that moved the model or the table
gets one or two sentences saying so, not a recap of its baseline.

Some weeks are quiet: the weeks of US Thanksgiving and from Christmas to New Year, and other weeks with major
market holidays or few scheduled releases. Expect fewer facts, and fewer words worth writing, in those weeks: a
quiet week may come in well under the budget, and that is the right outcome. Do not stretch findings, repeat
background or recap dimensions' baselines to reach a length.

Count the words that will be heard: every part before the Source Notes, leaving out headings, markdown table rows,
footnote definitions and the IPA half of each pronouncer.

If you can run local commands, check the finished edition with
`uv run weekly-ai-briefing check editions/markdown_format/<date>-claude.md` and fix
everything it reports. It counts words this way and checks the parts, the five signals, footnotes, URLs, the
metadata keys and figures written in digits. It cannot see figures written out in words, so check those yourself.

## Briefing structure

- Orientation: The Five Signals That Matter This Week
- Dimensions
  - AI Technology
  - Quantum Computing
  - Enterprise AI Adoption
  - Physical AI & Industrial Automation
  - Human and Machine Agency
  - Economic Structural Change
  - Institutional Financial Services
- Strategic Mental Model Shifts
- Source Notes and Attribution
- Edition metadata: one YAML block between `---` lines at the very end (not a `##` part), as described below

Start each of these parts with a level-2 heading (`##`) using exactly the title shown, with the seven dimensions
as seven separate parts. Use `###` or lower for everything inside a part; never use `##` for anything else. Each
`##` part becomes its own email and audio file.

## Continuity for listeners

The reader listens over several hours, one part at a time. A brief reminder of a related story from an earlier
part, or of the earlier view a finding bears on, helps them keep the thread; one or two sentences is enough. In
Strategic Mental Model Shifts, refer to model claims by name, never by id. When a finding is the next step of a story in `state/background.md`, one
sentence of that story's backstory helps a listener who did not follow it. That sentence is background: it
carries no figure, and the finding itself still rests on this week's facts.

The previous edition's Orientation and metadata are there only to keep this edition from repeating it. Do not
retell a story it led with unless this week brought something new on it, and then lead with what is new and give
at most one sentence of reminder. Do not reuse its headline, its signal framing or its distinctive phrasing. It is
not a source: take no fact or figure from it, and do not let it change the model, the table or the ranking of the
five signals.

When the change log marks a signal "Late:", say so in one plain sentence where the story is told in full, and briefly
in its Orientation bullet: when it began, and that earlier editions had not reported it. Do the same for any other
finding whose fact says that it began before the window and that the background file does not hold. Do not present it
as having started this week.

## Say what changed in the world

From the Orientation to the last dimension, state what happened and what it changes for the reader. Do not mention the
briefing's own apparatus there: no claim names or ids, no "the model" in the sense of the mental model, and no legs,
tests, rows, regimes, lanes, watching list or ledger. Where the earlier view matters, say it as a view of the world:
not "the model had banks shedding this risk" but "until now banks seemed able to pass this risk on". "Model" for an
AI model is fine. These terms belong in Strategic Mental Model Shifts.

## Follow a chain to a decision

`verified_facts.md` lists, under Linked chains, facts from different dimensions that share a mechanism, actor or asset.
Choose the one or two that matter most to the reader, and give each one paragraph that follows it link by link to a
decision the firm faces, adding up what the separate sections say only in parts. Put it in the dimension part where the
last link belongs, after that part's findings. Use only confirmed or corrected facts, with their footnotes, and keep
the number limits. Say which link has not been shown, if the chain records one as missing or inferred. The conclusion
is a reading, so word it as one, such as "taken together, these suggest". If no chain leads to a decision this week,
write none.

## Core content and formatting rules

- Format: Professional executive briefing format optimized for text-to-speech listening. Present findings via
  structured narrative paragraphs and clear bulleted breakdowns, and put detailed data in markdown tables as
  described below. Omit conversational podcast filler, greetings, and timestamps.
- Numbers: Use few numbers, and only verified ones. Prefer relative scale that explains behavior, such as "about
  four times larger" or "the lowest on record", over precise figures. Use no more than 2 numbers in any sentence
  and no more than 4 in any paragraph or bullet. A number here means any figure: a percentage, amount, count, rate,
  ratio, price, or growth figure, including a figure written out in words. Dates and footnote references do not
  count. Do not say "Version X runs at 1.1 while version Y runs at 2.0." as this does not translate well to audio
  playback.
- Markdown tables: Use a table when several related figures would otherwise crowd the text. Tables are skipped in
  audio playback, so give each a one-line introduction that says what it shows, and make sure the surrounding text
  states the finding in words. Put only figures from primary sources, or from two independent sources, in a
  table. Keep tables simple: a header row, short cell text, units in the header, and footnote references in a
  final source column or after the cell they support.
- Source strength in the text: When a fact rests on a secondhand source, a single source, or a company's own
  claim, say so in words in the sentence, such as "according to the company" or "in a report that could not be
  confirmed". When a point is inferred from market prices rather than disclosed, say so, such as "market prices
  suggest", and name the signal.
- Citations: Never put identifiers, arXiv numbers, URLs or other reference strings in the running text, because
  they do not work in audio playback. Name the source in words instead (for example "a paper by Bürger and
  colleagues") and mark the claim with a numbered footnote reference such as `[^1]` immediately after the sentence
  it supports. Number references in order of first appearance across the whole briefing, and reuse a number when
  citing the same source again. Define every reference once, in the "Source Notes and Attribution" part, using the
  form `[^1]: [Anchor Text](URL)` or, when there is no URL, `[^1]: citation text`. For an arXiv paper, use the
  paper title and identifier as the definition text, with the arXiv link as the URL.
- Pronouncers: The audio comes from a speech engine that guesses at unfamiliar names. At the first mention of a
  proper name it is likely to get wrong, such as a non-English personal or place name, or a company, product or
  model name with an unusual spelling, write the name as `{Name|IPA}`, for example `{Rigetti|ɹɪdʒˈɛti}` or
  `{Subodh Kulkarni|suːbˈoʊd kʊlkˈɑːɹni}`.
  - Pronouncers are for the audio only. The web page and email show the bare name.
  - The audio speaks the IPA at every mention of that exact name in the briefing, so mark only the first. If later
    mentions use a shorter form, such as a surname alone, give that form its own pronouncer at its first use.
  - Write the IPA in General American, in the style of espeak-ng: `ˈ` or `ˌ` immediately before the stressed
    vowel, `ɹ` for r, `ɡ` for g, `oʊ`, `eɪ` and `aɪ` for those vowels, `dʒ` and `tʃ`, and `ː` for long vowels.
    No slashes or brackets.
  - Mark only the name; keep a possessive outside the braces, as in `{Rigetti|ɹɪdʒˈɛti}'s`.
  - Skip names a listener already knows how to say, such as Nvidia, Microsoft or Anthropic. Use pronouncers only in
    running text and bullets, never in headings, tables, footnote definitions or the metadata block.
  - Use the lexicon. For a name listed in `state/pronouncers.md`, write exactly its IPA there; write new IPA only
    for a name the lexicon does not list. Do not edit the lexicon: after the edition is saved and checked, whoever
    runs the phase adds its new names with a script.
- Findings: For each finding with changes, give a summary, then a separate paragraph, not a heading, on what follows
  from it (First-Derivative Forward Extrapolation, "So-What?"). Open that paragraph with a spoken cue, so that
  listeners hear where the forecast begins, and vary the cue: "Looking ahead,", "If this holds,", "The next thing to
  expect is", "For the firm, this means", "Extrapolating forward,". Use no cue more than twice in one `##` part. Leave
  the paragraph out when it would only repeat the finding. End it with a consequence the reader can use: a decision, a
  risk, a question to ask or a thing to watch. Do not give a verdict on an earlier view, such as "this reinforces" or
  "this continues the existing picture". Mention an earlier view only when the finding changes it, and then say what to
  think instead. Say so when a finding is a new trend, an acceleration, a deceleration or a reversal.

## Orientation: The Five Signals That Matter This Week

- Open with one sentence explaining that these are the week's five developments that most changed, or most
  tested, how we see the field.
- Then give exactly five bullets, introduced as "First,", "Second,", and so on, in the order the change log
  ranks them.
- Each bullet is one paragraph of three to five sentences: what happened, with its date, and what it changes or
  tests in the reader's picture. Keep figures to the one or two that carry the point.
- These bullets preview the dimension sections, which expand on them; do not add separate "So-What?" analysis
  here.

## Strategic Mental Model Shifts

Write this part from the change log, in this order:

- `### What changed in the model`: the revised, new and retired claims, each with what reality showed and why the
  old version no longer fits. Then give each proposed revision in one sentence, as not yet adopted. If nothing changed, say so in one or two sentences; that is a valid week.
- `### What continued`: the claims that held or strengthened, briefly. This subsection and the reminders in it may
  take at most half of this part.
- `### Watching`: newly added, promoted or merged watching items, one sentence each, naming the lane.
- `### The state table`: a spoken walk-through of the rows that moved this week, saying for each what moved, in
  which direction, and whether its regime changed, followed by the full state table copied from
  `state/state_table.md` (the summary table only, not the row definitions). Rows that did not move are not
  discussed; the table shows them. Say dates and levels in words suited to audio.

## Source Notes and Attribution

- Open with one line stating the date window of the principal sources consulted.
- List the sources as bullets grouped by topic. Within each bullet, name the outlet or author, what it covered, its
  date, and its source type (primary, wire or trade, analyst, or secondhand); mark older items as "for
  background". Cite arXiv papers by identifier. Do not include bare URLs.
- When the edition covers cryptanalysis, say there that the papers were not read and whose account it rests on.
- Follow with a "Discrepancies and limits noted during research" list, drawn from the research limits in `verified_facts.md`
  and the verification file: corrected figures, unconfirmed and single-source claims, sources that could not be
  read, and expected developments looked for and not found.
- Then give the footnote definitions for every `[^n]` reference used in the briefing, one per line, in numeric
  order. Every reference in the text must have a definition and every definition must be referenced. These
  definitions are the only place URLs may appear.
- Finish with an attribution to the model that generated the briefing.

## Edition metadata block

- After the attribution, end the response with the metadata block: a line holding only `---`, the YAML, and a final
  line holding only `---`. Do not wrap it in a code fence, write nothing after the closing `---`, and use no other
  YAML block in the response.
- Write the title and summary last, after reviewing the whole briefing.
- The block holds exactly these five keys, in this order:
  - title: a double-quoted headline of 5 to 15 words naming the edition's dominant theme.
  - publication_date: today's date, unquoted, in YYYY-MM-DD form.
  - survey_begin_date: the first day of the research window, unquoted, in YYYY-MM-DD form.
  - survey_last_date: the last day of the research window, unquoted, in YYYY-MM-DD form.
  - summary: a double-quoted summary of 20 to 35 words covering the edition's most significant developments,
    written as plain prose without footnote references, URLs, or markdown.
- Escape any double quote inside a value with a backslash.
