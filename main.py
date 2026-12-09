"""Write one complete tiny story to the output folder."""

import os
from pathlib import Path

OPENING = "For forty years, Elias wound the station clock at dawn;"
TURN = "the morning he overslept, the whole town arrived late together, laughing,"
ENDING = "and he finally understood they had never needed the time — only him."


def story() -> str:
    return " ".join((OPENING, TURN, ENDING))


def deliver() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(story(), encoding="utf-8")


if __name__ == "__main__":
    deliver()
