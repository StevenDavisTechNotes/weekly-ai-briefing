"""The whole weekly release: check, voice, publish, push, wait for GitHub Pages, email, then audit the audio.

Stops before anything is generated or pushed if the tests or the newest edition fail their checks. The comparison with
the verified facts is checked only for an edition that has an edition_check.md; one from `generate` has none.
"""

import subprocess
import time
from datetime import date

from weekly_ai_briefing.audio.mispronunciations import run as audit_audio
from weekly_ai_briefing.audio.voicing import voice_latest
from weekly_ai_briefing.config import MARKDOWN_FOLDER, REPO_ROOT
from weekly_ai_briefing.edition.checks import check_path
from weekly_ai_briefing.edition.files import edition_page_url, latest_briefing, page_stem
from weekly_ai_briefing.generation.run_metrics import runs_folder
from weekly_ai_briefing.generation.source_cache import prune_and_report
from weekly_ai_briefing.harness.edition_review import check_review
from weekly_ai_briefing.history.index import update_index
from weekly_ai_briefing.publishing.blogger import convert_edition
from weekly_ai_briefing.publishing.mail import send_latest_edition
from weekly_ai_briefing.publishing.site import page_is_live, publish_site

PAGE_TIMEOUT_SECONDS = 10 * 60
POLL_SECONDS = 15


def run(description: str, *command: str) -> None:
    """Runs a command in the repository root; raises RuntimeError if it fails."""
    result = subprocess.run(command, cwd=REPO_ROOT)
    if result.returncode != 0:
        raise RuntimeError(f"{description} failed with exit code {result.returncode}.")


def wait_for_page(url: str) -> None:
    print(f"Waiting for GitHub Pages to publish {url} (up to 10 minutes)...")
    deadline = time.monotonic() + PAGE_TIMEOUT_SECONDS
    while time.monotonic() < deadline:
        if page_is_live(url):
            return
        print(f"The page is not live yet; checking again in {POLL_SECONDS} seconds.")
        time.sleep(POLL_SECONDS)
    raise RuntimeError(
        f"Timed out waiting for {url}. Once GitHub Pages is live, send the email with: uv run weekly-ai-briefing email",
    )


def check_against_record(edition_date: str) -> None:
    """Raises RuntimeError if the edition's comparison with the verified facts has something open."""
    if not (runs_folder() / edition_date / "edition_check.md").is_file():
        print(f"No edition check for {edition_date}; skipping it.")
        return
    _, _, problems = check_review(edition_date)
    if problems:
        raise RuntimeError("The edition check failed: " + "; ".join(problems))


def run_release() -> None:
    run("The test suite", "uv", "run", "pytest", "-q")
    briefing_path, edition_date = latest_briefing(MARKDOWN_FOLDER)
    problems, _ = check_path(briefing_path)
    if problems:
        raise RuntimeError("The edition rule check failed: " + "; ".join(problems))
    check_against_record(edition_date)

    voice_latest(None, check=True)
    convert_edition(None)
    publish_site(None, upload=True)
    run("git add", "git", "add", "index.html", "editions/html_format")
    run("git commit", "git", "commit", "-m", f"Publish {date.today().isoformat()} edition")
    run("git push", "git", "push")

    wait_for_page(edition_page_url(page_stem(edition_date)))
    send_latest_edition()
    update_index(edition_date)
    audit_audio(edition_date, None)  # a report for the next edition's lexicon; nothing in it blocks the release
    prune_and_report()
