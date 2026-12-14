"""Write the funniest one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late, my robot vacuum Kevin trapped both shoes under "
    "the sofa and, after twenty minutes of negotiations, released "
    "only the left one as goodwill."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
