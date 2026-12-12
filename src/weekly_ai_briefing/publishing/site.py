"""GitHub Pages site: one page per edition plus an index, with each voiced section's mp3 played from a release.

Rebuilding the site writes index.html and editions/html_format/; commit and push them afterwards to publish.
"""

import html
import urllib.error
import urllib.request
from typing import NamedTuple

from weekly_ai_briefing.config import HTML_FOLDER, MARKDOWN_FOLDER, POST_TITLE, SITE_INDEX
from weekly_ai_briefing.edition.bottom_matter import split_bottom_matter
from weekly_ai_briefing.edition.files import (
    audio_stem,
    edition_name,
    list_briefings,
    mp3_filename,
    page_path,
    page_stem,
)
from weekly_ai_briefing.edition.sections import Section, is_text_only, split_sections
from weekly_ai_briefing.publishing.releases import page_title, release_asset_url, release_tags, upload_release
from weekly_ai_briefing.rendering.markdown_html import markdown_to_html, strip_heading
from weekly_ai_briefing.rendering.templates import render_template


class Edition(NamedTuple):
    date: str
    briefing_stem: str
    has_audio: bool
    title: str
    summary: str


def audio_player(url: str) -> str:
    # preload="none": opening a page must not download the whole edition on a phone.
    return f'<audio controls preload="none"><source type="audio/mpeg" src="{html.escape(url)}"></audio>'


def insert_after_heading(rendered: str, extra: str) -> str:
    """Places extra after the first level-2 heading, or first when there is none."""
    end = rendered.find("</h2>")
    if end == -1:
        return f"{extra}\n{rendered}"
    end += len("</h2>")
    return f"{rendered[:end]}\n{extra}{rendered[end:]}"


def render_edition_page(date: str, briefing_stem: str, sections: list[Section], has_audio: bool) -> str:
    """Renders one briefing, with a player under each voiced section's heading when has_audio."""
    tag = edition_name(date)
    parts = []
    for number, section in enumerate(sections, start=1):
        markdown = strip_heading(section.markdown) if number == 1 else section.markdown  # the page has its own title
        rendered = markdown_to_html(markdown)
        if has_audio and not is_text_only(section):
            url = release_asset_url(tag, mp3_filename(briefing_stem, number))
            rendered = insert_after_heading(rendered, audio_player(url))
        parts.append((number, rendered))
    return render_template("github_hosted_edition.html.j2", title=page_title(date), sections=parts)


def render_index(editions: list[Edition]) -> str:
    """Renders the editions in the order given: date, title with summary, and icons, with no column headings."""
    return render_template(
        "github_hosted_index.html.j2",
        title=POST_TITLE,
        html_folder=HTML_FOLDER.as_posix(),
        editions=editions,
    )


def write_site(release_tags: set[str]) -> list[Edition]:
    """Writes the page of every briefing in MARKDOWN_FOLDER and the index; audio where a release exists."""
    HTML_FOLDER.mkdir(parents=True, exist_ok=True)
    editions = []
    for date, path in list_briefings(MARKDOWN_FOLDER):
        bottom_matter, body = split_bottom_matter(path.read_text(encoding="utf-8"))
        if bottom_matter is None:
            raise ValueError(
                f"{path} has no YAML bottom matter"
                " (title, publication_date, survey_begin_date, survey_last_date, summary)",
            )
        if bottom_matter.publication_date.isoformat() != date:
            raise ValueError(
                f"{path}: publication_date {bottom_matter.publication_date} does not match the file name date {date}",
            )
        edition = Edition(
            date,
            page_stem(date),
            edition_name(date) in release_tags,
            bottom_matter.title,
            bottom_matter.summary,
        )
        sections = split_sections(body)
        page = render_edition_page(date, audio_stem(date), sections, edition.has_audio)
        page_path(date).write_text(page, encoding="utf-8")
        editions.append(edition)
    SITE_INDEX.write_text(render_index(editions), encoding="utf-8")
    return editions


def page_is_live(url: str) -> bool:
    request = urllib.request.Request(url, method="HEAD")
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return response.status == 200
    except urllib.error.URLError, TimeoutError:  # includes HTTPError, e.g. 404 before GitHub Pages has built the page
        return False


def publish_site(date: str | None, upload: bool) -> list[Edition]:
    """Uploads the edition's mp3 files to its release when upload is set, then rebuilds the site.

    date defaults to the latest briefing's.
    """
    dates = [found for found, _ in list_briefings(MARKDOWN_FOLDER)]
    if not dates:
        raise ValueError(f"no briefings in {MARKDOWN_FOLDER}")
    date = date or dates[0]
    if date not in dates:
        raise ValueError(f"no briefing dated {date} in {MARKDOWN_FOLDER}")
    tags = release_tags()
    if upload:
        tags.add(upload_release(date, tags))
        print(f"Uploaded {date} audio to release {edition_name(date)}")
    editions = write_site(tags)
    print(f"Wrote {SITE_INDEX} and {len(editions)} pages in {HTML_FOLDER}")
    print(f"Next: git add {SITE_INDEX} {HTML_FOLDER.as_posix()}; git commit; git push")
    return editions
