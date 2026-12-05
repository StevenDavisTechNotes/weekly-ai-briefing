#!/usr/bin/env python3
"""Publish the newest edition: check, generate, push, wait for GitHub Pages, then email.

usage: uv run python scripts/publish_text.py
"""

import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PAGE_TIMEOUT_SECONDS = 10 * 60
POLL_SECONDS = 15
REQUEST_TIMEOUT_SECONDS = 15

PAGE_URL_CODE = (
    "from weekly_ai_briefing.config import MARKDOWN_FOLDER; "
    "from weekly_ai_briefing.email_briefing.briefing import edition_page_url, find_latest_briefing; "
    "briefing, _ = find_latest_briefing(MARKDOWN_FOLDER); "
    "print(edition_page_url(briefing.stem))"
)


def run(description: str, *command: str, capture: bool = False) -> str:
    """Run a command in the repository root; stop the script if it fails."""
    result = subprocess.run(command, cwd=REPO_ROOT, text=True, stdout=subprocess.PIPE if capture else None)
    if result.returncode != 0:
        sys.exit(f"{description} failed with exit code {result.returncode}.")
    return result.stdout if capture else ""


def page_is_live(url: str) -> bool:
    request = urllib.request.Request(url, method="HEAD")
    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            return response.status == 200
    except (urllib.error.URLError, TimeoutError):
        return False


def main() -> None:
    today = date.today().isoformat()

    # Stop before anything is generated or pushed if the code or the newest edition fails its checks.
    run("The test suite", "uv", "run", "pytest", "-q")
    run("The edition rule check", "uv", "run", "python", "-m", "weekly_ai_briefing.edition_checks", "--latest")

    run("Voice generation", "uv", "run", "python", "-m", "weekly_ai_briefing.email_briefing", "--voice")
    run("Blogger conversion", "uv", "run", "python", "-m", "weekly_ai_briefing.convert_for_blogger")
    run("Publishing", "uv", "run", "python", "-m", "weekly_ai_briefing.publish")
    run("git add", "git", "add", "index.html", "editions/html_format")
    run("git commit", "git", "commit", "-m", f"Publish {today} edition")
    run("git push", "git", "push")

    page_url = run("Getting the edition page URL", "uv", "run", "python", "-c", PAGE_URL_CODE, capture=True).strip()

    print(f"Waiting for GitHub Pages to publish {page_url} (up to 10 minutes)...")
    deadline = time.monotonic() + PAGE_TIMEOUT_SECONDS
    while time.monotonic() < deadline:
        if page_is_live(page_url):
            break
        print(f"The page is not live yet; checking again in {POLL_SECONDS} seconds.")
        time.sleep(POLL_SECONDS)
    else:
        sys.exit(
            f"Timed out waiting for {page_url}. Once GitHub Pages is live, send the email with: "
            "uv run python -m weekly_ai_briefing.email_briefing --email"
        )

    run("Email delivery", "uv", "run", "python", "-m", "weekly_ai_briefing.email_briefing", "--email")
    run("Source cache cleanup", "uv", "run", "python", "-m", "weekly_ai_briefing.source_cache", "--prune")


if __name__ == "__main__":
    main()
