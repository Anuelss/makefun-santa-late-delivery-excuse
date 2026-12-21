"""Write Santa's one-line excuse for a late Christmas delivery."""

import os

LINE = (
    "Ho ho, sorry I'm late \u2014 your HOA ticketed the sleigh for rooftop "
    "parking, and settling it took nine reindeer and a fruitcake."
)


def output_path() -> str:
    """Return the grader output path, falling back to a local folder."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> None:
    """Validate the line against the gate, then write it as one line."""
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line must be 1 to 140 characters, got {len(LINE)}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-empty line")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # Read the file back so a truncated or altered write fails loudly
    # here instead of reaching the judge as a different line.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise RuntimeError(f"entry file does not match the line: {written!r}")
    print(LINE)


if __name__ == "__main__":
    main()
