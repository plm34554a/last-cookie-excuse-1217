"""Last Cookie Excuse: write one funny excuse line for the judge."""

import os

# The excuse: a confession dressed up as witness protection, in reverse.
# The specificity of "the other eleven" is the turn -- it quietly admits
# the whole dozen vanished the same way, and lands on the final word.
LINE = (
    "I ate the last Christmas cookie before it could tell anyone "
    "what happened to the other eleven."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
