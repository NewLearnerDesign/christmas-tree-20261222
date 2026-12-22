"""The Christmas tree files its complaint, politely, in one line."""
import os

GRIEVANCES = [
    "dragged indoors",
    "dressed in tinsel",
    "watered exactly once, on Tuesday",
    "blamed for every needle on your carpet",
]


def complaint() -> str:
    listed = ", ".join(GRIEVANCES[:-1]) + f", and {GRIEVANCES[-1]}"
    line = f"I was {listed} — the needles are not litter, they are my resignation letter."
    assert 1 <= len(line) <= 200, len(line)
    return line


def emit(text: str) -> None:
    target = os.path.join(os.getenv("MAKEFUN_OUTPUT_DIR") or os.getenv("OUTPUT_DIR") or "/output", "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    emit(complaint())
