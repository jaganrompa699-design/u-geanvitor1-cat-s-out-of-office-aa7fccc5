"""Cat's Out-of-Office — make.fun entry.

Writes one line (at most 200 characters) to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

# cat in charge: meetings cancelled, naps approved, zoomies deadline
LINE = (
    "Auto-reply: my human is on vacation and left me in charge. "
    "All meetings are cancelled, naps are approved, and urgent matters "
    "will be reviewed after my 3 p.m. zoomies, then forgotten."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
