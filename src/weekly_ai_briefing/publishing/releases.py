"""GitHub releases that hold an edition's mp3 files; needs the GitHub CLI (gh), logged in."""

import shutil
import subprocess

from weekly_ai_briefing.config import GITHUB_REPO, MP3_FOLDER, POST_TITLE
from weekly_ai_briefing.edition.files import edition_name


def page_title(date: str) -> str:
    return f"{POST_TITLE} - {date}"


def release_asset_url(tag: str, filename: str) -> str:
    return f"https://github.com/{GITHUB_REPO}/releases/download/{tag}/{filename}"


def gh(*args: str) -> str:
    executable = shutil.which("gh")
    if executable is None:
        raise RuntimeError("GitHub CLI not found; install it (winget install GitHub.cli) and run 'gh auth login'")
    # gh's own error messages go straight to the terminal.
    return subprocess.run([executable, *args], check=True, stdout=subprocess.PIPE, text=True).stdout


def release_tags() -> set[str]:
    output = gh("release", "list", "--repo", GITHUB_REPO, "--limit", "1000", "--json", "tagName", "--jq", ".[].tagName")
    return set(output.split())


def upload_release(date: str, existing_tags: set[str]) -> str:
    """Attaches the edition's mp3 files to its release, creating the release if needed. Returns the tag."""
    tag = edition_name(date)
    folder = MP3_FOLDER / tag
    mp3_paths = [str(path) for path in sorted(folder.glob("*.mp3"))]
    if not mp3_paths:
        raise FileNotFoundError(f"No mp3 files in {folder}; run 'weekly-ai-briefing voice' first")
    if tag in existing_tags:
        gh("release", "upload", tag, *mp3_paths, "--clobber", "--repo", GITHUB_REPO)
    else:
        gh(
            "release",
            "create",
            tag,
            *mp3_paths,
            "--repo",
            GITHUB_REPO,
            "--title",
            page_title(date),
            "--notes",
            f"Audio for the {date} briefing.",
        )
    return tag
