"""A smaller starting file for one research worker, or for phase B, in place of the whole model.

The model, state table and background together are too much to read for a worker that bears on a few claims. Its pack
keeps each assigned claim's test, the names of its legs, its latest week and the evidence against it, and leaves out the
older evidence for it. Phase B checks facts rather than claims, so its pack has every claim's test, the watching items
and the state table, and no evidence. Both search the full files for anything they need by name.

Run it as `uv run weekly-ai-briefing state-pack <date> <1-7 or B>`.
"""

import re
from pathlib import Path

from weekly_ai_briefing.edition.checks import DIMENSIONS
from weekly_ai_briefing.generation.run_metrics import runs_folder
from weekly_ai_briefing.generation.verified_facts import blocks, part
from weekly_ai_briefing.harness.drafts import assigned_items, drafts_folder, state_texts

WEEK = "In the week to "
WEEK_DATE = re.compile(rf"{WEEK}(\d{{4}}-\d{{2}}-\d{{2}})")
WHY = "- Why we believe it"
LEG_INDENT = 2
BRIEF_LINE = re.compile(r"^- (?:Claim|Would be wrong if): .*$", re.MULTILINE)
VERIFICATION_LINE = re.compile(r"^- (?:Claim|Dimensions|Would be wrong if): .*$", re.MULTILINE)


def brief_claim(body: str, latest: str) -> str:
    """The claim without its older evidence: legs named, the latest week and the evidence against it in full."""
    kept: list[str] = []
    whole: int | None = None  # the indent of a bullet being kept with everything below it
    in_evidence = False
    for line in body.strip().splitlines():
        indent = len(line) - len(line.lstrip())
        if indent == 0:
            in_evidence = line.startswith(WHY)
            whole = None
            kept.append(line)
        elif not in_evidence or (whole is not None and indent > whole):
            kept.append(line)
        else:
            whole = indent if line.lstrip().startswith((f"- {WEEK}{latest}", "- Against the claim")) else None
            if whole is not None or indent == LEG_INDENT:
                kept.append(line)
    return "\n".join(kept)


def model_sections(model: str) -> list[str]:
    """The model's parts after its claims, in full."""
    return [
        f"## {title}\n\n{text}"
        for title in ("Proposed revisions", "Watching", "Test calendar")
        if (text := part(model, title).strip())
    ]


def summary_rows(table: str) -> str:
    rows = [line for line in table.partition("## Row definitions")[0].splitlines() if line.startswith("|")]
    return "## State table\n\n" + "\n".join(rows)


def verification_pack(model: str, table: str) -> str:
    sections = [
        "# State for verification\n\n"
        "The evidence for the claims is left out. Search `state/current_model.md` and `state/background.md` with grep "
        "for anything you need by name.",
        "## Claims",
        *(
            f"### {heading}\n\n" + "\n".join(VERIFICATION_LINE.findall(body))
            for heading, body in blocks(part(model, "Claims")).items()
        ),
        *model_sections(model),
        summary_rows(table),
        f"## Row definitions\n\n{part(table, 'Row definitions').strip()}",
    ]
    return "\n\n".join(sections) + "\n"


def pack(number: int, model: str, table: str, background: str) -> str:
    claims, rows = assigned_items(number=number, model=model, table=table)
    latest = max(WEEK_DATE.findall(model), default="")
    bodies = blocks(part(model, "Claims"))
    own = {heading: body for heading, body in bodies.items() if heading.split(" ", 1)[0] in claims}
    sections = [
        f"# State for {DIMENSIONS[number - 1]}\n\n"
        "Older evidence for your claims, and the evidence on other claims, is left out. Search "
        "`state/current_model.md` with grep for anything you need by name.",
        "## Claims",
        *(f"### {heading}\n\n{brief_claim(body, latest=latest)}" for heading, body in own.items()),
        "## Other claims",
        *(
            f"### {heading}\n\n" + "\n".join(BRIEF_LINE.findall(body))
            for heading, body in bodies.items()
            if heading not in own
        ),
    ]
    sections += model_sections(model)
    definitions = blocks(part(table, "Row definitions"))
    sections += [
        summary_rows(table),
        *(f"### {row}\n\n{definitions[row].strip()}" for row in rows),
    ]
    stories = [
        f"### {story.strip()}"
        for story in re.split(r"^## (?=B-)", background, flags=re.MULTILINE)[1:]
        if set(re.findall(r"M-\d+", story.partition("- Milestones")[0])) & set(claims)
    ]
    if stories:
        sections += ["## Background", *stories]
    return "\n\n".join(sections) + "\n"


def write_pack(date: str, worker: str) -> tuple[Path, int]:
    """Writes the pack of a research dimension, or of phase B, beside its drafts; returns its path and word count."""
    model, table = state_texts(date)
    if worker == "B":
        text = verification_pack(model=model, table=table)
        path = runs_folder() / date / "verification_drafts" / "state.md"
    else:
        number = int(worker)
        background = runs_folder().parent / "background.md"
        text = pack(
            number=number,
            model=model,
            table=table,
            background=background.read_text(encoding="utf-8") if background.is_file() else "",
        )
        path = drafts_folder(date) / f"state_D{number}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path, len(text.split())
