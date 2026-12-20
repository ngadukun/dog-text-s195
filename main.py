#!/usr/bin/env python3
"""One text message from a dog who has somehow obtained a phone.

Dogs do not prioritise like people. A rug incident that would top a
human's agenda gets demoted to a footnote the moment the squirrel
reappears at the window, acting like a tenant. The lowercase, breathless
delivery sells that this was typed with paws, mid-crisis.
"""

import os
from pathlib import Path

CHARACTER_BUDGET = 160  # the brief caps the text at 160 characters
FILENAME = "entry.txt"

# Three escalating dispatches from the front line: the alert, the
# insult to the household hierarchy, and the confession buried where
# the dog hopes nobody will dwell on it.
ALERT = "human. the squirrel is back."
OUTRAGE = "he looked at me through the window like HE pays rent."
CONFESSION = "also i threw up on the rug but let's focus on the squirrel"


def dog_text() -> str:
    """Join the dispatches and verify the message fits the brief."""
    message = " ".join([ALERT, OUTRAGE, CONFESSION])
    assert message == message.strip(), "no stray padding"
    assert "\n" not in message, "a text, not an essay"
    assert 0 < len(message) <= CHARACTER_BUDGET, len(message)
    return message


def output_path() -> Path:
    """MAKEFUN_OUTPUT_DIR wins; otherwise write next to main.py.

    That split keeps the judging run clean (the text lands in the
    folder the runner prepared) while still letting anyone who clones
    the repo run the script bare and see entry.txt appear beside it,
    byte-for-byte the same message either way.
    """
    folder = os.getenv("MAKEFUN_OUTPUT_DIR", "").strip()
    base = Path(folder).expanduser() if folder else Path(__file__).resolve().parent
    return base / FILENAME


def run() -> None:
    message = dog_text()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(message + "\n")
    print(message)


if __name__ == "__main__":
    run()
