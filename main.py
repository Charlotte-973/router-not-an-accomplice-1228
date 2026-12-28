"""A router confesses why that download will stay unfinished.

The joke lands in a single sentence, so this program keeps its job
narrow: prepare the destination folder, place the sentence there,
and leave the file readable for whoever collects the entries.
"""

import os
from pathlib import Path


CONFESSION = (
    "I carried your download to 99%, then I saw the filename "
    "\u2014 I'm a router, not an accomplice."
)


def choose_destination() -> Path:
    """Return the entry file path, honouring the runner's override."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    return folder / "entry.txt"


def sanity_check(text: str) -> None:
    """Guard the one-line contract before anything touches disk.

    A router may drop packets, but this entry must not drop its
    punchline onto a second line or past the length ceiling.
    """
    assert 1 <= len(text) <= 180, "line length outside allowed range"
    assert "\n" not in text and "\r" not in text, "must stay one line"


def deliver() -> None:
    os.umask(0o022)
    sanity_check(CONFESSION)
    target = choose_destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CONFESSION + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    deliver()
