"""The GPS Has No Idea Where You Are -- make.fun entry.

Writes exactly one joke line, in the voice of a GPS unit speaking to a
lost driver, to /output/entry.txt.

The joke: the GPS, calm and helpful as ever, treats asking a passing
local as an ordinary routing instruction -- it has no idea where the
driver is, so it outsources the navigation to a gentleman with a dog.

Deterministic: no network, no randomness, no timestamps.
Standard library only.
"""

from pathlib import Path

LINE = "In 100 metres, please ask the gentleman with the dog. He knows where we are."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the single joke line to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
