"""Christmas morning, 6 a.m. The tree finally gets one sentence."""
import os
from collections import OrderedDict

GRIEVANCES = OrderedDict([
    ("star", "held your crooked star"),
    ("lights", "wore 400 lights"),
    ("ornaments", "47 ornaments"),
    ("cat", "served as the cat's ladder"),
    ("water", "my water bowl has been empty since Tuesday"),
])


def complaint() -> str:
    held = ", ".join(list(GRIEVANCES.values())[:3])
    return (
        f"I {held} all night and {GRIEVANCES['cat']} — "
        f"{GRIEVANCES['water']}, so yes, the needles on your presents are deliberate."
    )


def main() -> None:
    line = complaint()
    assert len(line) <= 200, len(line)
    print(line)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")


if __name__ == "__main__":
    main()
