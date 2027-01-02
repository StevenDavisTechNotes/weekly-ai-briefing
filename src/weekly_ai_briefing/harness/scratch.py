"""Empties tmp/, where agent sessions keep their scripts and temporary files.

Run it as `uv run weekly-ai-briefing clear-tmp`, only while no session is using the folder.
"""

import shutil

from weekly_ai_briefing.config import SCRATCH_FOLDER


def clear_scratch() -> int:
    """Deletes everything in the scratch folder, creating it if missing; returns the number of entries deleted."""
    SCRATCH_FOLDER.mkdir(exist_ok=True)
    entries = list(SCRATCH_FOLDER.iterdir())
    for path in entries:
        try:
            if path.is_dir() and not path.is_symlink():
                shutil.rmtree(path)
            else:
                path.unlink()
        except PermissionError as error:
            raise RuntimeError(f"{path} is in use; close what uses it and run clear-tmp again") from error
    return len(entries)
