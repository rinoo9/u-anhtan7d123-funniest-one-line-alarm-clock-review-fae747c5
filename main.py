"""One-line alarm clock review entry."""

import os

REVIEW = (
    "Five stars: my 6:30 alarm screams like a smoke detector with a grudge, "
    "then accepts a snooze tap as hush money for nine minutes."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 140, "review must fit the 140-character cap"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    os.chmod(entry_path, 0o644)
    print(REVIEW)


if __name__ == "__main__":
    main()
